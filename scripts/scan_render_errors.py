"""DB 전체 수식($...$)을 실제 KaTeX로 렌더 시도해 "진짜 렌더링 에러"만 찾아낸다.

프론트(frontend/src/components/content/QuestionContent.tsx)가 쓰는 것과 동일하게
rehype-katex 기본 옵션(throwOnError: true, macros/trust 커스텀 없음, katex@^0.18.1
그대로)으로 렌더를 시도한다. 백엔드가 렌더 직전에 거치는
pdf_engine._normalize_math_text() 정규화까지 동일하게 적용한 뒤 검사하므로,
실제로 화면에서 깨지는 수식만 골라낸다(문법은 멀쩡한데 모양만 어색한 슬래시분수
같은 스타일 이슈는 별도 — scan_db_issues.py/detect_bare_math_words.py 영역).

사용:
    python3 scripts/scan_render_errors.py                # 전체 스캔
    python3 scripts/scan_render_errors.py --limit 500     # 문항 500개만(디버그)
    python3 scripts/scan_render_errors.py --out report.json
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "db" / "mathdb.sqlite"
NODE_SCRIPT = ROOT / "scripts" / "katex_render_check.js"

sys.path.insert(0, str(ROOT / "app"))
from pdf_engine import _normalize_math_text  # noqa: E402

_MATH_RE = re.compile(r"\$([^$]+?)\$")


def extract_segments(text: str, raw: bool = False) -> list[str]:
    if not text:
        return []
    if not raw:
        try:
            text = _normalize_math_text(text)
        except Exception:
            return []
    return _MATH_RE.findall(text)


def choices_texts(raw) -> list[str]:
    """raw: choices 컬럼 — SQLite는 JSON 문자열, Postgres jsonb는 psycopg2가
    이미 list/dict 로 자동 디코딩해서 넘겨준다(fix_katex_render_errors.py::
    fix_choices() 와 동일 이유 — 둘 다 처리해야 운영에서도 선지가 스캔됨)."""
    if not raw:
        return []
    if isinstance(raw, (list, dict)):
        items = raw
    else:
        try:
            items = json.loads(raw)
        except (TypeError, ValueError):
            return []
    if not isinstance(items, list):
        return []
    out = []
    for it in items:
        if isinstance(it, dict):
            t = it.get("text")
            if t:
                out.append(t)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=None, help="문항 수 제한(디버그용)")
    ap.add_argument("--out", default=None, help="실패 목록 전체 JSON 저장 경로")
    ap.add_argument("--raw", action="store_true",
                    help="_normalize_math_text 정규화 없이 DB 원문 그대로 추출 "
                         "(DB에 다시 정확히 매칭해서 패치해야 할 때 사용)")
    args = ap.parse_args()

    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row

    q_sql = "SELECT question_id, file_source, question_number, question_text, choices FROM questions"
    if args.limit:
        q_sql += f" LIMIT {args.limit}"
    questions = con.execute(q_sql).fetchall()

    qids = [r["question_id"] for r in questions]
    solutions_by_qid: dict[int, str] = {}
    CHUNK = 900  # SQLite 바인드 변수 한도(999) 회피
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

    items: list[tuple[str, str, str]] = []  # (natural_key, field, latex)
    for r in questions:
        key = f"{r['file_source']}#{r['question_number']}"
        for seg in extract_segments(r["question_text"], raw=args.raw):
            items.append((key, "question_text", seg))
        for i, ctext in enumerate(choices_texts(r["choices"])):
            for seg in extract_segments(ctext, raw=args.raw):
                items.append((key, f"choice[{i}]", seg))
        sol = solutions_by_qid.get(r["question_id"])
        if sol:
            for seg in extract_segments(sol, raw=args.raw):
                items.append((key, "solution_text", seg))

    print(f"대상 수식 세그먼트: {len(items):,}건 (문항 {len(questions):,}개)")
    if not items:
        return

    proc = subprocess.Popen(
        ["node", str(NODE_SCRIPT)],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True, bufsize=1,
    )
    input_lines = "".join(
        json.dumps({"id": i, "latex": latex, "display": False}, ensure_ascii=False) + "\n"
        for i, (_, _, latex) in enumerate(items)
    )
    out, err = proc.communicate(input=input_lines, timeout=1800)
    if proc.returncode != 0:
        print("node 실행 에러:", err[:2000], file=sys.stderr)
        sys.exit(1)

    results = {}
    for line in out.splitlines():
        if not line.strip():
            continue
        d = json.loads(line)
        results[d["id"]] = d

    failures = []
    for i, (key, field, latex) in enumerate(items):
        res = results.get(i)
        if res is None or not res.get("ok"):
            failures.append({
                "key": key, "field": field, "latex": latex,
                "error": (res or {}).get("error", "no result"),
            })

    print(f"\n렌더 실패: {len(failures):,}건 / {len(items):,}건")

    by_key = defaultdict(list)
    for f in failures:
        by_key[f["key"]].append(f)
    print(f"영향받는 문항 수: {len(by_key):,}개\n")

    print("── 상위 5건 샘플 ──")
    for f in failures[:5]:
        print(f"[{f['key']}] ({f['field']}) {f['latex'][:60]!r}")
        print(f"  → {f['error']}")

    if args.out:
        out_path = Path(args.out)
        out_path.write_text(json.dumps({
            "total_segments": len(items),
            "total_questions": len(questions),
            "failures": failures,
        }, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\n전체 결과 저장: {out_path}")


if __name__ == "__main__":
    main()
