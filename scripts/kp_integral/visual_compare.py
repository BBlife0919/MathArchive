"""원본 조판 PDF ↔ 새 조판 PDF 문항별 나란히 비교 이미지 생성 (교차검수용).

사용: python3 visual_compare.py ORIG.pdf NEW.pdf OUTDIR START END [--dpi 100]
 - 문항 n 마다 OUTDIR/q{n:03d}.png(문제) , s{n:03d}.png(해설) 생성
   왼쪽 = 원본, 오른쪽 = 새 책. 오른쪽에 없으면 빈칸으로 두므로 누락도 눈에 띈다.
원본 구조: 2단(좌 x≈51, 우 x≈378 @729pt 폭), 문제 'N.' / 해설 'N. [정답]'
새 책 구조: 카드 머리의 굵은 번호(12.5pt) / 해설 배지 '문제 N'(8pt)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import fitz
from PIL import Image


def words(page):
    return page.get_text("words")


# --------------------------------------------------------------- 원본
def orig_index(doc, skip_pages):
    """{('q'|'s', n): [(page, x0, y0)]} — 문제 시작과 해설 시작 위치"""
    idx = {}
    for pi, p in enumerate(doc):
        if pi in skip_pages:
            continue
        ws = words(p)
        for k, w in enumerate(ws):
            m = re.fullmatch(r'(\d+)\."?', w[4])
            if not m:
                continue
            n = int(m.group(1))
            if w[0] > 60 and not (330 < w[0] < 400):
                continue
            nxt = ws[k + 1][4] if k + 1 < len(ws) else ""
            kind = "s" if nxt.startswith("[정답]") else "q"
            if w[1] < 80:  # 머리글 영역
                continue
            idx.setdefault((kind, n), (pi, w[0], w[1]))
    return idx


def orig_crop(doc, idx, kind, n, dpi):
    if (kind, n) not in idx:
        return None
    pi, x0, y0 = idx[(kind, n)]
    page = doc[pi]
    col2 = x0 > 330
    cx0, cx1 = (372, 700) if col2 else (45, 365)
    # 같은 단에서 다음에 시작하는 문항/해설 y
    ys = [v[2] for kk, v in idx.items() if v[0] == pi and (v[1] > 330) == col2 and v[2] > y0 + 5]
    y1 = min(ys) - 4 if ys else 940
    crops = [(page, fitz.Rect(cx0, y0 - 6, cx1, y1))]
    if not ys and kind == "s":  # 해설만 단 끝까지 → 이어지는 단/쪽 (최대 2번)
        nxt_page, nxt_col2 = (pi, True) if not col2 else (pi + 1, False)
        for _ in range(2):
            if nxt_page >= len(doc):
                break
            p2 = doc[nxt_page]
            ys2 = [v[2] for kk, v in idx.items() if v[0] == nxt_page and (v[1] > 330) == nxt_col2]
            top = 80
            first = min(ys2) if ys2 else 940
            if first <= top + 12:  # 새 문항으로 바로 시작 → 이어짐 없음
                break
            cx0b, cx1b = (372, 700) if nxt_col2 else (45, 365)
            crops.append((p2, fitz.Rect(cx0b, top, cx1b, first - 4)))
            if ys2:
                break
            nxt_page, nxt_col2 = (nxt_page, True) if not nxt_col2 else (nxt_page + 1, False)
    return render(crops, dpi)


# --------------------------------------------------------------- 새 책
def new_index(doc, first_card_page, ans_div_page):
    """카드: 굵은 번호 span(12.5pt) / 해설: '문제 N' span"""
    idx = {}
    for pi, p in enumerate(doc):
        for b in p.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]:
                    t = s["text"].strip()
                    if 2 <= pi < ans_div_page and "Paperlogy" in s["font"] and abs(s["size"] - 12.5) < 0.3 and re.fullmatch(r"\d+", t):
                        idx.setdefault(("q", int(t)), (pi, s["bbox"][0], s["bbox"][1]))
                    m = re.fullmatch(r"문제\s*(\d+)", t)
                    if m and pi > ans_div_page:
                        idx.setdefault(("s", int(m.group(1))), (pi, s["bbox"][0], s["bbox"][1]))
    return idx


def new_crop(doc, idx, kind, n, dpi):
    if (kind, n) not in idx:
        return None
    pi, x0, y0 = idx[(kind, n)]
    page = doc[pi]
    col2 = x0 > 300
    cx0, cx1 = (300, 560) if col2 else (34, 300)
    ys = [v[2] for kk, v in idx.items() if kk[0] == kind and v[0] == pi and (v[1] > 300) == col2 and v[2] > y0 + 5]
    ymax = 812
    if kind == "q":
        y1 = (min(ys) - 4) if ys else ymax
        return render([(page, fitz.Rect(cx0, y0 - 6, cx1, y1))], dpi)
    y1 = min(ys) - 4 if ys else ymax
    crops = [(page, fitz.Rect(cx0, y0 - 6, cx1, y1))]
    if not ys:
        nxt_page, nxt_col2 = (pi, True) if not col2 else (pi + 1, False)
        for _ in range(3):
            if nxt_page >= len(doc):
                break
            p2 = doc[nxt_page]
            ys2 = [v[2] for kk, v in idx.items() if kk[0] == "s" and v[0] == nxt_page and (v[1] > 300) == nxt_col2]
            first = min(ys2) if ys2 else ymax
            if first <= 80:
                break
            cx0b, cx1b = (300, 560) if nxt_col2 else (34, 300)
            crops.append((p2, fitz.Rect(cx0b, 66, cx1b, first - 4)))
            if ys2:
                break
            nxt_page, nxt_col2 = (nxt_page, True) if not nxt_col2 else (nxt_page + 1, False)
    return render(crops, dpi)


# --------------------------------------------------------------- 공통
def render(crops, dpi):
    ims = []
    for page, rect in crops:
        if rect.height < 8:
            continue
        pm = page.get_pixmap(dpi=dpi, clip=rect)
        ims.append(Image.frombytes("RGB", (pm.width, pm.height), pm.samples))
    if not ims:
        return None
    W = max(i.width for i in ims)
    H = sum(i.height for i in ims) + 6 * (len(ims) - 1)
    out = Image.new("RGB", (W, H), "white")
    y = 0
    for i in ims:
        out.paste(i, (0, y))
        y += i.height + 6
    return out


def side_by_side(a, b, scale_w=520):
    def fit(im):
        if im is None:
            return Image.new("RGB", (scale_w, 40), (235, 235, 235))
        r = scale_w / im.width
        return im.resize((scale_w, max(1, int(im.height * r))))
    A, B = fit(a), fit(b)
    H = max(A.height, B.height)
    out = Image.new("RGB", (scale_w * 2 + 14, H), (255, 255, 255))
    out.paste(A, (0, 0))
    out.paste(B, (scale_w + 14, 0))
    return out


def main():
    orig_pdf, new_pdf, outdir, start, end = sys.argv[1:6]
    dpi = 100
    if "--dpi" in sys.argv:
        dpi = int(sys.argv[sys.argv.index("--dpi") + 1])
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    od, nd = fitz.open(orig_pdf), fitz.open(new_pdf)
    # 원본: 간지/표지 쪽(텍스트가 'CHAPTER'/'ANSWER' 등) 제외
    skip = {i for i, p in enumerate(od) if i == 0 or "KERNEL" not in p.get_text()[:30] and "ANSWER" in p.get_text() or "CHAPTER" in p.get_text()[:40]}
    oi = orig_index(od, skip)
    ans_div = next(i for i, p in enumerate(nd) if "SOLUTIONS" in p.get_text().replace("\xa0", "").replace(" ", ""))
    ni = new_index(nd, 0, ans_div)
    for n in range(int(start), int(end) + 1):
        for kind in ("q", "s"):
            a = orig_crop(od, oi, kind, n, dpi)
            b = new_crop(nd, ni, kind, n, dpi)
            side_by_side(a, b).save(out / f"{kind}{n:03d}.png")
    print("done", out)


if __name__ == "__main__":
    main()
