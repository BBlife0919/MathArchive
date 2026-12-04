#!/usr/bin/env python3
"""fix_katex_render_errors.py 의 10종 "확실한" 패턴을 로컬 sqlite + 운영
Postgres 양쪽에 적용한다 (verify_render_fixes.py 로 회귀 0건 확인된 규칙만).

순서: 로컬(db/mathdb.sqlite) 먼저 적용 → 운영(Supabase)에 자연키(file_source,
question_number)로 매칭해 동일 반영. questions.question_text/choices,
solutions.solution_text 세 컬럼 전부 대상.

기본은 DRY-RUN(바뀌는 행 수만 출력). `--apply-local`/`--apply-cloud` 를 줘야
실제로 쓴다.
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

try:
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
except ImportError:
    pass

sys.path.insert(0, str(ROOT / "scripts"))
from fix_katex_render_errors import fix_field, fix_choices  # noqa: E402


def compute_local_changes():
    """로컬 sqlite 를 읽어 (table, idcol, qid, key, new_value) 변경 목록 계산."""
    con = sqlite3.connect(str(DB))
    con.row_factory = sqlite3.Row

    q_changes = []  # (question_id, file_source, question_number, field, new_value)
    rows = con.execute(
        "SELECT question_id, file_source, question_number, question_text, choices FROM questions"
    ).fetchall()
    for r in rows:
        if r["question_text"]:
            new_q = fix_field(r["question_text"])
            if new_q != r["question_text"]:
                q_changes.append((r["question_id"], r["file_source"], r["question_number"],
                                   "question_text", new_q))
        new_ch, ch_changed = fix_choices(r["choices"])
        if ch_changed:
            q_changes.append((r["question_id"], r["file_source"], r["question_number"],
                               "choices", new_ch))

    s_changes = []  # (solution_id, question_id, file_source, question_number, new_value)
    srows = con.execute(
        "SELECT s.solution_id, s.question_id, s.solution_text, "
        "       q.file_source, q.question_number "
        "FROM solutions s JOIN questions q ON s.question_id = q.question_id"
    ).fetchall()
    for r in srows:
        if r["solution_text"]:
            new_s = fix_field(r["solution_text"])
            if new_s != r["solution_text"]:
                s_changes.append((r["solution_id"], r["question_id"],
                                   r["file_source"], r["question_number"], new_s))

    con.close()
    return q_changes, s_changes


def apply_local(q_changes, s_changes) -> None:
    con = sqlite3.connect(str(DB))
    for qid, _fs, _qn, field, new_val in q_changes:
        con.execute(f"UPDATE questions SET {field}=? WHERE question_id=?", (new_val, qid))
    for sid, _qid, _fs, _qn, new_val in s_changes:
        con.execute("UPDATE solutions SET solution_text=? WHERE solution_id=?", (new_val, sid))
    con.commit()
    con.close()


def apply_cloud(q_changes, s_changes) -> None:
    import psycopg2
    url = os.environ.get("SUPABASE_DB_URL")
    if not url:
        raise SystemExit("SUPABASE_DB_URL 이 .env 에 없습니다")
    conn = psycopg2.connect(
        url, keepalives=1, keepalives_idle=30, keepalives_interval=10, keepalives_count=5,
    )
    cur = conn.cursor()

    n_q = n_miss_q = 0
    for _qid, fs, qn, field, new_val in q_changes:
        col = "choices" if field == "choices" else "question_text"
        cast = "::jsonb" if field == "choices" else ""
        cur.execute(
            f"UPDATE questions SET {col}=%s{cast} WHERE file_source=%s AND question_number=%s",
            (new_val, fs, qn),
        )
        if cur.rowcount == 0:
            n_miss_q += 1
        else:
            n_q += cur.rowcount
    conn.commit()
    print(f"운영 questions 반영: {n_q}건 (자연키 미매칭 {n_miss_q}건)")

    n_s = n_miss_s = 0
    for _sid, _local_qid, fs, qn, new_val in s_changes:
        cur.execute(
            "UPDATE solutions SET solution_text=%s "
            "WHERE question_id = (SELECT question_id FROM questions "
            "                      WHERE file_source=%s AND question_number=%s LIMIT 1)",
            (new_val, fs, qn),
        )
        if cur.rowcount == 0:
            n_miss_s += 1
        else:
            n_s += cur.rowcount
    conn.commit()
    print(f"운영 solutions 반영: {n_s}건 (자연키 미매칭 {n_miss_s}건)")

    cur.close()
    conn.close()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply-local", action="store_true")
    ap.add_argument("--apply-cloud", action="store_true")
    ap.add_argument("--show", type=int, default=5)
    args = ap.parse_args()

    q_changes, s_changes = compute_local_changes()
    print(f"questions 변경: {len(q_changes)}건 / solutions 변경: {len(s_changes)}건")
    for qid, fs, qn, field, new_val in q_changes[:args.show]:
        print(f"  [{fs}#{qn}] ({field}) → {new_val[:90]!r}")

    if args.apply_local:
        apply_local(q_changes, s_changes)
        print("로컬 DB 적용 완료")

    if args.apply_cloud:
        apply_cloud(q_changes, s_changes)


if __name__ == "__main__":
    main()
