"""KERNEL POINT 적분 — 표지·챕터간지·정답및해설 간지 제작 + 합본.

입력: 사용자 본문 PDF (제목만 있는 챕터 표시 페이지 포함)
 - 표지: 미적분1_함수의극한_미분_KERNEL_POINT.pdf 1쪽을 복제, 부제만 교체(글씨 확대)
 - 챕터 표시 페이지는 삭제하고 같은 위치에 챕터간지(하우스 스타일)로 교체
 - 정답 및 해설 간지 신규 + 해설 첫 페이지의 '정답 및 해설' 배너 이미지 교체
산출물만 파일로 만들고 DB는 건드리지 않는다.
"""
from __future__ import annotations

import argparse
import tempfile
from pathlib import Path

import fitz
from playwright.sync_api import sync_playwright

FONT_DIR = Path.home() / "Library" / "Fonts"
NAVY = (0x23 / 255, 0x31 / 255, 0x5E / 255)
ORANGE = (0xC9 / 255, 0x6A / 255, 0x1E / 255)
BOOK = "적분"
ROMAN = ["I", "II", "III", "IV", "V", "VI"]


# ---------------------------------------------------------------- 표지
def make_cover(ref_pdf: str, subtitle: str, size: float) -> fitz.Document:
    src = fitz.open(ref_pdf)
    doc = fitz.open()
    doc.insert_pdf(src, from_page=0, to_page=0)
    page = doc[0]
    # 기존 부제 제거 (redaction은 큰 글자 KERNEL/POINT의 상자와 겹쳐 글자를 지우므로 콘텐츠 스트림에서 해당 텍스트 블록만 제거)
    import re
    xref = page.get_contents()[0]
    stream = doc.xref_stream(xref).decode("latin1")
    blocks = [m for m in re.finditer(r"BT\n/F7 16 Tf.*?ET", stream, re.S)]
    assert len(blocks) == 1, f"부제 블록 탐지 실패: {len(blocks)}"
    stream = stream[:blocks[0].start()] + stream[blocks[0].end():]
    doc.update_stream(xref, stream.encode("latin1"))
    # [참조 표지 전용 수치] 미적분1_함수의극한_미분_KERNEL_POINT.pdf 표지의 빨간 대각선 좌표
    # (선 시작 (137.03, 409.19), x+y=546.2). 다른 표지를 참조하면 이 값들을 다시 측정할 것.
    # 부제가 길어져도 폭 검사는 하지 않으므로 긴 부제는 육안 확인 필요.
    # 빨간 선(대각선) 시작점에 부제 시작을 맞추고, 글씨가 커진 만큼 선에서 수직으로 더 띄움
    # 선 시작 (137,409) → 기준선 좌표 u = (x-y)/√2 고정, 선과의 수직 간격 v = (x+y) 가 증가
    gap_pt = 14.0  # 글자 윗끝~선 사이 간격(원본 12pt 기준 약 14pt)
    cap = size * 0.80
    v = 546.2 + (gap_pt + cap) * 1.4142
    u = (137.03 - 409.19)
    x = (v + u) / 2
    y = (v - u) / 2
    pt = fitz.Point(x, y)
    page.insert_text(
        pt, subtitle,
        fontname="pl8", fontfile=str(FONT_DIR / "Paperlogy-8ExtraBold.ttf"),
        fontsize=size, color=(0x4A / 255, 0x4D / 255, 0x59 / 255),
        morph=(pt, fitz.Matrix(1, 0, 0, 1, 0, 0).prerotate(45)),
    )
    return doc


# ---------------------------------------------------------------- 간지
CSS = """
@font-face{font-family:PL;font-weight:900;src:url('file://%(fd)s/Paperlogy-9Black.ttf')}
@font-face{font-family:PL;font-weight:800;src:url('file://%(fd)s/Paperlogy-8ExtraBold.ttf')}
@page{size:595pt 842pt;margin:0}
html,body{margin:0;padding:0}
.pg{position:relative;width:595pt;height:842pt;overflow:hidden;background:#fff;
    page-break-after:always;font-family:PL,sans-serif}
.pg:last-child{page-break-after:auto}
.abs{position:absolute;white-space:nowrap;line-height:1}
.hl{left:78pt;top:84pt;font-size:9.6pt;font-weight:800;color:#1e3a8a;letter-spacing:.18em}
.hl-u{position:absolute;left:78pt;top:99pt;width:100.6pt;height:1.3pt;background:#1e3a8a}
.hr{right:%(rm)spt;top:85pt;font-size:8.8pt;font-weight:800;color:#475569}
.ghost{left:%(gx)spt;top:%(gt)spt;font-size:315pt;font-weight:900;color:#e2ecfa;letter-spacing:-.02em}
.rule{position:absolute;left:88.3pt;top:316.3pt;width:429pt;height:.7pt;background:#cbd5e1}
.dot{position:absolute;top:314pt;width:4.2pt;height:4.2pt;border-radius:50%%;background:#1e3a8a}
.kick{left:88pt;top:348pt;font-size:9.6pt;font-weight:800;color:#94a3b8;letter-spacing:.3em}
.title{left:88pt;top:378pt;font-size:%(ts)spt;font-weight:900;color:#1f2937;letter-spacing:-.02em}
.foot1{left:83pt;top:737pt;font-size:9.6pt;font-weight:800;color:#1f2937}
.foot2{left:83pt;top:757pt;font-size:8.8pt;font-weight:800;color:#6b7280}
"""


def divider_html(kind: str, title: str, kicker: str, ghost: str) -> str:
    return f"""
<div class="pg">
  <div class="abs hl">{kind}</div><div class="hl-u"></div>
  <div class="abs hr">{BOOK} · KERNEL POINT</div>
  <div class="abs ghost">{ghost}</div>
  <div class="rule"></div><div class="dot" style="left:88.3pt"></div><div class="dot" style="left:513.4pt"></div>
  <div class="abs kick">{kicker}</div>
  <div class="abs title">{title}</div>
  <div class="abs foot1">미적분1 · {BOOK} · KERNEL POINT</div>
  <div class="abs foot2">이영우 T</div>
</div>"""


def spaced(s: str) -> str:
    return "&nbsp;".join(s)


def render_dividers(chapters: list[str], out_pdf: Path) -> None:
    pages = []
    for i, name in enumerate(chapters, 1):
        pages.append(divider_html(spaced(f"CHAPTER · {i:02d}").replace("&nbsp;·&nbsp;", " · "),
                                  name, spaced("INTEGRAL"), f"{i:02d}"))
    pages.append(divider_html(spaced("ANSWER"), "정답 및 해설",
                              spaced("SOLUTIONS"), "A"))
    # 큰 제목은 44pt 고정(nowrap): 약 12자 넘는 긴 제목은 페이지 밖으로 넘칠 수 있음
    css = CSS % dict(fd=str(FONT_DIR), rm=78, gx=98, gt=190, ts=44)
    html = f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{''.join(pages)}</body></html>"
    with tempfile.TemporaryDirectory() as td:
        h = Path(td) / "d.html"
        h.write_text(html, encoding="utf-8")
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page()
            pg.goto(f"file://{h}")
            pg.wait_for_timeout(500)
            pg.pdf(path=str(out_pdf), prefer_css_page_size=True, print_background=True,
                   margin=dict(top="0", bottom="0", left="0", right="0"))
            b.close()


# ---------------------------------------------------------------- 정답 및 해설 배너 교체
def replace_answer_banner(page: fitz.Page) -> None:
    imgs = page.get_images(full=True)
    rects = [page.get_image_bbox(i) for i in imgs]
    banner = next((r for r in rects if r.y0 < 150 and r.width > 100), None)
    if banner is None:
        raise SystemExit("해설 첫 페이지 상단에서 '정답 및 해설' 배너 이미지를 찾지 못했습니다 (--answer-page 확인)")
    page.add_redact_annot(fitz.Rect(banner) + (-3, -3, 3, 3))
    page.add_redact_annot(fitz.Rect(48, 148, 358, 155))  # 기존 주황 밑줄
    page.apply_redactions(
        images=fitz.PDF_REDACT_IMAGE_REMOVE,
        graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED,
        text=fitz.PDF_REDACT_TEXT_NONE,
    )
    x0, y0, w, h = 51, 88, 218, 48
    page.draw_rect(fitz.Rect(x0, y0, x0 + w, y0 + h), color=None, fill=NAVY)
    page.draw_rect(fitz.Rect(x0, y0, x0 + 7, y0 + h), color=None, fill=ORANGE)
    fnt = fitz.Font(fontfile=str(FONT_DIR / "Paperlogy-9Black.ttf"))
    txt, fs = "정답 및 해설", 24
    tw = fnt.text_length(txt, fontsize=fs)
    page.insert_text(
        fitz.Point(x0 + 7 + (w - 7 - tw) / 2, y0 + h / 2 + fs * 0.34), txt,
        fontname="pl9", fontfile=str(FONT_DIR / "Paperlogy-9Black.ttf"),
        fontsize=fs, color=(1, 1, 1),
    )
    page.draw_line(fitz.Point(x0, 148), fitz.Point(353, 148), color=NAVY, width=1.6)


# ---------------------------------------------------------------- 쪽번호 재매김
def renumber_pages(doc: fitz.Document) -> int:
    """본문 하단 '- N -' 쪽번호를 합본 기준(표지=1쪽)으로 다시 쓴다. 표지·간지는 번호가 없으므로 건너뜀."""
    import re
    pat = re.compile(r"^-\W*\d+\W*-$")
    n = 0
    for i, page in enumerate(doc):
        targets = []
        for b in page.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for sp in l["spans"]:
                    if sp["origin"][1] > page.rect.height * 0.94 and pat.match(sp["text"].strip()):
                        targets.append(sp)
        for sp in targets:
            page.add_redact_annot(fitz.Rect(sp["bbox"]) + (-1, -1, 1, 1))
        if not targets:
            continue
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,
                              graphics=fitz.PDF_REDACT_LINE_ART_NONE)
        sp = targets[0]
        txt = f"- {i + 1} -"
        w = fitz.get_text_length(txt, fontname="helv", fontsize=sp["size"])
        page.insert_text(fitz.Point(page.rect.width / 2 - w / 2, sp["origin"][1]), txt,
                         fontname="helv", fontsize=sp["size"], color=(0, 0, 0))
        n += 1
    return n


# ---------------------------------------------------------------- 합본
def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--body")
    ap.add_argument("--ref-cover")
    ap.add_argument("--out", required=True)
    ap.add_argument("--renumber-only", help="이미 합본된 PDF의 쪽번호만 표지=1쪽 기준으로 다시 매겨 --out 에 저장")
    ap.add_argument("--subtitle", default="미적분1_적분")
    ap.add_argument("--subtitle-size", type=float, default=20)
    ap.add_argument("--chapter-pages", default="1,8,25,35", help="1-base, 챕터 제목만 있는 페이지")
    ap.add_argument("--chapters", default="부정적분,정적분,넓이,Challenge")
    ap.add_argument("--answer-page", type=int, default=44)
    a = ap.parse_args()

    if a.renumber_only:
        d = fitz.open(a.renumber_only)
        if Path(a.out).resolve() == Path(a.renumber_only).resolve():
            raise SystemExit("--out 이 입력과 같습니다")
        print("renumbered", renumber_pages(d), "pages")
        d.save(a.out, garbage=3, deflate=True)
        return
    if not (a.body and a.ref_cover):
        ap.error("--body 와 --ref-cover 가 필요합니다")

    ch_pages = [int(x) - 1 for x in a.chapter_pages.split(",")]
    names = a.chapters.split(",")
    body = fitz.open(a.body)
    if Path(a.out).resolve() == Path(a.body).resolve():
        raise SystemExit("--out 이 --body 와 같습니다 (원본 덮어쓰기 방지)")
    if len(ch_pages) != len(names):
        raise SystemExit(f"--chapter-pages({len(ch_pages)}개)와 --chapters({len(names)}개) 개수가 다릅니다")
    if len(names) > len(ROMAN):
        raise SystemExit(f"챕터는 최대 {len(ROMAN)}개까지 지원합니다")
    if ch_pages != sorted(set(ch_pages)) or not all(0 <= c < a.answer_page - 1 for c in ch_pages):
        raise SystemExit("--chapter-pages 는 오름차순이며 --answer-page 보다 앞이어야 합니다")
    if not 1 <= a.answer_page <= body.page_count:
        raise SystemExit("--answer-page 가 본문 쪽수를 벗어났습니다")
    W, H = body[0].rect.width, body[0].rect.height

    with tempfile.TemporaryDirectory() as work:
        div_pdf = Path(work) / "div.pdf"
        render_dividers(names, div_pdf)
        divs = fitz.open(div_pdf)
        divs = fitz.open("pdf", divs.tobytes())  # 임시폴더 삭제 전에 메모리로 적재
    cover = make_cover(a.ref_cover, a.subtitle, a.subtitle_size)
    replace_answer_banner(body[a.answer_page - 1])

    out = fitz.open()

    def add_scaled(srcdoc: fitz.Document, idx: int) -> None:
        pg = out.new_page(width=W, height=H)
        pg.show_pdf_page(pg.rect, srcdoc, idx)

    add_scaled(cover, 0)
    toc = [[1, "표지", 1]]
    ans = a.answer_page - 1
    for ci, start in enumerate(ch_pages):
        end = (ch_pages[ci + 1] if ci + 1 < len(ch_pages) else ans)
        add_scaled(divs, ci)
        toc.append([1, f"{ROMAN[ci]}. {names[ci]}", out.page_count])
        out.insert_pdf(body, from_page=start + 1, to_page=end - 1)
    add_scaled(divs, len(names))
    toc.append([1, "정답 및 해설", out.page_count])
    out.insert_pdf(body, from_page=ans, to_page=body.page_count - 1)
    renumber_pages(out)
    out.set_toc(toc)
    out.save(a.out, garbage=3, deflate=True)
    print("saved", a.out, out.page_count, "pages")


if __name__ == "__main__":
    main()
