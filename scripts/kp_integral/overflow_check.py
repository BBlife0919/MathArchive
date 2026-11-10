"""조판 결과 PDF의 넘침/겹침 자동 점검 — 본문 영역 밖으로 나간 글자·그림, 단 경계 침범."""
import sys

import fitz

PW, PH = 595.28, 841.89
MX, CT, CH = 40.0, 70.0, 738.0
doc = fitz.open(sys.argv[1])
first_body = int(sys.argv[2]) if len(sys.argv) > 2 else 2
bad = 0
for i, p in enumerate(doc):
    if i < first_body or i >= doc.page_count - 1:
        continue
    t = p.get_text()
    if "CHAPTER" in t[:60].replace("\xa0", "") or "ANSWER" in t[:40].replace("\xa0", "") or t.startswith("차례") or t.startswith("빠른정답"):
        continue
    probs = []
    for b in p.get_text("dict")["blocks"]:
        x0, y0, x1, y1 = b["bbox"]
        if b["type"] == 0:
            txt = "".join(s["text"] for l in b["lines"] for s in l["spans"])[:20]
            # 러닝 헤더/쪽번호/우측 탭 제외
            if y1 < 66 or y0 > 815 or x0 > 560:
                continue
        else:
            txt = "IMG"
        if y1 > CT + CH + 3 or x1 > PW - MX + 3 or x0 < MX - 3 or y0 < CT - 3:
            probs.append((round(x0), round(y0), round(x1), round(y1), txt))
    if probs:
        bad += 1
        print("page", i + 1, probs[:3])
print("pages with overflow:", bad)
