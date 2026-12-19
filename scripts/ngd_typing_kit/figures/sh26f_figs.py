# -*- coding: utf-8 -*-
"""소하고 sh26f(2026 1학기기말 대수) 그림: Q6 원-현, Q13 두 건물, Q19 원에 내접하는 사각형.
2026-12-04: 평가원 스타일(PFig)로 재작도. 실행: python3 sh26f_figs.py"""
import os
import math
import numpy as np
from pyeongga_style import PFig, LW_LINE, LW_DASH

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f):
    return f.save(os.path.join(OUT, f'{f.name}.png'))


def q06():
    f = PFig((-6.4, 6.4), (-6.0, 6.6), w_hwp=18000, name='sh26f_q06')
    O = (0, 0)
    R = 5
    from matplotlib.patches import Circle
    f.ax.add_patch(Circle(O, R, fill=False, ec='k', lw=LW_LINE))
    f.text('$O$', O, dx=10, dy=10, fs=10)
    A = (-4, -3)
    B = (4, -3)
    H = (0, -3)
    f.line(A, B, lw=LW_LINE)
    f.line(O, H, lw=LW_DASH)
    f.right_angle(H, O, A, size_pt=4.0)
    f.text('$3$', (0, -1.5), dx=10, dy=0, fs=9.5)
    f.text('$A$', A, dx=-12, dy=-10, fs=10)
    f.text('$B$', B, dx=12, dy=-10, fs=10)
    ang_c = 105
    C = (R * math.cos(math.radians(ang_c)), R * math.sin(math.radians(ang_c)))
    f.text('$C$', C, dx=-4, dy=14, fs=10)
    return _save(f)


def q13():
    f = PFig((-5.2, 29.5), (-2.0, 46.0), w_hwp=24000, name='sh26f_q13')
    h1 = 20 * math.sqrt(3)
    H = 15 * math.sqrt(3) + 15
    d = H / math.sqrt(3)
    x1 = 0.0
    w1 = 3.0
    x2 = d
    w2 = 4.2
    from matplotlib.patches import Polygon as MplPolygon
    # 건물1 (왼쪽, 낮음)
    f.ax.add_patch(MplPolygon([(x1, 0), (x1 + w1, 0), (x1 + w1, h1), (x1, h1)], closed=True, fill=False, ec='k', lw=LW_LINE))
    for gy in np.arange(4, h1 - 2, 4.5):
        f.line((x1 + 0.5, gy), (x1 + w1 - 0.5, gy), lw=LW_DASH * 0.7)
    # 건물2 (오른쪽, 높음)
    f.ax.add_patch(MplPolygon([(x2, 0), (x2 + w2, 0), (x2 + w2, H), (x2, H)], closed=True, fill=False, ec='k', lw=LW_LINE))
    for gy in np.arange(4, H - 2, 4.5):
        f.line((x2 + 0.5, gy), (x2 + w2 - 0.5, gy), lw=LW_DASH * 0.7)
    base1 = (x1 + w1, 0)
    roof1 = (x1 + w1, h1)
    top2 = (x2, H)
    f.dashed(base1, top2)
    f.dashed(roof1, top2)
    f.dashed(roof1, (x2, roof1[1]))
    f.angle(base1, (x1 + w1 + 3, 0), top2, 3.2, text=r'$60^{\circ}$', fs=9)
    f.angle(roof1, (x2, roof1[1]), top2, 2.6, text=r'$15^{\circ}$', fs=9)
    f.text(r'$20\sqrt{3}$', (x1, h1 / 2), dx=-10, dy=0, fs=9.5, ha='right')
    return _save(f)


def q19():
    f = PFig((-2.2, 6.0), (-2.6, 5.4), w_hwp=20000, name='sh26f_q19')
    O = (1.6, 1.4)
    R = 2.55
    from matplotlib.patches import Circle
    f.ax.add_patch(Circle(O, R, fill=False, ec='k', lw=LW_LINE))

    def pt(ang):
        r = math.radians(ang)
        return (O[0] + R * math.cos(r), O[1] + R * math.sin(r))

    A = pt(160)
    B = pt(230)
    C = pt(320)
    D = pt(70)
    for p, q in [(A, B), (B, C), (C, D), (D, A), (A, C), (B, D)]:
        f.line(p, q, lw=LW_LINE)

    def line_intersect(p1, p2, p3, p4):
        x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
        py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
        return (px, py)

    E = line_intersect(A, C, B, D)
    f.point('A', A, -14, 0)
    f.point('B', B, -6, -14)
    f.point('C', C, 10, -10)
    f.point('D', D, 6, 12)
    f.point('E', E, -4, 13)
    return _save(f)


if __name__ == '__main__':
    print('q06', q06())
    print('q13', q13())
    print('q19', q19())
