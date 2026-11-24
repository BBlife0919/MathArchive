"""광북2 수특 자작문항 표지. A4 300dpi PNG/PDF. 남색·주황+무채색만. 사용: python3 make_gwangbuk2_cover.py <출력폴더> [학교로고.png]"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
FD = Path.home() / "Library" / "Fonts"
fb = lambda n, s: ImageFont.truetype(str(FD / n), size=s)
W, H = 2480, 3508
NAVY, ORANGE, GHOST, GREY = (27, 42, 85), (232, 128, 26), (230, 233, 243), (110, 114, 135)
img = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(img)
# 좌측 남색 세로 면 + 주황 선
d.rectangle([0, 0, 260, H], fill=NAVY); d.rectangle([260, 0, 282, H], fill=ORANGE)
# 학교 로고(원형 마스크, 우측 상단)
LOGO = Path(sys.argv[2]) if len(sys.argv) > 2 else None
if LOGO:
    lg = Image.open(LOGO).convert("RGB"); m = min(lg.size)
    lg = lg.crop(((lg.width - m) // 2, (lg.height - m) // 2, (lg.width + m) // 2, (lg.height + m) // 2)).resize((880, 880), Image.LANCZOS)
    mk = Image.new("L", (880, 880), 0); ImageDraw.Draw(mk).ellipse([0, 0, 879, 879], fill=255)
    lx, ly = x_logo, y_logo = W - 200 - 880, 300
    img.paste(lg, (lx, ly), mk)
# 본문
x0 = 520
d.text((x0, 1280), "2026학년도 2학기 기말대비", font=fb("Paperlogy-8ExtraBold.ttf", 96), fill=ORANGE)
d.text((x0 - 10, 1440), "광북2", font=fb("Paperlogy-9Black.ttf", 520), fill=NAVY)
d.text((x0, 2020), "수특 자작문항", font=fb("Paperlogy-9Black.ttf", 250), fill=NAVY)
d.rectangle([x0, 2380, x0 + 1100, 2396], fill=ORANGE)
d.text((x0, 2480), "미적분1 · 미분 ~ 적분", font=fb("Paperlogy-7Bold.ttf", 92), fill=GREY)
# 하단
d.rectangle([x0, H - 560, W - 200, H - 548], fill=NAVY)
d.text((x0, H - 470), "이영우 T", font=fb("Paperlogy-9Black.ttf", 140), fill=ORANGE)
img.save(OUT / "광북2_수특_자작문항_표지.png", dpi=(300, 300))
img.save(OUT / "광북2_수특_자작문항_표지.pdf", "PDF", resolution=300.0)
print(OUT)
