# -*- coding: utf-8 -*-
"""명문고 2024 2학기기말 그림: Q3 유리함수 그래프, Q6 도로망(다중그래프), Q15 정팔각형.
평가원 스타일(PFig)로 재작성."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "png")


def q03():
    f = PFig((-2.8, 4.4), (-1.8, 6.2), w_hwp=10500, name="mm24f_q03")
    for (p, q) in (((-2.6, 0), (4.2, 0)), ((0, -1.6), (0, 6.0))):
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=0.8, color='k'), zorder=3)
    f.curve(lambda x: (2 * x + 1) / (x + 1), -2.5, -1.25)
    f.curve(lambda x: (2 * x + 1) / (x + 1), -0.75, 4.1)
    f.dashed((-2.6, 2), (4.0, 2))
    f.dashed((-1, -1.6), (-1, 5.8))
    f.text('$y$', (0, 5.5), dx=-10, dy=0, fs=10)
    f.text('$x$', (3.8, 0), dx=0, dy=-11, fs=10)
    f.text('O', (0, 0), dx=9, dy=-9, roman=True, fs=9)
    f.text('2', (0, 2), dx=-9, dy=9, fs=9)
    f.text('1', (0, 1), dx=-9, dy=-2, fs=9)
    f.text('-1', (-1, 0), dx=-8, dy=-12, fs=9)
    return f.save(f"{OUT}/mm24f_q03.png")


def q06():
    f = PFig((-1.3, 7.3), (-4.0, 4.0), w_hwp=10000, name="mm24f_q06")
    A, B, C, D = (0, 0), (3, 3), (3, -3), (6, 0)
    f.line(A, B); f.line(B, C); f.line(C, D); f.line(B, D)
    t = np.linspace(0, 1, 60)

    def bez(p, q, bulge):
        p, q = np.array(p, float), np.array(q, float)
        u = q - p
        nrm = np.array([-u[1], u[0]]) / np.hypot(*u)
        ctrl = (p + q) / 2 + nrm * bulge
        tt = t[:, None]
        return (1 - tt) ** 2 * p + 2 * (1 - tt) * tt * ctrl + tt ** 2 * q

    for bulge in (0.9, -0.9):
        pts = bez(A, C, bulge)
        f.ax.plot(pts[:, 0], pts[:, 1], color='k', lw=LW_LINE, zorder=2)
    for bulge in (1.1, -1.1):
        pts = bez(B, D, bulge)
        f.ax.plot(pts[:, 0], pts[:, 1], color='k', lw=LW_LINE, zorder=2)
    f.point('A', A, dx=-11, dy=0)
    f.point('B', B, dx=0, dy=6)
    f.point('C', C, dx=0, dy=-6)
    f.point('D', D, dx=8, dy=-9)
    return f.save(f"{OUT}/mm24f_q06.png")


def q15():
    f = PFig((-1.3, 1.3), (-1.3, 1.3), w_hwp=7000, name="mm24f_q15")
    n = 8
    ang0 = 90 + 360 / (2 * n)
    pts = [(np.cos(np.radians(ang0 + 360 * k / n)), np.sin(np.radians(ang0 + 360 * k / n))) for k in range(n)]
    for p, q in zip(pts, pts[1:] + pts[:1]):
        f.line(p, q)
    return f.save(f"{OUT}/mm24f_q15.png")


if __name__ == '__main__':
    print(q03())
    print(q06())
    print(q15())
