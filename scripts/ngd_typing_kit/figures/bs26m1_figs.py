# -*- coding: utf-8 -*-
"""방산고 2026 1학기중간 공통수학1 그림 4종.
 q05 별관 평면도 / q09 조립제법 표 / q15 테마별 놀이기구 표 / q20 객실 배치도
실행: python3 bs26m1_figs.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figlib import Fig
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Rectangle

KFONT = '/System/Library/AssetsV2/com_apple_MobileAsset_Font8/7a0b5c0f3c1d41c4c52a33343496c9c65ad52c50.asset/AssetData/NanumGothic.ttc'
if not os.path.exists(KFONT):
    KFONT = '/Applications/Hancom Office HWP.app/Contents/Resources/Hnc/Shared/TTF/Install/Hancom Gothic Regular.ttf'
KFP = FontProperties(fname=KFONT)


def klab(f, text, p, fs=9.0, ha='center', va='center'):
    f.ax.text(p[0], p[1], text, fontproperties=KFP, fontsize=fs, ha=ha, va=va, zorder=6)


def dimline(f, p, q, text, fs=9.0, gap=0.0):
    """치수선: 양 끝 짧은 눈금 + 가운데 끊어 글자(수식)를 넣는다."""
    import numpy as np
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.hypot(*(q - p))
    nrm = np.array([-u[1], u[0]])
    mid = (p + q) / 2
    w, h = f.text_size(text, fs)
    half = (abs(u[0]) * w / 2 + abs(u[1]) * h / 2 + 2.5) / f.pt_per_unit
    f.seg(p, mid - u * half, lw=0.7)
    f.seg(mid + u * half, q, lw=0.7)
    for e in (p, q):
        a, b = e + nrm * 0.28, e - nrm * 0.28
        f.seg(a, b, lw=0.7)
    f.lab(text, tuple(mid), fs=fs)


def q05():
    f = Fig('bs26m1_q05', 21500, (-1.0, 16.0), (-2.1, 10.6))
    W1, WX, WR, H, HY = 5.8, 4.2, 9.9, 8.4, 3.8      # 복도 폭, 과학실 왼벽, 전체 폭, 높이, 미술/과학 경계
    # 바깥 벽(굵게) + 안쪽 벽
    f.seg((0, 0), (WR, 0), lw=1.6)
    f.seg((WR, 0), (WR, H), lw=1.6)
    f.seg((WR, H), (0, H), lw=1.6)
    f.seg((0, H), (0, 0), lw=1.6)
    f.seg((W1, H), (W1, HY), lw=1.2)
    f.seg((W1, HY), (WX, HY), lw=1.2)
    f.seg((WX, HY), (WX, 0), lw=1.2)
    f.seg((WX, HY), (WR, HY), lw=1.2)
    # 교실 이름
    klab(f, '복도', (2.1, 4.2))
    klab(f, '미술실', (7.85, 6.2))
    klab(f, '과학실', (7.05, 1.9))
    # 치수선(바깥쪽, 연장선은 얇게)
    f.seg((0, H), (0, H + 1.0), lw=0.5)
    f.seg((W1, H), (W1, H + 1.0), lw=0.5)
    dimline(f, (0, H + 0.8), (W1, H + 0.8), '$x^{2}+x+2$')
    f.seg((WR, H), (WR + 1.0, H), lw=0.5)
    f.seg((WR, HY), (WR + 1.0, HY), lw=0.5)
    f.seg((WR, 0), (WR + 1.0, 0), lw=0.5)
    for (ya, yb, t) in ((H, HY, '$x+4$'), (HY, 0, '$2x^{2}-x^{3}+5$')):
        f.seg((WR + 0.8, ya), (WR + 0.8, yb), lw=0.7)
        for yy in (ya, yb):
            f.seg((WR + 0.5, yy), (WR + 1.1, yy), lw=0.7)
        f.lab(t, (WR + 1.2, (ya + yb) / 2), ha='left')
    f.seg((0, 0), (0, -1.0), lw=0.5)
    f.seg((WX, 0), (WX, -1.0), lw=0.5)
    f.seg((WR, 0), (WR, -1.0), lw=0.5)
    dimline(f, (0, -0.8), (WX, -0.8), '$x^{2}+1$')
    dimline(f, (WX, -0.8), (WR, -0.8), '$x^{3}-1$')
    f.ngd_on((WX, HY), (WR, HY), frac=0.62)
    f.save()


def q09():
    f = Fig('bs26m1_q09', 15500, (-0.6, 8.3), (-0.8, 5.6))
    c1, ca, cb, cc, cd = 1.5, 2.9, 4.3, 5.7, 7.1
    yh, y1, ln1, ys, y2, ln2, yf = 4.8, 3.75, 3.2, 2.55, 1.45, 0.9, 0.2
    # 머리줄
    f.lab('$3$', (0.0, yh))
    for x, t in zip([c1, ca, cb, cc, cd], ['$1$', '$a$', '$b$', '$c$', '$d$']):
        f.lab(t, (x, yh))
    # 첫째 곱 줄: 빈칸 4개
    def blank(cx, cy, lw=0.8):
        f.ax.add_patch(Rectangle((cx - 0.5, cy - 0.38), 1.0, 0.76, fill=False, ec='k', lw=lw, zorder=3))
    for x in (ca, cb, cc, cd):
        blank(x, y1)
    f.seg((0.75, yh + 0.45), (0.75, ln2), lw=1.0)
    f.seg((0.75, ln1), (7.9, ln1), lw=1.0)
    # 합 줄: 3 | 1 □ □ □ | (나머지 1)
    f.lab('$3$', (0.0, ys))
    f.lab('$1$', (c1, ys))
    for x in (ca, cb, cc):
        blank(x, ys)
    # 나머지 칸(굵은 테두리)
    f.ax.add_patch(Rectangle((cd - 0.75, ln1 - 1.1), 1.5, 1.1, fill=False, ec='k', lw=1.6, zorder=3))
    f.lab('$1$', (cd, ys))
    # 둘째 곱 줄: 빈칸 3개
    for x in (ca, cb, cc):
        blank(x, y2)
    f.seg((0.75, ln2), (cc - 0.75, ln2), lw=1.0)
    # 맨 아래 줄 1 2 -3 | -8
    for x, t in zip([c1, ca, cb], ['$1$', '$2$', '$-3$']):
        f.lab(t, (x, yf))
    f.ax.add_patch(Rectangle((cc - 0.75, ln2 - 1.2), 1.5, 1.2, fill=False, ec='k', lw=1.6, zorder=3))
    f.lab('$-8$', (cc, yf))
    f.seg((0.75, ln2), (cc - 0.75, ln2), lw=1.0)
    f.ngd_on((0.75, 4.9), (0.75, ln2), frac=0.17)
    f.save()


def q15():
    # 4열 표: 테마 | 마법의 나라 | 환상의 나라 | 모험의 나라
    cols = [2.0, 3.6, 3.6, 3.6]
    xs = [0]
    for c in cols:
        xs.append(xs[-1] + c)
    H1, H2 = 1.0, 3.0
    f = Fig('bs26m1_q15', 22000, (-0.1, xs[-1] + 0.1), (-0.1, H1 + H2 + 0.1))
    # 헤더 음영(옅은 회색) — 색이 아니라 글자·테두리로 구분 가능
    f.ax.add_patch(Rectangle((0, H2), xs[-1], H1, fc='#E4E4E4', ec='none', zorder=0.6))
    f.ax.add_patch(Rectangle((0, 0), cols[0], H2, fc='#E4E4E4', ec='none', zorder=0.6))
    for x in xs:
        f.seg((x, 0), (x, H1 + H2), lw=0.9)
    for y in (0, H2, H1 + H2):
        f.seg((0, y), (xs[-1], y), lw=0.9)
    for i, t in enumerate(['테마', '마법의 나라', '환상의 나라', '모험의 나라']):
        klab(f, t, ((xs[i] + xs[i + 1]) / 2, H2 + H1 / 2), fs=9.0)
    klab(f, '놀이\n기구', (cols[0] / 2, H2 / 2), fs=9.0)
    body = [['우주 관람차', '날아라 비행기'], ['회전목마', '범퍼카', '후룸라이드'], ['바이킹', '롤러코스터', '자이로드롬']]
    for i, items in enumerate(body):
        n = len(items)
        for j, t in enumerate(items):
            y = H2 / 2 + (n - 1) / 2 * 0.8 - j * 0.8
            klab(f, t, ((xs[i + 1] + xs[i + 2]) / 2, y), fs=9.0)
    f.ngd_on((cols[0], H2), (xs[-1], H2), frac=0.45)
    f.save()


def q20():
    f = Fig('bs26m1_q20', 17500, (-0.1, 8.3), (-0.1, 5.1))
    cw, ch = 2.0, 1.6
    ox, oy = 0.1, 0.1
    rooms = [['301', '302', '303', '304'], ['201', '202', '203', '204'], ['101', '102', '103', '104']]
    bad = {'303', '201'}
    x0, y0 = ox, oy
    for r in range(4):
        f.seg((x0, y0 + r * ch), (x0 + 4 * cw, y0 + r * ch), lw=0.9)
    for c in range(5):
        f.seg((x0 + c * cw, y0), (x0 + c * cw, y0 + 3 * ch), lw=0.9)
    for ri, row in enumerate(rooms):
        for ci, name in enumerate(row):
            cx = x0 + ci * cw + cw / 2
            cy = y0 + (2 - ri) * ch + ch * 0.72
            f.lab(f'${name}$', (cx, cy), fs=9.5)
            if name in bad:
                by = y0 + (2 - ri) * ch + ch * 0.30
                s = 0.30
                f.ax.add_patch(Rectangle((cx - s / 2 * 1.0, by - s / 2), s * 1.0, s, fill=False, ec='k', lw=0.7, zorder=3))
                f.seg((cx - s / 2, by - s / 2), (cx + s / 2, by + s / 2), lw=0.6)
                f.seg((cx - s / 2, by + s / 2), (cx + s / 2, by - s / 2), lw=0.6)
    f.ngd_on((x0, y0), (x0 + 4 * cw, y0), frac=0.5)
    f.save()


if __name__ == '__main__':
    q05(); q09(); q15(); q20()
    print('done')
