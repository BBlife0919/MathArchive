"""검수(데이터 무결성) 서비스 — app/pages/5_검수.py 의 스캔·자동복구 로직 그대로.

HWP_TOKEN_REFERENCE/HWP_TOKEN_PATTERNS/lookup_token()/_is_geometry_label()은
원본과 100% 동일 로직. scripts/ 의 순수 함수(extract_bare_words, fix_text류)를
그대로 재사용한다.
"""
from __future__ import annotations

import json
import re
import sys
import threading
import time
import uuid
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

from . import db_service

_ROOT_DIR = Path(__file__).resolve().parents[3]
_SCRIPTS_DIR = _ROOT_DIR / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

HISTORY_DIR = _ROOT_DIR / "output" / "audit_history"
HISTORY_DIR.mkdir(parents=True, exist_ok=True)


# ─────────────────────────────────────────────────────────
# HWP 토큰 → LaTeX 사전 (app/pages/5_검수.py 그대로)
# ─────────────────────────────────────────────────────────
HWP_TOKEN_REFERENCE = {
    "over": ("map", r"\frac"),
    "OVER": ("map", r"\frac"),
    "sqrt": ("map", r"\sqrt"),
    "root": ("map", r"\sqrt"),
    "bar": ("map", r"\overline"),
    "BAR": ("map", r"\overline"),
    "hat": ("map", r"\hat"),
    "dot": ("map", r"\dot"),
    "tilde": ("map", r"\tilde"),
    "vec": ("map", r"\vec"),
    "under": ("map", r"\underline"),
    "UNDER": ("map", r"\underline"),
    "underbrace": ("map", r"\underbrace"),
    "UNDERBRACE": ("map", r"\underbrace"),
    "overbrace": ("map", r"\overbrace"),
    "OVERBRACE": ("map", r"\overbrace"),
    "leq": ("map", r"\leq"), "LEQ": ("map", r"\leq"),
    "LE": ("map", r"\leq"),
    "geq": ("map", r"\geq"), "GEQ": ("map", r"\geq"),
    "GE": ("map", r"\geq"),
    "neq": ("map", r"\neq"), "NEQ": ("map", r"\neq"),
    "NE": ("map", r"\neq"),
    "approx": ("map", r"\approx"), "APPROX": ("map", r"\approx"),
    "equiv": ("map", r"\equiv"), "EQUIV": ("map", r"\equiv"),
    "sim": ("map", r"\sim"), "SIM": ("map", r"\sim"),
    "pm": ("map", r"\pm"), "PM": ("map", r"\pm"),
    "mp": ("map", r"\mp"), "MP": ("map", r"\mp"),
    "times": ("map", r"\times"), "TIMES": ("map", r"\times"),
    "cdot": ("map", r"\cdot"), "CDOT": ("map", r"\cdot"),
    "div": ("map", r"\div"), "DIV": ("map", r"\div"),
    "divide": ("map", r"\div"), "DIVIDE": ("map", r"\div"),
    "in": ("map", r"\in"), "IN": ("map", r"\in"),
    "notin": ("map", r"\notin"), "NOTIN": ("map", r"\notin"),
    "subset": ("map", r"\subset"), "SUBSET": ("map", r"\subset"),
    "supset": ("map", r"\supset"), "SUPSET": ("map", r"\supset"),
    "cup": ("map", r"\cup"), "CUP": ("map", r"\cup"),
    "cap": ("map", r"\cap"), "CAP": ("map", r"\cap"),
    "SMALLINTER": ("map", r"\cap"),
    "SMALLUNION": ("map", r"\cup"),
    "emptyset": ("map", r"\emptyset"),
    "circ": ("map", r"\circ"), "CIRC": ("map", r"\circ"),
    "triangle": ("map", r"\triangle"),
    "angle": ("map", r"\angle"), "ANGLE": ("map", r"\angle"),
    "perp": ("map", r"\perp"), "PERP": ("map", r"\perp"),
    "parallel": ("map", r"\parallel"),
    "bigcirc": ("map", r"\bigcirc"), "BIGCIRC": ("map", r"\bigcirc"),
    "Box": ("map", r"\square"),
    "forall": ("map", r"\forall"), "FORALL": ("map", r"\forall"),
    "exists": ("map", r"\exists"), "EXISTS": ("map", r"\exists"),
    "sum": ("map", r"\sum"), "SUM": ("map", r"\sum"),
    "prod": ("map", r"\prod"), "PROD": ("map", r"\prod"),
    "int": ("map", r"\int"), "INT": ("map", r"\int"),
    "partial": ("map", r"\partial"),
    "nabla": ("map", r"\nabla"),
    "cdots": ("map", r"\cdots"), "CDOTS": ("map", r"\cdots"),
    "ldots": ("map", r"\ldots"), "LDOTS": ("map", r"\ldots"),
    "vdots": ("map", r"\vdots"),
    "ddots": ("map", r"\ddots"),
    "rarrow": ("map", r"\rightarrow"),
    "RARROW": ("map", r"\rightarrow"),
    "larrow": ("map", r"\leftarrow"),
    "LARROW": ("map", r"\leftarrow"),
    "lrarrow": ("map", r"\leftrightarrow"),
    "LRARROW": ("map", r"\leftrightarrow"),
    "RIGHTARROW": ("map", r"\rightarrow"),
    "LEFTARROW": ("map", r"\leftarrow"),
    "therefore": ("map", r"\therefore"),
    "THEREFORE": ("map", r"\therefore"),
    "because": ("map", r"\because"),
    "BECAUSE": ("map", r"\because"),
    "infty": ("map", r"\infty"), "INFTY": ("map", r"\infty"),
    "bold": ("remove", ""),
    "BOLD": ("remove", ""),
    "IT": ("remove", ""),
    "it": ("remove", ""),
    "RM": ("remove", ""),
    "rm": ("remove", ""),
    "ITALIC": ("remove", ""),
    "uparrow": ("map", r"\uparrow"),
    "UPARROW": ("map", r"\uparrow"),
    "downarrow": ("map", r"\downarrow"),
    "DOWNARROW": ("map", r"\downarrow"),
    "updownarrow": ("map", r"\updownarrow"),
    "Uparrow": ("map", r"\Uparrow"),
    "Downarrow": ("map", r"\Downarrow"),
    "NSUBSET": ("map", r"\not\subset"),
    "nsubset": ("map", r"\not\subset"),
    "NSUPSET": ("map", r"\not\supset"),
    "SUPERSET": ("map", r"\supset"),
    "superset": ("map", r"\supset"),
    "SUBSETEQ": ("map", r"\subseteq"),
    "subseteq": ("map", r"\subseteq"),
    "SUPSETEQ": ("map", r"\supseteq"),
    "supseteq": ("map", r"\supseteq"),
    "dyad": ("map", r"\overrightarrow"),
    "DYAD": ("map", r"\overrightarrow"),
    "ANG": ("map", r"\angle"),
    "TRIANG": ("map", r"\triangle"),
    "SMALLPROD": ("map", r"\prod"),
    "smallprod": ("map", r"\prod"),
    "ARROW": ("map", r"\rightarrow"),
    "arrow": ("map", r"\rightarrow"),
    "SEARROW": ("map", r"\searrow"),
    "searrow": ("map", r"\searrow"),
    "NEARROW": ("map", r"\nearrow"),
    "SWARROW": ("map", r"\swarrow"),
    "NWARROW": ("map", r"\nwarrow"),
    "big": ("remove", ""),
    "BIG": ("remove", ""),
    "Big": ("remove", ""),
}

_GREEK_LOWER = ("alpha", "beta", "gamma", "delta", "epsilon", "zeta",
                "eta", "theta", "iota", "kappa", "lambda", "mu",
                "nu", "xi", "omicron", "pi", "rho", "sigma", "tau",
                "upsilon", "phi", "chi", "psi", "omega")
_GREEK_PAT = "|".join(_GREEK_LOWER)

_GREEK_UPPERCASE_LATEX = {
    "gamma": "Gamma", "delta": "Delta", "theta": "Theta",
    "lambda": "Lambda", "xi": "Xi", "pi": "Pi", "sigma": "Sigma",
    "upsilon": "Upsilon", "phi": "Phi", "psi": "Psi", "omega": "Omega",
}
for _greek in _GREEK_LOWER:
    HWP_TOKEN_REFERENCE.setdefault(_greek, ("map", f"\\{_greek}"))
    HWP_TOKEN_REFERENCE.setdefault(_greek.upper(), ("map", f"\\{_greek}"))
    _cap_latex = _GREEK_UPPERCASE_LATEX.get(_greek, _greek)
    HWP_TOKEN_REFERENCE.setdefault(_greek.capitalize(), ("map", f"\\{_cap_latex}"))

_SET_OPS = ("in", "IN", "notin", "NOTIN", "subset", "SUBSET",
            "supset", "SUPSET", "cup", "CUP", "cap", "CAP",
            "smallinter", "SMALLINTER", "smallunion", "SMALLUNION")
_SET_OPS_MAP = {
    "in": "in", "IN": "in", "notin": "notin", "NOTIN": "notin",
    "subset": "subset", "SUBSET": "subset",
    "supset": "supset", "SUPSET": "supset",
    "cup": "cup", "CUP": "cup", "cap": "cap", "CAP": "cap",
    "smallinter": "cap", "SMALLINTER": "cap",
    "smallunion": "cup", "SMALLUNION": "cup",
}

_TRIG_LOG = ("sin", "cos", "tan", "cot", "sec", "csc",
             "sinh", "cosh", "tanh", "log", "ln", "lim", "exp")
_TRIG_LOG_PAT = "|".join(_TRIG_LOG)

HWP_TOKEN_PATTERNS = [
    (re.compile(rf"^({'|'.join(_SET_OPS)})([A-Z])$"),
     lambda m: ("map", f"\\{_SET_OPS_MAP[m.group(1)]} {m.group(2)}")),
    (re.compile(r"^[Pp]rime([A-Z])$"),
     lambda m: ("map", f"{m.group(1)}'")),
    (re.compile(rf"^({_TRIG_LOG_PAT})({_GREEK_PAT})$"),
     lambda m: ("map", f"\\{m.group(1)}\\{m.group(2)}")),
    (re.compile(rf"^({_TRIG_LOG_PAT})([a-zA-Z])$"),
     lambda m: ("map", f"\\{m.group(1)} {m.group(2)}")),
    (re.compile(rf"^({_GREEK_PAT})([a-zA-Z])$"),
     lambda m: ("map", f"\\{m.group(1)} {m.group(2)}")),
    (re.compile(r"^(IT|RM|it|rm|bold|BOLD|big|BIG)([a-zA-Z]+)$"),
     lambda m: ("map", m.group(2))),
]


def lookup_token(token: str):
    if token in HWP_TOKEN_REFERENCE:
        return HWP_TOKEN_REFERENCE[token]
    for pat, fn in HWP_TOKEN_PATTERNS:
        m = pat.match(token)
        if m:
            return fn(m)
    return (None, "")


def is_geometry_label(token: str) -> bool:
    if not (2 <= len(token) <= 6):
        return False
    if re.fullmatch(r"[A-Z]{2,6}", token):
        return True
    if re.fullmatch(r"[a-z]{2,6}", token):
        vowels = sum(1 for c in token if c in "aeiou")
        if 1 <= vowels <= len(token) - 1 and len(token) >= 4:
            return False
        return True
    return False


# ─────────────────────────────────────────────────────────
# 히스토리 (베이스라인)
# ─────────────────────────────────────────────────────────
def load_last_run() -> dict:
    files = sorted(HISTORY_DIR.glob("audit_*.json"), reverse=True)
    if not files:
        return {}
    try:
        return json.loads(files[0].read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_run(bare_words: list, box_mismatch: int, code_block: int) -> None:
    fname = HISTORY_DIR / f"audit_{datetime.now():%Y%m%d_%H%M%S}.json"
    fname.write_text(
        json.dumps(
            {
                "timestamp": datetime.now().isoformat(),
                "bare_words": bare_words,
                "box_mismatch": box_mismatch,
                "code_block": code_block,
            },
            ensure_ascii=False, indent=2,
        ),
        encoding="utf-8",
    )


# ─────────────────────────────────────────────────────────
# 스캔 (TTL 캐시 — main.py:283/322 의 @st.cache_data(ttl=1800) 와 동등)
# ─────────────────────────────────────────────────────────
_SCAN_TTL = 1800
_bare_words_cache: tuple[float, list] | None = None
_struct_cache: tuple[float, dict] | None = None


def _fetch_question_rows() -> list:
    """questions(question_id, question_text) 전체 조회 — bare-word 탐지와
    구조 스캔 둘 다 이 데이터가 필요한데, 예전엔 각자 따로 조회해 같은
    174,874행을 두 번 네트워크로 가져왔다(운영 Postgres에서 조회만
    3.4초×2). 호출부에서 한 번만 가져와 공유한다(2026-11-04 발견 —
    검수 페이지 "처리 실패/네트워크 오류" 배너의 원인, 전체 스캔이
    36초나 걸려 타임아웃되고 있었다)."""
    conn = db_service.get_dedicated_connection()
    try:
        return conn.execute("SELECT question_id, question_text FROM questions").fetchall()
    finally:
        db_service.close_dedicated_connection(conn)


def _run_bare_word_detection(question_rows: list, min_len: int = 3) -> list:
    from detect_bare_math_words import extract_bare_words, KNOWN_TOKENS, COMMON_VARS

    conn = db_service.get_dedicated_connection()
    try:
        srows = conn.execute("SELECT solution_text FROM solutions").fetchall()

        total = Counter()
        for r in question_rows:
            total.update(extract_bare_words(r[1] or "", min_len))
        for r in srows:
            total.update(extract_bare_words(r[0] or "", min_len))

        user_tokens = set()
        try:
            rows = conn.execute("SELECT token FROM user_token_mappings").fetchall()
            user_tokens = {r[0] for r in rows}
        except Exception:
            pass
    finally:
        db_service.close_dedicated_connection(conn)

    for w in list(total.keys()):
        if w in KNOWN_TOKENS or w.lower() in KNOWN_TOKENS or w.upper() in KNOWN_TOKENS:
            del total[w]
        elif w in COMMON_VARS:
            del total[w]
        elif w in user_tokens:
            del total[w]

    return total.most_common()


def _run_structural_scan(question_rows: list) -> dict:
    box_mismatch_ids = []
    code_block_ids = []
    for qid, txt in question_rows:
        if not txt:
            continue
        if txt.count("<<BOX_START>>") != txt.count("<<BOX_END>>"):
            box_mismatch_ids.append(qid)
        body = re.sub(r"<<BOX_START>>.*?<<BOX_END>>", "", txt, flags=re.S)
        if re.search(r"(?:^|\n)(?:\t|    )\s*\$", body):
            code_block_ids.append(qid)

    return {
        "box_mismatch": len(box_mismatch_ids),
        "code_block": len(code_block_ids),
        "total_questions": len(question_rows),
    }


def get_scan(force: bool = False) -> dict:
    global _bare_words_cache, _struct_cache
    now = time.time()

    need_bare = force or _bare_words_cache is None or now - _bare_words_cache[0] >= _SCAN_TTL
    need_struct = force or _struct_cache is None or now - _struct_cache[0] >= _SCAN_TTL

    if need_bare or need_struct:
        question_rows = _fetch_question_rows()
        if need_bare and need_struct:
            # bare-word 탐지(questions+solutions 전체 재조회+정규식, 운영
            # Postgres 기준 ~20초)와 구조 스캔(순수 Python, ~1초)을 동시에
            # 돌려 전체 스캔 시간을 "더 느린 쪽" 하나로 줄인다 — 순차
            # 실행이면 두 시간의 합(36초)이라 검수 페이지 첫 진입/재스캔이
            # 번번이 타임아웃되고 있었다.
            with ThreadPoolExecutor(max_workers=2) as pool:
                bare_future = pool.submit(_run_bare_word_detection, question_rows)
                struct_future = pool.submit(_run_structural_scan, question_rows)
                _bare_words_cache = (now, bare_future.result())
                _struct_cache = (now, struct_future.result())
        elif need_bare:
            _bare_words_cache = (now, _run_bare_word_detection(question_rows))
        else:
            _struct_cache = (now, _run_structural_scan(question_rows))

    bare_words = _bare_words_cache[1]
    struct = _struct_cache[1]
    last = load_last_run()
    last_words = {w: n for w, n in (last.get("bare_words") or [])}
    new_count = sum(1 for w, _ in bare_words if w not in last_words)

    return {
        "bare_words": [
            {
                "token": w, "count": n, "is_new": w not in last_words,
                "recommend_action": lookup_token(w)[0],
                "recommend_latex": lookup_token(w)[1],
                "is_geometry_label": is_geometry_label(w),
            }
            for w, n in bare_words
        ],
        "new_count": new_count,
        "struct": struct,
        "has_baseline": bool(last),
    }


def save_baseline() -> None:
    """현재 캐시된 스캔 결과를 베이스라인으로 저장."""
    if _bare_words_cache is None or _struct_cache is None:
        get_scan()
    bare_words = _bare_words_cache[1]
    struct = _struct_cache[1]
    save_run(bare_words, struct["box_mismatch"], struct["code_block"])


def force_rescan() -> None:
    global _bare_words_cache, _struct_cache
    _bare_words_cache = None
    _struct_cache = None


# ─────────────────────────────────────────────────────────
# 전체 자동 정리 (구조 복구 + 토큰 한방처리 통합, 백그라운드)
# ─────────────────────────────────────────────────────────
# 두 작업 모두 15만+ 행 전체 스캔이라 수 분씩 걸린다. 하나의 HTTP 요청으로
# 묶어 동기 실행하면 Render 같은 PaaS 의 리버스 프록시 요청 제한시간(보통
# 수십~100초)에 걸려 응답이 강제로 끊긴다(2026-08-15 "처리 실패: 네트워크
# 오류" 확인). 그래서 백그라운드 스레드로 돌리고 프론트는 job_id 를 폴링한다.
_jobs: dict[str, dict] = {}
_JOBS_MAX = 200


def start_full_cleanup() -> str:
    job_id = uuid.uuid4().hex
    if len(_jobs) >= _JOBS_MAX:
        _jobs.clear()
    _jobs[job_id] = {"status": "running", "result": None, "error": None}

    def _run():
        try:
            struct_result = auto_fix_structural()
            force_rescan()
            token_result = bulk_auto()
            force_rescan()
            render_result = auto_fix_render_errors()
            leftright_result = auto_fix_leftright_errors()
            render_result = {
                k: render_result[k] + leftright_result[k] for k in render_result
            }
            _jobs[job_id] = {
                "status": "done",
                "result": {
                    "structural": struct_result,
                    "tokens": token_result,
                    "render_errors": render_result,
                },
                "error": None,
            }
        except Exception as e:
            _jobs[job_id] = {"status": "error", "result": None, "error": str(e)}

    threading.Thread(target=_run, daemon=True).start()
    return job_id


def get_job_status(job_id: str) -> dict:
    return _jobs.get(
        job_id, {"status": "not_found", "result": None, "error": "작업을 찾을 수 없습니다."}
    )


# ─────────────────────────────────────────────────────────
# 자동 처리
# ─────────────────────────────────────────────────────────
def _exec_write(conn, sql, params=()):
    conn.execute(sql, params)
    if hasattr(conn, "commit"):
        try:
            conn.commit()
        except Exception:
            pass


def _batch_update(conn, table: str, idcol: str, txtcol: str,
                  updates: list, *, jsonb: bool = False) -> int:
    if not updates:
        return 0
    if hasattr(conn, "_conn") and hasattr(conn._conn, "cursor"):
        from psycopg2.extras import execute_values
        cur = conn._conn.cursor()
        cast = "::jsonb" if jsonb else ""
        execute_values(
            cur,
            f"UPDATE {table} SET {txtcol} = data.t{cast} "
            f"FROM (VALUES %s) AS data(id, t) "
            f"WHERE {table}.{idcol} = data.id",
            updates,
            template="(%s, %s)",
            page_size=500,
        )
        try:
            conn._conn.commit()
        except Exception:
            pass
    else:
        raw = getattr(conn, "_conn", conn)
        raw.executemany(
            f"UPDATE {table} SET {txtcol}=? WHERE {idcol}=?",
            [(t, qid) for qid, t in updates],
        )
        try:
            raw.commit()
        except Exception:
            pass
    return len(updates)


def _choices_to_list(raw):
    if raw is None:
        return None
    if isinstance(raw, (list, dict)):
        return raw
    try:
        return json.loads(raw)
    except (TypeError, ValueError):
        return None


def _apply_to_choices(raw, text_fixer):
    choices = _choices_to_list(raw)
    if not choices:
        return None, False
    changed = False
    new_list = []
    for c in choices:
        if not isinstance(c, dict):
            new_list.append(c)
            continue
        txt = c.get("text") or ""
        new_txt = text_fixer(txt)
        if new_txt != txt:
            changed = True
        new_c = dict(c)
        new_c["text"] = new_txt
        new_list.append(new_c)
    if not changed:
        return None, False
    return json.dumps(new_list, ensure_ascii=False), True


def _fix_one_question(conn, qid: int, q_text: str, choices_raw,
                      fix_nested, fix_tokens) -> tuple[bool, bool]:
    q_changed = False
    if q_text:
        new_q = fix_tokens(fix_nested(q_text))
        if new_q != q_text:
            _exec_write(
                conn, "UPDATE questions SET question_text=? WHERE question_id=?",
                (new_q, qid),
            )
            q_changed = True
    new_choices, ch_changed = _apply_to_choices(
        choices_raw, lambda t: fix_tokens(fix_nested(t))
    )
    if ch_changed:
        if hasattr(conn, "_conn") and hasattr(conn._conn, "cursor"):
            cur = conn._conn.cursor()
            cur.execute(
                "UPDATE questions SET choices=%s::jsonb WHERE question_id=%s",
                (new_choices, qid),
            )
            try:
                conn._conn.commit()
            except Exception:
                pass
        else:
            _exec_write(
                conn, "UPDATE questions SET choices=? WHERE question_id=?",
                (new_choices, qid),
            )
    return q_changed, ch_changed


def auto_fix_render_errors() -> dict:
    """KaTeX 렌더 에러 중 "확실하게 안전한" 10종 패턴만 자동 복구.

    scripts/fix_katex_render_errors.py — 2026-12-03 전수스캔(수식 471만여건)에서
    수정 전/후 다시 렌더 체크해 회귀 0건 확인된 규칙만 모은 것. 괄호(\\left/\\right)
    중첩이 꼬인 나머지 실패는 정규식 하나로 안전하게 못 고쳐서(단순 치환 시 이미
    멀쩡한 `\\left...\\right` 쌍까지 잘못 건드릴 위험 실측 확인) 별도로
    auto_fix_leftright_errors()가 "후보생성+실제렌더검증" 방식으로 처리한다.
    """
    from fix_katex_render_errors import fix_field, fix_choices

    conn = db_service.get_dedicated_connection()
    try:
        q_updates = []
        ch_updates = []
        rows = conn.execute(
            "SELECT question_id, question_text, choices FROM questions"
        ).fetchall()
        for r in rows:
            qid, txt, ch_raw = r[0], r[1], r[2]
            if txt:
                new_txt = fix_field(txt)
                if new_txt != txt:
                    q_updates.append((qid, new_txt))
            new_ch, ch_changed = fix_choices(ch_raw)
            if ch_changed:
                ch_updates.append((qid, new_ch))

        s_updates = []
        rows = conn.execute("SELECT solution_id, solution_text FROM solutions").fetchall()
        for r in rows:
            sid, txt = r[0], r[1]
            if not txt:
                continue
            new_txt = fix_field(txt)
            if new_txt != txt:
                s_updates.append((sid, new_txt))

        n_q = _batch_update(conn, "questions", "question_id", "question_text", q_updates)
        n_s = _batch_update(conn, "solutions", "solution_id", "solution_text", s_updates)
        n_ch = _batch_update(conn, "questions", "question_id", "choices", ch_updates, jsonb=True)
    finally:
        db_service.close_dedicated_connection(conn)

    return {"questions_fixed": n_q, "solutions_fixed": n_s, "choices_fixed": n_ch}


def auto_fix_leftright_errors() -> dict:
    """`\\left`/`\\right` 괄호쌍이 꼬여 렌더 실패하는 수식을, 정규식 추측이
    아니라 "후보 생성 → 실제 katex.renderToString 으로 렌더 → 성공하는 것만
    채택"하는 방식(scripts/explore_leftright_repair.py)으로 복구한다.

    Node.js + katex가 컨테이너에 있어야 동작한다(backend/Dockerfile —
    scripts/package.json 로 katex만 따로 설치). 못 찾으면(로컬 개발 환경 등)
    조용히 0건으로 건너뛴다 — 이 기능이 없어도 검수 페이지의 나머지 기능은
    정상 동작해야 한다(2026-08-15 "검수 페이지가 전체 응답 불가" 사고 이후
    원칙 — 무거운/불안정할 수 있는 작업이 전체를 막으면 안 됨).

    같은 문구가 한 필드 안에 2번 이상 반복돼 "어느 자리인지" 특정 못 하는
    경우는 건드리지 않고 건너뛴다(scripts/apply_leftright_fixes.py 와 동일한
    안전장치 — 모호하면 적용 안 함).
    """
    import shutil
    if shutil.which("node") is None:
        return {"questions_fixed": 0, "solutions_fixed": 0, "choices_fixed": 0}

    from explore_leftright_repair import gen_candidates, render_check_batch
    from scan_render_errors import extract_segments, choices_texts

    conn = db_service.get_dedicated_connection()
    try:
        questions = conn.execute(
            "SELECT question_id, question_text, choices FROM questions"
        ).fetchall()
        solutions = conn.execute(
            "SELECT solution_id, question_id, solution_text FROM solutions"
        ).fetchall()
    finally:
        db_service.close_dedicated_connection(conn)

    # (row_key, field, segment_text) 전부 모아 한 번에 배치 렌더 체크
    items: list[tuple[tuple, str, str]] = []  # (row_key, field, latex)
    for r in questions:
        qid, txt, ch_raw = r[0], r[1], r[2]
        for seg in extract_segments(txt, raw=True):
            items.append((("q", qid), "question_text", seg))
        for i, ctext in enumerate(choices_texts(ch_raw)):
            for seg in extract_segments(ctext, raw=True):
                items.append((("q", qid), f"choice[{i}]", seg))
    for r in solutions:
        sid, _qid, txt = r[0], r[1], r[2]
        for seg in extract_segments(txt, raw=True):
            items.append((("s", sid), "solution_text", seg))

    if not items:
        return {"questions_fixed": 0, "solutions_fixed": 0, "choices_fixed": 0}

    try:
        ok = render_check_batch([seg for _, _, seg in items])
    except Exception:
        return {"questions_fixed": 0, "solutions_fixed": 0, "choices_fixed": 0}

    fail_idx = [i for i, o in enumerate(ok) if not o]
    if not fail_idx:
        return {"questions_fixed": 0, "solutions_fixed": 0, "choices_fixed": 0}

    # 후보 생성 → 배치 렌더 체크 → 실패 항목마다 첫 성공 후보만 채택
    flat_cands: list[str] = []
    owner: list[int] = []
    per_fail_cands: dict[int, list[str]] = {}
    for i in fail_idx:
        cands = gen_candidates(items[i][2])
        if cands:
            per_fail_cands[i] = cands
            for c in cands:
                owner.append(i)
                flat_cands.append(c)

    resolved: dict[int, str] = {}  # items 인덱스 -> 복구된 텍스트
    if flat_cands:
        try:
            cand_ok = render_check_batch(flat_cands)
        except Exception:
            return {"questions_fixed": 0, "solutions_fixed": 0, "choices_fixed": 0}
        for i, (fi, cand) in enumerate(zip(owner, flat_cands)):
            if cand_ok[i] and fi not in resolved:
                resolved[fi] = cand

    if not resolved:
        return {"questions_fixed": 0, "solutions_fixed": 0, "choices_fixed": 0}

    # (row_key, field) 별로 (before, after) 묶어서 "정확히 1번만 등장할 때만" 적용
    by_row_field: dict[tuple, list[tuple[str, str]]] = {}
    for i, after in resolved.items():
        row_key, field, before = items[i]
        by_row_field.setdefault((row_key, field), []).append((before, after))

    def _apply_pairs(text: str, pairs: list[tuple[str, str]]) -> str:
        """같은 before 가 여러 번 들어오면(같은 깨진 문구가 한 필드에 반복)
        전부 같은 after 로 수렴하는지 확인한 뒤 전체 치환한다 — 렌더체크가
        순수하게 텍스트만으로 판정해 같은 입력엔 항상 같은 출력이 나오므로
        "어느 자리인지 모호"한 게 아니다(scripts/apply_leftright_fixes.py::
        apply_to_text() 와 동일 로직, 2026-12-05 실측 확인)."""
        before_to_afters: dict[str, set[str]] = {}
        order: list[str] = []
        for before, after in pairs:
            if before not in before_to_afters:
                order.append(before)
                before_to_afters[before] = set()
            before_to_afters[before].add(after)

        # 서로 다른 before 끼리 포함관계면 치환 순서에 따라 교차오염된다(실제
        # 사례로 확인, 2026-12-05 교차검수 — scripts/apply_leftright_fixes.py::
        # apply_to_text() 와 동일 가드) — 이런 그룹은 통째로 건너뛴다.
        if len(order) > 1:
            for i in range(len(order)):
                for j in range(len(order)):
                    if i != j and order[i] in order[j]:
                        return text

        for before in order:
            afters = before_to_afters[before]
            if len(afters) == 1 and text.count(before) > 0:
                text = text.replace(before, next(iter(afters)))
        return text

    q_by_id = {r[0]: r for r in questions}
    s_by_id = {r[0]: r for r in solutions}

    q_updates: list[tuple] = []
    ch_updates: list[tuple] = []
    s_updates: list[tuple] = []
    touched_choices: dict = {}  # qid -> 현재까지 수정중인 choices list

    for (row_key, field), pairs in by_row_field.items():
        kind, rid = row_key
        if kind == "s":
            _, _, txt = s_by_id[rid]
            new_txt = _apply_pairs(txt, pairs)
            if new_txt != txt:
                s_updates.append((rid, new_txt))
            continue

        qid, txt, ch_raw = q_by_id[rid]
        if field == "question_text":
            new_txt = _apply_pairs(txt, pairs)
            if new_txt != txt:
                q_updates.append((qid, new_txt))
        elif field.startswith("choice["):
            idx = int(field[len("choice["):-1])
            items_list = touched_choices.get(qid)
            if items_list is None:
                try:
                    items_list = json.loads(ch_raw) if isinstance(ch_raw, str) else (ch_raw or [])
                except (TypeError, ValueError):
                    items_list = None
            if not isinstance(items_list, list) or idx >= len(items_list):
                continue
            old_text = items_list[idx].get("text") or "" if isinstance(items_list[idx], dict) else ""
            new_text = _apply_pairs(old_text, pairs)
            if new_text != old_text and isinstance(items_list[idx], dict):
                items_list[idx] = {**items_list[idx], "text": new_text}
                touched_choices[qid] = items_list

    for qid, items_list in touched_choices.items():
        ch_updates.append((qid, json.dumps(items_list, ensure_ascii=False)))

    conn = db_service.get_dedicated_connection()
    try:
        n_q = _batch_update(conn, "questions", "question_id", "question_text", q_updates)
        n_s = _batch_update(conn, "solutions", "solution_id", "solution_text", s_updates)
        n_ch = _batch_update(conn, "questions", "question_id", "choices", ch_updates, jsonb=True)
    finally:
        db_service.close_dedicated_connection(conn)

    return {"questions_fixed": n_q, "solutions_fixed": n_s, "choices_fixed": n_ch}


def auto_fix_structural() -> dict:
    from fix_nested_boxes import fix_text as fix_nested
    from fix_unmapped_hwp_tokens import fix_text as fix_tokens

    conn = db_service.get_dedicated_connection()
    try:
        q_updates = []
        ch_updates = []
        rows = conn.execute(
            "SELECT question_id, question_text, choices FROM questions"
        ).fetchall()
        for r in rows:
            qid, txt, ch_raw = r[0], r[1], r[2]
            if txt:
                new = fix_nested(txt)
                new = fix_tokens(new)
                if new != txt:
                    q_updates.append((qid, new))
            new_ch, ch_changed = _apply_to_choices(
                ch_raw, lambda t: fix_tokens(fix_nested(t))
            )
            if ch_changed:
                ch_updates.append((qid, new_ch))

        s_updates = []
        rows = conn.execute("SELECT solution_id, solution_text FROM solutions").fetchall()
        for r in rows:
            sid, txt = r[0], r[1]
            if not txt:
                continue
            new = fix_nested(txt)
            new = fix_tokens(new)
            if new != txt:
                s_updates.append((sid, new))

        n_q = _batch_update(conn, "questions", "question_id", "question_text", q_updates)
        n_s = _batch_update(conn, "solutions", "solution_id", "solution_text", s_updates)
        n_ch = _batch_update(conn, "questions", "question_id", "choices", ch_updates, jsonb=True)
    finally:
        db_service.close_dedicated_connection(conn)

    return {"questions_fixed": n_q, "solutions_fixed": n_s, "choices_fixed": n_ch}


def _apply_mappings_bulk(tokens_actions: dict) -> dict:
    """여러 토큰을 한 번의 테이블 스캔으로 일괄 치환.

    토큰마다 apply_user_mapping()을 반복 호출하면 토큰 수 × (questions+solutions+choices)
    LIKE 전체 스캔이 되어, 원격 Postgres 에서는 토큰 수십~수백 개만 되어도 수 분~수십 분이
    걸려 사실상 요청이 응답하지 않는 것처럼 보인다 (로컬 SQLite 기준 토큰당 약 1초).
    전체 로우를 테이블당 딱 한 번만 읽어, 모든 토큰을 하나의 정규식으로 동시에 치환한다
    (auto_fix_structural()과 동일한 단일 스캔 패턴).
    tokens_actions: {token: (action, latex)}
    """
    conn = db_service.get_dedicated_connection()
    try:
        all_tokens = list(tokens_actions.keys())
        if all_tokens:
            placeholders = ",".join("?" * len(all_tokens))
            try:
                conn.execute(
                    f"DELETE FROM user_token_mappings WHERE token IN ({placeholders})",
                    tuple(all_tokens),
                )
            except Exception:
                pass
            values_sql = ",".join(["(?, ?, ?)"] * len(all_tokens))
            params = []
            for t in all_tokens:
                action, latex = tokens_actions[t]
                params += [t, action, latex if action == "map" else ""]
            _exec_write(
                conn,
                f"INSERT INTO user_token_mappings (token, action, latex) VALUES {values_sql}",
                tuple(params),
            )

        to_sub = {
            t: (a, latex if a == "map" else "")
            for t, (a, latex) in tokens_actions.items() if a in ("map", "remove")
        }
        if not to_sub:
            return {"affected_total": 0}

        alternation = "|".join(re.escape(t) for t in sorted(to_sub, key=len, reverse=True))
        pattern = re.compile(rf"(?<![A-Za-z\\])({alternation})(?![A-Za-z])")

        def _sub(text: str) -> str:
            return pattern.sub(lambda m: to_sub[m.group(1)][1], text)

        q_rows = conn.execute("SELECT question_id, question_text FROM questions").fetchall()
        q_updates = [
            (qid, _sub(txt)) for qid, txt in q_rows if txt and pattern.search(txt)
        ]
        n_q = _batch_update(conn, "questions", "question_id", "question_text", q_updates)

        s_rows = conn.execute("SELECT solution_id, solution_text FROM solutions").fetchall()
        s_updates = [
            (sid, _sub(txt)) for sid, txt in s_rows if txt and pattern.search(txt)
        ]
        n_s = _batch_update(conn, "solutions", "solution_id", "solution_text", s_updates)

        ch_rows = conn.execute("SELECT question_id, choices FROM questions").fetchall()
        ch_updates = []
        for qid, raw in ch_rows:
            new_ch, changed = _apply_to_choices(raw, _sub)
            if changed:
                ch_updates.append((qid, new_ch))
        n_ch = _batch_update(conn, "questions", "question_id", "choices", ch_updates, jsonb=True)

        return {"affected_total": n_q + n_s + n_ch}
    finally:
        db_service.close_dedicated_connection(conn)


def _current_bare_words() -> list:
    """캐시된 bare_words 목록 (스캔을 다시 돌리지 않고 최근 스캔 결과 재사용)."""
    if _bare_words_cache is None:
        get_scan()
    return _bare_words_cache[1]


def bulk_auto() -> dict:
    """"한 방 처리" — 사전+패턴+도형+그리스로 추천 있는 토큰 전부 자동 적용."""
    bare_words = _current_bare_words()
    tokens_actions: dict = {}
    for token, _ in bare_words:
        action, latex = lookup_token(token)
        if action is None and is_geometry_label(token):
            action, latex = "ignore", ""
        if action is None:
            continue
        tokens_actions[token] = (action, latex or "")

    result = _apply_mappings_bulk(tokens_actions)

    n_mapped = n_removed = n_ignored = 0
    mapped_examples: list[str] = []
    ignored_examples: list[str] = []
    for token, (action, latex) in tokens_actions.items():
        if action == "map":
            n_mapped += 1
            if len(mapped_examples) < 5:
                mapped_examples.append(f"{token} → {latex}")
        elif action == "remove":
            n_removed += 1
        else:
            n_ignored += 1
            if len(ignored_examples) < 5:
                ignored_examples.append(token)

    total_done = n_mapped + n_removed + n_ignored
    remaining = max(0, len(bare_words) - total_done)
    return {
        "mapped": n_mapped, "removed": n_removed, "ignored": n_ignored,
        "affected_total": result["affected_total"], "remaining": remaining,
        "mapped_examples": mapped_examples, "ignored_examples": ignored_examples,
    }


def bulk_manual(items: list[dict]) -> dict:
    """미상 dropdown 일괄 적용 — action이 '선택'이 아니고 (map 이면 latex 필수)인 항목만."""
    bare_words = _current_bare_words()
    tokens_actions: dict = {}
    for it in items:
        action = it.get("action")
        if not action or action == "선택":
            continue
        latex = (it.get("latex") or "").strip()
        if action == "map" and not latex:
            continue
        tokens_actions[it["token"]] = (action, latex)

    result = _apply_mappings_bulk(tokens_actions)
    n_done = len(tokens_actions)
    remaining = max(0, len(bare_words) - n_done)
    return {"done": n_done, "affected": result["affected_total"], "remaining": remaining}


def ignore_tokens_bulk(tokens: list[str]) -> int:
    """남은 미상 토큰 전체를 한 번에 ignore 처리 (배치 SQL 1회)."""
    if not tokens:
        return 0
    conn = db_service.get_connection()
    placeholders = ",".join("?" * len(tokens))
    try:
        conn.execute(
            f"DELETE FROM user_token_mappings WHERE token IN ({placeholders})",
            tuple(tokens),
        )
    except Exception:
        pass
    values_sql = ",".join(["(?, ?, ?)"] * len(tokens))
    params = []
    for t in tokens:
        params += [t, "ignore", ""]
    _exec_write(
        conn,
        f"INSERT INTO user_token_mappings (token, action, latex) VALUES {values_sql}",
        tuple(params),
    )
    return len(tokens)


# ─────────────────────────────────────────────────────────
# 신고함
# ─────────────────────────────────────────────────────────
def _iso(v):
    return v.isoformat() if hasattr(v, "isoformat") else v


def list_flagged() -> list[dict]:
    conn = db_service.get_connection()
    rows = conn.execute(
        "SELECT f.flag_id, f.question_id, f.flagged_at, f.reason, "
        "       q.school, q.year, q.semester, q.exam_type, q.question_number, "
        "       q.chapter, q.question_text "
        "FROM flagged_problems f "
        "JOIN questions q ON f.question_id = q.question_id "
        "WHERE f.resolved = 0 "
        "ORDER BY f.flagged_at DESC"
    ).fetchall()
    out = []
    for r in rows:
        d = dict(r)
        d["flagged_at"] = _iso(d["flagged_at"])
        out.append(d)
    return out


def fix_flagged_one(flag_id: int) -> None:
    from fix_nested_boxes import fix_text as fix_nested
    from fix_unmapped_hwp_tokens import fix_text as fix_tokens

    conn = db_service.get_connection()
    row = conn.execute(
        "SELECT f.question_id, q.question_text, q.choices "
        "FROM flagged_problems f JOIN questions q ON f.question_id = q.question_id "
        "WHERE f.flag_id = ?",
        (flag_id,),
    ).fetchone()
    if not row:
        return
    _fix_one_question(
        conn, row["question_id"], row["question_text"] or "", row["choices"],
        fix_nested, fix_tokens,
    )


def resolve_flagged(flag_id: int) -> None:
    conn = db_service.get_connection()
    _exec_write(conn, "UPDATE flagged_problems SET resolved=1 WHERE flag_id=?", (flag_id,))


def fix_all_flagged() -> dict:
    from fix_nested_boxes import fix_text as fix_nested
    from fix_unmapped_hwp_tokens import fix_text as fix_tokens

    conn = db_service.get_connection()
    rows = conn.execute(
        "SELECT f.flag_id, f.question_id, q.question_text, q.choices "
        "FROM flagged_problems f JOIN questions q ON f.question_id = q.question_id "
        "WHERE f.resolved = 0"
    ).fetchall()
    n_fixed = 0
    n_failed = 0
    for r in rows:
        try:
            _fix_one_question(
                conn, r["question_id"], r["question_text"] or "", r["choices"],
                fix_nested, fix_tokens,
            )
            _exec_write(
                conn, "UPDATE flagged_problems SET resolved=1 WHERE flag_id=?",
                (r["flag_id"],),
            )
            n_fixed += 1
        except Exception:
            n_failed += 1
    return {"fixed": n_fixed, "failed": n_failed}
