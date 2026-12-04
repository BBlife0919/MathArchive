"""남은 KaTeX 렌더 실패(대부분 `\\left`/`\\right` 괄호쌍이 꼬인 경우) 중 일부를
"후보를 만들어서 실제로 렌더링해보고, 통과하는 후보만 채택"하는 방식으로 고친다
(추측이 아니라 실측 검증 — 이전에 시도한 단순 치환은 멀쩡한 `}\\right)`까지
건드리는 오탐이 나와서 폐기, scripts/fix_katex_render_errors.py 참고).

후보 생성 2종:
  A) `}` 바로 뒤에 `\\right<구분자>`가 오는 모든 지점에서, 그 `}`와
     `\\right<구분자>`의 순서를 바꿔본다(한 번에 하나씩만 — 조합 폭발 방지).
  B) 문자열 끝에 `\\right.`를 붙여본다(짝 없는 `\\left`가 남아 EOF 에러인 경우).

각 후보를 실제 katex.renderToString 으로 렌더 테스트해서, 성공하는 첫 후보만
채택한다 — 멀쩡한 부분을 건드렸다면 렌더가 실패할 것이므로 자동으로 걸러진다.

사용:
    python3 scripts/explore_leftright_repair.py --in render_errors_current.json
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NODE_SCRIPT = ROOT / "scripts" / "katex_render_check.js"

_SWAP = re.compile(r"\}(\\right(?:\\\{|\\\}|[^A-Za-z{}\\]|\\[a-zA-Z]+))")


def gen_candidates(latex: str) -> list[str]:
    """주의: 반드시 "이미 KaTeX 렌더에 실패한 것으로 확인된" latex 에만 호출할 것.
    `}` 바로 뒤에 `\\right<구분자>`가 오는 모양은 정상 LaTeX(`\\dfrac{a}{b}\\right)`
    등)에서도 흔히 나타나, 멀쩡한 전체 DB에 이 함수를 그냥 돌리면 오탐이 난다
    (교차검수에서 실측 확인, 2026-12-04). 안전한 건 "실패 목록에만 적용 +
    후보를 실제 렌더해서 성공하는 것만 채택"하는 이 파일의 전체 흐름 때문이지
    정규식 자체가 안전해서가 아니다."""
    cands = []
    for m in _SWAP.finditer(latex):
        cand = latex[:m.start()] + m.group(1) + "}" + latex[m.end():]
        if cand != latex:
            cands.append(cand)
    if latex.count("\\left") > latex.count("\\right"):
        cands.append(latex + r"\right.")
    return cands


def render_check_batch(items: list[str]) -> list[bool]:
    proc = subprocess.Popen(
        ["node", str(NODE_SCRIPT)],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True, bufsize=1,
    )
    input_lines = "".join(
        json.dumps({"id": i, "latex": s, "display": False}, ensure_ascii=False) + "\n"
        for i, s in enumerate(items)
    )
    out, err = proc.communicate(input=input_lines, timeout=1800)
    if proc.returncode != 0:
        # sys.exit()는 SystemExit(BaseException)을 던져 호출부의 `except Exception`을
        # 뚫고 지나간다 — audit_service.auto_fix_leftright_errors()처럼 백그라운드
        # 스레드 안에서 이 함수를 호출하는 경우 job이 "running"에 영원히 멈추는
        # 사고로 이어짐(교차검수에서 실측 확인, 2026-12-04). 일반 예외로 던져서
        # 호출부가 반드시 잡을 수 있게 한다 — CLI(main())는 이를 잡아 exit(1)한다.
        raise RuntimeError(f"node 렌더체크 실패: {err[:2000]}")
    results = [False] * len(items)
    for line in out.splitlines():
        if not line.strip():
            continue
        d = json.loads(line)
        if d.get("ok"):
            results[d["id"]] = True
    return results


def resolve_one_round(current: dict[int, str]) -> tuple[dict[int, str], set[int]]:
    """current: {fail_idx: 현재 latex} 중 후보가 있는 것만 한 라운드 시도,
    성공한 것만 갱신해서 돌려준다(실패한 건 그대로 유지, 다음 라운드에 재시도).
    반환: (fail_idx -> 채택된 후보, 복수 후보가 동시에 성공해 "어느 쪽이 맞는지
    모호했던" fail_idx 집합 — 이 경우도 첫 후보를 채택은 하지만 별도 표시해
    사후 검수 대상으로 남긴다)."""
    flat: list[str] = []
    owner: list[int] = []
    per_idx_cands: dict[int, list[str]] = {}
    for fi, latex in current.items():
        cands = gen_candidates(latex)
        if not cands:
            continue
        per_idx_cands[fi] = cands
        for c in cands:
            owner.append(fi)
            flat.append(c)
    if not flat:
        return {}, set()

    ok = render_check_batch(flat)
    updated: dict[int, str] = {}
    ok_count: dict[int, int] = {}
    for i, (fi, cand) in enumerate(zip(owner, flat)):
        if not ok[i]:
            continue
        ok_count[fi] = ok_count.get(fi, 0) + 1
        if fi not in updated:
            updated[fi] = cand
    ambiguous = {fi for fi, n in ok_count.items() if n > 1}
    return updated, ambiguous


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="infile", required=True)
    ap.add_argument("--out", default=None)
    ap.add_argument("--rounds", type=int, default=4, help="반복 적용 최대 횟수")
    args = ap.parse_args()

    try:
        _run(args)
    except RuntimeError as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)


def _run(args) -> None:
    data = json.load(open(args.infile, encoding="utf-8"))
    fails = data["failures"]
    print(f"대상 실패: {len(fails):,}건")

    current = {i: f["latex"] for i, f in enumerate(fails)}
    resolved_text: dict[int, str] = {}
    ambiguous_idx: set[int] = set()

    for rnd in range(1, args.rounds + 1):
        still = {i: t for i, t in current.items() if i not in resolved_text}
        if not still:
            break
        updated, ambiguous = resolve_one_round(still)
        if not updated:
            print(f"[라운드 {rnd}] 더 이상 고쳐지는 후보 없음 — 종료")
            break
        # resolve_one_round 가 채택한 후보는 그 자체로 이미 전체 렌더 성공이 확인된
        # 것(render_check_batch 가 전체 문자열 기준으로 ok 를 판정)이라 재검증은 불필요.
        for fi, new_text in updated.items():
            current[fi] = new_text
            resolved_text[fi] = new_text
        ambiguous_idx |= ambiguous
        print(f"[라운드 {rnd}] 완전 해결 {len(updated)}건(그중 복수후보 모호 "
              f"{len(ambiguous)}건), 누적 {len(resolved_text)}건")

    print(f"\n자동복구 성공: {len(resolved_text):,}건 / {len(fails):,}건"
          f" (복수 후보가 동시에 성공해 모호했던 건: {len(ambiguous_idx)}건 — "
          f"ambiguous=true 로 표시, 첫 후보 채택)")
    resolved = [
        {"key": fails[fi]["key"], "field": fails[fi]["field"],
         "before": fails[fi]["latex"], "after": text,
         "ambiguous": fi in ambiguous_idx}
        for fi, text in resolved_text.items()
    ]
    for r in resolved[:8]:
        print(f"[{r['key']}] ({r['field']})")
        print(f"  전: {r['before'][:100]!r}")
        print(f"  후: {r['after'][:100]!r}")

    if args.out:
        Path(args.out).write_text(
            json.dumps(resolved, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\n결과 저장: {args.out}")


if __name__ == "__main__":
    main()
