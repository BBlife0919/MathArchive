"""광북 1학년 기말 기출유사·자작 표지 — 캐릭터 + 말풍선. A4 300dpi PNG/PDF.
색각 규칙: 남색·주황 2색 + 무채색만 사용(빨강·초록·노랑 금지).
사용: python3 make_gwangbuk_giyu_cover.py <캐릭터.png> <출력폴더>
"""
from __future__ import annotations
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

CHAR_IMG = Path(sys.argv[1])
OUT_DIR = Path(sys.argv[2])
OUT_DIR.mkdir(parents=True, exist_ok=True)

FD = Path.home() / "Library" / "Fonts"
F_BLACK = str(FD / "Paperlogy-9Black.ttf")
F_XBOLD = str(FD / "Paperlogy-8ExtraBold.ttf")
F_BOLD = str(FD / "Paperlogy-7Bold.ttf")

W, H = 2480, 3508                       # A4 @300dpi
NAVY = (27, 42, 85)
ORANGE = (232, 128, 26)
BG = (244, 245, 249)
CARD = (229, 228, 234)                  # 캐릭터 이미지 배경색과 동일
WHITE = (255, 255, 255)
GREY = (110, 114, 135)

BUBBLE_TEXT = "오늘 폼 풀메장원영"
KICKER = "2026학년도 2학기 기말대비"
TITLE1 = "기말 기출유사"
TITLE2 = "타지역 기출 + 자작문항"
SUB = "광명북고 1학년 · 공통수학2 · 집합 ~ 함수"
TEACHER = "이영우 T"


def font(path, size):
    return ImageFont.truetype(path, size=size)


def centered(draw, cx, cy, text, fnt, fill):
    bx = draw.textbbox((0, 0), text, font=fnt)
    draw.text((cx - (bx[2] - bx[0]) // 2 - bx[0], cy - (bx[3] - bx[1]) // 2 - bx[1]), text, font=fnt, fill=fill)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # 상단 가로 띠(남색) + 주황 포인트 선
    d.rectangle([0, 0, W, 150], fill=NAVY)
    d.rectangle([0, 150, W, 172], fill=ORANGE)
    d.text((120, 52), "GWANGMYEONG BUKGO", font=font(F_XBOLD, 54), fill=WHITE)
    tw = d.textbbox((0, 0), "MATH · 2026", font=font(F_XBOLD, 54))
    d.text((W - 120 - (tw[2] - tw[0]), 52), "MATH · 2026", font=font(F_XBOLD, 54), fill=WHITE)

    # 킥커 + 제목
    d.text((170, 330), KICKER, font=font(F_XBOLD, 92), fill=ORANGE)
    d.text((160, 470), TITLE1, font=font(F_BLACK, 330), fill=NAVY)
    d.text((170, 880), TITLE2, font=font(F_XBOLD, 150), fill=NAVY)
    d.rectangle([170, 1110, 170 + 1150, 1126], fill=ORANGE)

    # 캐릭터 카드 (이미지 배경색과 같은 회색 카드, 남색 굵은 테두리)
    ch = Image.open(CHAR_IMG).convert("RGB")
    cw = 1340
    chh = round(ch.height * cw / ch.width)
    ch = ch.resize((cw, chh), Image.LANCZOS)
    card_x = (W - cw) // 2
    card_y = 1690
    pad = 36
    d.rounded_rectangle([card_x - pad, card_y - pad, card_x + cw + pad, card_y + chh + pad],
                        radius=70, fill=CARD, outline=NAVY, width=14)
    mask = Image.new("L", ch.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, ch.width, ch.height], radius=44, fill=255)
    img.paste(ch, (card_x, card_y), mask)

    # 말풍선(캐릭터 머리 쪽을 가리킴)
    bf = font(F_BLACK, 150)
    bb = d.textbbox((0, 0), BUBBLE_TEXT, font=bf)
    bw, bh = bb[2] - bb[0], bb[3] - bb[1]
    bx0, by0 = (W - bw) // 2 - 130 - 40, 1300
    bx1, by1 = bx0 + bw + 260, by0 + bh + 200
    # 꼬리: 풍선 아래 → 캐릭터 머리(카드 안쪽)
    tx = card_x + int(cw * 0.45)
    tail = [(tx - 90, by1 - 8), (tx + 110, by1 - 8), (tx + 40, card_y + 120)]
    d.polygon(tail, fill=WHITE)
    d.line([tail[0], tail[2], tail[1]], fill=NAVY, width=14, joint="curve")
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=110, fill=WHITE, outline=NAVY, width=14)
    d.polygon([(tx - 78, by1 - 4), (tx + 98, by1 - 4), (tx + 30, by1 + 40)], fill=WHITE)  # 풍선 하단선 가리기
    centered(d, (bx0 + bx1) // 2, (by0 + by1) // 2 - 6, BUBBLE_TEXT, bf, NAVY)

    # 하단 정보
    d.rectangle([170, H - 520, W - 170, H - 506], fill=NAVY)
    d.text((170, H - 450), SUB, font=font(F_XBOLD, 100), fill=NAVY)
    tb = d.textbbox((0, 0), TEACHER, font=font(F_BLACK, 120))
    d.text((W - 170 - (tb[2] - tb[0]), H - 460), TEACHER, font=font(F_BLACK, 120), fill=ORANGE)
    d.rectangle([0, H - 110, W, H], fill=NAVY)

    png = OUT_DIR / "광북_기말_기출유사_표지.png"
    pdf = OUT_DIR / "광북_기말_기출유사_표지.pdf"
    img.save(png, dpi=(300, 300))
    img.save(pdf, "PDF", resolution=300.0)
    print(png)
    print(pdf)


if __name__ == "__main__":
    main()
