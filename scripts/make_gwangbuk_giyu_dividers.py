"""광북 기말 기출유사 챕터간지 2장(타지역 기출 유사 / 자작문항). A4 300dpi PNG.
색각 규칙: 남색·주황 + 무채색만. 표지(make_gwangbuk_giyu_cover.py)와 같은 스타일.
사용: python3 make_gwangbuk_giyu_dividers.py <출력폴더>   → divider_1.png, divider_2.png
"""
from __future__ import annotations
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
FD = Path.home() / "Library" / "Fonts"
F_BLACK = str(FD / "Paperlogy-9Black.ttf")
F_XBOLD = str(FD / "Paperlogy-8ExtraBold.ttf")
F_BOLD = str(FD / "Paperlogy-7Bold.ttf")
W, H = 2480, 3508
NAVY = (27, 42, 85)
ORANGE = (232, 128, 26)
BG = (255, 255, 255)
GHOST = (226, 229, 240)      # 연한 남색회색 고스트 숫자
GREY = (110, 114, 135)

PAGES = [
    dict(no="01", kicker="CHAPTER · 01", title="타지역 기출 유사",
         lines=["원본 문항별로 묶어 수록했습니다.",
                "시간이 없는 경우 문항별로 한 문항씩 풀어보세요."],
         fn="divider_1.png"),
    dict(no="02", kicker="CHAPTER · 02", title="자작문항",
         lines=["타지역에서 기출되지 않은 형태의 문항들을",
                "원본 문항별로 묶어 수록했습니다."],
         fn="divider_2.png"),
]


def font(p, s):
    return ImageFont.truetype(p, size=s)


def centered(d, cx, cy, text, fnt, fill):
    bb = d.textbbox((0, 0), text, font=fnt)
    d.text((cx - (bb[2] - bb[0]) // 2 - bb[0], cy - (bb[3] - bb[1]) // 2 - bb[1]), text, font=fnt, fill=fill)


def make(p):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # 상단 헤더바(표지와 동일 띠) + 우측 하단 쪽 고스트 넘버
    d.rectangle([0, 0, W, 150], fill=NAVY)
    d.rectangle([0, 150, W, 172], fill=ORANGE)
    gf = font(F_BLACK, 1500)
    gb = d.textbbox((0, 0), p["no"], font=gf)
    d.text((W - 80 - (gb[2] - gb[0]) - gb[0], 1000 - gb[1]), p["no"], font=gf, fill=GHOST)
    # 본문
    d.text((200, 1380), p["kicker"], font=font(F_XBOLD, 100), fill=ORANGE)
    d.text((190, 1520), p["title"], font=font(F_BLACK, 330), fill=NAVY)
    d.rectangle([200, 1960, 200 + 1100, 1976], fill=ORANGE)
    y = 2100
    for ln in p["lines"]:
        d.text((200, y), ln, font=font(F_BOLD, 90), fill=GREY)
        y += 140
    # 하단
    centered(d, W // 2, H - 330, "이영우 T", font(F_BLACK, 110), ORANGE)
    d.rectangle([0, H - 110, W, H], fill=NAVY)
    img.save(OUT / p["fn"], dpi=(300, 300))
    print(OUT / p["fn"])


for pg in PAGES:
    make(pg)
