r"""KaTeX 렌더 에러 전수검사(scan_render_errors.py)에서 찾아낸 실패 수식들 중,
기계적으로 안전하게 고칠 수 있는 정형 패턴만 모은 수정기.

전부 "텍스트 in → 텍스트 out" 순수함수 — fix_unmapped_hwp_tokens.py/
fix_nested_boxes.py 와 동일한 구조. DB IO는 scan_db_issues 계열과 마찬가지로
별도 스크립트(apply_render_error_fixes.py, 예정)에서 처리한다.

패턴 10종(2026-12-03 전수스캔, 12,456건 실패 분석 결과):
 1) mathrm/조건 등 안의 `{X_}{N}` → `{X}_{N}` (닫는 중괄호가 한 토큰 일찍 닫힘)
 2) `\sqrt}{N}` → `\sqrt{N}}` (sqrt도 동일한 "한 토큰 일찍 닫힘" 버그)
 3) 조합/순열 표기 `_{7C}_3` → `{}_{7}\mathrm{C}_{3}`
 4) `\sum\limits_{..}^{N}_{N}` 처럼 상한이 중복 기재된 공허 아래첨자 제거
 5) `_{}_{X}` (빈 아래첨자 + 바로 다음 아래첨자) → 하나로 병합
 6) `^\sqrt{..}`/`_\sqrt{..}` (중괄호 누락) → `^{\sqrt{..}}`/`_{\sqrt{..}}`
 7) 지수 자리에 덩그러니 남은 `^\,` (내용 없음) → 제거
 8) 정의 안 된 제어열(역슬래시+숫자 한 글자, `\\`줄바꿈과는 무관) → 역슬래시만 제거
 9) `\under \over {\begin{matrix}\end{matrix}}` 잔해 → 제거(평가구간 대괄호 변환 중 남은 쓰레기)
10) HWP 수식폰트(HYhwpEQ) PUA 글리프 `\ue050` → 제거(점 이름 사이 보이지 않는 잡음 글자)
"""
from __future__ import annotations

import json
import re

_PUA_GLYPH = "\ue050"


def fix_brace_before_arg(text: str) -> str:
    """`{X_}{N}` → `{X}_{N}` — 닫는 `}`가 `_`를 삼키고 한 토큰 일찍 닫힌 경우."""
    return re.sub(r"\{([^{}]*?)_\}\{", r"{\1}_{", text)


def fix_sqrt_brace_before_arg(text: str) -> str:
    """`\\sqrt}{N}` → `\\sqrt{N}}` — sqrt 버전의 동일 버그(내용에 중괄호 없을 때만)."""
    return re.sub(r"\\sqrt\}\{([^{}]*)\}", r"\\sqrt{\1}}", text)


def fix_combo_notation(text: str) -> str:
    """`_{7C}_3` / `_{7C}_{3}` → `{}_{7}\\mathrm{C}_{3}` (조합·순열·중복조합 표기 복원).

    글자를 C/P/H(조합·순열·중복조합)로만 제한한다 — 같은 모양(`_{1D}_2` 등)이
    "D_1, D_2"(두 점 이름) 같은 다른 버그에서도 생길 수 있는데, 그 경우까지
    "조합"으로 잘못 해석해 의미가 바뀌는 사고가 실제 DB에서 확인됨(2026-12-04
    교차검수에서 발견 — D/O/M/a/R 등 비(非)조합 글자 오매칭)."""
    return re.sub(
        r"_\{(\d+)([CPH])\}_\{?(\d+)\}?",
        r"{}_{\1}\\mathrm{\2}_{\3}",
        text,
    )


def fix_duplicated_sum_limit_subscript(text: str) -> str:
    """`\\sum\\limits_{..}^{16}_{16}` → `\\sum\\limits_{..}^{16}` (상한 중복 아래첨자 제거).

    반드시 `\\limits_{...}^{N}` 바로 뒤에 똑같은 `_{N}`이 붙었을 때만 지운다 —
    `\\limits` 조건 없이 `^{N}_{N}` 모양 전체를 지우면 `C^{5}_{5}`처럼 애초에
    멀쩡히 렌더링되던(에러가 아니었던) 식까지 아래첨자를 지워버리는 사고가
    교차검수에서 확인됨(2026-12-04)."""
    return re.sub(r"(\\limits_\{[^{}]*\}\^\{([^{}]+)\})_\{\2\}", r"\1", text)


def fix_empty_subscript_merge(text: str) -> str:
    """`_{}_{X}` / `_{}_X` → `_{X}` / `_X` (빈 아래첨자 다음 실제 아래첨자 병합)."""
    return re.sub(r"_\{\}_", "_", text)


def fix_unbraced_sqrt_script(text: str) -> str:
    """`^\\sqrt{2}` / `_\\sqrt{2}` (중괄호 누락) → `^{\\sqrt{2}}` / `_{\\sqrt{2}}`."""
    return re.sub(
        r"([_^])\s*(\\sqrt\{[^{}]*\})",
        r"\1{\2}",
        text,
    )


def fix_dangling_caret_comma(text: str) -> str:
    """지수 자리에 내용 없이 남은 `^\\,` 제거 (뒤에 `{`가 없는 경우만, 즉 진짜 빈 지수)."""
    return re.sub(r"\^\s*\\,(?!\{)", "", text)


def fix_lone_backslash_digit(text: str) -> str:
    """`\\7`처럼 정의 안 된 역슬래시+숫자 → 역슬래시만 제거(`\\\\`줄바꿈 뒤 숫자는 제외)."""
    return re.sub(r"(?<!\\)\\(\d)(?![a-zA-Z])", r"\1", text)


_UNDER_OVER_GARBAGE = re.compile(
    r"\\under\s*\\over\s*\{\\begin\{matrix\}\\end\{matrix\}\}"
)


def fix_under_over_garbage(text: str) -> str:
    """평가구간 대괄호 변환 잔해 `\\under \\over {\\begin{matrix}\\end{matrix}}` 제거."""
    return _UNDER_OVER_GARBAGE.sub("", text)


def fix_pua_glyph(text: str) -> str:
    """HYhwpEQ 폰트의 PUA 글리프(U+E050, 점 이름 사이 보이지 않는 잡음) 제거."""
    return text.replace(_PUA_GLYPH, "")


FIXERS = [
    fix_brace_before_arg,
    fix_sqrt_brace_before_arg,
    fix_combo_notation,
    fix_duplicated_sum_limit_subscript,
    fix_empty_subscript_merge,
    fix_unbraced_sqrt_script,
    fix_dangling_caret_comma,
    fix_lone_backslash_digit,
    fix_under_over_garbage,
    fix_pua_glyph,
]


def fix_text(text: str) -> str:
    """위 10종 패턴을 전부 순서대로 적용 (순수 수식 문자열, `$` 없이)."""
    if not text:
        return text
    for fn in FIXERS:
        text = fn(text)
    return text


_MATH_SPAN = re.compile(r"\$([^$]+?)\$")


def fix_field(text: str) -> str:
    """question_text/solution_text 전체(한글 본문 + `$...$` 수식 여러 개가 섞인 문자열)에
    fix_text() 를 각 수식 스팬에만 적용 — fix_over_fraction_slash.py 와 동일 패턴."""
    if not text:
        return text
    return _MATH_SPAN.sub(lambda m: "$" + fix_text(m.group(1)) + "$", text)


def fix_choices(raw) -> tuple[str | None, bool]:
    """choices(JSON 문자열 또는 이미 파싱된 list/dict — Postgres jsonb는 psycopg2가
    자동 변환해 list 로 들어옴)의 각 보기 text 에 fix_field() 적용.
    반환: (새_JSON문자열|None, 변경여부). 입력(list/dict)은 제자리에서 바꾸지
    않고 새 객체를 만든다 — 호출자가 넘긴 원본을 보존(순수함수 관례,
    scripts/fix_unmapped_hwp_tokens.py::_fix_choices() 와 동일 패턴)."""
    if not raw:
        return None, False
    if isinstance(raw, (list, dict)):
        items = raw
    else:
        try:
            items = json.loads(raw)
        except (TypeError, ValueError):
            return None, False
    if not isinstance(items, list):
        return None, False
    changed = False
    new_list = []
    for it in items:
        if isinstance(it, dict) and it.get("text"):
            new_t = fix_field(it["text"])
            if new_t != it["text"]:
                it = {**it, "text": new_t}
                changed = True
        new_list.append(it)
    if not changed:
        return None, False
    return json.dumps(new_list, ensure_ascii=False), True
