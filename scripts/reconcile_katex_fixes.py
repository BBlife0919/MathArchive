"""교차검수에서 fix_combo_notation 이 C/P/H 가 아닌 글자(D/O/M/a/R 등 — 점 이름·
수열첨자가 다른 버그로 조합표기와 같은 모양이 된 경우)까지 조합표기로 잘못
변환한 사고를 발견(2026-12-04). fix_katex_render_errors.py 를 이미 수정했으니
(C/P/H 로 제한), "수정 전 원본 백업"(apply_katex_render_fixes.py 적용 직전에
떠둔 db/mathdb.sqlite 스냅샷)을 기준으로 지금의 새 규칙을 다시 돌려 현재 DB와
비교 → 달라진 곳만(=잘못 바뀐 뒤 되돌려야 할 곳) 로컬+운영에 재적용한다.

사용:
    python3 scripts/reconcile_katex_fixes.py                 # dry-run
    python3 scripts/reconcile_katex_fixes.py --apply-local
    python3 scripts/reconcile_katex_fixes.py --apply-cloud
"""
from __future__ import annotations

import argparse
import json
import os
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "db" / "mathdb.sqlite"
BACKUP = Path("/Users/youngwoolee/.claude/jobs/15953fa4/tmp/mathdb_before_render_fix.sqlite.bak")

try:
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
except ImportError:
    pass

sys.path.insert(0, str(ROOT / "scripts"))
from fix_katex_render_errors import fix_field, fix_choices  # noqa: E402


def compute_diffs():
    """백업(원본) 기준으로 새 규칙을 다시 적용한 값과, 지금 현재 DB 값을 비교."""
    bak = sqlite3.connect(f"file:{BACKUP}?mode=ro", uri=True)
    bak.row_factory = sqlite3.Row
    cur = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    cur.row_factory = sqlite3.Row

    q_diffs = []  # (question_id, file_source, question_number, field, recomputed_value, current_value)
    bak_rows = {r["question_id"]: r for r in bak.execute(
        "SELECT question_id, file_source, question_number, question_text, choices FROM questions"
    ).fetchall()}
    cur_rows = {r["question_id"]: r for r in cur.execute(
        "SELECT question_id, question_text, choices FROM questions"
    ).fetchall()}

    for qid, br in bak_rows.items():
        cr = cur_rows.get(qid)
        if cr is None:
            continue
        if br["question_text"]:
            recomputed = fix_field(br["question_text"])
            if recomputed != cr["question_text"]:
                q_diffs.append((qid, br["file_source"], br["question_number"],
                                 "question_text", recomputed, cr["question_text"]))
        new_ch, ch_changed_from_orig = fix_choices(br["choices"])
        recomputed_choices = new_ch if ch_changed_from_orig else br["choices"]
        cur_choices = cr["choices"]
        # 둘 다 JSON 문자열이므로 파싱해서 비교(공백 등 serialize 차이 무시)
        try:
            same = json.loads(recomputed_choices or "null") == json.loads(cur_choices or "null")
        except (TypeError, ValueError):
            same = recomputed_choices == cur_choices
        if not same:
            q_diffs.append((qid, br["file_source"], br["question_number"],
                             "choices", recomputed_choices, cur_choices))

    s_diffs = []  # (solution_id, file_source, question_number, recomputed_value, current_value)
    bak_srows = {r["solution_id"]: r for r in bak.execute(
        "SELECT s.solution_id, s.question_id, s.solution_text, q.file_source, q.question_number "
        "FROM solutions s JOIN questions q ON s.question_id = q.question_id"
    ).fetchall()}
    cur_srows = {r["solution_id"]: r for r in cur.execute(
        "SELECT solution_id, solution_text FROM solutions"
    ).fetchall()}
    for sid, br in bak_srows.items():
        cr = cur_srows.get(sid)
        if cr is None or not br["solution_text"]:
            continue
        recomputed = fix_field(br["solution_text"])
        if recomputed != cr["solution_text"]:
            s_diffs.append((sid, br["file_source"], br["question_number"],
                             recomputed, cr["solution_text"]))

    bak.close(); cur.close()
    return q_diffs, s_diffs


def apply_local(q_diffs, s_diffs) -> None:
    con = sqlite3.connect(str(DB))
    for qid, _fs, _qn, field, new_val, _old in q_diffs:
        con.execute(f"UPDATE questions SET {field}=? WHERE question_id=?", (new_val, qid))
    for sid, _fs, _qn, new_val, _old in s_diffs:
        con.execute("UPDATE solutions SET solution_text=? WHERE solution_id=?", (new_val, sid))
    con.commit()
    con.close()


def apply_cloud(q_diffs, s_diffs) -> None:
    import psycopg2
    url = os.environ.get("SUPABASE_DB_URL")
    conn = psycopg2.connect(
        url, keepalives=1, keepalives_idle=30, keepalives_interval=10, keepalives_count=5,
    )
    cur = conn.cursor()
    n_q = 0
    for _qid, fs, qn, field, new_val, _old in q_diffs:
        col = "choices" if field == "choices" else "question_text"
        cast = "::jsonb" if field == "choices" else ""
        cur.execute(
            f"UPDATE questions SET {col}=%s{cast} WHERE file_source=%s AND question_number=%s",
            (new_val, fs, qn),
        )
        n_q += cur.rowcount
    conn.commit()
    print(f"운영 questions 반영: {n_q}건")

    n_s = 0
    for _sid, fs, qn, new_val, _old in s_diffs:
        cur.execute(
            "UPDATE solutions SET solution_text=%s "
            "WHERE question_id = (SELECT question_id FROM questions "
            "                      WHERE file_source=%s AND question_number=%s LIMIT 1)",
            (new_val, fs, qn),
        )
        n_s += cur.rowcount
    conn.commit()
    print(f"운영 solutions 반영: {n_s}건")
    cur.close(); conn.close()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply-local", action="store_true")
    ap.add_argument("--apply-cloud", action="store_true")
    ap.add_argument("--show", type=int, default=20)
    args = ap.parse_args()

    q_diffs, s_diffs = compute_diffs()
    print(f"questions 되돌릴 것: {len(q_diffs)}건 / solutions 되돌릴 것: {len(s_diffs)}건")
    for qid, fs, qn, field, new_val, old_val in q_diffs[:args.show]:
        print(f"  [{fs}#{qn}] ({field})")
        print(f"    현재(잘못됨): {old_val[:90]!r}")
        print(f"    복구(올바름): {new_val[:90]!r}")
    for sid, fs, qn, new_val, old_val in s_diffs[:args.show]:
        print(f"  [{fs}#{qn}] (solution_text)")
        print(f"    현재(잘못됨): {old_val[:90]!r}")
        print(f"    복구(올바름): {new_val[:90]!r}")

    if args.apply_local:
        apply_local(q_diffs, s_diffs)
        print("로컬 DB 반영 완료")
    if args.apply_cloud:
        apply_cloud(q_diffs, s_diffs)


if __name__ == "__main__":
    main()
