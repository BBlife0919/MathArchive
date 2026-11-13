"""HWP 수식 스크립트 전처리 — 중괄호 없는 `A over B`의 피연산자 확정.

HWP 수식편집기는 `{a+6 over 3 x^3}` 같은 입력에서 over의 분자·분모를 "공백으로 끊기는 바로
앞/뒤 한 덩어리"로 잡는다 (예: `1 over 4 x^2 + Cx` = (1/4)·x² + Cx,
`- a+6 over 3 x^3` = -(a+6)/3·x³ — 적분 교재 원본 조판 PDF로 검증, 2026-11-10).
기존 parse_hwpx 변환기는 분모를 다음 연산자까지 늘려 `\\dfrac{1}{4 x^2 + Cx}`로 만들고,
\\left[...\\right] 와 섞이면 KaTeX 오류까지 냈다(해설 46건) — 오류 없이 틀린 오조판은 더 많았다.

여기서는 변환기에 넘기기 전에 `{A} over {B}`로 피연산자를 확정해 준다.
괄호식(`left( .. right)`)·키워드가 피연산자인 경우는 건드리지 않아 기존 동작을 유지한다.
"""
from __future__ import annotations

import re

_RUNCH = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789.+-^_")
_KW = {"left", "right", "sqrt", "root", "rm", "it", "bar", "cases", "pmatrix", "matrix",
       "times", "cdots", "int", "lim", "sum", "over", "le", "ge", "neq", "div", "pm", "mp"}
_OVER = re.compile(r"(?<![A-Za-z0-9_])over(?![A-Za-z0-9_{])")


def _match_open(s: str, close_idx: int) -> int | None:
    """s[close_idx] == '}' 에 대응하는 '{' 위치."""
    depth = 0
    for i in range(close_idx, -1, -1):
        if s[i] == "}":
            depth += 1
        elif s[i] == "{":
            depth -= 1
            if depth == 0:
                return i
    return None


def _left_operand(s: str, over_idx: int):
    e = over_idx
    while e > 0 and s[e - 1] in " \t":
        e -= 1
    if e == 0:
        return None
    if s[e - 1] == "}":
        st = _match_open(s, e - 1)
        if st is None:
            return None
        before = s[max(0, st - 5):st]
        if before.endswith(("^", "_")) or re.search(r"(left|right|[A-Za-z0-9])$", before) or s[st - 1:st] == "\\":
            return None  # 첨자 인자, left{ / right} 리터럴 중괄호 등은 피연산자가 아님
        return st, e, s[st:e]
    st = e
    while st > 0 and s[st - 1] in _RUNCH:
        st -= 1
    run = s[st:e]
    if not run:
        return None
    m = re.match(r"^(it)([+\-].*)$", run)  # `it-3 over 2` : it 는 부호 앞 장식
    if m:
        st += 2
        run = s[st:e]
    if run in _KW or re.fullmatch(r"[A-Za-z]{4,}", run) and run in _KW:
        return None
    return st, e, "{" + run + "}"


def _right_operand(s: str, over_idx: int):
    b = over_idx + 4
    while b < len(s) and s[b] in " \t":
        b += 1
    if b >= len(s):
        return None
    if s[b] == "{":  # 이미 중괄호로 묶인 분모 — 그대로 확정 (뒤따르는 항이 분모로 딸려 들어가지 않게)
        d, k = 0, b
        while k < len(s):
            d += s[k] == "{"
            d -= s[k] == "}"
            k += 1
            if d == 0:
                break
        return (b, k, s[b:k]) if d == 0 else None
    e = b
    while e < len(s) and (s[e] in _RUNCH):
        e += 1
    # 첨자 중괄호 인자 `x^{3}` 를 런에 포함
    while e < len(s) and s[e] == "{" and s[e - 1] in "^_":
        d, k = 0, e
        while k < len(s):
            d += s[k] == "{"
            d -= s[k] == "}"
            k += 1
            if d == 0:
                break
        e = k
        while e < len(s) and s[e] in _RUNCH:
            e += 1
    run = s[b:e]
    if not run or run in _KW:
        return None
    # 붙어 쓴 키워드 꼬리 (`3right`): 분모는 숫자 부분만
    m = re.match(r"^([0-9.]+)(left|right)$", run)
    if m:
        e = b + len(m.group(1))
        run = m.group(1)
    return b, e, "{" + run + "}"


def brace_over_operands(script: str) -> str:
    s = re.sub(r"\bover(?=\d)", "over ", script)  # `over2` 붙여쓰기 오타
    s = re.sub(r"(?<=\d)(?=(?:left|right)\b)", " ", s) if "over" in s else s
    out = s
    for m in reversed(list(_OVER.finditer(s))):
        L = _left_operand(out, m.start())
        R = _right_operand(out, m.start())
        if not L or not R:
            continue
        (ls, le, lt), (rs, re_, rt) = L, R
        out = out[:ls] + lt + " over " + rt + out[re_:]
    return out


# 강사 원본 스크립트 자체의 괄호 짝 오류 (HWP는 관대하게 렌더하지만 LaTeX 변환은 깨짐). 정확한 문자열 치환.
RAW_PATCHES = [
    ("= int _{ 1} ^{2 } { left{f`' left( x right) g left( x right)  + {f left( x right) g`' left( x right) right} }`dx",
     "= int _{ 1} ^{2 } { left{f`' left( x right) g left( x right)  + f left( x right) g`' left( x right) right} }`dx"),
    ("= int _{ 0} ^{3 } { left{ left( x+1 right)^2 }- left( x-1 right)^2 right}}`dx ",
     "= int _{ 0} ^{3 } { left{ left( x+1 right)^2 - left( x-1 right)^2 right} }`dx "),
    ("+  int _{ a} ^{ 2} { left{ - {  left(x+2 right) left (x-a right)  left (x-2 right) right}  }`dx",
     "+  int _{ a} ^{ 2} { left{ -   left(x+2 right) left (x-a right)  left (x-2 right) right}  }`dx"),
]


def fix_script(script: str) -> str:
    key = re.sub(r"\s+", "", script)
    for a, b in RAW_PATCHES:
        if key == re.sub(r"\s+", "", a):
            script = b
    # HWP 는 공백 없는 지수/첨자 덩어리를 통째로 올린다: x^n+1 = x^{n+1}, S_n-1 = S_{n-1}
    script = re.sub(r"([\^_])\s*([A-Za-z0-9]+)([+\-])([0-9]+)(?![A-Za-z0-9])", r"\1{\2\3\4}", script)
    script = re.sub(r"(?i:left)\s*lbrace", "left{", script)    # 크기 조절형 중괄호: LEFT lbrace ... RIGHT rbrace
    script = re.sub(r"(?i:right)\s*rbrace", "right}", script)
    script = re.sub(r"pile\s*\{\s*it\s*#\s*it\s*\}", "", script)  # 괄호 키우기용 빈 2줄 pile — LaTeX 는 \\left\\right 가 알아서 키움
    script = re.sub(r"(?<![A-Za-z])over(?=[A-Za-z]{1,2}(?![A-Za-z]))", "over ", script)  # `overh` 붙여쓰기
    script = re.sub(r"(?:\bit\s*)?\+-", " pm ", script)  # HWP `+-` = ±
    script = re.sub(r"-\+", " mp ", script)              # HWP `-+` = ∓
    return brace_over_operands(script)


# 변환 후 LaTeX 에 남는 HWP 리터럴 토큰 → 올바른 기호 (span 단위 정규식)
_LATEX_FIXES = [
    (re.compile(r"\\neq\s*(?:ARROW|arrow)"), "\\nearrow"),
    (re.compile(r"(?<![\\A-Za-z])(?:SEARROW|searrow)(?![A-Za-z])"), "\\searrow"),
    (re.compile(r"(?<![\\A-Za-z])lbrace(?![A-Za-z])"), "\\lbrace"),
    (re.compile(r"(?<![\\A-Za-z])rbrace(?![A-Za-z])"), "\\rbrace"),
    (re.compile(r"(?<![\\A-Za-z])xint(?![A-Za-z])"), "x\\int"),
    (re.compile(r"(?<![\\A-Za-z])xdx(?![A-Za-z])"), "x\\,dx"),
    (re.compile(r"(?<![\\A-Za-z])anx(?![A-Za-z])"), "a n x"),
    (re.compile(r"(?<![\\A-Za-z])mp(?![A-Za-z])"), "\\mp"),
]


def fix_latex(latex: str) -> str:
    for pat, rep in _LATEX_FIXES:
        latex = pat.sub(lambda m, r=rep: r, latex)
    return latex


# ---------------------------------------------------------------- 그림 앵커 위치 보정
_LEAD_IMG = re.compile(r"^([ \t]*(?:\$[^$\n]{1,12}\$|[^\s<$]{1,4}?))((?:<<IMG:[^>]+>>)+)(?=[가-힣A-Za-z0-9])", re.M)


def fix_leading_images(text: str) -> str:
    """HWP 플로팅 그림의 앵커가 줄 맨 앞 1~4글자 뒤에 있어 단어('오|른쪽')를 쪼개는 경우,
    그림을 그 줄의 첫 문장 끝(없으면 줄 끝)으로 옮긴다."""
    def move(line_start: int, m: re.Match, text: str) -> str:
        return ""

    out, pos = [], 0
    while True:
        m = _LEAD_IMG.search(text, pos)
        if not m:
            out.append(text[pos:])
            break
        out.append(text[pos:m.start()])
        imgs = m.group(2)
        eol = text.find("\n", m.end())
        eol = len(text) if eol < 0 else eol
        line_rest = text[m.end():eol]
        masked = re.sub(r"\$[^$]*\$", lambda x: "_" * len(x.group(0)), line_rest)
        se = re.search(r"[.?](?=\s|$)", masked)
        head = m.group(1)
        if se and se.end() < len(line_rest):
            first, rest = line_rest[:se.end()], line_rest[se.end():]
            out.append(head + first + "\n" + imgs + "\n" + rest.lstrip(" \t"))
        else:
            out.append(head + line_rest + "\n" + imgs)
        pos = eol
    return "".join(out)


# ---------------------------------------------------------------- 표시용 LaTeX 정리 (조판 단계)
_DELIM = re.compile(r"\\left\s*(\\?[()\[\]|.]|\\\{|\\lbrace|\\langle)|\\right\s*(\\?[()\[\]|.]|\\\}|\\rbrace|\\rangle)")
_HEAVY = re.compile(r"\\d?frac|\\int|\\sum|\\lim|\\begin|\\sqrt|\\prod|\\overline|\\binom")


def simplify_parens(tex: str) -> str:
    """내용이 단순한 `\\left( ... \\right)` 는 일반 괄호로 — f \\left( x \\right) 가 `f (x)` 처럼 벌어지고 괄호만 커 보이는 것을 막는다.
    분수·적분·루트 등 키 큰 내용이 들어 있거나 짝이 안 맞는 경우는 그대로 둔다. [ ] { } | 는 항상 유지."""
    toks = list(_DELIM.finditer(tex))
    stack, pairs = [], []
    for t in toks:
        if t.group(1) is not None:
            stack.append(t)
        elif stack:
            pairs.append((stack.pop(), t))
    plain: set[int] = set()
    for l, r in sorted(pairs, key=lambda p: -p[0].start()):  # 안쪽부터
        if l.group(1) != "(" or r.group(2) != ")":
            continue
        inner = tex[l.end():r.start()]
        kept_inside = any(
            (q.start() > l.start() and q.end() < r.end() and q.start() not in plain)
            for q in toks if q is not l and q is not r
        )
        if _HEAVY.search(inner) or kept_inside:
            continue
        plain.add(l.start())
        plain.add(r.start())
    out, pos = [], 0
    for t in toks:
        if t.start() in plain:
            out.append(tex[pos:t.start()])
            out.append("(" if t.group(1) is not None else ")")
            pos = t.end()
    out.append(tex[pos:])
    return "".join(out)


def display_tex(tex: str) -> str:
    """조판용: 단순 괄호 평문화 + \\dfrac → \\frac (KaTeX 기본 textstyle 유지, 수식 크기 균일)."""
    tex = simplify_parens(tex).replace("\\dfrac", "\\frac")
    # \lim·\sum·\prod 의 아래끝/위끝은 항상 위아래에 놓는다 (KaTeX 인라인 기본은 옆으로 붙음)
    return re.sub(r"\\(lim|sum|prod)(?![A-Za-z])(?!\s*\\limits)", r"\\\1\\limits", tex)


def fix_inline_images(text: str) -> str:
    """줄 한가운데(앞뒤에 글이 있는 곳)에 앵커된 그림은 문장을 끊으므로 그 줄 끝으로 옮긴다."""
    out = []
    for ln in text.split("\n"):
        imgs = re.findall(r"<<IMG:[^>]+>>", ln)
        if not imgs:
            out.append(ln)
            continue
        parts = re.split(r"<<IMG:[^>]+>>", ln)
        # 그림 i 의 앞쪽 글/뒤쪽 글 존재 여부
        moved, keep = [], []
        for i, im in enumerate(imgs):
            before = "".join(parts[: i + 1]).strip()
            after = "".join(parts[i + 1:]).strip()
            (moved if before and after else keep).append(im)
        if not moved:
            out.append(ln)
            continue
        base = ln
        for im in moved:
            base = base.replace(im, "", 1)
        out.append(base.rstrip())
        out.append("".join(moved))
    return "\n".join(out)


# 파서가 병합 셀 표를 평탄화해 깨뜨리는 개별 해설 — 정확한 문자열 치환
def apply_book_fixes(qs: list[dict]) -> None:
    for q in qs:
        n = int(q["question_number"])
        if n == 45:  # 원본 오기: (a-2)(a^2+a+1)=0 이므로 a=2
            t = q["solution_text"]
            fixed = t.replace("이므로 $a=1$", "이므로 $a=2$")
            assert fixed != t, "45번 해설 보정 실패"
            q["solution_text"] = fixed
        if n == 54:  # 원본 오기: f'(0)=0 → f'(x)=0
            t = q["solution_text"]
            fixed = t.replace("$f' \\left( 0 \\right) =0$에서", "$f' \\left( x \\right) =0$에서")
            assert fixed != t, "54번 해설 보정 실패"
            q["solution_text"] = fixed
        if int(q["question_number"]) == 142:
            t = q["solution_text"]
            new = re.sub(
                r"\n<<BOX_START>>\n\|.*?<<BOX_END>>\n",
                " $=\\\\begin{cases}x^{2}-ax & (x \\\\leq 0 \\\\text{ 또는 } x \\\\geq a) \\\\\\\\ -x^{2}+ax & (0<x<a)\\\\end{cases}$\n",
                t, count=1, flags=re.S)
            assert new != t, "142번 해설 표 치환 실패"
            q["solution_text"] = new
