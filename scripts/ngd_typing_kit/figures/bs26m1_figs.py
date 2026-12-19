# -*- coding: utf-8 -*-
"""방산고 2026 1학기중간 공통수학1 그림 4종.
 q05 별관 평면도 / q09 조립제법 표 / q15 테마별 놀이기구 표 / q20 객실 배치도
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로). 실행: python3 bs26m1_figs.py"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig
from matplotlib.patches import Rectangle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def dimline(f, p, q, text, fs=9.0):
    """치수선: 양 끝 짧은 눈금 + 가운데 끊어 글자(수식)를 넣는다."""
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.hypot(*(q - p))
    nrm = np.array([-u[1], u[0]])
    mid = (p + q) / 2
    w, h = f.text_size(text, fs)
    half = (abs(u[0]) * w / 2 + abs(u[1]) * h / 2 + 2.5) / f.pt_per_unit
    f.line(p, mid - u * half, lw=0.7)
    f.line(mid + u * half, q, lw=0.7)
    for e in (p, q):
        a, b = e + nrm * 0.28, e - nrm * 0.28
        f.line(a, b, lw=0.7)
    f.text(text, tuple(mid), fs=fs)


def q05():
    f = PFig((-1.0, 16.0), (-2.1, 10.6), w_hwp=21500, name='bs26m1_q05')
    W1, WX, WR, H, HY = 5.8, 4.2, 9.9, 8.4, 3.8      # 복도 폭, 과학실 왼벽, 전체 폭, 높이, 미술/과학 경계
    # 바깥 벽(굵게) + 안쪽 벽
    f.line((0, 0), (WR, 0), lw=1.6)
    f.line((WR, 0), (WR, H), lw=1.6)
    f.line((WR, H), (0, H), lw=1.6)
    f.line((0, H), (0, 0), lw=1.6)
    f.line((W1, H), (W1, HY), lw=1.2)
    f.line((W1, HY), (WX, HY), lw=1.2)
    f.line((WX, HY), (WX, 0), lw=1.2)
    f.line((WX, HY), (WR, HY), lw=1.2)
    # 교실 이름
    f.text_kr('복도', (2.1, 4.2))
    f.text_kr('미술실', (7.85, 6.2))
    f.text_kr('과학실', (7.05, 1.9))
    # 치수선(바깥쪽, 연장선은 얇게)
    f.line((0, H), (0, H + 1.0), lw=0.5)
    f.line((W1, H), (W1, H + 1.0), lw=0.5)
    dimline(f, (0, H + 0.8), (W1, H + 0.8), '$x^{2}+x+2$')
    f.line((WR, H), (WR + 1.0, H), lw=0.5)
    f.line((WR, HY), (WR + 1.0, HY), lw=0.5)
    f.line((WR, 0), (WR + 1.0, 0), lw=0.5)
    for (ya, yb, t) in ((H, HY, '$x+4$'), (HY, 0, '$2x^{2}-x^{3}+5$')):
        f.line((WR + 0.8, ya), (WR + 0.8, yb), lw=0.7)
        for yy in (ya, yb):
            f.line((WR + 0.5, yy), (WR + 1.1, yy), lw=0.7)
        f.text(t, (WR + 1.2, (ya + yb) / 2), ha='left')
    f.line((0, 0), (0, -1.0), lw=0.5)
    f.line((WX, 0), (WX, -1.0), lw=0.5)
    f.line((WR, 0), (WR, -1.0), lw=0.5)
    dimline(f, (0, -0.8), (WX, -0.8), '$x^{2}+1$')
    dimline(f, (WX, -0.8), (WR, -0.8), '$x^{3}-1$')
    f.ngd_on((WX, HY), (WR, HY), frac=0.62)
    return _save(f, 'bs26m1_q05')


def q09():
    f = PFig((-0.6, 8.3), (-0.8, 5.6), w_hwp=15500, name='bs26m1_q09')
    c1, ca, cb, cc, cd = 1.5, 2.9, 4.3, 5.7, 7.1
    yh, y1, ln1, ys, y2, ln2, yf = 4.8, 3.75, 3.2, 2.55, 1.45, 0.9, 0.2
    # 머리줄
    f.text('$3$', (0.0, yh))
    for x, t in zip([c1, ca, cb, cc, cd], ['$1$', '$a$', '$b$', '$c$', '$d$']):
        f.text(t, (x, yh))
    # 첫째 곱 줄: 빈칸 4개
    def blank(cx, cy, lw=0.8):
        f.ax.add_patch(Rectangle((cx - 0.5, cy - 0.38), 1.0, 0.76, fill=False, ec='k', lw=lw, zorder=3))
    for x in (ca, cb, cc, cd):
        blank(x, y1)
    f.line((0.75, yh + 0.45), (0.75, ln2), lw=1.0)
    f.line((0.75, ln1), (7.9, ln1), lw=1.0)
    # 합 줄: 3 | 1 □ □ □ | (나머지 1)
    f.text('$3$', (0.0, ys))
    f.text('$1$', (c1, ys))
    for x in (ca, cb, cc):
        blank(x, ys)
    # 나머지 칸(굵은 테두리)
    f.ax.add_patch(Rectangle((cd - 0.75, ln1 - 1.1), 1.5, 1.1, fill=False, ec='k', lw=1.6, zorder=3))
    f.text('$1$', (cd, ys))
    # 둘째 곱 줄: 빈칸 3개
    for x in (ca, cb, cc):
        blank(x, y2)
    f.line((0.75, ln2), (cc - 0.75, ln2), lw=1.0)
    # 맨 아래 줄 1 2 -3 | -8
    for x, t in zip([c1, ca, cb], ['$1$', '$2$', '$-3$']):
        f.text(t, (x, yf))
    f.ax.add_patch(Rectangle((cc - 0.75, ln2 - 1.2), 1.5, 1.2, fill=False, ec='k', lw=1.6, zorder=3))
    f.text('$-8$', (cc, yf))
    f.line((0.75, ln2), (cc - 0.75, ln2), lw=1.0)
    f.ngd_on((0.75, 4.9), (0.75, ln2), frac=0.17)
    return _save(f, 'bs26m1_q09')


def q15():
    # 4열 표: 테마 | 마법의 나라 | 환상의 나라 | 모험의 나라
    cols = [2.0, 3.6, 3.6, 3.6]
    xs = [0]
    for c in cols:
        xs.append(xs[-1] + c)
    H1, H2 = 1.0, 3.0
    f = PFig((-0.1, xs[-1] + 0.1), (-0.1, H1 + H2 + 0.1), w_hwp=22000, name='bs26m1_q15')
    # 헤더 음영(옅은 회색) — 색이 아니라 글자·테두리로 구분 가능
    f.ax.add_patch(Rectangle((0, H2), xs[-1], H1, fc='#E4E4E4', ec='none', zorder=0.6))
    f.ax.add_patch(Rectangle((0, 0), cols[0], H2, fc='#E4E4E4', ec='none', zorder=0.6))
    for x in xs:
        f.line((x, 0), (x, H1 + H2), lw=0.9)
    for y in (0, H2, H1 + H2):
        f.line((0, y), (xs[-1], y), lw=0.9)
    for i, t in enumerate(['테마', '마법의 나라', '환상의 나라', '모험의 나라']):
        f.text_kr(t, ((xs[i] + xs[i + 1]) / 2, H2 + H1 / 2), fs=9.0)
    f.text_kr('놀이\n기구', (cols[0] / 2, H2 / 2), fs=9.0)
    body = [['우주 관람차', '날아라 비행기'], ['회전목마', '범퍼카', '후룸라이드'], ['바이킹', '롤러코스터', '자이로드롬']]
    for i, items in enumerate(body):
        n = len(items)
        for j, t in enumerate(items):
            y = H2 / 2 + (n - 1) / 2 * 0.8 - j * 0.8
            f.text_kr(t, ((xs[i + 1] + xs[i + 2]) / 2, y), fs=9.0)
    f.ngd_on((cols[0], H2), (xs[-1], H2), frac=0.45)
    return _save(f, 'bs26m1_q15')


def q20():
    f = PFig((-0.1, 8.3), (-0.1, 5.1), w_hwp=17500, name='bs26m1_q20')
    cw, ch = 2.0, 1.6
    ox, oy = 0.1, 0.1
    rooms = [['301', '302', '303', '304'], ['201', '202', '203', '204'], ['101', '102', '103', '104']]
    bad = {'303', '201'}
    x0, y0 = ox, oy
    for r in range(4):
        f.line((x0, y0 + r * ch), (x0 + 4 * cw, y0 + r * ch), lw=0.9)
    for c in range(5):
        f.line((x0 + c * cw, y0), (x0 + c * cw, y0 + 3 * ch), lw=0.9)
    for ri, row in enumerate(rooms):
        for ci, name in enumerate(row):
            cx = x0 + ci * cw + cw / 2
            cy = y0 + (2 - ri) * ch + ch * 0.72
            f.text(f'${name}$', (cx, cy), fs=9.5)
            if name in bad:
                by = y0 + (2 - ri) * ch + ch * 0.30
                s = 0.30
                f.ax.add_patch(Rectangle((cx - s / 2 * 1.0, by - s / 2), s * 1.0, s, fill=False, ec='k', lw=0.7, zorder=3))
                f.line((cx - s / 2, by - s / 2), (cx + s / 2, by + s / 2), lw=0.6)
                f.line((cx - s / 2, by + s / 2), (cx + s / 2, by - s / 2), lw=0.6)
    f.ngd_on((x0, y0), (x0 + 4 * cw, y0), frac=0.5)
    return _save(f, 'bs26m1_q20')


if __name__ == '__main__':
    print('q05', q05())
    print('q09', q09())
    print('q15', q15())
    print('q20', q20())
    print('done')
