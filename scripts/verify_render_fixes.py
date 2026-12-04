"""fix_katex_render_errors.py 의 10종 패턴을 DB 전체 수식에 적용했을 때
1) 원래 실패하던 것 중 몇 건이 고쳐지는지
2) 원래 멀쩡하던 것 중 혹시 새로 깨지는 게 있는지(회귀)
를 같은 추출본으로 전/후 두 번 렌더 체크해서 비교한다. DB에는 아직 쓰지 않는다
(읽기 전용 검증 — DB 적용은 별도 스크립트에서, 이 결과를 사용자에게 보고한 뒤).

사용:
    python3 scripts/verify_render_fixes.py [--limit N]
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "db" / "mathdb.sqlite"
NODE_SCRIPT = ROOT / "scripts" / "katex_render_check.js"

sys.path.insert(0, str(ROOT / "app"))
sys.path.insert(0, str(ROOT / "scripts"))
from pdf_engine import _normalize_math_text  # noqa: E402
from fix_katex_render_errors import fix_text  # noqa: E402

_MATH_RE = re.compile(r"\$([^$]+?)\$")


def extract_segments(text: str) -> list[str]:
    if not text:
        return []
    try:
        text = _normalize_math_text(text)
    except Exception:
        return []
    return _MATH_RE.findall(text)


def choices_texts(raw) -> list[str]:
    if not raw:
        return []
    try:
        items = json.loads(raw)
    except (TypeError, ValueError):
        return []
    if not isinstance(items, list):
        return []
    return [it.get("text") for it in items if isinstance(it, dict) and it.get("text")]


def render_check(latex_list: list[str]) -> list[bool]:
    proc = subprocess.Popen(
        ["node", str(NODE_SCRIPT)],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True, bufsize=1,
    )
    input_lines = "".join(
        json.dumps({"id": i, "latex": latex, "display": False}, ensure_ascii=False) + "\n"
        for i, latex in enumerate(latex_list)
    )
    out, err = proc.communicate(input=input_lines, timeout=1800)
    if proc.returncode != 0:
        print("node 실행 에러:", err[:2000], file=sys.stderr)
        sys.exit(1)
    results = [False] * len(latex_list)
    for line in out.splitlines():
        if not line.strip():
            continue
        d = json.loads(line)
        if d.get("ok"):
            results[d["id"]] = True
    return results


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=None)
    args = ap.parse_args()

    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    q_sql = "SELECT question_id, file_source, question_number, question_text, choices FROM questions"
    if args.limit:
        q_sql += f" LIMIT {args.limit}"
    questions = con.execute(q_sql).fetchall()

    qids = [r["question_id"] for r in questions]
    solutions_by_qid: dict[int, str] = {}
    CHUNK = 900
    for i in range(0, len(qids), CHUNK):
        chunk = qids[i:i + CHUNK]
        placeholders = ",".join("?" * len(chunk))
        rows = con.execute(
            f"SELECT question_id, solution_text FROM solutions WHERE question_id IN ({placeholders})",
            chunk,
        ).fetchall()
        for r in rows:
            solutions_by_qid[r["question_id"]] = r["solution_text"]
    con.close()

    keys: list[str] = []
    fields: list[str] = []
    originals: list[str] = []
    for r in questions:
        key = f"{r['file_source']}#{r['question_number']}"
        for seg in extract_segments(r["question_text"]):
            keys.append(key); fields.append("question_text"); originals.append(seg)
        for i, ctext in enumerate(choices_texts(r["choices"])):
            for seg in extract_segments(ctext):
                keys.append(key); fields.append(f"choice[{i}]"); originals.append(seg)
        sol = solutions_by_qid.get(r["question_id"])
        if sol:
            for seg in extract_segments(sol):
                keys.append(key); fields.append("solution_text"); originals.append(seg)

    print(f"대상 수식 세그먼트: {len(originals):,}건 (문항 {len(questions):,}개)")

    fixed = [fix_text(s) for s in originals]
    n_changed = sum(1 for a, b in zip(originals, fixed) if a != b)
    print(f"수정 규칙이 실제로 건드린 세그먼트: {n_changed:,}건")

    print("원본 렌더 체크 중...")
    before_ok = render_check(originals)
    print("수정본 렌더 체크 중...")
    after_ok = render_check(fixed)

    before_fail = sum(1 for ok in before_ok if not ok)
    after_fail = sum(1 for ok in after_ok if not ok)
    print(f"\n원본 실패: {before_fail:,}건 → 수정본 실패: {after_fail:,}건")

    resolved = 0
    regressed = []
    still_failing = []
    for i in range(len(originals)):
        if not before_ok[i] and after_ok[i]:
            resolved += 1
        elif before_ok[i] and not after_ok[i]:
            regressed.append(i)
        elif not before_ok[i] and not after_ok[i]:
            still_failing.append(i)

    print(f"고쳐짐(fail→ok): {resolved:,}건")
    print(f"회귀(ok→fail)  : {len(regressed):,}건  ← 0이어야 안전")
    print(f"여전히 실패     : {len(still_failing):,}건")

    if regressed:
        print("\n── 회귀 샘플(최대 10건) ──")
        for i in regressed[:10]:
            print(f"[{keys[i]}] ({fields[i]})")
            print(f"  원본: {originals[i][:90]!r}")
            print(f"  수정: {fixed[i][:90]!r}")

    report = {
        "total_segments": len(originals),
        "changed_segments": n_changed,
        "before_fail": before_fail,
        "after_fail": after_fail,
        "resolved": resolved,
        "regressed": [
            {"key": keys[i], "field": fields[i], "before": originals[i], "after": fixed[i]}
            for i in regressed
        ],
        "still_failing_sample": [
            {"key": keys[i], "field": fields[i], "latex": originals[i]}
            for i in still_failing[:200]
        ],
    }
    out_path = Path("/Users/youngwoolee/.claude/jobs/15953fa4/tmp/verify_render_fixes.json")
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n전체 결과 저장: {out_path}")


if __name__ == "__main__":
    main()
