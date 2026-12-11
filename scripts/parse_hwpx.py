#!/usr/bin/env python3
"""HWPX 파일 파서 — 수학 기출문제 문항 분리 및 구조화 (v2)

v2 변경사항:
- 최상위 <p>만 순회 (endNote 내부 중복 순회 제거)
- endNote = 해설/정답, 나머지 = 문제본문 (XML 구조 기반 분리)
- tbl(조건박스/보기박스), pic(그림) 등 모든 첨부자료를 문항에 포함
- 수식 변환 버그 수정 (sqrt-N, cases 중첩, BOX, oversqrt 등)

사용법:
    python scripts/parse_hwpx.py raw/파일명.hwpx              # 단일 파일
    python scripts/parse_hwpx.py raw/파일명.hwpx -o out.json   # 출력 지정
    python scripts/parse_hwpx.py raw/파일명.hwpx --debug       # 디버그 모드
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from strip_review_notes import strip_review_notes  # 오검/벌점 편집메모 제거

# ── 네임스페이스 ──────────────────────────────────────────────
NS_SEC = "{http://www.hancom.co.kr/hwpml/2011/section}"
NS_PAR = "{http://www.hancom.co.kr/hwpml/2011/paragraph}"
NS_CORE = "{http://www.hancom.co.kr/hwpml/2011/core}"


# ── HWP Equation → LaTeX 변환 ────────────────────────────────
GREEK_MAP = {
    "alpha": r"\alpha", "beta": r"\beta", "gamma": r"\gamma",
    "delta": r"\delta", "epsilon": r"\epsilon", "zeta": r"\zeta",
    "eta": r"\eta", "theta": r"\theta", "iota": r"\iota",
    "kappa": r"\kappa", "lambda": r"\lambda", "mu": r"\mu",
    "nu": r"\nu", "xi": r"\xi", "pi": r"\pi",
    "rho": r"\rho", "sigma": r"\sigma", "tau": r"\tau",
    "upsilon": r"\upsilon", "phi": r"\phi", "chi": r"\chi",
    "psi": r"\psi", "omega": r"\omega",
    "Alpha": r"\Alpha", "Beta": r"\Beta", "Gamma": r"\Gamma",
    "Delta": r"\Delta", "Theta": r"\Theta", "Lambda": r"\Lambda",
    "Pi": r"\Pi", "Sigma": r"\Sigma", "Phi": r"\Phi",
    "Omega": r"\Omega",
}

SYMBOL_MAP = {
    "TIMES": r"\times", "times": r"\times",
    "CDOT": r"\cdot", "cdot": r"\cdot",
    "DIVIDE": r"\div", "divide": r"\div", "DIV": r"\div", "div": r"\div",
    "PM": r"\pm", "pm": r"\pm",
    "MP": r"\mp",
    "LEQ": r"\leq", "leq": r"\leq", "le": r"\leq",
    "LE": r"\leq",
    "GEQ": r"\geq", "geq": r"\geq", "ge": r"\geq",
    "GE": r"\geq",
    "NEQ": r"\neq", "neq": r"\neq", "ne": r"\neq",
    "NE": r"\neq",
    "APPROX": r"\approx",
    "EQUIV": r"\equiv",
    "SIM": r"\sim", "sim": r"\sim",
    "THEREFORE": r"\therefore", "therefore": r"\therefore",
    "BECAUSE": r"\because",
    "TRIANGLE": r"\triangle",
    "ANGLE": r"\angle",
    "PERP": r"\perp", "perp": r"\perp",
    "PARALLEL": r"\parallel",
    "INFTY": r"\infty", "infty": r"\infty",
    "BULLET": r"\bullet",
    "CDOTS": r"\cdots", "cdots": r"\cdots",
    "LDOTS": r"\ldots", "ldots": r"\ldots",
    "VDOTS": r"\vdots",
    "DDOTS": r"\ddots",
    "FORALL": r"\forall",
    "EXISTS": r"\exists",
    "IN": r"\in",
    "SUBSET": r"\subset",
    "SUPSET": r"\supset",
    "NSUBSET": r"\not\subset", "nsubset": r"\not\subset",
    "NSUPSET": r"\not\supset", "nsupset": r"\not\supset",
    "CUP": r"\cup", "cup": r"\cup",
    "CAP": r"\cap", "cap": r"\cap",
    "EMPTYSET": r"\emptyset", "emptyset": r"\emptyset",
    "RIGHTARROW": r"\rightarrow",
    "LEFTARROW": r"\leftarrow",
    "LEFTRIGHTARROW": r"\leftrightarrow",
    "rarrow": r"\rightarrow", "RARROW": r"\rightarrow",
    "larrow": r"\leftarrow",  "LARROW": r"\leftarrow",
    "lrarrow": r"\leftrightarrow", "LRARROW": r"\leftrightarrow",
    # 집합 / 원소 / 합성함수 — 소문자 변형 추가
    "subset": r"\subset", "supset": r"\supset",
    "in": r"\in", "notin": r"\notin", "NOTIN": r"\notin",
    # "nin" — 일부 강사가 notin 대신 쓰는 비표준 축약(실제 발견, 2026-10-12).
    "nin": r"\notin",
    "circ": r"\circ", "CIRC": r"\circ",
    # 추가 누락 케이스
    "FORALL": r"\forall", "forall": r"\forall",
    "EXISTS": r"\exists", "exists": r"\exists",
    "PARTIAL": r"\partial", "partial": r"\partial",
    "NABLA": r"\nabla", "nabla": r"\nabla",
    "SUM": r"\sum", "sum": r"\sum",
    "PROD": r"\prod", "prod": r"\prod",
    "INT": r"\int", "int": r"\int",
    "VDOTS": r"\vdots", "vdots": r"\vdots",
    "DDOTS": r"\ddots", "ddots": r"\ddots",
    # HWP 특유 토큰 (작은/큰 연산자, brace)
    "SMALLINTER": r"\cap", "SMALLUNION": r"\cup",
    "smallinter": r"\cap", "smallunion": r"\cup",
    "BIGCAP": r"\bigcap", "BIGCUP": r"\bigcup",
    "BIGINT": r"\int",
    "UNDERBRACE": r"\underbrace", "OVERBRACE": r"\overbrace",
    "NOTSUBSET": r"\not\subset",
    "BIGCIRC": r"\bigcirc",
    "TO": r"\to", "to": r"\to",
    "VERT": r"|", "vert": r"|",
    "MID": r"\mid", "mid": r"\mid",
    "lim": r"\lim", "LIM": r"\lim",
    "inf": r"\infty", "INF": r"\infty", "Inf": r"\infty",
}

# LaTeX 명령으로 보존해야 하는 화이트리스트
_LATEX_KEEP = {
    "frac", "dfrac", "tfrac", "cfrac",
    "sqrt", "overline", "underline", "left", "right",
    "times", "cdot", "div", "pm", "mp", "leq", "geq", "neq",
    "approx", "equiv", "sim", "therefore", "because",
    "triangle", "angle", "perp", "parallel", "infty",
    "alpha", "beta", "gamma", "delta", "epsilon", "zeta",
    "eta", "theta", "iota", "kappa", "lambda", "mu",
    "nu", "xi", "pi", "rho", "sigma", "tau",
    "upsilon", "phi", "chi", "psi", "omega",
    "Gamma", "Delta", "Theta", "Lambda", "Pi", "Sigma", "Phi", "Omega",
    "mathrm", "mathbf", "mathit", "mathbb", "begin", "end",
    "rightarrow", "leftarrow", "leftrightarrow",
    "cdots", "ldots", "vdots", "ddots", "bullet",
    "in", "subset", "supset", "cup", "cap", "emptyset",
    "forall", "exists", "hat", "vec", "dot", "ddot", "tilde",
    "overrightarrow", "overleftarrow",
    "circ", "degree", "neq", "ne", "le", "ge", "boxed",
    "square", "Box", "phantom",
    "to", "lim",
    # SYMBOL_MAP 이 만들어내는 명령인데 화이트리스트 누락으로
    # _strip_unknown 에 즉시 되잘리던 것들 (2026-09-09 발견 — int/sum/prod
    # 등은 SYMBOL_MAP 매핑 자체는 정상 동작했지만 여기 없어서 매번 원상복귀됨).
    "int", "sum", "prod", "partial", "nabla", "mid", "not", "notin",
    "bigcap", "bigcup", "bigcirc", "overbrace", "underbrace",
}


def _strip_hwp_revision_history(script: str) -> str:
    """HWP 수식 개정 이력 래퍼 제거.

    HWP는 같은 수식의 이전 버전을 다음 형태로 중첩 저장한다:
        {{{...{<원본>} to <ws>{<ver_code_1>}} to <ws>{<ver_code_2>}} ... to <ws>{<ver_code_N>}}

    여기서 `<ver_code>`는 소문자+숫자 코드 (예: tgr510471, edr460488).
    N개의 래퍼는 각각 `{`를 하나씩 앞에 붙이고, 뒤에 `} to {ver}`을 하나씩 덧붙인다.
    → 원본 추출: N개의 선행 `{` 제거, 첫 `} to {ver}` 직전까지.
    """
    s = script
    # 이력 코드 개수 카운트
    n_codes = len(re.findall(
        r"\}\s*to\s*[\r\n\s]*\{[a-z][a-z0-9]{3,}\}", s
    ))
    if n_codes == 0:
        return script
    # 선행 whitespace 제거, N개의 '{' 벗기기
    s2 = s.lstrip()
    stripped = 0
    while stripped < n_codes and s2.startswith("{"):
        s2 = s2[1:]
        stripped += 1
    if stripped < n_codes:
        return script  # 구조가 기대와 다름: 원본 반환
    # 첫 `} to {ver_code}` 앞까지를 원본으로
    m = re.search(r"\}\s*to\s*[\r\n\s]*\{[a-z][a-z0-9]{3,}\}", s2)
    if not m:
        return script
    return s2[:m.start()].strip()


def _balance_braces(t: str) -> str:
    """괄호 짝 보정: 매칭 안 되는 '}'를 제거하고 남은 '{'에 '}'를 추가.

    `\\{` 과 `\\}` (delimiter 이스케이프)는 일반 중괄호 카운트에서 제외.
    """
    bad = []
    depth = 0
    i = 0
    while i < len(t):
        ch = t[i]
        # 이스케이프된 delimiter는 건너뜀 (\{, \})
        if ch == "\\" and i + 1 < len(t) and t[i + 1] in ("{", "}"):
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            if depth == 0:
                bad.append(i)
            else:
                depth -= 1
        i += 1
    if bad:
        arr = list(t)
        for i in reversed(bad):
            del arr[i]
        t = "".join(arr)
    # 남은 '{' 에 대한 닫기 추가 (이스케이프 제외 재계산)
    depth = 0
    i = 0
    while i < len(t):
        ch = t[i]
        if ch == "\\" and i + 1 < len(t) and t[i + 1] in ("{", "}"):
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        i += 1
    if depth > 0:
        t = t + ("}" * depth)
    return t


def _match_balanced_brace(s: str, start: int):
    """s[start] == '{' 전제. 짝 맞는 '}' 바로 다음 인덱스를 반환(못 찾으면 None)."""
    depth = 0
    i = start
    while i < len(s):
        if s[i] == "{":
            depth += 1
        elif s[i] == "}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return None


_OWNED_BRACE_PRECEDING = re.compile(
    r"(?:[_^]|\\?(?:overline|underline|overrightarrow|overleftarrow|"
    r"mathrm|mathbf|mathit|mathbb|text|mbox|sqrt|root|bar|hat|vec|dot|ddot|"
    r"tilde|boxed|phantom|begin|end))$"
)


def _convert_over_fractions(s: str) -> str:
    """`{A} over {B}` → `\\frac{A}{B}`, A/B 안에 중첩 중괄호가 몇 겹이든 허용.

    기존 정규식 기반 변환(고정 1단 중첩만 지원)은 분모에 `sqrt{...^{2}}`처럼
    2단 이상 중첩된 중괄호가 있으면 매칭 실패 → "over"가 안 지워진 채
    남아있다가 최종 fallback(`over`→` / `)에 걸려 "5x/√2+4ax^2-3a"처럼
    분수가 아니라 슬래시로 깨져 렌더링됨 (2026-09-10 발견, 마플시너지
    43/50/69/79/80/85번 등에서 재현 — sqrt 안에 지수가 있는 분모 패턴 다발).
    좌우 괄호 카운팅으로 직접 스캔해 중첩 깊이 제한 없이 매칭한다.

    단, `_{5}`/`^{2}`/`bar{AB}`처럼 첨자·단항 명령의 "필수 인자" 중괄호는
    그 자체로 독립된 분자/분모 후보가 아니므로 건드리지 않는다 — 안 그러면
    `P_{5} / {...}` 가 `P_\\frac{5}{...}` 로 깨짐(2026-09-10 발견, DB
    감사 중 재현).
    """
    out = []
    i, n = 0, len(s)
    while i < n:
        if s[i] == "{":
            if _OWNED_BRACE_PRECEDING.search(s[:i]):
                out.append(s[i])
                i += 1
                continue
            end = _match_balanced_brace(s, i)
            if end is not None:
                j = end
                while j < n and s[j] in " \t\n":
                    j += 1
                if s[j:j + 4] == "over" and (j + 4 >= n or not (s[j + 4].isalnum() or s[j + 4] == "_")):
                    k = j + 4
                    while k < n and s[k] in " \t\n":
                        k += 1
                    if k < n and s[k] == "{":
                        end2 = _match_balanced_brace(s, k)
                        if end2 is not None:
                            num = _convert_over_fractions(s[i + 1:end - 1])
                            den = _convert_over_fractions(s[k + 1:end2 - 1])
                            out.append(r"\frac{" + num + "}{" + den + "}")
                            i = end2
                            continue
        out.append(s[i])
        i += 1
    return "".join(out)


def _split_plus_minus_terms(seg: str) -> list:
    """`seg`를 최상위(괄호 밖) '+'/'-' 경계로 쪼갠 항 리스트로 반환한다.
    각 항은 자신의 부호(+/-)를 포함한 채로 반환(맨 앞 항은 부호가 없으면
    그대로). 괄호/중괄호로 싸인 그룹 내부, `^`/`_` 첨자 바로 뒤의 부호
    (`x^-2`), `sqrt`/`root` 바로 뒤의 부호(`sqrt-3`)는 쪼개지 않는다."""
    terms: list = []
    cur: list = []
    depth = 0
    i, n = 0, len(seg)
    while i < n:
        ch = seg[i]
        if ch in "({":
            depth += 1
            cur.append(ch)
            i += 1
        elif ch in ")}":
            depth -= 1
            cur.append(ch)
            i += 1
        elif depth == 0 and ch in "^_" and i + 1 < n and seg[i + 1] == "-":
            # x^-2, a_-1 처럼 첨자의 음수부호는 항 경계가 아니다.
            cur.append(ch)
            cur.append("-")
            i += 2
            while i < n and seg[i].isalnum():
                cur.append(seg[i])
                i += 1
        elif (depth == 0 and ch == "-"
              and re.search(r"(?:sqrt|root)$", "".join(cur))):
            # sqrt-3, root-3 처럼 근호 바로 뒤 음수부호도 항 경계가 아니다.
            cur.append(ch)
            i += 1
        elif depth == 0 and ch in "+-" and "".join(cur).strip() != "":
            terms.append("".join(cur))
            cur = [ch]
            i += 1
        else:
            cur.append(ch)
            i += 1
    if cur:
        terms.append("".join(cur))
    return terms


_OVER_CHAIN_KW = re.compile(r"(?<![A-Za-z])over(?!line\b|right\b|left\b)(?![A-Za-z])")


def _convert_over_chain_no_brace(s: str) -> str:
    """중괄호 없는 `A over B` 연쇄를 분수로 바꾼다.

    기존 방식(OPERAND 정규식, 한 토큰만 분자/분모로 인식)은 분자·분모가
    `+`/`-`로 이어지는 다항식일 때 한 항만 먹고 나머지를 분수 밖으로
    흘렸다 — `1 over x-2`가 `1/x - 2`로, `9 over x+1`이 `9/x + 1`로
    깨지는 근본 버그(2026-10-29 발견, 분수 포함 문항 전반 — 실사용 예:
    "-2x+1 over x-2" = -2x + 1/(x-2) 인데 뒤따르는 전개식(ax²-(2+a)x-2a+7=0)
    으로 분모가 전체 (x-2) 여야 함을 직접 검증함).

    분모는 체인 규칙으로 복구한다: 이 세그먼트(현재 over와 다음 over
    사이) 뒤에 또 다른 over가 있으면 "첫 항만" 분모, 나머지는 다음 분수의
    분자로 넘긴다. 마지막 세그먼트는 통째로 분모.
    분자는 항상 "바로 앞 over 직전의 마지막 항 하나"만 사용한다 — 분자가
    여러 항인 중괄호 없는 입력(예: 산술기하평균 `y+z over x + ...`처럼
    분자 자체가 다항식인 경우)은 원본 텍스트만으로는 "이 항들이 분자에
    속하는지, 분수 앞의 별개 항인지" 구분할 근거가 전혀 없어(동일한
    "seg 안에 항이 여럿" 구조가 정반대 두 가지 의도를 모두 나타낼 수 있음을
    확인함) 일반적으로 풀 수 없는 모호함이다 — 이 경우는 기존 동작과
    동일하게 남는다(회귀 없음, 개선도 없음). 실제 코퍼스는 "다항식 분모"
    패턴(유리함수 등)이 압도적으로 흔해 이쪽을 우선 고친다.

    괄호/중괄호 그룹 안도 재귀적으로 먼저 처리해 중첩된 over 체인을 지원.
    """
    # 중괄호/소괄호 짝이 안 맞는 손상된 입력(HWP 수식 개정이력 찌꺼기 등,
    # 2026-10-29 전체 코퍼스 회귀 검사에서 실제 발견 — 13중 미closed
    # 중괄호 같은 극단적 케이스)은 괄호 깊이 추적 자체가 신뢰할 수 없으므로
    # 아예 손대지 않는다(기존 동작 그대로 반환) — 억지로 닫다가 구조를 더
    # 꼬이게 만드는 것보다 안전하다.
    if s.count("{") != s.count("}") or s.count("(") != s.count(")"):
        return s

    # 괄호/중괄호 안쪽부터 재귀 처리 (바깥쪽 over 스캔 시 하나의 통짜
    # 토큰으로 취급하기 위해 — 안은 이미 처리 완료 상태로 들어간다).
    def _recurse_groups(text: str, open_ch: str, close_ch: str) -> str:
        out = []
        i, n = 0, len(text)
        while i < n:
            if text[i] == open_ch:
                depth = 1
                j = i + 1
                while j < n and depth > 0:
                    if text[j] == open_ch:
                        depth += 1
                    elif text[j] == close_ch:
                        depth -= 1
                    j += 1
                inner = text[i + 1:j - 1] if depth == 0 else text[i + 1:j]
                # close_ch==")" 이고 \left(...\right) 쌍이면, 짝 맞는 ")"는
                # "\right)"의 것이라 inner 끝에 "\right" 텍스트까지 같이
                # 잡힌다 — 그대로 재귀에 넘기면 "\right"가 분모 등 안쪽에
                # 갇혀 구조가 깨진다(전체 코퍼스 회귀 검사에서 발견). inner
                # 끝의 "\right"는 떼어내 닫는 괄호 쪽으로 넘긴다.
                suffix = ""
                if close_ch == ")":
                    m = re.search(r"\\right\s*$", inner)
                    if m:
                        suffix = inner[m.start():]
                        inner = inner[:m.start()]
                out.append(open_ch + _convert_over_chain_no_brace(inner) + suffix + close_ch)
                i = j
            else:
                out.append(text[i])
                i += 1
        return "".join(out)

    s = _recurse_groups(s, "{", "}")
    s = _recurse_groups(s, "(", ")")

    # "=", "<", ">", ","는 전혀 다른 절의 경계 — 체인/분모가 그 너머까지
    # 번져서 삼켜지면 안 된다(2026-10-29 발견: "...over x-2 =ax+a-4"에서
    # 마지막 세그먼트 규칙이 "=ax+a-4"까지 통째로 분모로 흡수해버린 회귀).
    # 구분자 기준으로 절을 나눠 각 절 안에서만 체인을 돈다 — 단, 반드시
    # 괄호 깊이 0(괄호 밖)에 있는 구분자만 써야 한다. 전체 문자열에 그냥
    # re.split 을 쓰면 "(x=0)"처럼 이미 재귀로 처리 완료된 괄호 그룹
    # *내부*의 "="까지 또 쪼개버려서, cases{...} 안에 "(x!=0)" 같은 조건이
    # 섞이면 그 조각이 괄호 불균형 상태로 재귀호출돼 "(x!)=0)"처럼 괄호가
    # 통째로 망가지는 회귀가 있었다(전체 코퍼스 회귀 검사에서 발견).
    def _split_at_depth0(text: str, seps: str) -> list:
        parts, cur, depth = [], [], 0
        for ch in text:
            if ch in "({":
                depth += 1
                cur.append(ch)
            elif ch in ")}":
                depth -= 1
                cur.append(ch)
            elif (depth == 0 and ch == "=" and seps == "=<>,"
                  and re.search(r"_[A-Za-z0-9]*$", "".join(cur))):
                # "sum_n=1^5", "x_5=10" 처럼 `_`(첨자) 바로 뒤의 "="는
                # sum/int 하한 변수 초기화이지 식의 경계가 아니다 — 여기서
                # 쪼개면 "sum_n=1^5{...}" 의 나머지가 분모로 흡수돼
                # 깨진다(전체 코퍼스 회귀 검사에서 발견). 쪼개지 않는다.
                cur.append(ch)
            elif depth == 0 and ch in seps:
                parts.append("".join(cur))
                parts.append(ch)
                cur = []
            else:
                cur.append(ch)
        parts.append("".join(cur))
        return parts

    rel_parts = _split_at_depth0(s, "=<>,")
    if len(rel_parts) > 1:
        return "".join(
            part if part in ("=", "<", ">", ",")
            else _convert_over_chain_no_brace(part)
            for part in rel_parts
        )

    matches = list(_OVER_CHAIN_KW.finditer(s))
    if not matches:
        return s

    segs = []
    prev_end = 0
    for m in matches:
        segs.append(s[prev_end:m.start()])
        prev_end = m.end()
    segs.append(s[prev_end:])

    def _split_sign(term: str):
        t = term.strip()
        if t.startswith("+"):
            return "+", t[1:].strip()
        if t.startswith("-"):
            return "-", t[1:].strip()
        return "", t

    pieces = []
    first_terms = _split_plus_minus_terms(segs[0])
    if first_terms:
        if len(first_terms) > 1:
            pieces.append("".join(first_terms[:-1]))
        pending_numerator = first_terms[-1]
    else:
        pending_numerator = ""

    for idx in range(1, len(segs)):
        seg = segs[idx]
        is_last = (idx == len(segs) - 1)
        terms = _split_plus_minus_terms(seg)
        if not terms:
            denom_terms, rest_terms = [], []
        elif is_last:
            denom_terms, rest_terms = terms, []
        else:
            denom_terms, rest_terms = terms[:1], terms[1:]

        num_sign, num_body = _split_sign(pending_numerator)
        denominator = _strip_outer_braces("".join(denom_terms).strip())
        _, den_body = _split_sign(denominator)
        numerator = _strip_outer_braces(num_body)
        if numerator:
            pieces.append(num_sign + r"\frac{" + numerator + "}{" + den_body + "}")
        else:
            # 분자를 못 찾은 비정상 입력(예: "a over b over c"처럼 over가
            # 비정상적으로 연쇄된 경우) — 깨진 `\frac{}{...}`를 내느니
            # 분모 텍스트만 그대로 둔다.
            pieces.append(den_body)

        if not is_last:
            if rest_terms:
                if len(rest_terms) > 1:
                    pieces.append("".join(rest_terms[:-1]))
                pending_numerator = rest_terms[-1]
            else:
                pending_numerator = ""

    return "".join(pieces)


def _balance_left_right(t: str) -> str:
    """\\left / \\right 짝 보정.

    KaTeX는 \\left\\{ ... } 처럼 \\right 없이 닫히면 전체 수식이 빨간 에러로 렌더.
    짝 안 맞는 \\left 는 \\right\\}를 추가, 남는 \\right 는 \\left를 앞에 추가.
    """
    # 단순 카운트: `\left` 와 `\right` 개수
    n_left = len(re.findall(r"\\left(?![a-zA-Z])", t))
    n_right = len(re.findall(r"\\right(?![a-zA-Z])", t))
    if n_left == n_right:
        return t
    if n_left > n_right:
        # 부족한 \right 추가: 마지막 } 직전에 \right\} 삽입하거나 문자열 끝에 추가
        # 가장 안전한 것은 문자열 끝에 \right. 또는 \right\}
        # \left\{ 로 열렸다면 \right\} 를 끝에 추가
        missing = n_left - n_right
        # 가장 바깥쪽 \left 가 어떤 구분자로 열렸는지 확인
        lefts = re.findall(r"\\left\s*(\\[\{\}]|[\(\[\|\.]|\\\|)", t)
        closers = []
        for L in lefts[-missing:]:
            if L in (r"\{", r"\(", "("):
                closers.append(r"\right" + {"(": ")", r"\{": r"\}"}.get(L, ")"))
            elif L == "[":
                closers.append(r"\right]")
            elif L in ("|", r"\|"):
                closers.append(r"\right|")
            elif L == ".":
                closers.append(r"\right.")
            else:
                closers.append(r"\right.")
        return t + "".join(closers)
    else:
        # 남는 \right — 처음에 \left. 를 앞에 추가
        missing = n_right - n_left
        return (r"\left. " * missing) + t


def _strip_outer_braces(tok: str) -> str:
    """operand 토큰의 가장 바깥쪽 {...} 한 겹만 제거."""
    tok = tok.strip()
    if tok.startswith("{") and tok.endswith("}"):
        depth = 0
        for i, ch in enumerate(tok):
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0 and i < len(tok) - 1:
                    return tok
        return tok[1:-1]
    return tok


def hwp_eq_to_latex(script: str) -> str:
    """HWP 수식편집기 스크립트를 LaTeX로 변환한다."""
    if not script:
        return ""

    s = script.strip()

    # -1.7) HWP 전용 PUA(Private Use Area) 특수문자 — 심볼 글꼴 코드가 그대로
    #      유니코드로 남아 KaTeX가 못 읽음. 집합기호 "such that" 세로선으로 확인.
    #      (2026-09-09 마플시너지 함수의 극한에서 발견, U+E04D)
    s = s.replace("", r"\mid")

    # -1.5) lim 극한 관용구: "lim_x->a-", "lim _{x->a-}" 등 (한/양쪽 괄호,
    #      한쪽극한 부호 유무 다양) → `\lim_{x \to a^{-}}` 로 통일 구성.
    #      HWP 수식편집기에서 자유 입력되는 "->" 화살표 + 좌우극한 부호는
    #      일반 전처리(문자경계 분리)로는 못 잡아 별도 처리 필요
    #      (2026-09-09 마플시너지 수학2 시리즈에서 발견 — "함수의 극한"
    #      단원 전체에 고빈도로 등장, raw "->" 노출 원인).
    def _lim_repl(m):
        var = m.group("var")
        pt = m.group("pt")
        sign = m.group("sign") or ""
        pt = re.sub(r"(?<![A-Za-z\\])inf(?![A-Za-z])", r"\\infty", pt)
        sup = f"^{{{sign}}}" if sign else ""
        return f"\\lim _{{{var} \\to {pt}{sup}}}"

    _LIM_VAR = r"[A-Za-z]"
    # 음수 극한점(-1, -inf 등)도 허용 — 뒤따르는 부호(한쪽극한 +/-)와는
    # 별도 그룹이라 역참조 없이도 "->-1-" 처럼 안전하게 분리 매칭됨.
    _LIM_PT = r"-?(?:\\infty|inf|[A-Za-z0-9]+)"
    _ARROW = r"(?:->|[Rr][Aa][Rr][Rr][Oo][Ww])"
    s = re.sub(
        rf"lim\s*_\s*\{{\s*(?P<var>{_LIM_VAR})\s*{_ARROW}\s*(?P<pt>{_LIM_PT})\s*(?P<sign>[+-])?\s*\}}",
        _lim_repl, s,
    )
    s = re.sub(
        rf"lim\s*_\s*(?P<var>{_LIM_VAR})\s*{_ARROW}\s*(?P<pt>{_LIM_PT})\s*(?P<sign>[+-])?(?![A-Za-z0-9])",
        _lim_repl, s,
    )
    # 위 관용구에 안 걸린 나머지 화살표 "->" (lim 아닌 문맥 등) → \to
    s = re.sub(r"-+>", r" \\to ", s)

    # -1.6) sum/int/prod FROM {lower} TO {upper} 관용구 (구간합/구간적분 범위).
    #      HWP 원본은 "sum from x=0 to 3 {...}"처럼 위/아래끝을 from/to로
    #      표기하는데, from은 SYMBOL_MAP에 없어 그대로 남고 sum/to만 개별
    #      변환돼 "\sum from x=0 \to 3"처럼 구조가 깨진다(2026-09-17 발견 —
    #      확통 조건부확률·이항정리 단원 다수). 반드시 SYMBOL_MAP(13번, sum/to
    #      개별 변환)보다 먼저 실행해야 raw "sum"/"from"/"to" 상태에서 통째로
    #      잡는다.
    def _strip_outer_braces_range(t: str) -> str:
        t = t.strip()
        if t.startswith("{") and t.endswith("}"):
            return t[1:-1].strip()
        return t

    def _range_op_repl(m):
        op = m.group("op").lower()
        lower = _strip_outer_braces_range(m.group("lower"))
        upper = _strip_outer_braces_range(m.group("upper"))
        upper = re.sub(r"(?<![A-Za-z\\])inf(?![A-Za-z])", r"\\infty", upper,
                        flags=re.IGNORECASE)
        latex_op = {"sum": r"\sum", "int": r"\int", "prod": r"\prod"}[op]
        return f"{latex_op} _{{{lower}}} ^{{{upper}}}"

    _RANGE_OP = r"(?P<op>[Ss][Uu][Mm]|[Ii][Nn][Tt]|[Pp][Rr][Oo][Dd])"
    # 위/아래끝이 "n-1"/"2n+1"처럼 붙어있는 간단한 사칙연산 식일 수도 있음 —
    # 단일 토큰([A-Za-z0-9]+)만 허용하면 "to n-1"에서 "-1"이 범위 밖으로
    # 떨어져나가 `^{n}-1`처럼 의미가 바뀌는 사고가 난다(2026-09-17 검수에서
    # 발견). +/- 로 이어지는 붙어있는 항은 전부 하나의 식으로 묶는다.
    _SIMPLE_EXPR = r"[A-Za-z0-9\\]+(?:[+-][A-Za-z0-9\\]+)*"
    # 중괄호 형태는 1단 중첩까지 허용 — {a_{1}}처럼 첨자가 낀 하한/상한도
    # 실사용되므로, 안 그러면 매치가 통째로 실패해 뒤쪽 bare "to"→\to
    # 치환이 그 잔여물을 더 어중간하게 만든다(2026-09-17 2차 검수에서 발견).
    _BRACED = r"\{(?:[^{}]|\{[^{}]*\})*\}"
    # 괄호 없는 형태(x=0)와 HWP 타이핑 스킬이 자주 쓰는 중괄호 형태({k=1}) 모두 허용.
    _RANGE_LOWER = rf"(?:{_BRACED}|[A-Za-z0-9]+(?:=[+-]?{_SIMPLE_EXPR})?)"
    _RANGE_UPPER = rf"(?:{_BRACED}|-?(?:\\infty|infty|inf|INF|Inf|{_SIMPLE_EXPR}))"
    s = re.sub(
        rf"(?<![A-Za-z]){_RANGE_OP}\s*from\s*(?P<lower>{_RANGE_LOWER})"
        rf"\s*(?<![A-Za-z])to(?![A-Za-z])\s*(?P<upper>{_RANGE_UPPER})",
        _range_op_repl, s,
    )

    # -1) pile → matrix 별칭. HWP 수식편집기의 배열(array) 구문으로
    #     `matrix{}`와 동일하게 동작하지만 일부 강사가 `pile{...}`로 표기.
    #     반드시 다른 전처리(0-c의 le/ge/ne 비교연산자 분리 등)보다 먼저 치환해야
    #     함 — 안 그러면 "pile"의 "le"가 비교연산자로 오인되어 "pi le"로
    #     쪼개진 뒤 GREEK_MAP("pi"→\pi)+SYMBOL_MAP("le"→\leq)가 순서대로
    #     적용되어 `\pi \leq{...}`로 깨짐 (2026-08-14 실제 발견된 사고).
    s = re.sub(r"(?<![A-Za-z\\])pile(?=\s*\{)", "matrix", s)

    # 0) 전처리: 붙어있는 키워드 분리 (}over{, 2overX, overY 등)
    #    LaTeX 명령(overline, overrightarrow, overleftarrow)은 보존.
    #    좌우 양쪽이 붙어있는 경우: 양쪽에 공백 삽입
    _OVER_KEEP = r"(?!line|right|left)"
    s = re.sub(rf"([A-Za-z0-9}}\)\]])over{_OVER_KEEP}(\{{|\(|\[|\\|-|\d)", r"\1 over \2", s)
    s = re.sub(rf"([A-Za-z0-9}}\)\]])over{_OVER_KEEP}([A-Za-z])(?![A-Za-z])", r"\1 over \2", s)
    #    우측만 붙어있는 경우 (예: `2 overa` → `2 over a`)
    s = re.sub(rf"(?<![A-Za-z])over{_OVER_KEEP}([0-9\(\[])", r"over \1", s)
    s = re.sub(rf"(?<![A-Za-z])over{_OVER_KEEP}([A-Za-z])(?![A-Za-z])", r"over \1", s)

    # 0-b) 붙어있는 HWP 키워드 분리 (alphabar → alpha bar, 3alpha → 3 alpha 등)
    #      영숫자·키워드 경계는 Python \b가 검출 못하므로 명시 분리.
    _all_hwp_kw = (
        sorted(GREEK_MAP.keys(), key=len, reverse=True)
        + ["bar", "rm", "RM", "it", "IT", "sqrt", "root", "leq", "geq", "neq",
           "le", "ge", "ne", "LE", "GE", "NE", "LEQ", "GEQ", "NEQ",
           "rarrow", "RARROW", "larrow", "LARROW",
           "cdot", "cdots", "ldots", "vdots", "ddots",
           # 강조기호(accent) — bar는 있었는데 hat/vec/dot/ddot/tilde가 빠져
           # "2vec{AP}"처럼 숫자 바로 뒤에 붙으면 분리가 안 돼 \b가 실패하고
           # 변환도 안 됐다(2026-09-17 발견 — 벡터 문항 다수에서 재발).
           "hat", "vec", "ddot", "dot", "tilde",
           "times", "pm", "mp", "infty", "angle", "triangle",
           "perp", "parallel", "therefore", "because",
           "vert", "VERT", "mid", "cap", "cup", "emptyset",
           "to", "TO", "DIVIDE", "divide",
           "LEFT", "RIGHT", "left", "right",
           "TIMES", "CDOT", "ANGLE", "PERP", "INFTY",
           "subset", "supset", "in", "notin", "NOTIN", "nin",
           "SUBSET", "SUPSET", "IN",
           "circ", "CIRC",
           "forall", "FORALL", "exists", "EXISTS",
           "sum", "SUM", "prod", "PROD", "int", "INT",
           "partial", "PARTIAL", "nabla", "NABLA",
           "lim", "LIM", "inf", "INF", "Inf"]
    )
    _kw_pat = "|".join(_all_hwp_kw)
    # 키워드끼리 연속 (alphabar, gammadelta 등) — 여러 번 반복해 3개 이상 대비
    for _ in range(5):
        new = re.sub(rf"({_kw_pat})({_kw_pat})(?![A-Za-z])", r"\1 \2", s)
        if new == s:
            break
        s = new
    # 숫자 + 키워드 (3alpha, 2alphabeta 등) — 숫자 뒤 공백 삽입
    for _ in range(3):
        new = re.sub(rf"(\d)({_kw_pat})(?![A-Za-z])", r"\1 \2", s)
        if new == s:
            break
        s = new

    # 0-b2) 이항 키워드 + 단일 영문자 분리 (vertx → vert x, capx → cap x 등)
    #       집합 기호/절대값에서 자주 발생. 단일 영문자 뒤가 비영문자일 때만.
    _binary_kw = ["vert", "VERT", "cap", "cup", "mid", "emptyset",
                  "to", "TO", "DIVIDE", "divide"]
    _binary_pat = "|".join(_binary_kw)
    # 왼쪽: 영숫자/닫힘괄호 + kw → 공백 분리
    s = re.sub(rf"([A-Za-z0-9\}}\)\]])({_binary_pat})(?![A-Za-z])",
               r"\1 \2", s)
    # 오른쪽: kw + 영숫자 → 공백 분리 (단 후속이 여러 영문자면 단어일 수 있어 보호:
    #        vertical 같은 일반 단어 → 첫 2글자는 분리 안 함)
    s = re.sub(rf"(?<![A-Za-z])({_binary_pat})([A-Za-z])(?![A-Za-z])",
               r"\1 \2", s)
    s = re.sub(rf"(?<![A-Za-z])({_binary_pat})(\d)", r"\1 \2", s)

    # 0-c) 비교 연산자 le/ge/ne 접합 분리 (mle3, lekle1, 2ge5 등)
    #      HWP 수식에서는 이들이 비교기호로만 쓰이므로 영숫자와 붙으면 분리.
    #      단 left/leftarrow/leq/geq/neq/overline 같은 LaTeX·HWP 키워드 보호:
    #      - le 뒤 ft/q: left·leftarrow·leftrightarrow·leq 보호
    #      - ge 뒤 q:   geq 보호
    #      - ne 뒤 q/g: neq·neg 보호
    #      - overline·overrightarrow·overleftarrow: 이름 끝의 `ne`·`line` 보호
    _protected_cmds = [
        "overline", "overrightarrow", "overleftarrow",
        "underline", "underrightarrow", "underleftarrow",
        # TRIANGLE/ANGLE(대소문자 모두) — 끝 두 글자가 "LE"라 보호 안 하면
        # 위 le/LE 분리 루프에 걸려 "TRIANG \leq"/"ang \leq"로 깨진다
        # (2026-09-17 발견, 도형 문제 일부에서 실제 확인됨).
        "TRIANGLE", "triangle", "ANGLE", "angle",
    ]
    _cmd_stash = []
    def _stash_cmd(m):
        _cmd_stash.append(m.group(0))
        return f"\x01CMD{len(_cmd_stash)-1}\x02"
    _cmd_pat = re.compile(
        r"\\?(?:" + "|".join(_protected_cmds) + r")(?![A-Za-z])"
    )
    s = _cmd_pat.sub(_stash_cmd, s)

    for kw, keep in (("leq", ""), ("geq", ""), ("neq", ""),
                      ("LEQ", ""), ("GEQ", ""), ("NEQ", ""),
                      ("le",  "(?!ft|q)"),
                      ("ge",  "(?!q)"),
                      ("ne",  "(?!q|g)"),
                      # 대문자 LE/GE/NE: LEFT·LEQ·GEQ·NEQ·NEG 보호
                      ("LE",  "(?!FT|Q)"),
                      ("GE",  "(?!Q)"),
                      ("NE",  "(?!Q|G)")):
        s = re.sub(rf"(?<=[A-Za-z0-9]){kw}{keep}(?![A-Za-z])", rf" {kw}", s)
        s = re.sub(rf"(?<![A-Za-z\\]){kw}{keep}(?=[A-Za-z0-9])", rf"{kw} ", s)

    # 보호된 명령 복원
    for i, v in enumerate(_cmd_stash):
        s = s.replace(f"\x01CMD{i}\x02", v)

    # 1) LEFT / RIGHT 괄호 (대소문자 모두)
    #    기존 \b(단어경계) 기준이었으나, "mLEFT(x+1 RIGHT)"처럼 계수/변수 바로 뒤에 공백 없이
    #    LEFT가 붙는 실제 정상 패턴(예: "m(x+1)")에서 "m"과 "L"이 둘 다 단어문자라 경계가
    #    안 생겨 LEFT가 전혀 인식 안 되고 \left/\right 개수가 안 맞아 _balance_left_right가
    #    엉뚱하게 "\left."을 끼워넣는 사고가 있었다(2026-08-29 발견). 앞에 대문자만 없으면
    #    (다른 전대문자 키워드 중간에 우연히 끼는 경우만 방지) 매칭하도록 완화.
    s = re.sub(r"(?<![A-Z])[Ll][Ee][Ff][Tt]\s*\(", r"\\left(", s)
    s = re.sub(r"(?<![A-Z])[Rr][Ii][Gg][Hh][Tt]\s*\)", r"\\right)", s)
    s = re.sub(r"(?<![A-Z])[Ll][Ee][Ff][Tt]\s*\[", r"\\left[", s)
    s = re.sub(r"(?<![A-Z])[Rr][Ii][Gg][Hh][Tt]\s*\]", r"\\right]", s)
    s = re.sub(r"(?<![A-Z])[Ll][Ee][Ff][Tt]\s*\{", r"\\left\\{", s)
    s = re.sub(r"(?<![A-Z])[Rr][Ii][Gg][Hh][Tt]\s*\}", r"\\right\\}", s)
    s = re.sub(r"(?<![A-Z])[Ll][Ee][Ff][Tt]\s*\|", r"\\left|", s)
    s = re.sub(r"(?<![A-Z])[Rr][Ii][Gg][Hh][Tt]\s*\|", r"\\right|", s)
    # LEFT. / RIGHT. (보이지 않는 delimiter)
    s = re.sub(r"(?<![A-Z])[Ll][Ee][Ff][Tt]\s*\.", r"\\left.", s)
    s = re.sub(r"(?<![A-Z])[Rr][Ii][Gg][Hh][Tt]\s*\.", r"\\right.", s)

    # 2) cases 환경: cases{...#...} → \begin{cases}...\\ ...\end{cases}
    #    중첩 중괄호를 수동 매칭으로 처리
    def _find_matching_brace(text, start):
        """start 위치의 '{'에 대응하는 '}' 위치를 반환."""
        depth = 0
        for i in range(start, len(text)):
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
                if depth == 0:
                    return i
        return -1

    # 2-a) eqalign{...} 래퍼 제거 (HWP 수식의 정렬 그룹, LaTeX에선 불필요).
    #      cases 내부에 섞여 나오므로 cases 변환 전에 미리 벗겨둔다.
    while True:
        m = re.search(r"(?<![A-Za-z\\])eqalign\s*\{", s)
        if not m:
            break
        brace_start = m.end() - 1
        brace_end = _find_matching_brace(s, brace_start)
        if brace_end == -1:
            break
        inner = s[brace_start + 1:brace_end]
        s = s[:m.start()] + inner + s[brace_end + 1:]

    # cases 반복 처리
    for _ in range(5):
        m = re.search(r"\bcases\s*\{", s)
        if not m:
            break
        brace_start = m.end() - 1
        brace_end = _find_matching_brace(s, brace_start)
        if brace_end == -1:
            # HWP 원본이 `}` 누락된 경우: 문자열 끝을 경계로 사용
            brace_end = len(s)
            inner = s[brace_start + 1:brace_end]
        else:
            inner = s[brace_start + 1:brace_end]
        # HWP cases의 행 구분자는 `#` 이 기본이지만 일부 강사가 `\\`(실제 두
        # 백슬래시)를 사용. 두 형식 모두 LaTeX `\\`로 변환.
        # 열 구분자는 `&&` — LaTeX에서 `&`로 바꿔 정렬 컬럼 보존.
        lines = re.split(r"#|\\\\", inner)
        converted_lines = []
        for p in lines:
            p = p.strip()
            if not p:
                continue
            # `&&` → ` & ` (열 구분), 잔여 `&` 는 이미 단일이므로 유지
            p = re.sub(r"&&", " & ", p)
            converted_lines.append(p)
        converted = " \\\\ ".join(converted_lines)
        # `{cases{...}}`처럼 바깥 grouping 중괄호가 있는 경우 제거
        # (KaTeX에서 `{\begin{cases}...\end{cases}}`는 blank 그룹으로 인식돼 렌더 깨짐).
        # 단, pre의 `{`와 post의 `}`가 모두 있을 때만 짝 맞춰 제거.
        left_end = m.start()
        right_start = brace_end + 1
        pre = s[:left_end]
        post = s[right_start:]
        pre_rs = pre.rstrip()
        post_ls = post.lstrip()
        if pre_rs.endswith("{") and post_ls.startswith("}"):
            pre = pre[:len(pre_rs) - 1] + pre[len(pre_rs):]
            ws_len = len(post) - len(post_ls)
            post = post[:ws_len] + post_ls[1:]
        s = pre + r"\begin{cases}" + converted + r"\end{cases}" + post

    # 2-b) matrix/pmatrix/bmatrix/vmatrix/Bmatrix 변환
    #      HWP의 행렬 문법 `matrix{a&&b#c&&d}` → `\begin{matrix}a&b\\c&d\end{matrix}`
    #      `\left\{matrix{...}}\right\}` 같은 piecewise는 cases로 변환.
    for env in ("pmatrix", "bmatrix", "vmatrix", "Bmatrix", "matrix"):
        pat = re.compile(rf"(?<![A-Za-z\\])(?:\\)?{env}\s*\{{")
        for _ in range(5):
            m = pat.search(s)
            if not m:
                break
            brace_start = m.end() - 1
            brace_end = _find_matching_brace(s, brace_start)
            if brace_end == -1:
                brace_end = len(s)
                inner = s[brace_start + 1:brace_end]
            else:
                inner = s[brace_start + 1:brace_end]
            # 행: # 또는 \\ 구분자
            rows = re.split(r"#|\\\\", inner)
            # 열: && 또는 & 구분자 (HWP는 && 일반적)
            converted_rows = []
            for row in rows:
                cols = re.split(r"&&|&", row)
                converted_rows.append(" & ".join(c.strip() for c in cols if c.strip()))
            body = " \\\\ ".join(r for r in converted_rows if r)
            # \left\{matrix{...}}\right\} 케이스 — piecewise cases
            pre = s[:m.start()]
            post = s[brace_end + 1:] if brace_end < len(s) else ""
            # \left\{ 바로 앞 + \right\} 바로 뒤면 cases로 승격
            pre_strip = pre.rstrip()
            post_strip = post.lstrip()
            if (pre_strip.endswith(r"\left\{") and
                (post_strip.startswith(r"}\right\}") or post_strip.startswith(r"\right\}"))):
                # cases 환경으로
                pre = pre_strip[:-len(r"\left\{")]
                if post_strip.startswith(r"}\right\}"):
                    post = post_strip[len(r"}\right\}"):]
                else:
                    post = post_strip[len(r"\right\}"):]
                s = pre + r"\begin{cases}" + body + r"\end{cases}" + post
            elif pre_strip.endswith(r"\left\{") and post_strip.startswith(r"\right."):
                # 연립방정식/부등식 표기: LEFT{...RIGHT. (보이지 않는 닫힘) — 동일하게 cases로 승격
                pre = pre_strip[:-len(r"\left\{")]
                post = post_strip[len(r"\right."):]
                s = pre + r"\begin{cases}" + body + r"\end{cases}" + post
            else:
                s = pre + r"\begin{" + env + "}" + body + r"\end{" + env + "}" + post

    # 3) 분수: {num} over {den} → \frac{num}{den} (중첩 몇 겹이든 허용 —
    #    괄호 카운팅 기반 _convert_over_fractions, 2026-09-10 교체.
    #    기존 정규식(1단 중첩만 지원)은 분모에 sqrt{...^{2}} 처럼 2단 이상
    #    중첩되면 매칭 실패했음.)
    s = _convert_over_fractions(s)

    # 3-a) frac{A}{B} → \frac{A}{B} (HWP가 `frac{..}{..}` 표기하는 변형)
    s = re.sub(
        r"(?<![A-Za-z\\])frac(\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\})(\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\})",
        r"\\frac\1\2", s,
    )

    # 3-b) 중괄호 없는 over: 체인 인식 기반 분수 변환(_convert_over_chain_no_brace).
    #      과거엔 분자/분모를 "한 토큰"까지만 잡는 OPERAND 정규식을 썼는데,
    #      분모가 `x-2`처럼 +/-로 이어진 다항식이면 한 항만 먹고 나머지가
    #      분수 밖으로 흘러 `1/(x-2)`가 `1/x-2`로 깨졌다(2026-10-29 발견,
    #      유리함수 분수 문항 전반 — 자세한 근거는 함수 docstring 참고).
    s = _convert_over_chain_no_brace(s)

    # 4) root {n} of {x} → n제곱근 (\sqrt[n]{x}). 반드시 일반 root→sqrt 별칭 치환보다 먼저 처리
    #    (안 그러면 아래 별칭 규칙이 "root {n}"만 sqrt{n}으로 먹어버리고 "of {x}"가 떨어져나감)
    s = re.sub(
        r"(?<![A-Za-z])root\s*\{\s*([^{}]+)\s*\}\s*of\s*\{",
        lambda m: r"\sqrt[" + m.group(1).strip() + r"]{",
        s,
    )

    # 4-b) root → sqrt 별칭
    s = re.sub(r"(?<![A-Za-z])root\s*\{", r"sqrt{", s)
    s = re.sub(
        r"(?<![A-Za-z])root\s*(-?\s*[A-Za-z0-9]+)",
        lambda m: r"sqrt{" + m.group(1).replace(" ", "") + r"}",
        s,
    )
    s = re.sub(r"(\d)sqrt\{", r"\1 sqrt{", s)

    # 5) sqrt → \sqrt (중괄호 있는 경우)
    s = re.sub(r"\bsqrt\s*\{", r"\\sqrt{", s)
    # sqrt 중괄호 없는 경우: sqrt(expr), sqrt-N, sqrtN
    s = re.sub(r"\bsqrt\s*\(([^)]+)\)", r"\\sqrt{\1}", s)
    # sqrt-(expr) → \sqrt{-(expr)}
    s = re.sub(r"\bsqrt\s*-\s*\(([^)]+)\)",
               lambda m: r"\sqrt{-(" + m.group(1) + r")}", s)
    s = re.sub(r"\bsqrt\s*(-[A-Za-z0-9]+)", r"\\sqrt{\1}", s)
    s = re.sub(r"\bsqrt\s+([A-Za-z0-9])", r"\\sqrt{\1}", s)
    # sqrtN (붙어있는 경우)
    s = re.sub(r"\bsqrt([0-9])", r"\\sqrt{\1}", s)
    # sqrt 뒤 \frac 직접 접합 또는 공백 (sqrt\frac·sqrt \frac → \sqrt\frac)
    # KaTeX에서 \sqrt\frac{..}{..}는 \sqrt{\frac{..}{..}}와 동일 렌더.
    s = re.sub(r"(?<![A-Za-z\\])sqrt\s*(?=\\frac)", r"\\sqrt", s)

    # 6-7) 강조기호(bar/hat/vec/dot/ddot/tilde) — bar만 6가지 케이스(중괄호·
    #      공백+식별자·숫자직접접합·공백+숫자·음수·LaTeX명령인자·괄호그룹)를
    #      전부 처리했고 hat/vec/dot/ddot/tilde는 처음 2가지만 처리해
    #      "vec \dfrac{a}{b}"(over 변환 후 명령이 붙는 경우) 같은 패턴을
    #      놓쳤다 — bar와 동일하게 전부 적용해 통일 (2026-09-17 발견).
    _ACCENTS = {"bar": "overline", "hat": "hat", "vec": "vec",
                "dot": "dot", "ddot": "ddot", "tilde": "tilde"}
    # rm(로만체) 뒤에 accent 키워드가 바로 오면 아래 8번 rm 변환이 accent
    # 키워드 자체를 인자로 통째로 삼켜 `\mathrm{vec}{OQ}`처럼 깨진다
    # (2026-09-17 발견, 벡터 문항 다수). accent 앞의 rm은 의미가 없으므로
    # accent 처리 전에 미리 제거 — rm 변환(8번)이 손댈 게 없어짐.
    s = re.sub(
        rf"\brm\s+(?=(?:{'|'.join(_ACCENTS)})(?![A-Za-z]))", "", s,
    )
    for hwp_name, latex_name in _ACCENTS.items():
        def _wrap(m, a=latex_name):
            return rf"\{a}{{" + m.group(1) + "}"
        s = re.sub(rf"\b{hwp_name}\s*\{{", rf"\\{latex_name}{{", s)
        # 공백 + 식별자 (vec a → \vec{a})
        s = re.sub(
            rf"(?<![A-Za-z\\])(?:\\mathrm\{{)?{hwp_name}(?:\}})?\s+([A-Za-z][A-Za-z0-9]*)",
            _wrap, s,
        )
        # 뒤 영숫자 직접 접합 (bar2z → \overline{2z})
        s = re.sub(
            rf"(?<![A-Za-z\\]){hwp_name}(?=[0-9])([0-9A-Za-z]+)",
            _wrap, s,
        )
        # 공백 + 숫자/혼합 (bar 4i → \overline{4i})
        s = re.sub(
            rf"\b{hwp_name}\s+([0-9][A-Za-z0-9]*)",
            _wrap, s,
        )
        # `-숫자` (bar-3 → \overline{-3})
        s = re.sub(rf"\b{hwp_name}(-[0-9]+)", _wrap, s)
        s = re.sub(rf"\b{hwp_name}\s+(-[0-9]+)", _wrap, s)
        # 뒤 LaTeX 명령 (vec \dfrac{..}{..} → \vec{\dfrac{..}{..}})
        s = re.sub(
            rf"\b{hwp_name}\s*(\\[A-Za-z]+(?:\{{[^{{}}]*(?:\{{[^{{}}]*\}}[^{{}}]*)*\}}){{1,2}})",
            _wrap, s,
        )
        # 괄호로 묶인 식
        s = re.sub(rf"\b{hwp_name}\s*(\([^()]*\))", _wrap, s)

    # 8) rm{...} → \mathrm{...}
    s = re.sub(r"\brm\s*\{", r"\\mathrm{", s)
    s = re.sub(r"\brm\s*([A-Za-z]\w*)", lambda m: f"\\mathrm{{{m.group(1)}}}", s)
    # rm 뒤 숫자 직접 접합 (rm200 → 200, 수학모드에서 숫자는 기본 로만체)
    s = re.sub(r"(?<![A-Za-z])rm(?=[0-9])", "", s)

    # 9) BOX{...} → \boxed{...}
    s = re.sub(r"\bBOX\s*\{", r"\\boxed{", s)
    s = re.sub(r"\bbox\s*\{", r"\\boxed{", s)
    # BOX/box 단독(뒤에 { 없음) → \square (빈 네모 기호)
    s = re.sub(r"\b[Bb][Oo][Xx](?![A-Za-z{])", r"\\square ", s)
    # 빈 \boxed{}는 KaTeX에서 거의 안 보일 정도로 작으므로 \square로 교체
    s = re.sub(r"\\boxed\{\s*\}", r"\\square ", s)

    # 10) prime → '
    # HWP 원본은 `A`prime`(백틱 구분자)로 표기하는데, prime 뒤에 다음 변수가
    # 공백 없이 바로 붙는 경우(예: `A`primeB`primeC`prime` = A'B'C')가 있어
    # trailing \b 요구 시 매칭 실패 → 문자 그대로 "primeB" 가 노출되는 사고.
    # 앞의 백틱도 함께 삼켜서 "A`prime" → "A'"(공백 없이) 로 붙임 —
    # 백틱을 남기면 뒤 단계(14번, `→\,)에서 `\mathrm{A}\,'` 가 되어 KaTeX가
    # 깨진 텍스트로 렌더(사고 사례: 도형의 이동 09번 A'B'C').
    s = re.sub(r"`?\bprime", "'", s)
    # `prime prime`(이계도함수 f'')처럼 원본에 공백이 있던 자리는 치환 후
    # "' '"(프라임-공백-프라임)로 남는데, KaTeX는 공백으로 분리된 두 개의
    # 독립 위첨자를 "Double superscript" 에러로 처리해 렌더링이 통째로
    # 깨진다(빨간 원본 텍스트 노출). 공백을 지워 인접한 "''"로 합쳐야
    # 하나의 위첨자로 인식된다 (2026-09-10 발견 — f''(x) 있는 문제 전반).
    s = re.sub(r"'(?:\s+')+", lambda m: "'" * m.group(0).count("'"), s)

    # 11) it (italic) — LaTeX 수학모드 기본이므로 제거
    s = re.sub(r"\bit\s+", "", s)
    s = re.sub(r"\bit(?=[+-])", "", s)
    # it 뒤에 영문자·숫자 둘 다 제거 대상 (3ita → 3a, it2x → 2x, it3 → 3)
    s = re.sub(r"(?<![A-Za-z])it(?=[A-Za-z0-9])", "", s)
    s = re.sub(r"\bit\b", "", s)

    # 11-a-2) ^/_ 뒤 "음수부호+숫자"(예: -5)는 바로 아래 11-b 규칙(영숫자만
    #       매칭, 부호는 포함 안 됨)이 못 잡는다 — `_-5`가 그대로 남으면
    #       LaTeX이 `-`만 첨자로 먹고 `5`는 밖으로 떨어져나가 적분/합 위끝
    #       아래끝에 음수가 들어갈 때 렌더링이 깨진다(2026-10-29 발견, 정적분
    #       아래끝이 음수인 문항 다수). 11-b보다 먼저 처리해 중괄호를 먼저
    #       씌워두면 11-b는 이미 묶인 부분을 건드리지 않는다.
    #       `_` 와 부호 사이에 공백이 낀 경우(`int _ -1 ^ x`)도 실제로
    #       흔해서 \s* 로 같이 흡수한다.
    s = re.sub(r"\^\s*(-[A-Za-z0-9]+)(?![A-Za-z0-9])", r"^{\1}", s)
    s = re.sub(r"_\s*(-[A-Za-z0-9]+)(?![A-Za-z0-9])", r"_{\1}", s)

    # 11-b) ^/_ 뒤 연속 영숫자 2자 이상은 {..}로 묶어 KaTeX가 다자 지수/첨자로 인식
    #       (HWP 관례: z^97 = z의 97제곱. LaTeX는 z^9 7로 해석하므로 래핑 필요)
    s = re.sub(r"\^([A-Za-z0-9]{2,})(?![A-Za-z0-9])", r"^{\1}", s)
    s = re.sub(r"_([A-Za-z0-9]{2,})(?![A-Za-z0-9])", r"_{\1}", s)

    # 12) 그리스 문자
    # 전처리: 붙어있는 그리스문자명 분리 (alphabeta → alpha beta)
    _greek_names = sorted(GREEK_MAP.keys(), key=len, reverse=True)
    _greek_pat = "|".join(_greek_names)
    for _ in range(3):  # 3개 이상 연속 대비
        s_new = re.sub(rf"({_greek_pat})({_greek_pat})", r"\1 \2", s)
        if s_new == s:
            break
        s = s_new
    # Python \b는 한글(\w 포함)과 영문자 사이 경계를 인식 못해 `beta이` 같은
    # 경우 매치에 실패한다. 영문자 경계만 직접 검사하도록 lookaround로 교체.
    for hwp, latex in GREEK_MAP.items():
        s = re.sub(rf"(?<![A-Za-z\\]){hwp}(?![A-Za-z])",
                   lambda m, r=latex: r, s)

    # 13) 기호
    for hwp, latex in SYMBOL_MAP.items():
        s = re.sub(rf"(?<![A-Za-z\\]){hwp}(?![A-Za-z])",
                   lambda m, r=latex: r, s)

    # 14) ` → \, (thin space), ~ → 일반 공백
    s = s.replace("`", r"\,")
    s = re.sub(r"~+", " ", s)

    # 14-a) `_` 바로 뒤에 `\,`(thin space)만 오는 경우 — 첨자 연산자에 실질
    #      인자가 없어 KaTeX가 "Got function '\mskip' with no arguments as
    #      subscript"로 실패. cases 블록 셀 끝 정렬용으로 쓰인 흔글 언더스코어가
    #      원인 추정 — 첨자 의도가 아니므로 `_`만 제거(`\,`는 유지).
    #      (2026-09-09 마플시너지 "함수의 극대 극소와 그래프" 22번에서 발견)
    s = re.sub(r"_(?=\\,)", "", s)

    # 14-b) `\,'` (thin space 바로 뒤 프라임) 은 KaTeX 0.16.9에서 100% parse
    #      error ("Got group of unknown type: 'internal'") — 버전 자체 버그.
    #      도함수 f`'(x) 처럼 흔글에서 백틱+프라임으로 입력된 경우 재현.
    #      시각적으로 프라임 앞 얇은 공백은 없어도 무방하므로 그냥 제거.
    #      (2026-09-09 마플시너지 "미분계수와 도함수" 등에서 다량 발견)
    s = re.sub(r"\\,\s*'", "'", s)

    # 14-c) `\,` 바로 뒤에 `^`/`_`(첨자)가 오는 경우 — 역방향(14-a는 `_` 뒤에
    #      `\,`, 이건 `\,` 뒤에 `^`/`_`) 같은 KaTeX 버그 계열. `\,`가 첨자의
    #      밑(base)으로 쓰이면 "Got group of unknown type: 'internal'" 에러.
    #      한글에서 `A`_n`, `U`^C` 처럼 서로 다른 글자체(이탤릭/로만) 경계에
    #      백틱을 찍은 게 원인 추정 — 시각적으로 그 공백 없어도 무방하므로
    #      `\,`만 제거(첨자 자체는 유지).
    #      (2026-10-12 마플시너지 "집합의 뜻/연산" 다수 문항에서 발견)
    s = re.sub(r"(?:\\,\s*)+(?=[\^_])", "", s)

    # 15) & 제거, # → \\
    # matrix/cases/array 환경 내부의 `&`(열 구분자)는 보존해야 하므로
    # placeholder로 임시 치환 → & 제거 → 복원.
    _env_pat = re.compile(
        r"\\begin\{(matrix|pmatrix|bmatrix|vmatrix|Bmatrix|cases|array)\}"
        r".*?\\end\{\1\}",
        re.DOTALL,
    )
    _env_stash = []
    def _stash(m):
        _env_stash.append(m.group(0))
        return f"\x01ENV{len(_env_stash)-1}\x02"
    s = _env_pat.sub(_stash, s)
    s = s.replace("&", "")
    s = re.sub(r"\s*#\s*", r" \\\\ ", s)
    for i, v in enumerate(_env_stash):
        s = s.replace(f"\x01ENV{i}\x02", v)

    # 16) 끝에 매달린 단독 백슬래시 제거
    #     단, `\\`(LaTeX 줄바꿈, matrix/cases 행 구분자) 짝의 두 번째 백슬래시는
    #     보존 — (?<!\\) 없이는 "\\\\ "에서 두 번째 `\`가 "단독"으로 오인되어
    #     제거돼 행렬/cases 줄바꿈이 깨지는 사고가 있었음 (2026-08-14 발견,
    #     기존에는 cases만 21번 단계에서 사후 복구하고 matrix는 방치돼 있었음).
    s = re.sub(r"(?<!\\)\\(?=\s|$)", "", s)
    s = re.sub(r"(?<!\\)\\$", "", s)

    # 17) 괄호 짝 보정
    s = _balance_braces(s)

    # 17-b) \left / \right 짝 보정 (KaTeX 렌더 에러 방지)
    s = _balance_left_right(s)

    # 18) 후처리
    s = _postprocess_latex(s)

    # 19) 남은 over 강제 처리 — 이미 변환된 LaTeX 명령(\alpha 등)도 OPERAND로 인식
    def _final_over_repl(m):
        # 여기서도 3-b와 동일하게 "owned brace"(첨자·단항명령 인자) 보호 —
        # 이 단계는 bar→\overline 변환(20번) 이후라 명령이 이미 백슬래시
        # 붙은 채로 들어옴(2026-09-10 발견, 세 번째 over→frac 변환처에서
        # 같은 버그 재발 확인).
        g1 = m.group(1)
        if g1.startswith("{") and _OWNED_BRACE_PRECEDING.search(s[:m.start(1)]):
            return m.group(0)
        return r"\frac{" + _strip_outer_braces(g1) + r"}{" + _strip_outer_braces(m.group(2)) + r"}"

    s = re.sub(
        r"(\{[^{}]*\}|\\[A-Za-z]+|[A-Za-z0-9+\-]+)\s*over\s*(\{[^{}]*\}|\\[A-Za-z]+|[A-Za-z0-9+\-]+)",
        _final_over_repl,
        s,
    )
    # 최종 방어선: 남은 단독 over 키워드(양옆이 영문자 아님)는 '/'로 변환
    # (중괄호 짝 불균형·다토큰 분모 등 원본이 비정상인 케이스 대비).
    # overline/overrightarrow 등 LaTeX 명령은 영문자 연속이라 매치 안 됨.
    s = re.sub(r"(?<![A-Za-z\\])over(?![A-Za-z])", " / ", s)

    # 20) 남은 bar, root
    s = re.sub(
        r"\bbar\s*([A-Za-z]\w*)",
        lambda m: r"\overline{" + m.group(1) + r"}",
        s,
    )
    s = re.sub(
        r"\broot\s*(-?[A-Za-z0-9]+)",
        lambda m: r"\sqrt{" + m.group(1) + r"}",
        s,
    )
    s = re.sub(r"\broot\b", r"\\sqrt", s)

    # 21) 불필요한 다중 공백 정리
    s = re.sub(r"  +", " ", s)

    # 21-b) \frac → \dfrac — inline $...$ 안에서도 분수를 크게 (displaystyle) 표시.
    #       교재·시험지 가독성을 위해 DB 전역에 적용.
    s = re.sub(r"\\frac(?=\{)", r"\\dfrac", s)

    # 21-c) backslash 빠진 LaTeX 명령 복원
    #       `overline{...}`, `mathrm{...}`, `sqrt{...}` 같이 `{` 직전인데
    #       앞에 `\` 없는 경우 자동으로 붙임 (KaTeX가 raw 텍스트로 렌더하는 것 방지).
    _BARE_CMDS = ("overline", "underline", "mathrm", "mathbf", "mathit",
                  "mathbb", "overrightarrow", "overleftarrow",
                  "hat", "vec", "tilde", "boxed", "sqrt", "dfrac",
                  "tfrac", "cfrac")
    for cmd in _BARE_CMDS:
        s = re.sub(rf"(?<![A-Za-z\\]){cmd}(?=\{{)", rf"\\{cmd}", s)

    # 22) cases body의 행 구분자 방어적 복구
    #     일부 HWP 원본에서 행구분이 `\\`로 쓰였지만 전처리 중 `\ `(backslash+공백)로
    #     축소돼 cases 변환기의 split을 통과할 수 있음. body 안에서만 `\ ` → `\\\\`.
    def _fix_cases_body(m):
        body = m.group(1)
        body = re.sub(r"(?<!\\)\\ ", r" \\\\ ", body)
        return r"\begin{cases}" + body + r"\end{cases}"
    s = re.sub(
        r"\\begin\{cases\}(.*?)\\end\{cases\}",
        _fix_cases_body, s, flags=re.DOTALL
    )

    return s.strip()


def _postprocess_latex(s: str) -> str:
    """변환된 LaTeX 문자열의 잔여 HWP 키워드를 정리한다."""
    s = s.replace(r"\(", "(").replace(r"\)", ")")
    # `\{`, `\}` 이스케이프는 `\left\{` / `\right\}` delimiter의 일부일 때만 유지.
    # (blanket replace로 벗기면 `\left\{` → `\left{`가 돼 KaTeX에서 delimiter 오류.)
    s = re.sub(r"(?<!\\left)\\\{", "{", s)
    s = re.sub(r"(?<!\\right)\\\}", "}", s)

    # tri angle → \triangle
    s = re.sub(r"\btri\s+angle\b", lambda m: r"\triangle", s)
    s = re.sub(r"\bTRI\s+ANGLE\b", lambda m: r"\triangle", s)
    s = re.sub(r"\btri\s*\\angle", lambda m: r"\triangle", s)

    # 소문자 right/left 잔여
    s = re.sub(r"(?<![A-Za-z\\])right(?=\s*[\)\]\|\}])", "", s)
    s = re.sub(r"(?<![A-Za-z\\])left(?=\s*[\(\[\|\{])", "", s)

    # 긴 키워드 우선 변환
    for kw, latex in (
        ("TRIANGLE", r"\triangle "), ("triangle", r"\triangle "),
        ("CDOTS", r"\cdots "), ("cdots", r"\cdots "),
        ("LDOTS", r"\ldots "), ("ldots", r"\ldots "),
    ):
        s = re.sub(rf"(?<![A-Za-z\\]){kw}", lambda m, r=latex: r, s)

    # 결합 키워드 분리
    for kw in ("ANGLE", "TIMES", "CDOT", "RIGHT", "LEFT", "BAR", "RM", "DEG",
               "angle", "times", "cdot", "perp", "infty", "circ"):
        s = re.sub(rf"(?<=[A-Za-z0-9])(?<!\\){kw}", r" " + kw, s)
        s = re.sub(rf"(?<!\\){kw}(?=[A-Za-z0-9])", kw + r" ", s)

    # it 잔여
    s = re.sub(r"\bit(?=[A-Za-z])", "", s)
    s = re.sub(r"\bit\s+", "", s)

    # HWP 기호 키워드 → LaTeX
    KEYWORD_MAP = {
        "ANGLE": r"\angle ", "angle": r"\angle ",
        "TIMES": r"\times ", "times": r"\times ",
        "CDOT": r"\cdot ", "cdot": r"\cdot ",
        "DEG": r"^{\circ}", "deg": r"^{\circ}",
        "circ": r"\circ ",
        "PERP": r"\perp ", "perp": r"\perp ",
        "PARALLEL": r"\parallel ", "parallel": r"\parallel ",
        "INFTY": r"\infty ", "infty": r"\infty ",
        "THEREFORE": r"\therefore ", "therefore": r"\therefore ",
        "BECAUSE": r"\because ", "because": r"\because ",
    }
    # \b 대신 영문자 경계만 검사 (한글 인접 시에도 동작)
    for kw, latex in KEYWORD_MAP.items():
        s = re.sub(rf"(?<![A-Za-z\\]){kw}(?![A-Za-z])",
                   lambda m, r=latex: r, s)

    # tri \angle 결합 회수
    s = re.sub(r"\btri\s*\\angle", lambda m: r"\triangle", s)

    # in/notin/subset/supset 잔여 — 위 KEYWORD_MAP 루프는 뒤에 알파벳이
    # 오면(?![A-Za-z]) 매칭을 포기하는데, 바로 그 "집합이름 한 글자가
    # 바로 붙는" 경우(예: "inA", "subsetA")가 실제로 가장 흔하다
    # (2026-10-12 집합의 뜻/연산 추출 중 실제 발견). 뒤가 대문자 한 글자든
    # 아니든 변환하고, 이미 "\in"처럼 변환된 뒤에 알파벳이 바로 붙어
    # "\inA"(미정의 명령)가 되는 것도 함께 막는다.
    s = re.sub(r"(?<![A-Za-z\\])notin(?=[A-Za-z]|$|[^A-Za-z])", r"\\notin ", s)
    s = re.sub(r"(?<![A-Za-z\\])nin(?=[A-Za-z]|$|[^A-Za-z])", r"\\notin ", s)
    s = re.sub(r"(?<![A-Za-z\\])NOTIN(?=[A-Za-z]|$|[^A-Za-z])", r"\\notin ", s)
    s = re.sub(r"(?<![A-Za-z\\])subset(?=[A-Za-z]|$|[^A-Za-z])", r"\\subset ", s)
    s = re.sub(r"(?<![A-Za-z\\])SUBSET(?=[A-Za-z]|$|[^A-Za-z])", r"\\subset ", s)
    s = re.sub(r"(?<![A-Za-z\\])supset(?=[A-Za-z]|$|[^A-Za-z])", r"\\supset ", s)
    s = re.sub(r"(?<![A-Za-z\\])SUPSET(?=[A-Za-z]|$|[^A-Za-z])", r"\\supset ", s)
    s = re.sub(r"(?<![A-Za-z\\])IN(?=[A-Z])", r"\\in ", s)
    s = re.sub(r"(?<![A-Za-z\\])in(?=[A-Z])", r"\\in ", s)
    # SMALLINTER/SMALLUNION 도 같은 글루 문제 — "SMALLINTERB"처럼 뒤에
    # 집합이름 알파벳이 바로 붙으면 메인 KEYWORD_MAP 바운더리 체크에서
    # 누락된다(2026-10-12 발견). NSUBSET/NSUPSET 도 방어적으로 함께 처리.
    s = re.sub(r"(?<![A-Za-z\\])SMALLINTER(?=[A-Za-z]|$|[^A-Za-z])", r"\\cap ", s)
    s = re.sub(r"(?<![A-Za-z\\])SMALLUNION(?=[A-Za-z]|$|[^A-Za-z])", r"\\cup ", s)
    # smallinter/smallunion 소문자형 + sim(부정 기호 ~) 도 같은 글루 문제 —
    # "PsmallinterQ", "simq"처럼 집합/조건 이름이 바로 붙으면 메인
    # KEYWORD_MAP 바운더리 체크(뒤에 알파벳 없어야 매칭)에서 누락된다
    # (2026-10-15 발견, 명제 교재 "두 조건 p, q" 서술에서 실제 깨짐).
    s = re.sub(r"(?<![A-Za-z\\])smallinter(?=[A-Za-z]|$|[^A-Za-z])", r"\\cap ", s)
    s = re.sub(r"(?<![A-Za-z\\])smallunion(?=[A-Za-z]|$|[^A-Za-z])", r"\\cup ", s)
    s = re.sub(r"(?<![A-Za-z\\])sim(?=[A-Za-z]|$|[^A-Za-z])", r"\\sim ", s)
    s = re.sub(r"(?<![A-Za-z\\])SIM(?=[A-Za-z]|$|[^A-Za-z])", r"\\sim ", s)
    s = re.sub(r"(?<![A-Za-z\\])NSUBSET(?=[A-Za-z]|$|[^A-Za-z])", r"\\not\\subset ", s)
    s = re.sub(r"(?<![A-Za-z\\])NSUPSET(?=[A-Za-z]|$|[^A-Za-z])", r"\\not\\supset ", s)
    # nsubset/nsupset 소문자형도 같은 글루 문제 ("nsubsetA" — KERNEL POINT
    # 집합의 뜻 해설에서 실제 발견, 2026-10-12). NSUBSET만 방어하고 소문자를
    # 빠뜨렸던 누락을 보완.
    s = re.sub(r"(?<![A-Za-z\\])nsubset(?=[A-Za-z]|$|[^A-Za-z])", r"\\not\\subset ", s)
    s = re.sub(r"(?<![A-Za-z\\])nsupset(?=[A-Za-z]|$|[^A-Za-z])", r"\\not\\supset ", s)
    # 이미 "\in"/"\subset" 등으로 변환된 뒤에도 알파벳이 바로 붙어 있으면
    # ("\inA") LaTeX이 하나의 미정의 명령으로 읽는다 — 공백으로 분리.
    s = re.sub(r"\\(in(?!fty|t)|notin|subset|supset)(?=[A-Za-z])", r"\\\1 ", s)

    # over 잔여 — LaTeX 명령(\alpha)을 포함한 OPERAND
    NESTED = r"\{(?:[^{}]|\{[^{}]*\})*\}"
    SQRT_TOK = r"\\?sqrt\{[^{}]*\}"
    OPERAND = rf"(?:{SQRT_TOK}|{NESTED}|\\[A-Za-z]+|[A-Za-z0-9]+)"
    def _final_over_repl2(m):
        g1 = m.group(1)
        if g1.startswith("{") and _OWNED_BRACE_PRECEDING.search(s[:m.start(1)]):
            return m.group(0)
        return r"\frac{" + _strip_outer_braces(g1) + r"}{" + _strip_outer_braces(m.group(2)) + r"}"

    s = re.sub(
        rf"({OPERAND})\s*over\s*({OPERAND})",
        _final_over_repl2,
        s,
    )
    # 최종 방어선: 남은 단독 over 키워드(양옆이 영문자 아님)는 '/'로 변환
    # (중괄호 짝 불균형·다토큰 분모 등 원본이 비정상인 케이스 대비).
    # overline/overrightarrow 등 LaTeX 명령은 영문자 연속이라 매치 안 됨.
    s = re.sub(r"(?<![A-Za-z\\])over(?![A-Za-z])", " / ", s)

    # bar/root 잔여
    s = re.sub(
        r"(?i)\bbar(?:\s+|(?=[A-Za-z]))([A-Za-z]\w*)",
        lambda m: r"\overline{" + m.group(1) + "}",
        s,
    )
    # {bar} 고립 케이스: over 분수 파싱이 분모를 잘못 쪼갠 잔재를 복구.
    #   `\frac{1}{bar} z`  →  `\frac{1}{\overline{z}}`
    s = re.sub(
        r"\{bar\}\s*([A-Za-z0-9]+)",
        lambda m: r"{\overline{" + m.group(1) + "}}",
        s,
    )
    # {bar} + LaTeX 명령 (예: `{bar} \alpha^2` → `{\overline{\alpha^2}}`)
    s = re.sub(
        r"\{bar\}\s*(\\[A-Za-z]+(?:\^[A-Za-z0-9]+|\{[^{}]*\})?)",
        lambda m: r"{\overline{" + m.group(1) + "}}",
        s,
    )
    # frac 두번째 분모가 {bar}{X} 분할된 케이스: `\frac{A}{bar}{B}` → `\frac{A}{\overline{B}}`
    s = re.sub(
        r"\}\{bar\}\{([^{}]+)\}",
        lambda m: r"}{\overline{" + m.group(1) + "}}",
        s,
    )
    # {sqrt} 고립 케이스: `{bar}`와 동일 원인 (over 분수 분모 쪼갬).
    #   `\frac{8}{sqrt} { -2}`  →  `\frac{8}{\sqrt{-2}}`
    # 공백+숫자/단어 형태도 처리: `{sqrt} 2` → `{\sqrt{2}}`
    s = re.sub(
        r"\{sqrt\}\s*\{\s*([^{}]+?)\s*\}",
        lambda m: r"{\sqrt{" + m.group(1).strip() + "}}",
        s,
    )
    s = re.sub(
        r"\{sqrt\}\s+(-?[A-Za-z0-9]+)",
        lambda m: r"{\sqrt{" + m.group(1) + "}}",
        s,
    )
    # {sqrt} + LaTeX 명령 (`{sqrt} \alpha` → `{\sqrt{\alpha}}`)
    s = re.sub(
        r"\{sqrt\}\s*(\\[A-Za-z]+(?:\^[A-Za-z0-9]+|\{[^{}]*\})?)",
        lambda m: r"{\sqrt{" + m.group(1) + "}}",
        s,
    )
    # {box} 고립 → {\boxed{...}} (1단계 중첩 브레이스 허용)
    s = re.sub(
        r"(?<!\\)\bbox\s*\{((?:[^{}]|\{[^{}]*\})*)\}",
        lambda m: r"\boxed{" + m.group(1).strip() + "}",
        s,
    )
    # bar 뒤 숫자 접합 (postprocess 잔여분)
    s = re.sub(
        r"(?<![A-Za-z\\])bar(?=[0-9])([0-9A-Za-z]+)",
        lambda m: r"\overline{" + m.group(1) + "}",
        s,
    )
    s = re.sub(
        r"(?<![A-Za-z])root\s*(-?[A-Za-z0-9]+)",
        lambda m: r"\sqrt{" + m.group(1) + "}",
        s,
    )
    s = re.sub(r"(?<![A-Za-z])root\b", r"\\sqrt", s)

    # times 결합
    s = re.sub(r"(?i)\btimes(?=[A-Za-z])", r"\\times ", s)

    # rm 잔여 — HWP는 roman(직립)을 `rm` 접두사로 표기. LaTeX에선 기본 italic이므로
    # 대부분 삭제가 안전. `_`/`{`/숫자 앞, 영문자 뒤 모두 커버.
    # 대문자 RM 먼저 (i 플래그 있지만 명시적)
    s = re.sub(r"(?<![A-Za-z\\])RM(?=[A-Za-z_\{])", "", s)
    s = re.sub(r"(?<![A-Za-z\\])RM\s+(?=[A-Za-z\\])", "", s)
    s = re.sub(r"(?i)(?<![A-Za-z\\])rm(?=[A-Za-z_\{])", "", s)
    s = re.sub(r"(?i)(?<![A-Za-z\\])rm\s+(?=\\)", "", s)
    s = re.sub(r"(?i)(?<![A-Za-z\\])rm\b\s*", "", s)
    # it 접두사도 동일 (italic은 LaTeX 기본이라 삭제)
    s = re.sub(r"(?<![A-Za-z\\])it(?=[A-Za-z_\{])", "", s)
    s = re.sub(r"(?<![A-Za-z\\])it\s+(?=\\)", "", s)

    # RIGHT/LEFT 잔여 — 이미 \left/\right로 변환된 LaTeX 명령은 보존
    s = re.sub(r"(?i)(?<!\\)RIGHT\s*\|", r"\\right|", s)
    s = re.sub(r"(?i)(?<!\\)LEFT\s*\|", r"\\left|", s)
    s = re.sub(r"(?i)(?<!\\)\bRIGHT\b", "", s)
    s = re.sub(r"(?i)(?<!\\)\bLEFT\b", "", s)

    # 비교 연산자 (단, 영숫자/닫는괄호 바로 뒤의 "!="는 "계승(!)+등호"이므로 보존 — "5!=10"을
    # "5≠10"으로 잘못 바꾸면 안 됨. 공백 등 뒤에 "!"가 홀로 오는 경우만 진짜 부등호로 간주)
    s = re.sub(r"(?<![A-Za-z0-9_\)\]\}])!=", r"\\neq ", s)

    # 알 수 없는 백슬래시 명령 정리
    def _strip_unknown(m):
        name = m.group(1)
        return m.group(0) if name in _LATEX_KEEP else name
    s = re.sub(r"\\([A-Za-z]+)", _strip_unknown, s)

    # 중첩 백슬래시 정리
    s = re.sub(r"\\{2,}(?=[A-Za-z])", r"\\", s)

    return s


# ── 파일명 메타데이터 파싱 ────────────────────────────────────
def parse_filename_metadata(filename: str) -> dict:
    """파일명에서 메타데이터를 추출한다.

    macOS APFS 는 한글 파일명을 NFD 로 보존하므로 zip 항목명을 그대로
    파싱하면 NFD 문자열이 region/school 등에 들어가 NFC/NFD 동일 글자가
    DB 에 별개 키로 저장되는 버그가 발생. 메타데이터를 추출하기 전에 NFC
    로 정규화한다.
    """
    import unicodedata
    filename = unicodedata.normalize("NFC", filename)
    meta = {}
    brackets = re.findall(r"\[([^\]]+)\]", filename)
    # 학교급(`고`/`중`/`초`) bracket 을 anchor 로 잡는다.
    # Why: 일부 파일은 `[재배포]`, `[복사본]` 등 prefix bracket 이 앞에 붙어
    # `brackets[0]==school_level` 가정이 깨지면 school/region/year 가 한 칸씩
    # 밀려 저장됨 (예: school 에 `2-2-a` 가 들어가는 사고).
    anchor = -1
    for i, b in enumerate(brackets):
        if b in ("고", "중", "초"):
            anchor = i
            break
    if anchor >= 0 and len(brackets) >= anchor + 6:
        meta["school_level"] = brackets[anchor]
        meta["year"] = brackets[anchor + 1]
        grade_parts = brackets[anchor + 2].split("-")
        if len(grade_parts) >= 3:
            meta["grade"] = grade_parts[0]
            meta["semester"] = grade_parts[1]
            meta["exam_type"] = grade_parts[2]
        meta["region"] = brackets[anchor + 3]
        meta["school"] = brackets[anchor + 4]
        meta["subject"] = brackets[anchor + 5]
        for b in brackets[anchor + 6:]:
            if re.search(r"[가-힣].*[-~].*[가-힣]", b):
                meta["chapter_range"] = b
                break
    return meta


# ── XML 파싱: ContentItem ─────────────────────────────────────
class ContentItem:
    """단락 내 하나의 콘텐츠 요소."""
    __slots__ = ("kind", "text", "image_ref", "hwp_eq", "latex")

    def __init__(self, kind, text="", image_ref="", hwp_eq="", latex=""):
        self.kind = kind
        self.text = text
        self.image_ref = image_ref
        self.hwp_eq = hwp_eq
        self.latex = latex

    def __repr__(self):
        if self.kind == "text":
            return f'T:"{self.text[:40]}"'
        if self.kind == "equation":
            return f'EQ:"{self.latex[:40]}"'
        return f'IMG:{self.image_ref}'


def _is_watermark_equation(eq_elem) -> bool:
    """워터마크/로고 수식인지 판별한다."""
    color = eq_elem.attrib.get("textColor", "")
    if color == "#FFFFFF":
        return True
    script_el = eq_elem.find(NS_PAR + "script")
    if script_el is not None and script_el.text:
        raw = script_el.text.strip()
        if "N.G.D" in raw or "무단" in raw or "공동 작업" in raw or "공동 저작" in raw:
            return True
    return False


def _is_watermark_pic(pic_elem) -> bool:
    """워터마크/로고 이미지 판별.

    과거: treatAsChar="0" (문단 옆에 떠있는 그림) 를 워터마크로 판정 → HWP 편집기
    기본 삽입 방식이 이 형태여서 문제 본문 그림도 대량 필터되는 문제 있었음.
    개선: masterpage 참조 이미지 목록 (호출부에서 watermark_images 로 전달) 로만 필터.
    반복 참조 이미지(대표문제·다른풀이 배지 등)는 빌드 단계에서 배지 필터로 제거.
    """
    return False


def _process_equation(eq_elem, items):
    """수식 요소를 처리하여 items에 추가한다."""
    if _is_watermark_equation(eq_elem):
        return
    script_el = eq_elem.find(NS_PAR + "script")
    if script_el is None or not script_el.text:
        return
    raw = script_el.text
    # HWP 수식 개정 이력 래퍼 제거 (최우선)
    raw = _strip_hwp_revision_history(raw)
    raw = re.split(r"\n\s*\n", raw)[0].strip()
    clean = re.sub(r"\s+", "", raw)
    if not clean or re.fullmatch(r"To\d+", clean):
        return
    latex = hwp_eq_to_latex(raw)
    items.append(ContentItem("equation", hwp_eq=raw, latex=latex))


def _process_pic(pic_elem, items):
    """이미지 요소를 처리하여 items에 추가한다."""
    if _is_watermark_pic(pic_elem):
        return
    img_el = pic_elem.find(".//" + NS_CORE + "img")
    if img_el is not None:
        ref = img_el.attrib.get("binaryItemIDRef", "")
        if ref:
            items.append(ContentItem("image", image_ref=ref))


def _process_tbl(tbl_elem, items):
    """테이블 요소를 <tr>/<tc> 구조를 보존해 직렬화한다.
    - 다열 표(조립제법/행렬)는 Markdown 파이프 테이블로 변환해 UI에서 격자
      렌더링 + 셀 내 KaTeX 수식 정상 동작을 동시에 보장한다.
    - 1열 표(조건박스/보기박스)는 기존처럼 줄바꿈으로 나열.
    - <<BOX_START>>/<<BOX_END>> 마커로 감싸 UI에서 테두리 표시.
    """
    items.append(ContentItem("text", text="\n<<BOX_START>>\n"))
    rows = tbl_elem.findall(NS_PAR + "tr")
    if not rows:
        # 비정상 구조 방어: tr이 없으면 평탄화 처리
        for tc in tbl_elem.iter(NS_PAR + "tc"):
            for p in tc.findall(NS_PAR + "subList/" + NS_PAR + "p"):
                for run in p.findall(NS_PAR + "run"):
                    _process_run_no_endnote(run, items)
                items.append(ContentItem("text", text="\n"))
        items.append(ContentItem("text", text="<<BOX_END>>\n"))
        return

    # 각 셀 콘텐츠를 미리 문자열로 직렬화
    table_rows = []
    max_cols = 0
    for tr in rows:
        cells = tr.findall(NS_PAR + "tc")
        row_cells = []
        for tc in cells:
            cell_paras = tc.findall(NS_PAR + "subList/" + NS_PAR + "p")
            # 셀 내 각 <p>를 개별 직렬화한 뒤 <br>로 이어 붙인다.
            # (한 셀에 ㄱ./ㄴ./ㄷ. 같은 여러 항목이 별도 p로 들어올 때
            # MD 테이블 셀 내에서 시각적 줄바꿈을 보존하기 위함.)
            para_strs = []
            for pe in cell_paras:
                para_items = []
                for run in pe.findall(NS_PAR + "run"):
                    _process_run_no_endnote(run, para_items)
                s = serialize_items(para_items).strip()
                if s:
                    para_strs.append(s)
            cell_str = "<br>".join(para_strs) if para_strs else ""
            # 테이블 셀 안전 변환: 잔여 개행 → 공백.
            # `|` 이스케이프는 다열 파이프 테이블로 출력할 때만 한다(아래).
            # 여기서 미리 하면 1열 박스(보기)의 절댓값 `\left| x \right|`가
            # `\left\| x \right\|`(이중선 ‖)로 바뀐다 (2026-12-07 발견).
            cell_str = cell_str.replace("\n", " ")
            row_cells.append(cell_str)
        table_rows.append(row_cells)
        if len(row_cells) > max_cols:
            max_cols = len(row_cells)

    # 선지용 이미지 표 감지:
    #   셀들이 ①②③④⑤ 라벨과 이미지/그래프만 담고 있는 경우 파이프 테이블
    #   대신 inline 선지 나열로 출력. 안 그러면 ①등이 choice 추출기에 의해
    #   파이프 문법까지 선지 텍스트로 흡수됨.
    _all_cells = [c.strip() for row in table_rows for c in row if c.strip()]
    _circ_chars = set("①②③④⑤⑥⑦⑧⑨")
    # 셀 타입 분류
    _cell_is_circle = lambda c: c in _circ_chars
    _cell_is_img = lambda c: bool(
        re.match(r"^(?:&lt;&lt;IMG:[^>]+&gt;&gt;|<<IMG:[^>]+>>)$", c)
    )
    _cell_is_combined = lambda c: bool(re.match(
        r"^[①②③④⑤⑥⑦⑧⑨]\s*(?:<br>)?\s*(?:&lt;&lt;IMG:[^>]+&gt;&gt;|<<IMG:[^>]+>>)$",
        c
    ))
    # 모든 셀이 "원문자 라벨 | 이미지 | 조합" 중 하나, 그리고 원문자가 최소 3개
    n_circles = sum(
        1 for c in _all_cells
        if _cell_is_circle(c) or _cell_is_combined(c)
    )
    _is_choice_grid = (
        bool(_all_cells)
        and n_circles >= 3
        and all(
            _cell_is_circle(c) or _cell_is_img(c) or _cell_is_combined(c)
            for c in _all_cells
        )
    )

    if _is_choice_grid:
        # BOX_START 되돌리기 — 선지 grid는 박스로 감싸지 않음
        if items and items[-1].kind == "text" and items[-1].text.strip() == "<<BOX_START>>":
            items.pop()
        # 원문자 + 인접 이미지 셀을 한 짝으로 묶어 출력
        parts = []
        i = 0
        while i < len(_all_cells):
            c = _all_cells[i]
            if _cell_is_combined(c):
                parts.append(c)
                i += 1
            elif _cell_is_circle(c):
                # 다음 셀이 이미지면 같이 묶음
                if i + 1 < len(_all_cells) and _cell_is_img(_all_cells[i + 1]):
                    parts.append(f"{c} {_all_cells[i + 1]}")
                    i += 2
                else:
                    parts.append(c)
                    i += 1
            else:
                # 고아 이미지 — 이전 원문자에 합치기
                if parts and not parts[-1].endswith(">>"):
                    parts[-1] = f"{parts[-1]} {c}"
                else:
                    parts.append(c)
                i += 1
        items.append(ContentItem("text", text="\n" + "  ".join(parts) + "\n"))
        return

    # 테두리 프레임 감지: <보기>·<조건> 같은 박스는 HWP에서
    #   [빈 셀] [내용] [빈 셀]
    #   [빈 셀] [빈 셀] [빈 셀]
    # 식으로 주변을 빈 셀로 감싸 만듦. 내용 셀이 1개 컬럼에만 있으면
    # 테두리로 판단, 중앙 콘텐츠만 추출해 깔끔한 BOX로 렌더.
    _content_cells = [
        (r, c, cell) for r, row in enumerate(table_rows)
        for c, cell in enumerate(row) if cell.strip()
    ]
    # 완전히 빈 테이블 — BOX도 출력하지 말고 이미 넣은 BOX_START도 제거
    if not _content_cells:
        if items and items[-1].kind == "text" and items[-1].text.strip() == "<<BOX_START>>":
            items.pop()
        return

    if max_cols >= 2:
        cols_used = {c[1] for c in _content_cells}
        if len(cols_used) == 1:
            # 테두리 프레임 — 중앙 콘텐츠만 세로로 나열
            for _, _, cell in _content_cells:
                # <br> → 줄바꿈 복원 (셀 내부는 <br>로 연결돼있음)
                content = cell.replace("<br>", "\n")
                items.append(ContentItem("text", text=content + "\n"))
            items.append(ContentItem("text", text="<<BOX_END>>\n"))
            return

    if max_cols <= 1:
        # 1열 — 기존처럼 줄 단위 나열 (조건박스/보기박스)
        for row in table_rows:
            for cell in row:
                items.append(ContentItem("text", text=(cell or "") + "\n"))
    else:
        # 다열 — Markdown 파이프 테이블로 출력 (첫 행은 빈 헤더)
        header = "|" + "|".join(["   "] * max_cols) + "|"
        sep = "|" + "|".join(["---"] * max_cols) + "|"
        items.append(ContentItem("text", text=header + "\n"))
        items.append(ContentItem("text", text=sep + "\n"))
        for row in table_rows:
            padded = list(row) + [""] * (max_cols - len(row))
            # 빈 셀은 공백 하나로 채워 렌더링 유지
            padded = [c.replace("|", r"\|") if c else " " for c in padded]
            items.append(ContentItem("text", text="| " + " | ".join(padded) + " |\n"))

    items.append(ContentItem("text", text="<<BOX_END>>\n"))


def _process_run_no_endnote(run_elem, items):
    """<run> 요소를 처리하되, endNote는 건너뛴다."""
    for child in run_elem:
        tag = child.tag.split("}")[-1]

        if tag == "t":
            # <hp:t>는 내부에 <hp:tab> 등 자식을 포함할 수 있고, 탭 뒤 텍스트는
            # 자식의 .tail에 저장된다. .text만 읽으면 `① ㄱ<tab>② ㄴ<tab>③ ㄷ`
            # 같은 한 줄 압축 선지에서 ②③가 손실된다.
            parts = []
            if child.text:
                parts.append(child.text)
            for sub in child:
                if sub.tag.split("}")[-1] == "tab":
                    parts.append("\t")
                if sub.tail:
                    parts.append(sub.tail)
            merged = "".join(parts)
            if merged:
                items.append(ContentItem("text", text=merged))

        elif tag == "equation":
            _process_equation(child, items)

        elif tag == "pic":
            _process_pic(child, items)

        elif tag == "rect":
            # rect = HWP의 조건 박스 (예: (가)(나)(다)). <<BOX_START>>/<<BOX_END>>
            # 마커로 감싸 Streamlit·PDF 양쪽이 박스 UI로 렌더하도록 한다.
            #
            # 단, rect 안에 tbl 이 들어있는 경우(조립제법·행렬 등 표를 둘러싼
            # 사각 테두리)는 외곽 BOX 를 따로 발행하지 않는다. tbl 자체가
            # <<BOX_START>>/<<BOX_END>> 를 발행하므로 외곽까지 추가하면 BOX 가
            # 중첩되고, 동시에 drawText 의 subList 를 iter() 로 재귀 순회하면
            # 표 셀 내부 subList 까지 다시 끌려 들어와 셀 값이 본문에 그대로
            # 덤프되는 'shadow text' 가 발생한다.
            inner_tbl = next(iter(child.iter(NS_PAR + "tbl")), None)
            if inner_tbl is not None:
                _process_tbl(inner_tbl, items)
                continue
            items.append(ContentItem("text", text="\n<<BOX_START>>\n"))
            for dt in child.iter(NS_PAR + "drawText"):
                # iter → findall: drawText 의 직속 subList 만 (셀 subList 차단)
                for sl in dt.findall(NS_PAR + "subList"):
                    for p in sl.findall(NS_PAR + "p"):
                        for run in p.findall(NS_PAR + "run"):
                            _process_run_no_endnote(run, items)
                        # (가)/(나)/(다) 줄이 한 줄로 붙지 않도록 각 p 끝에 줄바꿈.
                        items.append(ContentItem("text", text="\n"))
            items.append(ContentItem("text", text="<<BOX_END>>\n"))

        elif tag == "tbl":
            _process_tbl(child, items)

        elif tag == "ctrl":
            for sub in child:
                stag = sub.tag.split("}")[-1]
                if stag == "endNote":
                    continue  # endNote는 별도 처리
                elif stag == "pic":
                    _process_pic(sub, items)
                elif stag == "equation":
                    _process_equation(sub, items)
                elif stag == "tbl":
                    _process_tbl(sub, items)


def _process_endnote(endnote_elem, answer_items, solution_items):
    """endNote 내부를 처리: 첫 번째 p → 정답, 나머지 → 해설."""
    # subList 직속 <p>만 가져옴 (테이블 셀 내부 <p> 중복 순회 방지)
    inner_ps = list(endnote_elem.findall(NS_PAR + "subList/" + NS_PAR + "p"))
    for idx, p in enumerate(inner_ps):
        target = answer_items if idx == 0 else solution_items
        for run in p.findall(NS_PAR + "run"):
            _process_run_no_endnote(run, target)
        target.append(ContentItem("text", text="\n"))


# ── 콘텐츠 직렬화 ────────────────────────────────────────────
# 집합기호 안에 한글이 들어가는 조건제시법은 NGD 규칙상 수식 – 한글 – 수식으로
# 쪼개 입력한다: `A=LEFT{x``|``x` + `는 소수` + `RIGHT}`.
# 수식별 변환 결과는 `$A=\left\{x|x\right\}$는 소수$\left. \right\}$` 로 괄호가 어긋나므로
# 하나의 수식으로 합친다 (2026-12-07).
_SPLIT_SET = re.compile(
    r"\$([^$]*?)\\right\\\}\$"                          # 앞 수식 (자동 보정된 닫힘 제거)
    r"((?:[^$\n①②③④⑤]|\$[^$\n]*\$){0,120}?)"             # 사이 한글/수식
    r"\$\\left\. \\right\\\}([^$]*)\$"                  # 뒤 수식 (RIGHT} 단독)
)


def _merge_split_set_equations(text: str) -> str:
    def _join(m):
        mid = m.group(2).replace("$", "")
        return f"${m.group(1)}{mid}\\right\\}}{m.group(3)}$"
    prev = None
    while prev != text:
        prev = text
        text = _SPLIT_SET.sub(_join, text)
    return text


def serialize_items(items: list) -> str:
    """ContentItem 리스트를 문자열로 합친다."""
    parts = []
    last_was_eq = False
    for item in items:
        if item.kind == "text":
            parts.append(item.text)
            if item.text.strip():
                last_was_eq = False
        elif item.kind == "equation":
            # 빈 수식은 skip — `$$` 연쇄가 후속 $...$ 파싱을 망가뜨림
            if not item.latex or not item.latex.strip():
                continue
            rendered = f"${item.latex}$"
            if last_was_eq:
                parts.append(" ")
            parts.append(rendered)
            last_was_eq = True
        elif item.kind == "image":
            parts.append(f"<<IMG:{item.image_ref}>>")
            last_was_eq = False
    return _merge_split_set_equations("".join(parts))


_BOX_REGION = re.compile(r"<<BOX_START>>.*?<<BOX_END>>", re.S)
# CommonMark 스펙상 "빈 줄 바로 뒤 + 탭 또는 4칸 이상 공백"으로 시작하는
# 줄만 진짜 코드블록으로 오인된다(빈 줄 없이 이어지는 줄은 lazy continuation
# 이라 안전, 1~3칸 공백도 안전 — 2026-09-17 실제 remark 파이프라인으로 검증).
# 그 좁은 조건만 잡아야 한다 — 처음에 `^[ \t]+`(줄 시작 공백 아무거나)로
# 짰다가 흔한 한 칸 들여쓰기까지 전부 걸려 DB 절반 이상이 바뀌는 사고가
# 났었다(2026-09-17, /근본 검수 전 dry-run에서 발견).
_LEADING_LINE_WS = re.compile(r"(?<=\n\n)(?:\t|[ ]{4,})[ \t]*(?=\S)")


def _strip_leading_line_ws(text: str) -> str:
    """빈 줄 뒤 탭/4칸+ 공백 들여쓰기 제거 (BOX 밖 본문만).

    HWP의 <hp:tab>이 줄바꿈 직후에 오면 그 줄이 tab/4-space 들여쓰기로
    시작하는데, 바로 앞줄이 빈 줄이면 markdown이 이를 코드블록으로 오인해
    수식이 렌더링되지 않고 원본 텍스트가 그대로 노출된다(2026-09-17 발견).
    BOX(조건틀 등) 안은 줄 정렬에 탭이 쓰이므로 건드리지 않는다.
    """
    if not text or "<<BOX_START>>" not in text:
        return _LEADING_LINE_WS.sub("", text) if text else text
    parts = re.split(r"(<<BOX_START>>.*?<<BOX_END>>)", text, flags=re.S)
    for i, part in enumerate(parts):
        if not part.startswith("<<BOX_START>>"):
            parts[i] = _LEADING_LINE_WS.sub("", part)
    return "".join(parts)


def sanitize_outside_math(text: str) -> str:
    """수식($...$) 바깥은 백슬래시 정리, 안쪽은 LaTeX 잔여 정리."""
    parts = re.split(r"(\$[^$]*\$)", text)
    for i, p in enumerate(parts):
        if i % 2 == 0:
            parts[i] = _sanitize_text_node(p)
        else:
            inner = p[1:-1]
            inner = _postprocess_latex(inner)
            # \{, \} (delimiter 이스케이프)는 brace 카운트에서 제외
            counted = re.sub(r"\\[\{\}]", "", inner)
            open_b = counted.count("{")
            close_b = counted.count("}")
            if open_b > close_b:
                inner = inner + ("}" * (open_b - close_b))
            elif close_b > open_b:
                extra = close_b - open_b
                # \} 가 아닌 일반 } 중 문자열 끝 쪽부터 제거
                for _ in range(extra):
                    inner = re.sub(r"(?<!\\)\}(?=[^{}]*$)", "", inner, count=1)
            # 축소된 결과가 비거나 공백만 남으면 `$$` 연쇄 방지 위해 전체 삭제
            if not inner.strip():
                parts[i] = ""
            else:
                parts[i] = "$" + inner + "$"
    return "".join(parts)


def _sanitize_text_node(text: str) -> str:
    """본문 텍스트의 HWP 잔여 키워드를 정리한다."""
    def fix(m):
        name = m.group(1)
        if name in _LATEX_KEEP:
            return m.group(0)
        return name
    text = re.sub(r"\\([A-Za-z]+)", fix, text)
    text = re.sub(r"(RIGHT|LEFT)\s*[\)\]\|\}]?", "", text)
    text = re.sub(r"\b(RM|BAR|ANGLE|DEG)\b", "", text)
    text = text.replace(r"\(", "(").replace(r"\)", ")")
    text = text.replace(r"\{", "{").replace(r"\}", "}")
    return text


# ── 문항 구조화: XML 구조 기반 (v2 핵심) ─────────────────────

# 원 번호 → 숫자.  HWPX 편집자마다 서로 다른 유니코드 원문자를 씀:
#  U+2460 ①②③④⑤       (Enclosed Alphanumerics)   ─ 표준
#  U+2776 ❶❷❸❹❺       (Dingbat Negative Circled)
#  U+2780 ➀➁➂➃➄       (Dingbat Circled Sans-Serif)  ← 이번 HWPX 에서 사용
#  U+278A ➊➋➌➍➎       (Dingbat Negative Circled Sans-Serif)
CIRCLE_NUM = {
    "①": 1, "②": 2, "③": 3, "④": 4, "⑤": 5,
    "❶": 1, "❷": 2, "❸": 3, "❹": 4, "❺": 5,
    "➀": 1, "➁": 2, "➂": 3, "➃": 4, "➄": 5,
    "➊": 1, "➋": 2, "➌": 3, "➍": 4, "➎": 5,
}
CIRCLES = list(CIRCLE_NUM.keys())

# 중단원명 정규화
CHAPTER_NORMALIZE = {
    # 경우의 수
    "경우의 상": "경우의 수",
    "경우의수": "경우의 수",
    # 고차방정식
    "고차 방정식": "고차방정식",
    "고차방장석": "고차방정식",
    "고차방장식": "고차방정식",
    "삼차방정식": "고차방정식",
    # 항등식과 나머지정리
    "나머지 정리 (시험 범위 외)": "항등식과 나머지정리",
    "나머지 정리와 인수분해": "항등식과 나머지정리",
    "항등식과 나마지정리": "항등식과 나머지정리",
    "항등식과 나머니 정리": "항등식과 나머지정리",
    "항등식과 나머니정리": "항등식과 나머지정리",
    "항등식과 나머지": "항등식과 나머지정리",
    "항등식과 나머지 정리": "항등식과 나머지정리",
    "항등식과 나머지정리.": "항등식과 나머지정리",
    "나머지정리": "항등식과 나머지정리",
    "나머지 정리": "항등식과 나머지정리",
    # 이차함수
    "다항함수": "이차함수",
    "다함함수": "이차함수",
    "이차방정식과 이차함수": "이차함수",
    # 다항식의 연산
    "다항식": "다항식의 연산",
    "다항식 연산": "다항식의 연산",
    "다항식과 연산": "다항식의 연산",
    "다항식의": "다항식의 연산",
    "다항식의 계산": "다항식의 연산",
    "다항식의 계수": "다항식의 연산",
    "다항식의 곱셈": "다항식의 연산",
    "다항식의 연산\\": "다항식의 연산",
    "다항식의 전개": "다항식의 연산",
    "다항식의연산": "다항식의 연산",
    "다항식이 연산": "다항식의 연산",
    # 도형의 이동
    "도형의이동": "도형의 이동",
    "도형이 이동": "도형의 이동",
    # 등비수열
    "등비수옇": "등비수열",
    # 명제
    "명제의 증명": "명제",
    # 무리식과 무리함수
    "무리수와 무리함수": "무리식과 무리함수",
    "무리식과 무맇마수": "무리식과 무리함수",
    "무리식와 무리함수": "무리식과 무리함수",
    "무리함수": "무리식과 무리함수",
    "무식과 무리함수": "무리식과 무리함수",
    "유리함수, 무리함수": "무리식과 무리함수",
    "유리함수,무리함수": "무리식과 무리함수",
    # 복소수
    "복수수": "복소수",
    "볶소수": "복소수",
    "이복소수": "복소수",
    # 부등식
    "부": "부등식",
    "연립부등식": "부등식",
    # 조합
    "순열, 조합": "조합",
    "순열,조합": "조합",
    "순열~조합": "조합",
    "순열과 조합": "조합",
    "조함": "조합",
    # 여러가지 방정식
    "여러 가지 방정식": "여러가지 방정식",
    "여러가지방정식": "여러가지 방정식",
    # 연립방정식
    "연립": "연립방정식",
    "연립방징식": "연립방정식",
    # 원의 방정식
    "원의 반지름": "원의 방정식",
    "원의방정식": "원의 방정식",
    "원이 방정식": "원의 방정식",
    # 유리식과 유리함수
    "유리식과 무리함수": "유리식과 유리함수",
    "유리식과 유리합수": "유리식과 유리함수",
    "유리함수": "유리식과 유리함수",
    # 인수분해
    "인수분히": "인수분해",
    # 이차방정식
    "이치방정식": "이차방정식",
    # 절대부등식
    "절대 부등식": "절대부등식",
    # 평면좌표
    "점과 좌표": "평면좌표",
    "퍙면좌표": "평면좌표",
    "펑면좌표": "평면좌표",
    "폄면좌표": "평면좌표",
    "평면죄표": "평면좌표",
    "평며좌표": "평면좌표",
    "평면 좌표": "평면좌표",
    # 직선의 방정식
    "직선의  방정식": "직선의 방정식",
    "직선의방정식": "직선의 방정식",
}


def _normalize_difficulty(raw: str) -> str:
    """난이도 값을 정규화한다.

    우선순위: 킬(최상 포함) > 증/즁(오탈자→중) > 상/특(특상→상) > 중 > 하
    ㅎ 시작 오타(히/한/허) → 하.
    변형 흡수: trailing ], ) 제거, 이중마커 포함 문자열 → 가장 강한 단일값.
    """
    if not raw:
        return ""
    s = raw.strip()
    s = re.sub(r"[\]\)\s]+$", "", s).strip()
    if "최상" in s or "킬" in s:
        return "킬"
    if "증" in s or "즁" in s:
        return "중"
    if "특" in s or "상" in s:
        return "상"
    if "중" in s:
        return "중"
    # 하 / 히 / 한 / 허 (ㅎ 시작 단음절 오타)
    if s in ("하", "히", "한", "허"):
        return "하"
    if "하" in s:
        return "하"
    return s


POINTS_PATTERN = re.compile(r"\[\s*\$?([\d.]+)\$?\s*점\s*\]")


def parse_answer_value(raw: str) -> dict:
    """정답 문자열을 파싱한다."""
    raw = raw.strip()
    for circle, num in CIRCLE_NUM.items():
        if circle in raw:
            return {"answer": str(num), "answer_type": "choice"}
    m = re.search(r"\$\s*([\d/.\-]+)\s*\$", raw)
    if m:
        return {"answer": m.group(1), "answer_type": "short_answer"}
    m = re.search(r"([\d/.\-]+)", raw)
    if m:
        return {"answer": m.group(1), "answer_type": "short_answer"}
    return {"answer": raw.strip(), "answer_type": "unknown"}


def _split_compressed_values(block: str) -> list:
    """압축된 선택지 값을 분리한다.

    ① $1$$2$$3$ 처럼 $...$ 구간만 이어붙은 진짜 압축형만 분리 대상이다.
    "① 지불해야 할 금액이 더 큰 사람은 $C\\,$이다." 같은 문장형 선지는
    문장 안에 $...$가 여러 번 나와도 전체가 한 선지 텍스트이므로 분리하면
    안 된다 — $...$ 구간을 전부 제거했을 때 공백 외 잔여 텍스트(한글/문장
    부호 등)가 남으면 문장형으로 보고 통째로 반환한다.
    """
    block = block.strip()
    if not block:
        return []
    vals = re.findall(r"\$([^$]+)\$", block)
    if vals:
        residue = re.sub(r"\$[^$]+\$", "", block)
        if len(vals) == 1:
            if residue.strip() == "":
                return [f"${vals[0].strip()}$"]
            return [block]
        # 진짜 압축형("$1$$2$$3$")은 $...$ 구간이 공백 없이 바로 붙어 있다.
        # "$A=B$ $=C$"처럼 등호통수식 분리로 공백 하나만 낀 경우는 한 선지가
        # 여러 수식박스로 쪼개진 것일 뿐이므로 분리하면 뒤 조각이 통째로
        # 사라진다(2026-12-11 실제 발견) — residue가 정확히 빈 문자열(진짜
        # 맞붙음)일 때만 압축형으로 간주한다.
        if residue == "":
            return [f"${v.strip()}$" for v in vals if v.strip()]
        return [block]
    parts = [p.strip() for p in re.split(r"\$\$+|\s{2,}|\t", block) if p.strip()]
    return parts


def extract_choices(text: str) -> list:
    """선택지를 추출한다.

    BOX 내부 ⃝번호는 선지 그리드 표 (예: 5×4 (가)/(나)/(다)/사분면 매핑)
    의 행 라벨일 수 있어 ① 위치 사이의 모든 셀 텍스트가 선지로 잘못
    합쳐진다. BOX 외부 ⃝만 본다. BOX 안에만 있으면 빈 리스트 반환 — 사용자
    UI 는 BOX 표 자체를 보여주므로 별도 선지 분리는 필요 없음.
    """
    # BOX 외부 영역만 추려서 검색 대상으로 삼되, 위치 보존을 위해 BOX 부분은
    # 같은 길이의 공백으로 치환한다.
    masked_chars = []
    parts = re.split(r"(<<BOX_START>>|<<BOX_END>>)", text)
    box_depth = 0
    for part in parts:
        if part == "<<BOX_START>>":
            box_depth += 1
            masked_chars.append(" " * len(part))
        elif part == "<<BOX_END>>":
            box_depth -= 1
            masked_chars.append(" " * len(part))
        else:
            if box_depth > 0:
                masked_chars.append(" " * len(part))
            else:
                masked_chars.append(part)
    masked = "".join(masked_chars)

    found = []
    for c in CIRCLES:
        for m in re.finditer(re.escape(c), masked):
            found.append((m.start(), CIRCLE_NUM[c]))
    if not found:
        return []
    found.sort()

    choices = []
    for i, (pos, num) in enumerate(found):
        start = pos + 1
        end = found[i + 1][0] if i + 1 < len(found) else len(text)
        block = text[start:end]
        if i + 1 >= len(found):
            block = block.split("\n")[0]
        vals = _split_compressed_values(block)
        if not vals:
            continue
        next_num = found[i + 1][1] if i + 1 < len(found) else None
        for j, v in enumerate(vals):
            target = num + j
            if next_num is not None and target >= next_num:
                break
            choices.append({"number": target, "text": v})

    seen = {}
    for c in choices:
        seen.setdefault(c["number"], c)
    return [seen[k] for k in sorted(seen)]


def _extract_questions_from_xml(section_root, watermark_images, debug=False):
    """section0.xml의 최상위 <p>를 순회하여 문항 리스트를 반환한다.

    각 문항 = endNote P(정답+해설) + 이후 P들(본문, 조건박스, 그림, 선택지)
    → [중단원]/[난이도]까지 한 세트.
    """
    top_ps = list(section_root.findall(NS_PAR + "p"))

    if debug:
        print(f"[DEBUG] Total top-level <p>: {len(top_ps)}", file=sys.stderr)

    # 1단계: 각 P를 분류하고 콘텐츠 추출
    paragraphs = []  # list of dicts with role, items, etc.

    for p_idx, p_elem in enumerate(top_ps):
        # endNote 존재 여부 확인
        endnote_elem = None
        for run in p_elem.findall(NS_PAR + "run"):
            for child in run:
                tag = child.tag.split("}")[-1]
                if tag == "ctrl":
                    for sub in child:
                        if sub.tag.split("}")[-1] == "endNote":
                            endnote_elem = sub
                            break

        if endnote_elem is not None:
            # endNote가 있는 P: 정답+해설(endNote 내부) + 문제시작(외부)
            answer_items = []
            solution_items = []
            question_items = []

            _process_endnote(endnote_elem, answer_items, solution_items)

            # endNote 외부의 콘텐츠 = 문제 본문 시작
            for run in p_elem.findall(NS_PAR + "run"):
                _process_run_no_endnote(run, question_items)

            # 같은 P 안의 tbl (endNote 안이 아닌 것)
            for run in p_elem.findall(NS_PAR + "run"):
                for child in run:
                    tag = child.tag.split("}")[-1]
                    if tag == "tbl":
                        _process_tbl(child, question_items)
                    elif tag == "ctrl":
                        for sub in child:
                            stag = sub.tag.split("}")[-1]
                            if stag == "tbl":
                                _process_tbl(sub, question_items)

            paragraphs.append({
                "index": p_idx,
                "role": "endnote",
                "answer_items": answer_items,
                "solution_items": solution_items,
                "question_items": question_items,
            })
        else:
            # endNote 없는 일반 P
            items = []
            has_tbl = False
            has_pic = False

            for run in p_elem.findall(NS_PAR + "run"):
                _process_run_no_endnote(run, items)

            # 직접 자식으로 tbl/pic이 있는 경우도 처리
            for child in p_elem:
                tag = child.tag.split("}")[-1]
                if tag == "tbl":
                    has_tbl = True
                    _process_tbl(child, items)
                elif tag == "run":
                    for sub in child:
                        stag = sub.tag.split("}")[-1]
                        if stag == "tbl":
                            has_tbl = True
                        elif stag == "pic":
                            has_pic = True
                        elif stag == "ctrl":
                            for ss in sub:
                                if ss.tag.split("}")[-1] == "tbl":
                                    has_tbl = True
                                elif ss.tag.split("}")[-1] == "pic":
                                    has_pic = True

            items.append(ContentItem("text", text="\n"))

            text = serialize_items(items).strip()

            role = "body"
            if re.match(r"\[중단원\]", text):
                role = "chapter"
            elif re.match(r"\[난이도\]", text):
                role = "difficulty"
            elif re.match(r"\[문제\s*오류\]", text):
                role = "error"
            elif not text:
                role = "empty"

            paragraphs.append({
                "index": p_idx,
                "role": role,
                "items": items,
                "text": text,
                "has_tbl": has_tbl,
                "has_pic": has_pic,
            })

    # 2단계: endNote P를 기준으로 문항 블록 구성
    questions = []
    endnote_indices = [i for i, p in enumerate(paragraphs) if p["role"] == "endnote"]

    for en_pos, en_idx in enumerate(endnote_indices):
        en_para = paragraphs[en_idx]

        # 정답 파싱
        answer_text = serialize_items(en_para["answer_items"]).strip()
        # [정답] 제거
        answer_raw = re.sub(r"\[정답\]\s*", "", answer_text).strip()
        answer_info = parse_answer_value(answer_raw)

        # 해설
        solution_items = en_para["solution_items"]
        solution_text = serialize_items(solution_items).strip()

        # 문제 본문: endNote P의 외부 콘텐츠 + 이후 P들 (다음 endNote 전까지)
        question_items = list(en_para["question_items"])

        # 다음 endNote 위치 (또는 끝)
        next_en_idx = endnote_indices[en_pos + 1] if en_pos + 1 < len(endnote_indices) else len(paragraphs)

        chapter = ""
        difficulty = ""
        error_note = ""
        is_subjective = False
        subjective_num = None
        points = None

        # 이후 P들 순회
        for p_idx in range(en_idx + 1, next_en_idx):
            para = paragraphs[p_idx]
            text = para.get("text", "")

            if para["role"] == "chapter":
                if not chapter:  # 첫 번째 [중단원]만 사용 (편집메모 방지)
                    ch_match = re.search(r"\[중단원\]\s*(.+?)(?:\n|$)", text)
                    if ch_match:
                        chapter = ch_match.group(1).strip()
                        chapter = CHAPTER_NORMALIZE.get(chapter, chapter)
                continue

            if para["role"] == "difficulty":
                diff_match = re.search(r"\[난이도\]\s*(.+?)(?:\n|$)", text)
                if diff_match:
                    difficulty = _normalize_difficulty(diff_match.group(1))
                continue

            if para["role"] == "error":
                err_match = re.search(r"\[문제\s*오류\]\s*(.*?)(?:\n|$)", text)
                if err_match:
                    error_note = err_match.group(1).strip()
                continue

            if para["role"] == "empty":
                continue

            # 서답형 감지
            subj_match = re.search(r"\[서[답술]형\s*(\d+)\]", text)
            if subj_match:
                is_subjective = True
                subjective_num = int(subj_match.group(1))
            if re.search(r"서[답술]형\s*문제", text):
                is_subjective = True

            # 본문 P → 문제에 추가
            question_items.extend(para.get("items", []))

        # 문제 텍스트 직렬화
        question_text = serialize_items(question_items).strip()

        # 메타 패턴 제거
        meta_clean = re.compile(
            r"\[중단원\]\s*.+?(?:\n|$)|\[난이도\]\s*.+?(?:\n|$)"
            r"|\[문제\s*오류\].*?(?:\n|$)|\[서[답술]형\s*\d+\]\s*"
            r"|※\s*여기서\s*부터는\s*서[답술]형\s*문제입니다\.?\s*"
        )
        question_text = meta_clean.sub("", question_text).strip()

        # 인라인 워터마크 수식 제거 (본문 끝에 붙은 `$bold{\mathrm{NGD}}$` 등).
        # junk_pattern이 줄 단위로 걸러 본문 전체가 날아가는 것을 차단.
        inline_watermark = re.compile(r"\$\s*bold\s*\{\s*\\?mathrm\s*\{\s*NGD\s*\}\s*\}?\s*\}?\s*\$")
        question_text = inline_watermark.sub("", question_text)
        solution_text = inline_watermark.sub("", solution_text)

        # 오검/편집오검/벌점 채점메모 블록 제거 (본문 뒤 꼬리 주석)
        question_text = strip_review_notes(question_text)
        solution_text = strip_review_notes(solution_text)

        # 저작권/프리앰블/편집메모 필터
        junk_pattern = re.compile(
            r"콘텐츠산업|NGD|무단.*복제|제작연월일|네이버카페|공동 저작"
            r"|<편집팀|편집팀\s*오검|오검내역|파일명의\s*단원|해\d+\.\s*-\s*부호"
        )
        if junk_pattern.search(question_text):
            lines = question_text.split("\n")
            filtered = [l for l in lines if not junk_pattern.search(l)]
            question_text = "\n".join(filtered).strip()

        # 배점 추출
        pts_match = POINTS_PATTERN.search(question_text)
        if pts_match:
            points = float(pts_match.group(1))

        # 선택지 추출
        choices = extract_choices(question_text)

        # 본문에서 선택지 제거
        if choices:
            question_text = _strip_choices_from_text(question_text)

        # 이미지 참조 추출
        image_refs = re.findall(r"<<IMG:(image\d+)>>", question_text)
        # 해설에서도 이미지 참조 추출 (해설에 그림이 있을 수 있음)
        sol_image_refs = re.findall(r"<<IMG:(image\d+)>>", solution_text)

        # 워터마크 이미지 제거
        image_refs = [r for r in image_refs if r not in watermark_images]
        sol_image_refs = [r for r in sol_image_refs if r not in watermark_images]

        # 수식 외 영역 정리
        question_text = sanitize_outside_math(question_text)
        solution_text = sanitize_outside_math(solution_text)
        for c in choices:
            c["text"] = sanitize_outside_math(c["text"])

        # 줄 시작 탭/공백 제거 — 빈 줄 뒤에 오면 markdown이 코드블록으로
        # 오인해 수식이 원본 텍스트로 노출되는 사고 방지.
        question_text = _strip_leading_line_ws(question_text)
        solution_text = _strip_leading_line_ws(solution_text)
        for c in choices:
            c["text"] = _strip_leading_line_ws(c["text"])

        # 글머리 기호(⦁·●·■) 앞에 줄바꿈을 강제해 한 줄로 붙는 것을 방지.
        # 같은 <p> 안에 여러 항목을 나열한 원본의 시각 구조를 복원.
        question_text = _break_before_bullets(question_text)
        solution_text = _break_before_bullets(solution_text)

        # 빈 줄 정리
        question_text = re.sub(r"\n{3,}", "\n\n", question_text).strip()
        solution_text = re.sub(r"\n{3,}", "\n\n", solution_text).strip()

        if debug:
            print(f"  Q{len(questions)+1}: answer={answer_info['answer']}, "
                  f"chapter={chapter}, diff={difficulty}, "
                  f"imgs={image_refs}, choices={len(choices)}", file=sys.stderr)

        questions.append({
            "question_number": len(questions) + 1,
            "answer": answer_info["answer"],
            "answer_type": answer_info["answer_type"],
            "is_subjective": is_subjective,
            "subjective_number": subjective_num,
            "points": points,
            "chapter": chapter,
            "difficulty": difficulty,
            "question_text": question_text,
            "solution_text": solution_text,
            "choices": choices,
            "image_refs": image_refs + sol_image_refs,
            "has_image": len(image_refs) > 0,
            "error_note": error_note,
        })

    return questions


def _strip_choices_from_text(text: str) -> str:
    """문제본문에서 선택지 부분(첫 ⃝번호 이후)을 제거한다.

    단, BOX(<<BOX_START>>..<<BOX_END>>) 내부의 ①②③④⑤ 는 선지가 아니라
    선지 그리드 표(예: ①제2사분면 ②제1사분면 처럼 (가)/(나)/(다) 와
    매핑된 표) 의 일부일 수 있다. BOX 안 ① 에서 잘라내면 표가 중간에서
    끊어지고 짝 안 맞는 BOX_START 만 남아 렌더 깨짐.

    전략: BOX 외부의 첫 ⃝번호에서만 잘라낸다. BOX 안에만 있으면 그대로 둔다.
    """
    if not text:
        return text
    # BOX 깊이를 추적하면서 BOX 외부의 첫 ⃝번호 위치 찾기
    parts = re.split(r"(<<BOX_START>>|<<BOX_END>>)", text)
    pos = 0
    box_depth = 0
    for part in parts:
        if part == "<<BOX_START>>":
            box_depth += 1
            pos += len(part)
        elif part == "<<BOX_END>>":
            box_depth -= 1
            pos += len(part)
        else:
            if box_depth == 0:
                # CIRCLES 전체(①②③④⑤·➀➁···➊➋··· 4계열) 검색
                m = re.search("[" + "".join(re.escape(c) for c in CIRCLES) + "]", part)
                if m:
                    return text[: pos + m.start()].rstrip()
            pos += len(part)
    return text.strip()


_BULLET_CHARS = r"⦁●■◆◇▪▫•"
# 한글 자음 항목 기호 (ㄱ./ㄴ./ㄷ./ㄹ./ㅁ./ㅂ./ㅅ./ㅇ./ㅈ./ㅊ./ㅋ./ㅌ./ㅍ./ㅎ.)
_HANGUL_ITEM = r"[ㄱ-ㅎ]\."


def _break_before_bullets(text: str) -> str:
    """글머리 기호 또는 ㄱ./ㄴ./ㄷ. 한글 자음 항목 앞에 줄바꿈 삽입.
    첫 등장은 문장 시작일 수 있으므로 제외.
    BOX 영역(<<BOX_START>>..<<BOX_END>>) 내부는 이미 Markdown 테이블 구조라
    줄바꿈 삽입 시 테이블이 깨지므로 건드리지 않는다 (셀 내 <br>은 파서가 삽입)."""
    if not text:
        return text

    # BOX 블록을 통째로 보존하기 위해 분리 처리
    parts = re.split(r"(<<BOX_START>>.*?<<BOX_END>>)", text, flags=re.S)
    bullet_pat = re.compile(rf"(?<=\S)[ \t]*([{_BULLET_CHARS}])")
    hangul_pat = re.compile(rf"(?<=\S)[ \t]+({_HANGUL_ITEM})")
    out = []
    for seg in parts:
        if seg.startswith("<<BOX_START>>"):
            out.append(seg)
        else:
            seg = bullet_pat.sub(r"\n\1", seg)
            seg = hangul_pat.sub(r"\n\1", seg)
            out.append(seg)
    return "".join(out)


# ── 이미지 추출 ──────────────────────────────────────────────
def extract_images(hwpx_path: str, image_refs: set, output_dir: str,
                   file_stem: str) -> dict:
    """HWPX에서 문제용 이미지만 추출한다."""
    mapping = {}
    with zipfile.ZipFile(hwpx_path, "r") as zf:
        for ref in image_refs:
            for name in zf.namelist():
                fname = os.path.basename(name)
                name_stem = os.path.splitext(fname)[0]
                if name_stem == ref and name.startswith("BinData/"):
                    ext = os.path.splitext(fname)[1]
                    out_name = f"{file_stem}_{ref}{ext}"
                    out_path = os.path.join(output_dir, out_name)
                    with zf.open(name) as src, open(out_path, "wb") as dst:
                        dst.write(src.read())
                    mapping[ref] = out_path
                    break
    return mapping


def get_masterpage_images(extract_dir: str) -> set:
    """masterpage0.xml에서 참조되는 이미지 ID를 반환한다."""
    refs = set()
    mp_path = os.path.join(extract_dir, "Contents", "masterpage0.xml")
    if not os.path.exists(mp_path):
        return refs
    content = open(mp_path, "r", encoding="utf-8").read()
    for m in re.findall(r'binaryItemIDRef="(image\d+)"', content):
        refs.add(m)
    return refs


# 코퍼스 전체(8227개 HWPX, 2026-10-29 스캔)를 돌며 "20개 이상의 서로 다른
# 파일에서 완전히 동일한 바이트로 반복되는 이미지"를 뽑아 육안으로 전수
# 확인한 결과 — 전부 저작권 안내 배너(초록 띠)·© 로고·"02054" 숫자 스탬프
# 류 워터마크였다(실제 문제 그림이 여러 파일에서 바이트 단위로 완전히
# 똑같을 가능성은 사실상 없음). masterpage 참조 방식은 "반복 배경 템플릿"
# 만 잡아서, 본문 흐름 안에 낱개로 박힌 이런 반복 이미지는 전혀 못
# 걸렀다 — 샘플 400개 중 397개(99%)에 최소 1개씩 들어있었다. 사용자가
# 직접 지적한 "02054" 숫자뭉치 노출 사례가 이 중 하나(2138개 파일, 전체
# 26%)였다.
KNOWN_WATERMARK_IMAGE_HASHES = {
    "44f1f1f19deb54b6ca2038d7c6bc665e",  # 저작권 안내 배너
    "2296ae6ffc6554a136dd90989ecc75a2",  # © 로고
    "0f3a5916f1f5203665c35083e040ff18",  # "02054" 숫자 스탬프
    "2b0363cc8f20d6ca7db0ddeb6c7332ca",
    "38f6f6a4e4ad06b05088c6dbb5db19cd",
    "8cd2fb497dd4d5bc918c99f57f3cda86",
    "917cad97b0448dd3a8fa3cdd7301e561",
    "427177ceff7dfafca62daa8c6bfed1ba",
    "4e79189740ec599f02c1538a328ddf3c",
    "b5544540a98364949d9c76b27a251eeb",
    "2a4fb423ffe0cae5b673c406cf925f83",
    "0140d7201aad450393239481f7b399c2",
    "c0b7dc06f9410f7a69b8dbe13362becd",
    "f6c800363bc2ce0f7902fa5ef83f4d94",
}


def get_watermark_image_refs(extract_dir: str) -> set:
    """BinData 폴더의 이미지 중 알려진 워터마크 해시(KNOWN_WATERMARK_IMAGE_HASHES)와
    일치하는 것들의 ref ID(imageN, 확장자 제거) 집합을 반환한다."""
    refs = set()
    bindata_dir = os.path.join(extract_dir, "BinData")
    if not os.path.isdir(bindata_dir):
        return refs
    for fname in os.listdir(bindata_dir):
        stem = os.path.splitext(fname)[0]
        fpath = os.path.join(bindata_dir, fname)
        try:
            with open(fpath, "rb") as f:
                digest = hashlib.md5(f.read()).hexdigest()
        except OSError:
            continue
        if digest in KNOWN_WATERMARK_IMAGE_HASHES:
            refs.add(stem)
    return refs


# ── 메인 파싱 함수 ───────────────────────────────────────────
def parse_hwpx(hwpx_path: str, image_output_dir: str = None,
               debug: bool = False) -> dict:
    """HWPX 파일 하나를 파싱하여 구조화된 딕셔너리를 반환한다."""
    hwpx_path = os.path.abspath(hwpx_path)
    file_stem = Path(hwpx_path).stem

    file_meta = parse_filename_metadata(file_stem)

    tmp_dir = tempfile.mkdtemp(prefix="hwpx_")
    try:
        with zipfile.ZipFile(hwpx_path, "r") as zf:
            zf.extractall(tmp_dir)

        watermark_images = get_masterpage_images(tmp_dir)
        watermark_images |= get_watermark_image_refs(tmp_dir)

        section_path = os.path.join(tmp_dir, "Contents", "section0.xml")
        if not os.path.exists(section_path):
            raise FileNotFoundError(f"section0.xml not found in {hwpx_path}")

        tree = ET.parse(section_path)
        root = tree.getroot()

        # XML 구조 기반 문항 추출 (v2)
        questions = _extract_questions_from_xml(
            root, watermark_images, debug=debug
        )

        # 모든 문항에서 참조하는 이미지 수집
        all_image_refs = set()
        for q in questions:
            all_image_refs.update(q["image_refs"])
        all_image_refs -= watermark_images

        # 이미지 추출
        image_mapping = {}
        if image_output_dir and all_image_refs:
            os.makedirs(image_output_dir, exist_ok=True)
            image_mapping = extract_images(
                hwpx_path, all_image_refs, image_output_dir, file_stem
            )

        # 이미지 경로 매핑
        for q in questions:
            q["image_paths"] = [
                image_mapping.get(ref, ref)
                for ref in q["image_refs"]
                if ref not in watermark_images
            ]

        import unicodedata
        return {
            "file_source": unicodedata.normalize(
                "NFC", os.path.basename(hwpx_path)
            ),
            "file_metadata": file_meta,
            "total_questions": len(questions),
            "questions": questions,
        }

    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


# ── CLI ──────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="HWPX 수학 기출문제 파서")
    parser.add_argument("hwpx_file", help="파싱할 HWPX 파일 경로")
    parser.add_argument("-o", "--output", help="출력 JSON 파일 경로")
    parser.add_argument("--image-dir", default="images",
                        help="이미지 추출 디렉토리 (기본: images)")
    parser.add_argument("--debug", action="store_true", help="디버그 출력")
    parser.add_argument("--no-images", action="store_true",
                        help="이미지 추출 건너뛰기")
    args = parser.parse_args()

    if not os.path.exists(args.hwpx_file):
        print(f"Error: 파일을 찾을 수 없습니다: {args.hwpx_file}", file=sys.stderr)
        sys.exit(1)

    img_dir = None if args.no_images else args.image_dir
    result = parse_hwpx(args.hwpx_file, image_output_dir=img_dir,
                        debug=args.debug)

    output_json = json.dumps(result, ensure_ascii=False, indent=2)

    if args.output:
        os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output_json)
        print(f"저장 완료: {args.output} ({result['total_questions']}문항)",
              file=sys.stderr)
    else:
        print(output_json)

    # 요약 출력
    print(f"\n=== 파싱 요약 ===", file=sys.stderr)
    print(f"파일: {result['file_source']}", file=sys.stderr)
    print(f"문항 수: {result['total_questions']}", file=sys.stderr)
    for q in result["questions"]:
        subj = f" [서답형{q['subjective_number']}]" if q["is_subjective"] else ""
        err = " [오류]" if q["error_note"] else ""
        img = f" [그림{len(q['image_refs'])}]" if q["has_image"] else ""
        print(
            f"  Q{q['question_number']:2d}: 정답={q['answer']:>3s} "
            f"난이도={q['difficulty']:<2s} "
            f"단원={q['chapter']}"
            f"{subj}{err}{img}",
            file=sys.stderr
        )


if __name__ == "__main__":
    main()
