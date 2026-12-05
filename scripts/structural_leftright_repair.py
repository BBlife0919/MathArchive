"""`\\left`/`\\right` 괄호쌍이 꼬인 수식을, 블라인드 탐색이 아니라 실제 중첩
구조를 추적해서 고친다 (explore_leftright_repair.py의 "주변 `}` 아무거나
시도" 방식이 렌더는 성공하지만 의미가 틀린 결과를 낼 수 있음을 실측으로
확인한 뒤 설계 — 2026-12-06).

핵심 아이디어:
1) `{`/`}`와 `\\left<구분자>`/`\\right<구분자>`를 하나의 스택으로 같이 추적해서,
   "`}`가 나왔는데 스택 맨 위가 열린 `\\left`"인 지점(타입 불일치 = 결함 후보)을
   정확히 찾는다 — 이미 멀쩡한 쌍은 애초에 이 불일치가 발생하지 않으므로
   블라인드 탐색과 달리 멀쩡한 곳을 건드릴 수가 없다.
2) 그 지점부터는 `{`/`}` 는 무시하고 `\\left`/`\\right`끼리만 깊이를 세어
   (중첩된 다른 \\left...\\right 쌍은 건너뛰고) 지금 열려있는 `\\left`의
   진짜 짝 `\\right`를 찾는다 — KaTeX는 `\\left...\\right`가 중간에 다른
   `{}` 그룹에 걸쳐 있는 걸 허용하지 않으므로(실측 확인), 원래 그 `\\right`는
   이 결함 지점 "앞"에 있어야 했다.
3) 찾은 `\\right`를 결함 지점(조숙한 `}`) 바로 앞으로 옮긴다.
4) 재배열한 결과가 실제로 완전히 균형 잡히는지(별도 검증)와, 실제 katex로
   렌더에 성공하는지(호출부에서 검증) 둘 다 확인한 것만 채택한다.

결함이 정확히 하나일 때만 다룬다 — 여러 개 섞이면 건드리지 않는다(안전 우선).

안전장치 4종(2026-12-06, 실측 샘플 검토로 추가):
  (a) `\\left[`(대괄호, 적분평가구간·가우스기호 표기) 제외
  (b) 옮긴 `\\right` 바로 뒤에 첨자(`_`/`^`)가 있던 경우 제외
  (c) `\\left`와 결함 지점 사이 내용이 비어있는 경우 제외
  (d) 결함 아래에 또 다른 열린 `\\left`가 남아있는 경우(이중 중첩) 제외

**알려진 한계(미해결)**: 위 4종을 다 통과해도 드물게(50건 수동 샘플 중 1건,
약 2%) 틀린 결과가 나올 수 있음을 확인했다 — `\\dfrac{\\left| 6}{x +k
\\right|-k}` 같은 경우, `-k`가 원래는 분수 "바깥"의 별항이어야 하는데
(`\\dfrac{|6|}{x+k}-k`) 이 함수는 `-k`를 분모 "안"으로 흡수해버린다
(`\\dfrac{|6|}{x+k-k}`) — 진짜 결함이 "닫는 중괄호 하나가 통째로 빠진"
경우라 토큰 재배치만으로는 못 고치는데, 우연히 괄호수가 맞아떨어져 다른(틀린)
구조로 파싱돼버림. **이 한계 때문에 이 모듈의 결과는 아직 DB에 일괄 적용하지
않았다** — 사람 검수를 거치거나, 이 한계를 더 좁히는 안전장치가 추가된
뒤에 적용할 것(scripts/tmp_structural_review 류 산출물 참고, 2026-12-06
세션 인수인계 기록 — docs/HANDOVER.md 또는 메모리 참고).
"""
from __future__ import annotations

import re

_TOKEN = re.compile(
    r"\\left(?P<ldelim>\\\{|\\\}|[^A-Za-z{}\\]|\\[a-zA-Z]+)"
    r"|\\right(?P<rdelim>\\\{|\\\}|[^A-Za-z{}\\]|\\[a-zA-Z]+)"
    r"|(?P<brace_open>\{)|(?P<brace_close>\})"
)


def _tokenize(s: str):
    out = []
    for m in _TOKEN.finditer(s):
        if m.group("ldelim") is not None:
            out.append(("L", m.start(), m.end()))
        elif m.group("rdelim") is not None:
            out.append(("R", m.start(), m.end()))
        elif m.group("brace_open") is not None:
            out.append(("{", m.start(), m.end()))
        else:
            out.append(("}", m.start(), m.end()))
    return out


def is_fully_balanced(tokens) -> bool:
    stack = []
    for kind, _, _ in tokens:
        if kind in ("L", "{"):
            stack.append(kind)
        elif kind == "}":
            if not stack or stack[-1] != "{":
                return False
            stack.pop()
        elif kind == "R":
            if not stack or stack[-1] != "L":
                return False
            stack.pop()
    return not stack


def find_single_defect_fix(latex: str) -> str | None:
    """구조적 결함이 정확히 하나 있고 안전하게 고칠 수 있으면 수정된 문자열을,
    아니면 None을 반환한다."""
    tokens = _tokenize(latex)
    stack = []  # (kind, start, end)
    defect_brace_idx = None
    defect_left_tok = None

    for i, (kind, start, end) in enumerate(tokens):
        if kind in ("L", "{"):
            stack.append((kind, start, end))
        elif kind == "}":
            if not stack:
                return None
            if stack[-1][0] == "{":
                stack.pop()
            elif stack[-1][0] == "L":
                defect_brace_idx = i
                defect_left_tok = stack[-1]
                break  # 결함 지점 확정 — 이후는 별도의 L/R 전용 탐색으로 넘어간다
            else:
                return None
        elif kind == "R":
            if not stack or stack[-1][0] != "L":
                return None
            stack.pop()

    if defect_brace_idx is None:
        return None  # 이 함수가 다루는 종류의 결함이 없음(이미 정상이거나 다른 문제)

    # 안전장치(d): 결함을 일으킨 \left 아래에 "아직 안 닫힌 또 다른 \left"가
    # 남아있으면(중첩된 \left가 둘 이상 동시에 열린 채 결함 발생) 건드리지
    # 않는다 — 어느 \right가 어느 \left 짝인지 깊이 세기만으로는 헷갈려서,
    # 집합기호 `{(x,y) | 식}` 같은 이중 \left 구조에서 엉뚱하게 잘못 묶는
    # 사례를 실측으로 확인함(2026-12-06).
    if any(k == "L" for k, _, _ in stack[:-1]):
        return None

    # 안전장치(a): `\left[`(대괄호)는 이 데이터셋에서 거의 항상 "적분 평가구간"
    # `[F(x)]_a^b` 또는 "가우스기호(최대정수)" `[식]` 표기인데, 둘 다 `\left[`가
    # 실제로는 훨씬 더 큰 하위식(분수 전체 등)을 감싸야 해서 단순 토큰
    # 재배치로는 그 경계를 알 수 없다(실측 확인, 2026-12-06 — 예:
    # "[200]/11"로 고쳐지지만 실제로는 "[200/11]"이 맞는 가우스기호 식).
    left_delim = latex[defect_left_tok[1]:defect_left_tok[2]]
    if re.match(r"\\left\[", left_delim):
        return None

    # defect_brace_idx 바로 뒤부터, {}는 무시하고 L/R 깊이만 세어 짝 \right 탐색.
    depth = 1
    right_idx = None
    for i in range(defect_brace_idx + 1, len(tokens)):
        kind = tokens[i][0]
        if kind == "L":
            depth += 1
        elif kind == "R":
            depth -= 1
            if depth == 0:
                right_idx = i
                break
    if right_idx is None:
        return None

    bc_start, bc_end = tokens[defect_brace_idx][1], tokens[defect_brace_idx][2]
    r_start, r_end = tokens[right_idx][1], tokens[right_idx][2]

    # 안전장치(b): \right 바로 뒤에 아래/위첨자가 있으면(적분 평가구간 표기
    # `\right]_0^2` 등) 건드리지 않는다 — 그 괄호가 실제로 감싸야 할 하위식
    # 경계 자체가 단순 토큰 재배치로는 알 수 없는 경우가 실측에서 다수
    # 확인됨(25건+30건 수동 샘플 검토, 2026-12-06).
    if re.match(r"\s*[_^]", latex[r_end:]):
        return None

    # 안전장치(c): \left 와 그 바로 뒤 결함 `}` 사이에 내용이 거의 없으면(예:
    # "{\left|}k \right|" 처럼 \left와 \right가 사실상 붙어버리는 경우) 단순
    # 재배치 버그가 아니라 원래 있어야 할 내용 자체가 소실된 다른 종류의
    # 손상일 가능성이 높다(실측 확인, 2026-12-06 — "P(B||A)" 류가 빈
    # "\left(\right)"로 둔갑). 건드리지 않는다.
    inner = latex[defect_left_tok[2]:bc_start].strip()
    if len(inner) < 1:
        return None

    new_latex = (
        latex[:bc_start]
        + latex[r_start:r_end]
        + latex[bc_start:r_start]
        + latex[r_end:]
    )

    if not is_fully_balanced(_tokenize(new_latex)):
        return None

    return new_latex
