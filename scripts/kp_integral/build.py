"""KERNEL POINT 적분 교재 조판 — HWPX 원본 → KaTeX 렌더 → A4 PDF (KERNEL POINT Vol.3 함수와 동일 하우스 스타일).

파이프라인: parse(수식 전처리 포함) → 그림 추출/자르기 → HTML 카드 → 높이 측정 → 2단4분할 배치 → 페이지별 PDF → 합본.
수식은 node + KaTeX 로 서버측 렌더(throwOnError)해 오류를 빌드 단계에서 차단한다.
산출물(PDF)만 만들고 DB는 건드리지 않는다.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent.parent))
import fitz  # noqa: E402
from PIL import Image  # noqa: E402

import kp_integral.parse as K  # noqa: E402
from kp_integral.hwp_fix import apply_book_fixes, display_tex, fix_inline_images, fix_leading_images  # noqa: E402

KATEX_DIR = HERE.parent.parent / "frontend" / "node_modules" / "katex"
FONT_DIR = Path.home() / "Library" / "Fonts"
NAVY, ORANGE = "#1b2a55", "#c96a1e"

# ---- 지오메트리 (pt) ----
PW, PH = 595.28, 841.89
MX = 40.0                    # 좌우 여백
COLW = 247.0                 # 단 폭
GAP = PW - 2 * MX - 2 * COLW  # 단 간격
CT, CH = 70.0, 738.0         # 본문 영역 top/height
SLOT = CH / 2
KP_H = 30.0                  # KEY POINT 박스 + 여백
WIDE_W = 2 * COLW + GAP

BOOK = "적분"
BOOKFULL = "미적분1 · 적분"
CHAPTERS = [("부정적분", 1), ("정적분", 30), ("넓이", 121), ("Challenge", 163)]  # (이름, 시작 문항번호)
ROMAN = ["I", "II", "III", "IV", "V", "VI"]
CIRC = "①②③④⑤"


# =============================================================== 수식 (KaTeX)
_KATEX_JS = r"""
const katex=require(process.argv[2]);
const spans=JSON.parse(require('fs').readFileSync(process.argv[3],'utf8'));
const out=[];const errs=[];
spans.forEach((tex,i)=>{
  try{ out.push(katex.renderToString(tex,{throwOnError:true,strict:'ignore',displayMode:false,output:'html'})); }
  catch(e){ out.push(''); errs.push([i,String(e.message).slice(0,200)]); }
});
require('fs').writeFileSync(process.argv[4],JSON.stringify({out,errs}));
"""


def katex_batch(texs: list[str], work: Path) -> dict[str, str]:
    js = work / "katex_batch.js"
    js.write_text(_KATEX_JS, encoding="utf8")
    inp, outp = work / "katex_in.json", work / "katex_out.json"
    disp = [display_tex(t) for t in texs]  # 조판용 정리(단순 괄호 평문화, \\dfrac→\\frac)
    inp.write_text(json.dumps(disp, ensure_ascii=False), encoding="utf8")
    subprocess.run(["node", str(js), str(KATEX_DIR), str(inp), str(outp)], check=True)
    res = json.loads(outp.read_text(encoding="utf8"))
    if res["errs"]:
        for i, m in res["errs"][:20]:
            print("KATEX ERROR:", disp[i][:120], "||", m, file=sys.stderr)
        raise SystemExit(f"KaTeX 오류 {len(res['errs'])}건 — 빌드 중단")
    return dict(zip(texs, res["out"]))


# =============================================================== 그림
def extract_images(hwpx: str, outdir: Path) -> None:
    outdir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(hwpx) as z:
        for n in z.namelist():
            if n.startswith("BinData/"):
                stem = Path(n).stem
                dst = outdir / f"{stem}.jpg"
                if dst.exists():
                    continue
                with z.open(n) as f:
                    im = Image.open(f)
                    im.load()
                    if im.mode in ("RGBA", "LA", "P"):
                        im = im.convert("RGBA")
                        bg = Image.new("RGB", im.size, "white")
                        bg.paste(im, mask=im.split()[-1])
                        im = bg
                    else:
                        im = im.convert("RGB")
                    im.save(dst, quality=90, subsampling=0, optimize=True)  # 스캔 도판 — 고품질 JPEG 로 용량 절감


def image_path(ref: str, imgdir: Path) -> Path:
    base, _, crop = ref.partition("@")
    src = imgdir / f"{base}.jpg"
    if not crop:
        return src
    l, t, r, b = (float(x) for x in crop.split(","))
    dst = imgdir / f"{base}_crop_{crop.replace(',', '_')}.jpg"
    if not dst.exists():
        im = Image.open(src)
        W, H = im.size
        im.crop((round(l * W), round(t * H), round(r * W), round(b * H))).save(dst, quality=90, subsampling=0, optimize=True)
    return dst


# =============================================================== 텍스트 → HTML
class Ctx:
    def __init__(self, math: dict[str, str], imgdir: Path, sizes: dict, scale: float):
        self.math, self.imgdir, self.sizes, self.scale = math, imgdir, sizes, scale


_BOX_TOK = re.compile(r"<<BOX_START>>|<<BOX_END>>")


def parse_boxes(t: str):
    """텍스트 → [str | ('box', [...])] 트리."""
    root: list = []
    stack = [root]
    pos = 0
    for m in _BOX_TOK.finditer(t):
        if m.start() > pos:
            stack[-1].append(t[pos:m.start()])
        if m.group(0) == "<<BOX_START>>":
            node = ("box", [])
            stack[-1].append(node)
            stack.append(node[1])
        elif len(stack) > 1:
            stack.pop()
        pos = m.end()
    if pos < len(t):
        stack[-1].append(t[pos:])
    return root


def _norm(s: str) -> str:
    return re.sub(r"\s+", "", s)


def norm_math(t: str) -> str:
    """$...$ 수식 안의 원본 줄바꿈은 공백으로 (줄 단위 처리 시 $ 짝이 깨지지 않게)."""
    parts = t.split("$")
    for i in range(1, len(parts), 2):
        parts[i] = re.sub(r"\s*\n\s*", " ", parts[i])
    return "$".join(parts)


def collect_math(t: str, bag: set):
    t = norm_math(t)
    parts = t.split("$")
    for i in range(1, len(parts), 2):
        bag.add(parts[i])


_ARROWFIX = None


def inline(t: str, ctx: Ctx) -> str:
    """수식($..$)·그림(<<IMG>>)을 HTML 로. 줄바꿈은 <br>."""
    parts = t.split("$")
    out = []
    for i, p in enumerate(parts):
        if i % 2 == 1:
            out.append(ctx.math[p])
        else:
            out.append(_text_with_imgs(p, ctx))
    s = "".join(out)
    s = re.sub(r"(<br>\s*){3,}", "<br><br>", s)
    return s


def _text_with_imgs(p: str, ctx: Ctx) -> str:
    pieces = re.split(r"(<<IMG:[^>]+>>)", p)
    out = []
    for pc in pieces:
        m = re.fullmatch(r"<<IMG:([^>]+)>>", pc)
        if m:
            out.append(img_html(m.group(1), ctx))
        else:
            out.append(html.escape(pc).replace("\n", "<br>").replace("\t", "<span class='tb'></span>"))
    return "".join(out)


def img_html(ref: str, ctx: Ctx, w_override: float | None = None) -> str:
    if ref.split("@")[0] == "image71":  # '다른풀이' 적록 배너 → 하우스 배지
        return '<span class="altsol">다른풀이</span>'
    path = image_path(ref, ctx.imgdir)
    w = w_override
    if w is None:
        sz = ctx.sizes.get(ref)
        w = (sz[0] * ctx.scale) if sz else 120
        w = max(60.0, min(w, COLW - 14))
    return f'<img class="fig" style="width:{w:.0f}pt" src="file://{path}">'


def _table_html(lines: list[str], ctx: Ctx) -> str:
    rows = []
    for ln in lines:
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        rows.append(cells)
    rows = [r for r in rows if not all(re.fullmatch(r"-{3,}", c) or c == "" for c in r) or any(c for c in r)]
    rows = [r for r in rows if not all(re.fullmatch(r"-{3,}", c) for c in r)]
    if rows and all(c == "" for c in rows[0]):
        rows = rows[1:]
    body = "".join(
        "<tr>" + "".join(f"<td{'' if '$' in c else ' class=tx'}>{inline(c, ctx)}</td>" for c in r) + "</tr>" for r in rows
    )
    return f'<table class="soltbl">{body}</table>'


def block_atoms(text: str, ctx: Ctx) -> list[str]:
    """박스 밖 일반 텍스트 → 줄 단위 조각 목록 (표 마크다운은 한 조각)."""
    out, tbl = [], []

    def flush_tbl():
        if tbl:
            out.append(_table_html(tbl, ctx))
            tbl.clear()

    for ln in text.strip("\n").split("\n"):
        if ln.lstrip().startswith("|"):
            tbl.append(ln)
            continue
        flush_tbl()
        s_ = ln.strip(" \t")
        if not s_:
            if out and out[-1] != "<div class='gap'></div>":
                out.append("<div class='gap'></div>")
            continue
        out.append(f'<div class="ln">{inline(s_, ctx)}</div>')
    flush_tbl()
    while out and out[-1] == "<div class='gap'></div>":
        out.pop()
    return out


def block_html(text: str, ctx: Ctx) -> str:
    return "".join(block_atoms(text, ctx))


_BOGI = re.compile(r"(?=(?:ㄱ|ㄴ|ㄷ|ㄹ|ㅁ|ㅂ)\.\s)")


def box_html(children: list, ctx: Ctx) -> str:
    # 자식이 박스 하나뿐이면 이중 테두리 방지로 pass-through
    kids = [c for c in children if not (isinstance(c, str) and not c.strip())]
    if len(kids) == 1 and isinstance(kids[0], tuple):
        return box_html(kids[0][1], ctx)
    # '<보기>' 평문 중복 제거: 같은 박스 안에 항목 박스와 그 내용이 평문으로 또 있으면 평문을 버린다
    texts = [(i, _norm(_flat(c))) for i, c in enumerate(kids)]
    drop = set()
    for i, ci in enumerate(kids):
        for j, cj in enumerate(kids):
            if i == j or j in drop:
                continue
            ni, nj = texts[i][1], texts[j][1]
            if isinstance(ci, tuple) and isinstance(cj, str) and ni and len(ni) > 8 and ni in nj.replace("<보기>", ""):
                drop.add(j)
    parts = []
    for i, c in enumerate(kids):
        if i in drop:
            continue
        if isinstance(c, tuple):
            flat = _flat(c).strip()
            if flat == "<보기>":
                parts.append('<div class="bogi-label">&lt;보기&gt;</div>')
            else:
                parts.append(box_inner(c[1], ctx))
        else:
            parts.append(box_text(c, ctx))
    return f'<div class="condbox">{"".join(parts)}</div>'


def box_inner(children: list, ctx: Ctx) -> str:
    return "".join(box_text(c, ctx) if isinstance(c, str) else box_inner(c[1], ctx) for c in children)


def box_text(c: str, ctx: Ctx) -> str:
    c = c.strip("\n")
    if not c.strip():
        return ""
    if c.strip() == "<보기>":
        return '<div class="bogi-label">&lt;보기&gt;</div>'
    c = re.sub(r"^\s*<보기>\s*\n", "", c)
    if re.match(r"\s*ㄱ\.", c):  # 보기 항목: 항목마다 줄바꿈
        items = [x for x in _BOGI.split(c) if x.strip()]
        return "".join(f'<div class="bogi-item">{inline(x.strip(), ctx)}</div>' for x in items)
    return block_html(c, ctx)


def _flat(c) -> str:
    if isinstance(c, str):
        return c
    return "".join(_flat(x) for x in c[1])


def text_atoms(t: str, ctx: Ctx) -> list[str]:
    t = fix_inline_images(fix_leading_images(norm_math(t)))
    out: list[str] = []
    for n in parse_boxes(t):
        if isinstance(n, str):
            out += block_atoms(n, ctx)
        elif _norm(_flat(n)):
            out.append(box_html(n[1], ctx))
    while out and out[0] == "<div class='gap'></div>":
        out.pop(0)
    return out


def text_html(t: str, ctx: Ctx) -> str:
    return "".join(text_atoms(t, ctx))


def choices_html(choices: list[dict], ctx: Ctx) -> str:
    if not choices:
        return ""
    texts = [c["text"] for c in choices]
    all_img = all(re.fullmatch(r"\s*<<IMG:[^>]+>>\s*", x) for x in texts)
    cells = []
    for i, c in enumerate(choices):
        label = CIRC[c["number"] - 1]
        if all_img:
            ref = re.search(r"<<IMG:([^>]+)>>", c["text"]).group(1)
            sz = ctx.sizes.get(ref)
            w = 68.0
            cells.append(f'<div class="cg"><span class="cl">{label}</span><br>{img_html(ref, ctx, w)}</div>')
        else:
            plain = re.sub(r"\$[^$]*\$", "XX", c["text"])
            long_ = len(plain) > 22
            cells.append(f'<span class="ch{" chlong" if long_ else ""}"><span class="cl">{label}</span> {inline(norm_math(c["text"]), ctx)}</span>')
    cls = "choices grid" if all_img else "choices"
    return f'<div class="{cls}">{"".join(cells)}</div>'


def card_atoms(q: dict, ctx: Ctx) -> list[str]:
    chips = "".join(f'<span class="chip">{x}</span>' for x in ["1차", "2차", "3차", "O", "X"])
    head = f'<div class="qh"><span class="qn">{q["question_number"]}</span>{chips}</div>'
    body = [f'<div class="qbi">{x}</div>' for x in text_atoms(q["question_text"], ctx)]
    ch = choices_html(q["choices"], ctx)
    return [head] + body + ([ch] if ch else [])


def answer_label(q: dict) -> str:
    a = str(q["answer"]).strip()
    if q["answer_type"] == "choice" and a.isdigit() and 1 <= int(a) <= 5:
        return CIRC[int(a) - 1]
    return html.escape(a)


def sol_atoms(q: dict, ctx: Ctx) -> list[str]:
    head = (f'<div class="solnum"><span class="badge">문제 {q["question_number"]}</span>'
            f'<span class="sans">{answer_label(q)}</span></div>')
    return [head] + [f'<div class="sa">{x}</div>' for x in text_atoms(q["solution_text"], ctx)]


# =============================================================== CSS
def css() -> str:
    fd = str(FONT_DIR)
    return f"""
@font-face{{font-family:PL;font-weight:900;src:url('file://{fd}/Paperlogy-9Black.ttf')}}
@font-face{{font-family:PL;font-weight:800;src:url('file://{fd}/Paperlogy-8ExtraBold.ttf')}}
@font-face{{font-family:PL;font-weight:400;src:url('file://{fd}/Paperlogy-4Regular.ttf')}}
@page{{size:{PW}pt {PH}pt;margin:0}}
html,body{{margin:0;padding:0;background:#fff}}
body{{font-family:"Apple SD Gothic Neo","Noto Sans KR",sans-serif;color:#111;word-break:keep-all;overflow-wrap:break-word}}
.page{{position:relative;width:{PW}pt;height:{PH}pt;overflow:hidden;page-break-after:always;background:#fff}}
.abs{{position:absolute;white-space:nowrap;line-height:1}}
/* 러닝 헤더 / 푸터 / 우측 탭 */
.rh-l{{left:{MX}pt;top:40pt;font:800 9pt PL;color:{NAVY}}}
.rh-r{{right:{MX}pt;top:40pt;font:800 9pt PL;color:{NAVY}}}
.rline{{position:absolute;left:{MX}pt;right:{MX}pt;top:56pt;height:1.2pt;background:{NAVY}}}
.pn{{position:absolute;left:0;right:0;top:822pt;text-align:center;font:400 7.5pt PL;color:#6b7280}}
.rtab{{position:absolute;right:15pt;top:90pt;writing-mode:vertical-rl;font:800 6.5pt PL;letter-spacing:.2em;color:#6b7280;border-left:.8pt solid #9aa3b5;padding-left:4pt;white-space:nowrap}}
.vdiv{{position:absolute;left:{PW/2}pt;top:{CT}pt;height:{CH}pt;border-left:.6pt dotted #c7ccd6}}
.col{{position:absolute;top:{CT}pt;height:{CH}pt;width:{COLW}pt}}
.c1{{left:{MX}pt;padding-right:14pt;box-sizing:border-box}}
.c2{{left:{MX+COLW+GAP}pt;padding-left:14pt;box-sizing:border-box}}
.wide{{position:absolute;left:{MX}pt;top:{CT}pt;width:{WIDE_W}pt;height:{CH}pt}}
.slot{{position:absolute;left:0;right:0;box-sizing:border-box}}
/* 카드 */
.card{{height:100%;display:flex;flex-direction:column}}
.qh{{display:flex;align-items:center;gap:4pt;margin-bottom:7pt;flex-wrap:nowrap}}
.qn{{font:800 12.5pt PL;color:#111;margin-right:3pt}}
.chip{{font:400 5.4pt PL;border:.6pt solid #8f98ab;border-radius:2pt;padding:1.2pt 3.4pt;color:#5b6475;line-height:1}}
.qb,.qbi,.sbody{{font-size:10.3pt;line-height:1.72;word-break:keep-all;overflow-wrap:break-word}}
.ln{{margin:0}}
/* 수식 크기: KaTeX 기본 1.21em → 0.968em (Vol.3 함수와 동일, 본문 10.3pt 기준 수식 약 10pt) */
.katex{{font-size:.968em !important}}
.gap{{height:5pt}}
.tb{{display:inline-block;width:14pt}}
.sa{{font-size:9.4pt;line-height:1.66;word-break:keep-all;overflow-wrap:break-word}}
.sa .fig{{margin:5pt 0}}
.colflow{{display:flex;flex-direction:column}}
.soltop{{margin-top:15pt}}
.fig{{display:block;margin:6pt 0}}
.kp{{margin-top:auto;padding-top:6pt}}
.kp-box{{background:#fdf3e4;border:1pt solid {ORANGE};border-radius:6pt;height:24pt;box-sizing:border-box;padding:0 8pt;display:flex;align-items:center}}
.pill{{background:{NAVY};color:#fff;font:800 6.5pt PL;border-radius:10pt;padding:3pt 9pt;line-height:1;letter-spacing:.06em}}
/* 선지 */
.choices{{display:flex;flex-wrap:wrap;gap:3pt 12pt;margin-top:8pt;font-size:10pt}}
.ch{{white-space:nowrap}} .chlong{{flex-basis:100%;white-space:normal}}
.cl{{font-size:10pt;margin-right:2pt}}
.choices.grid{{gap:6pt 0;justify-content:flex-start}} .cg{{flex:0 0 33%;font-size:10pt}} .cg .fig{{margin:2pt 0}}
/* 조건/보기 박스, 표 */
.condbox{{border:.9pt solid {NAVY};border-radius:3pt;padding:5pt 8pt;margin:5pt 0;background:#fff}}
.bogi-label{{text-align:center;font-weight:700;margin-bottom:2pt}}
.bogi-item{{display:block}}
.soltbl{{border-collapse:collapse;margin:4pt 0;font-size:10pt;max-width:100%}}
.soltbl td{{border:.6pt solid #9aa3b5;padding:2pt 6pt;text-align:center}}
.soltbl td.tx{{white-space:nowrap}}
.altsol{{display:inline-block;background:{ORANGE};color:#fff;font:800 7.5pt PL;border-radius:9pt;padding:2.5pt 9pt;margin:3pt 0;line-height:1}}
/* 해설 */
.sol{{position:absolute}}
.solnum{{display:flex;align-items:center;gap:7pt;margin-bottom:5pt}}
.badge{{background:{ORANGE};color:#fff;font:800 8pt PL;border-radius:9pt;padding:3pt 9pt;line-height:1}}
.sans{{font-size:10.5pt;font-weight:600}}
/* 측정용 */
.mbox{{position:absolute;left:-9999pt;top:0;visibility:hidden}}
/* POINT NOTE */
.ntitle{{position:absolute;left:{MX}pt;top:74pt;font:800 13pt PL;color:{NAVY}}}
.nline{{position:absolute;left:{MX}pt;right:{MX}pt;height:0;border-top:.6pt solid #cfd4de}}
.nline.first{{border-top:1.4pt solid {NAVY}}}
/* 차례 / 빠른정답 */
.toc h1,.qa h1{{position:absolute;left:{MX}pt;top:46pt;margin:0;font:900 19pt PL;color:{NAVY}}}
.toc .row{{position:absolute;left:{MX}pt;right:{MX}pt;display:flex;justify-content:space-between;align-items:baseline;border-bottom:.6pt solid #d5dae3;padding-bottom:9pt;font:800 12.5pt PL;color:#222}}
.toc .row .p{{font:800 12.5pt PL;color:#111}}
.toc .row.ans{{color:{ORANGE}}} .toc .row.ans .p{{color:{ORANGE}}}
.qa table{{position:absolute;left:{MX}pt;top:104pt;width:{PW-2*MX}pt;border-collapse:collapse;table-layout:fixed}}
.qa td:nth-child(odd){{width:30pt}}
.qa td{{height:12.4pt;text-align:center;font-size:8pt;color:#555;border:.5pt solid #d9dde6;padding:0}}
.qa td.a{{font:800 9.5pt PL;color:{NAVY}}} .qa td.sh{{background:#f1eee6}}
""" + div_css()


def div_css() -> str:
    from make_kernel_integral_book import CSS as DIV
    t = DIV % dict(fd=str(FONT_DIR), rm=78, gx=98, gt=190, ts=44)
    return re.sub(r"@page\{[^}]*\}", "", t)


# =============================================================== 측정 (Playwright)
def shell(body: str, extra_css: str = "") -> str:
    return (
        "<!doctype html><html><head><meta charset='utf-8'>"
        f"<link rel='stylesheet' href='file://{KATEX_DIR}/dist/katex.min.css'>"
        f"<style>{css()}{extra_css}</style></head><body>{body}</body></html>"
    )


_WAIT_JS = """async()=>{await document.fonts.ready;
 await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));
 await document.fonts.ready; return true}"""


def measure(items: list[tuple[str, str, float]], work: Path, pw) -> dict[str, float]:
    """items: (id, inner_html, width_pt) → {id: height_pt}"""
    body = "<div class='mbox'>" + "".join(
        f"<div data-m id='{i}' style='width:{w}pt;position:relative'>{h}</div>" for i, h, w in items
    ) + "</div>"
    f = work / "measure.html"
    f.write_text(shell(body), encoding="utf8")
    page = pw.new_page()
    page.goto(f"file://{f}")
    page.evaluate(_WAIT_JS)
    res = page.evaluate("()=>[...document.querySelectorAll('[data-m]')].map(e=>[e.id,e.getBoundingClientRect().height])")
    page.close()
    return {i: h * 0.75 for i, h in res}


# =============================================================== 폭 맞춤 (넘치는 조각만 축소)
def fit_atoms(named: dict, width_pt: float, work: Path, pw) -> tuple[dict, int]:
    """줄바꿈이 불가능한 긴 수식/표가 단 폭을 넘으면 그 조각만 zoom 으로 줄인다. {key: [atom,...]} → 같은 구조."""
    body = "<div class='mbox'>"
    ids = []
    for key, atoms in named.items():
        for i, a in enumerate(atoms):
            ids.append((key, i))
            body += f"<div data-f id='f{len(ids) - 1}' style='width:{width_pt}pt;position:relative'>{a}</div>"
    body += "</div>"
    f = work / "fit.html"
    f.write_text(shell(body), encoding="utf8")
    page = pw.new_page()
    page.goto(f"file://{f}")
    page.evaluate(_WAIT_JS)
    ratios = page.evaluate("""()=>[...document.querySelectorAll('[data-f]')].map(w=>{
        const a=w.firstElementChild; if(!a) return 1;
        let sw=a.scrollWidth, cw=a.clientWidth||w.clientWidth;
        for(const k of a.querySelectorAll('.katex,table,img,.ch')){ const r=k.getBoundingClientRect(), wr=w.getBoundingClientRect(); sw=Math.max(sw, r.right-wr.left); }
        return sw>cw+0.5 ? cw/sw : 1 })""")
    page.close()
    out, n = {k: list(v) for k, v in named.items()}, 0
    for idx, ((key, i), r) in enumerate(zip(ids, ratios)):
        if r < 1:
            z = max(0.62, r * 0.985)
            if r < 0.62:
                print(f"경고: 문항 {key} 조각 {i} 가 너무 넓습니다 (비율 {r:.2f})", file=sys.stderr)
            out[key][i] = re.sub(r"^<(\w+)", lambda m: f'<{m.group(1)} style="zoom:{z:.3f}"', out[key][i], count=1)
            n += 1
    return out, n


# =============================================================== 배치
CW = COLW - 14  # 카드/해설 내용 폭 (한쪽 단)


def pack_cards(heights: dict, wide_heights: dict, qnums: list[int]):
    """한 챕터의 카드들 → 페이지 리스트. 각 페이지: list of (col, slot0, nslots|'wide', qnum)"""
    pages, cur, ptr = [], [], 0
    pos = [(0, 0), (0, 1), (1, 0), (1, 1)]
    half_max = SLOT - KP_H
    full_max = CH - KP_H

    def newpage():
        nonlocal cur, ptr
        if cur:
            pages.append(cur)
        cur, ptr = [], 0

    for n in qnums:
        h = heights[f"c{n}"]
        if h <= half_max:
            if ptr >= 4:
                newpage()
            cur.append((pos[ptr][0], pos[ptr][1], 1, n))
            ptr += 1
        elif h <= full_max:
            if ptr % 2 == 1:
                ptr += 1
            if ptr >= 4:
                newpage()
            cur.append((pos[ptr][0], 0, 2, n))
            ptr += 2
        else:
            hw = wide_heights[f"w{n}"]
            if hw > full_max:
                raise SystemExit(f"문항 {n} 이(가) 한 페이지 폭 기준으로도 넘칩니다 ({hw:.0f}pt > {full_max:.0f}pt)")
            newpage()
            cur.append((0, 0, "wide", n))
            ptr = 4
    newpage()
    return pages


SOL_GAP = 15.0


def measure_sols(atoms: dict[int, list[str]], work: Path, pw) -> dict[int, list[float]]:
    """해설 조각별 높이(pt, 마진 포함) — 각 조각은 컨테이너의 직계 자식."""
    body = "<div class='mbox'>" + "".join(
        f"<div data-s id='s{n}' class='colflow' style='width:{CW}pt'>{''.join(a)}</div>" for n, a in atoms.items()
    ) + "</div>"
    f = work / "measure_sol.html"
    f.write_text(shell(body), encoding="utf8")
    page = pw.new_page()
    page.goto(f"file://{f}")
    page.evaluate(_WAIT_JS)
    res = page.evaluate("""()=>[...document.querySelectorAll('[data-s]')].map(e=>[e.id,[...e.children].map(c=>{
        const cs=getComputedStyle(c); return c.getBoundingClientRect().height+parseFloat(cs.marginTop)+parseFloat(cs.marginBottom)})])""")
    page.close()
    return {int(i[1:]): [h * 0.75 for h in hs] for i, hs in res}


def pack_sol_flow(atoms_h: dict[int, list[float]], nums: list[int]):
    """해설을 책처럼 이어 흘린다: 한 해설이 단/쪽을 넘어가도 조각(줄·그림·박스) 단위로 이어짐.
    제목 배지는 첫 조각과 붙여 단 끝에 홀로 남지 않게 한다."""
    pages, cols, ci, y = [], [[], []], 0, 0.0

    def newpage():
        nonlocal cols, ci, y
        if cols[0] or cols[1]:
            pages.append(cols)
        cols, ci, y = [[], []], 0, 0.0

    def advance():
        nonlocal ci, y
        if ci == 0:
            ci, y = 1, 0.0
        else:
            newpage()

    for n in nums:
        hs = atoms_h[n]
        i, first = 0, True
        while i < len(hs):
            unit = [0, 1] if (i == 0 and len(hs) > 1) else [i]
            uh = sum(hs[k] for k in unit)
            if uh > CH:
                raise SystemExit(f"해설 {n} 의 조각 {unit} 이 한 단보다 큽니다 ({uh:.0f}pt)")
            gap = SOL_GAP if (first and y > 0) else 0.0
            if y + gap + uh > CH + 0.01:
                advance()
                gap = 0.0
            if gap:
                cols[ci].append(("gap", 0))
                y += gap
            for k in unit:
                cols[ci].append((n, k))
            y += uh
            i += len(unit)
            first = False
    newpage()
    return pages


# =============================================================== 페이지 HTML
def hdr(ci: int, pn: int) -> str:
    name = CHAPTERS[ci][0]
    return (
        f"<div class='abs rh-l'>{BOOK} · KERNEL POINT</div>"
        f"<div class='abs rh-r'>{ROMAN[ci]}. {html.escape(name)}</div><div class='rline'></div>"
        f"<div class='rtab'>{ROMAN[ci]}. {html.escape(name)}</div><div class='pn'>{pn}</div>"
    )


def kp_box() -> str:
    return "<div class='kp'><div class='kp-box'><span class='pill'>KEY POINT</span></div></div>"


def cards_page(ci: int, pn: int, placed, inner: dict, winner: dict) -> str:
    c1, c2, wide = [], [], []
    for col, s0, ns, n in placed:
        if ns == "wide":
            wide.append(f"<div class='card'>{winner[n]}{kp_box()}</div>")
            continue
        top = s0 * SLOT
        hgt = SLOT * ns
        cell = f"<div class='slot' style='top:{top}pt;height:{hgt}pt'><div class='card'>{inner[n]}{kp_box()}</div></div>"
        (c1 if col == 0 else c2).append(cell)
    body = hdr(ci, pn) + "<div class='vdiv'></div>"
    if wide:
        body = hdr(ci, pn) + f"<div class='wide'>{''.join(wide)}</div>"
    else:
        body += f"<div class='col c1'>{''.join(c1)}</div><div class='col c2'>{''.join(c2)}</div>"
    return f"<div class='page'>{body}</div>"


def note_page(ci: int, pn: int) -> str:
    lines = []
    top0, step = 112.0, 19.6
    for i in range(29):
        lines.append(f"<div class='nline{' first' if i == 0 else ''}' style='top:{top0 + i * step}pt'></div>")
    return f"<div class='page'>{hdr(ci, pn)}<div class='ntitle'>POINT NOTE</div>{''.join(lines)}</div>"


def sol_page(pn: int, cols, atoms: dict[int, list[str]]) -> str:
    def col_html(items):
        out = []
        for n, k in items:
            out.append(f"<div style='height:{SOL_GAP}pt'></div>" if n == "gap" else atoms[n][k])
        return "".join(out)

    return (
        "<div class='page'><div class='vdiv'></div>"
        f"<div class='col c1 colflow'>{col_html(cols[0])}</div>"
        f"<div class='col c2 colflow'>{col_html(cols[1])}</div>"
        f"<div class='pn'>{pn}</div></div>"
    )


def quick_page(pn: int, qs: list[dict]) -> str:
    rows = []
    per = 4
    nrows = (len(qs) + per - 1) // per
    for r in range(nrows):
        tds = []
        for c in range(per):
            i = r * per + c
            sh = " sh" if (r + c) % 2 else ""
            if i < len(qs):
                q = qs[i]
                tds.append(f"<td class='{sh.strip()}'>{q['question_number']}</td><td class='a{sh}'>{answer_label(q)}</td>")
            else:
                tds.append(f"<td class='{sh.strip()}'></td><td class='a{sh}'></td>")
        rows.append("<tr>" + "".join(tds) + "</tr>")
    return (
        f"<div class='page qa'><h1>빠른정답 — {BOOK}</h1>"
        f"<table>{''.join(rows)}</table><div class='pn'>{pn}</div></div>"
    )


def toc_page(entries: list[tuple[str, int, bool]]) -> str:
    rows = []
    top = 112.0
    for i, (name, p, ans) in enumerate(entries):
        rows.append(f"<div class='row{' ans' if ans else ''}' style='top:{top + i * 40}pt'><span>{html.escape(name)}</span><span class='p'>{p}</span></div>")
    return f"<div class='page toc'><h1>차례 — {BOOK}</h1>{''.join(rows)}</div>"


# =============================================================== PDF 렌더
def render_pdf(pages_html: list[str], out_pdf: Path, work: Path, pw, chunk: int = 10) -> None:
    docs = fitz.open()
    for i in range(0, len(pages_html), chunk):
        part = pages_html[i:i + chunk]
        f = work / f"chunk_{i // chunk:03d}.html"
        f.write_text(shell("".join(part)), encoding="utf8")
        page = pw.new_page()
        page.goto(f"file://{f}")
        page.evaluate(_WAIT_JS)
        tmp = work / f"chunk_{i // chunk:03d}.pdf"
        page.pdf(path=str(tmp), prefer_css_page_size=True, print_background=True,
                 margin=dict(top="0", bottom="0", left="0", right="0"))
        page.close()
        d = fitz.open(tmp)
        if d.page_count != len(part):
            raise SystemExit(f"청크 {i // chunk}: 페이지 수 불일치 {d.page_count} != {len(part)}")
        docs.insert_pdf(d)
    docs.save(out_pdf)


# =============================================================== 메인
def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hwpx", required=True)
    ap.add_argument("--ref-cover", required=True, help="표지 복제 원본 (미적분1 KERNEL POINT PDF)")
    ap.add_argument("--logo-from", default=str(Path.home() / "클로드교재" / "KERNEL_POINT_함수.pdf"),
                    help="뒤표지 로고를 추출할 기존 교재 PDF (마지막 쪽의 이미지)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--fig-scale", type=float, default=1.15)
    ap.add_argument("--sol-fig-scale", type=float, default=0.95)
    ap.add_argument("--limit", type=int, default=0, help="디버그: 앞 N문항만")
    a = ap.parse_args()
    work = Path(a.work)
    work.mkdir(parents=True, exist_ok=True)

    data = K.parse(a.hwpx)
    qs = data["questions"]
    apply_book_fixes(qs)
    if a.limit:
        qs = qs[:a.limit]
    nums = [int(q["question_number"]) for q in qs]
    assert nums == list(range(1, len(nums) + 1)), "문항 번호가 1..N 연속이 아닙니다"
    qmap = {int(q["question_number"]): q for q in qs}
    imgdir = work / "img"
    extract_images(a.hwpx, imgdir)

    # 수식 전수 렌더 (오류 0 게이트)
    bag: set = set()
    for q in qs:
        collect_math(q["question_text"], bag)
        collect_math(q["solution_text"], bag)
        for c in q["choices"]:
            collect_math(c["text"], bag)
    math = katex_batch(sorted(bag), work)
    print(f"수식 {len(bag)}종 KaTeX 렌더 OK (오류 0)")

    ctx = Ctx(math, imgdir, K.SIZES, a.fig_scale)
    ctx_s = Ctx(math, imgdir, K.SIZES, a.sol_fig_scale)
    chap_of = {}
    for ci, (_, start) in enumerate(CHAPTERS):
        for n in nums:
            if n >= start:
                chap_of[n] = ci
    catoms = {n: card_atoms(qmap[n], ctx) for n in nums}
    satoms = {n: sol_atoms(qmap[n], ctx_s) for n in nums}

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch()
        catoms, nfit_c = fit_atoms(catoms, CW, work, br)
        satoms, nfit_s = fit_atoms(satoms, CW, work, br)
        print(f"폭 맞춤(축소) 조각: 문항 {nfit_c}, 해설 {nfit_s}")
        inner = {n: "".join(catoms[n]) for n in nums}
        items = []
        for n in nums:
            items += [(f"c{n}", inner[n], CW), (f"w{n}", inner[n], WIDE_W)]
        H = measure(items, work, br)
        SH = measure_sols(satoms, work, br)
        card_pages = []
        for ci in range(len(CHAPTERS)):
            ns = [n for n in nums if chap_of[n] == ci]
            card_pages.append(pack_cards(H, H, ns) if ns else [])
        sol_pages = pack_sol_flow(SH, nums)

        # ---- 페이지 시퀀스 / 쪽번호
        seq = [("cover",), ("toc",)]
        for ci in range(len(CHAPTERS)):
            seq += [("div", ci), ("note", ci)] + [("cards", ci, pg) for pg in card_pages[ci]]
        seq.append(("ansdiv",))
        seq.append(("quick",))
        seq += [("sol", pg) for pg in sol_pages]
        seq.append(("back",))
        first_pn = {}
        for i, s in enumerate(seq):
            if s[0] == "div":
                first_pn[s[1]] = i + 1
            if s[0] == "ansdiv":
                first_pn["ans"] = i + 1
            if s[0] == "quick":
                first_pn["quick"] = i + 1

        html_pages = []
        for i, s in enumerate(seq):
            pn = i + 1
            k = s[0]
            if k == "toc":
                ent = [(f"{ROMAN[ci]}. {CHAPTERS[ci][0]}", first_pn[ci], False) for ci in range(len(CHAPTERS))]
                ent += [("정답 및 해설", first_pn["ans"], True), ("빠른정답", first_pn["quick"], False)]
                html_pages.append(toc_page(ent))
            elif k == "div":
                from make_kernel_integral_book import divider_html, spaced
                ci = s[1]
                html_pages.append(divider_html(spaced(f"CHAPTER · {ci + 1:02d}").replace("&nbsp;·&nbsp;", " · "),
                                               CHAPTERS[ci][0], spaced("INTEGRAL"), f"{ci + 1:02d}"))
            elif k == "note":
                html_pages.append(note_page(s[1], pn))
            elif k == "cards":
                html_pages.append(cards_page(s[1], pn, s[2], inner, inner))
            elif k == "ansdiv":
                from make_kernel_integral_book import divider_html, spaced
                html_pages.append(divider_html(spaced("ANSWER"), "정답 및 해설", spaced("SOLUTIONS"), "A"))
            elif k == "quick":
                html_pages.append(quick_page(pn, [qmap[n] for n in nums]))
            elif k == "sol":
                html_pages.append(sol_page(pn, s[1], satoms))
        mid_pdf = work / "mid.pdf"
        render_pdf(html_pages, mid_pdf, work, br)
        br.close()

    # ---- 합본: 표지 + 본문 + 뒤표지
    from make_kernel_integral_book import make_cover
    cover = make_cover(a.ref_cover, "미적분1_적분", 20)
    out = fitz.open()
    pg = out.new_page(width=PW, height=PH)
    pg.show_pdf_page(pg.rect, cover, 0)
    mid = fitz.open(mid_pdf)
    out.insert_pdf(mid)
    back = out.new_page(width=PW, height=PH)
    bg = (0.9569, 0.9451, 0.9176)
    back.draw_rect(back.rect, color=None, fill=bg)
    logo_src = fitz.open(a.logo_from)
    lp = logo_src[logo_src.page_count - 1]
    img = lp.get_images(full=True)[0]
    pix = fitz.Pixmap(logo_src, img[0])
    back.insert_image(fitz.Rect(272, 757, 555, 796), pixmap=pix)
    toc = [[1, "표지", 1]]
    for ci in range(len(CHAPTERS)):
        toc.append([1, f"{ROMAN[ci]}. {CHAPTERS[ci][0]}", first_pn[ci]])
    toc += [[1, "정답 및 해설", first_pn["ans"]], [1, "빠른정답", first_pn["quick"]]]
    out.set_toc(toc)
    out.save(a.out, garbage=3, deflate=True)
    print("saved", a.out, out.page_count, "pages")


if __name__ == "__main__":
    main()
