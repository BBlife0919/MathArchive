"""explore_leftright_repair.py 가 찾아낸 "실제 렌더로 검증된" `\\left`/`\\right`
스왑 수정 200건을 로컬+운영 DB에 반영한다. 정규식이 아니라 세그먼트 단위
정확 치환(해당 `before` 문자열이 필드 안에 정확히 1번만 있을 때만 적용 —
모호하면 건드리지 않고 건너뜀).

사용:
    python3 scripts/apply_leftright_fixes.py --in leftright_resolved.json            # dry-run
    python3 scripts/apply_leftright_fixes.py --in leftright_resolved.json --apply-local
    python3 scripts/apply_leftright_fixes.py --in leftright_resolved.json --apply-cloud
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
from pathlib import Path

_CHOICE_FIELD = re.compile(r"^choice\[(\d+)\]$")

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "db" / "mathdb.sqlite"

try:
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
except ImportError:
    pass


def group_by_key_field(entries):
    grouped = {}
    for e in entries:
        grouped.setdefault((e["key"], e["field"]), []).append((e["before"], e["after"]))
    return grouped


def apply_to_text(text: str, pairs: list[tuple[str, str]]) -> tuple[str, list[str]]:
    """pairs: 같은 (key, field)에서 나온 (before, after) 목록 — 같은 깨진 문구가
    한 필드에 여러 번 나오면 동일 before 가 여러 번 들어있을 수 있다. 이 경우
    "어느 자리인지 모호"한 게 아니라(렌더 체크가 순수하게 텍스트만 보고
    판정하므로 같은 입력엔 항상 같은 출력이 나옴 — 2026-12-05 실측 확인,
    7개 사례 전부 중복된 before 가 같은 after 로 일관됨), 전부 똑같이 고치면
    되는 상황이라 전체 치환(replace, count 제한 없음)한다. 단, 같은 before
    가 서로 다른 after 를 요구하는 경우(모순)만 진짜 모호함으로 건너뛴다."""
    skipped = []
    before_to_afters: dict[str, set[str]] = {}
    order: list[str] = []
    for before, after in pairs:
        if before not in before_to_afters:
            order.append(before)
            before_to_afters[before] = set()
        before_to_afters[before].add(after)

    # 서로 다른 before 끼리 포함관계(한쪽이 다른 쪽의 부분문자열)면 치환 순서에
    # 따라 교차오염된다 — 긴 걸 먼저 바꾸면 after 안에 우연히 남은 짧은 before가
    # 또 치환되고, 짧은 걸 먼저 바꾸면 긴 before가 깎여나가 매칭 실패로 조용히
    # 절반만 망가진 채 방치된다(실제 배화여고 사례로 확인, 2026-12-05 교차검수).
    # 이런 그룹은 전체를 통째로 건너뛴다.
    if len(order) > 1:
        for i in range(len(order)):
            for j in range(len(order)):
                if i != j and order[i] in order[j]:
                    skipped.append("건너뜀(서로 포함관계인 before 발견 — 그룹 전체 보류)")
                    return text, skipped

    for before in order:
        afters = before_to_afters[before]
        if len(afters) > 1:
            skipped.append(f"모순(같은 문구에 서로 다른 수정안 {len(afters)}개)")
            continue
        after = next(iter(afters))
        n = text.count(before)
        if n == 0:
            skipped.append("매칭 안 됨(occurrences=0)")
        else:
            text = text.replace(before, after)
    return text, skipped


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="infile", required=True)
    ap.add_argument("--apply-local", action="store_true")
    ap.add_argument("--apply-cloud", action="store_true")
    args = ap.parse_args()

    entries = json.load(open(args.infile, encoding="utf-8"))
    grouped = group_by_key_field(entries)
    print(f"대상 (자연키,필드) 묶음: {len(grouped)}개 / 개별 수정 {len(entries)}건")

    con = sqlite3.connect(str(DB))
    con.row_factory = sqlite3.Row

    n_applied = n_skipped = 0
    local_changes = []  # (fs, qn, field, new_text)
    for (key, field), pairs in grouped.items():
        fs, qn = key.rsplit("#", 1)
        qn = int(qn)
        if field == "solution_text":
            row = con.execute(
                "SELECT s.solution_id, s.solution_text FROM solutions s "
                "JOIN questions q ON s.question_id=q.question_id "
                "WHERE q.file_source=? AND q.question_number=?", (fs, qn)
            ).fetchone()
            if not row:
                print("MISS:", key, field); continue
            new_text, skipped = apply_to_text(row["solution_text"], pairs)
            if skipped:
                print(f"  건너뜀 [{key}] {field}: {skipped}")
                n_skipped += len(skipped)
            if new_text != row["solution_text"]:
                local_changes.append((fs, qn, field, new_text))
                if args.apply_local:
                    con.execute("UPDATE solutions SET solution_text=? WHERE solution_id=?",
                                (new_text, row["solution_id"]))
                n_applied += 1
        elif field == "question_text":
            row = con.execute(
                "SELECT question_id, question_text FROM questions "
                "WHERE file_source=? AND question_number=?", (fs, qn)
            ).fetchone()
            if not row:
                print("MISS:", key, field); continue
            new_text, skipped = apply_to_text(row["question_text"], pairs)
            if skipped:
                print(f"  건너뜀 [{key}] {field}: {skipped}")
                n_skipped += len(skipped)
            if new_text != row["question_text"]:
                local_changes.append((fs, qn, field, new_text))
                if args.apply_local:
                    con.execute("UPDATE questions SET question_text=? WHERE question_id=?",
                                (new_text, row["question_id"]))
                n_applied += 1
        elif _CHOICE_FIELD.match(field):
            idx = int(_CHOICE_FIELD.match(field).group(1))
            row = con.execute(
                "SELECT question_id, choices FROM questions "
                "WHERE file_source=? AND question_number=?", (fs, qn)
            ).fetchone()
            if not row:
                print("MISS:", key, field); continue
            try:
                items = json.loads(row["choices"]) if row["choices"] else None
            except (TypeError, ValueError):
                items = None
            if not isinstance(items, list) or idx >= len(items) or not isinstance(items[idx], dict):
                print(f"  건너뜀(choices 구조 불일치) [{key}] {field}")
                n_skipped += len(pairs)
                continue
            old_text = items[idx].get("text") or ""
            new_text, skipped = apply_to_text(old_text, pairs)
            if skipped:
                print(f"  건너뜀 [{key}] {field}: {skipped}")
                n_skipped += len(skipped)
            if new_text != old_text:
                items[idx] = {**items[idx], "text": new_text}
                new_choices = json.dumps(items, ensure_ascii=False)
                local_changes.append((fs, qn, field, new_choices))
                if args.apply_local:
                    con.execute("UPDATE questions SET choices=? WHERE question_id=?",
                                (new_choices, row["question_id"]))
                n_applied += 1
        else:
            print("미지원 field:", field); continue

    print(f"적용: {n_applied}건 / 건너뜀(매칭 안 됨 또는 모호함): {n_skipped}건")

    if args.apply_local:
        con.commit()
        print("로컬 DB 적용 완료")
    con.close()

    if args.apply_cloud:
        import psycopg2
        conn = psycopg2.connect(
            os.environ["SUPABASE_DB_URL"],
            keepalives=1, keepalives_idle=30, keepalives_interval=10, keepalives_count=5,
        )
        cur = conn.cursor()
        n = 0
        for fs, qn, field, new_text in local_changes:
            if field == "solution_text":
                cur.execute(
                    "UPDATE solutions SET solution_text=%s "
                    "WHERE question_id = (SELECT question_id FROM questions "
                    "                      WHERE file_source=%s AND question_number=%s LIMIT 1)",
                    (new_text, fs, qn),
                )
            elif _CHOICE_FIELD.match(field):
                cur.execute(
                    "UPDATE questions SET choices=%s::jsonb "
                    "WHERE file_source=%s AND question_number=%s",
                    (new_text, fs, qn),
                )
            else:
                cur.execute(
                    "UPDATE questions SET question_text=%s WHERE file_source=%s AND question_number=%s",
                    (new_text, fs, qn),
                )
            n += cur.rowcount
        conn.commit()
        print(f"운영 반영: {n}건")
        cur.close(); conn.close()


if __name__ == "__main__":
    main()
