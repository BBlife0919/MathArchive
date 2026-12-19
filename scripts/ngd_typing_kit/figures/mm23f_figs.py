# -*- coding: utf-8 -*-
"""명문고 2023 2학기기말 그림: Q3 유리함수 그래프+수선의 발, Q5 무리함수 그래프, Q12 5영역 색칠.
평가원 스타일(PFig)로 재작성."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "png")


def q03():
    f = PFig((-1.0, 6.3), (-1.0, 8.5), w_hwp=12500, name="mm23f_q03")
    for (p, q) in (((-0.6, 0), (6.1, 0)), ((0, -0.6), (0, 8.1))):
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=0.8, color='k'), zorder=3)
    f.text('$x$', (5.8, 0), dx=0, dy=-11)
    f.text('$y$', (0, 7.8), dx=-10, dy=0)
    f.curve(lambda x: 9 / (x - 1) + 2, 1.6, 6.0)
    f.dashed((1, 0), (1, 7.8))
    f.dashed((-0.6, 2), (6.0, 2))
    px = 4.0
    py = 9 / (px - 1) + 2
    f.dashed((px, 2), (px, py))
    f.dashed((1, py), (px, py))
    f.right_angle((px, 2), (px, py), (px - 1, 2))
    f.right_angle((1, py), (px, py), (1, py - 1))
    f.point('O', (0, 0), dx=-9, dy=-9)
    f.point('P', (px, py), dx=10, dy=10)
    f.point('Q', (px, 2), dx=0, dy=-14)
    f.point('R', (1, py), dx=-22, dy=0)
    f.text('1', (1, 0), dx=0, dy=-11, fs=9)
    f.text('2', (0, 2), dx=-10, dy=9, fs=9)
    return f.save(f"{OUT}/mm23f_q03.png")


def q05():
    f = PFig((-0.8, 4.3), (-1.0, 4.3), w_hwp=9500, name="mm23f_q05")
    for (p, q) in (((-0.6, 0), (4.1, 0)), ((0, -0.6), (0, 4.1))):
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=0.8, color='k'), zorder=3)
    f.text('$x$', (3.8, 0), dx=0, dy=-11)
    f.text('$y$', (0, 3.8), dx=-10, dy=0)
    f.curve(lambda x: np.sqrt(max(0.0, -2 * x + 4)) + 1, -2.0, 2.0)
    f.dashed((2, 0), (2, 1))
    f.dashed((0, 1), (2, 1))
    f.point('O', (0, 0), dx=-9, dy=-9)
    f.text('3', (0, 3), dx=-9, dy=-9, fs=9)
    f.text('1', (0, 1), dx=-10, dy=0, fs=9)
    f.text('2', (2, 0), dx=0, dy=-11, fs=9)
    return f.save(f"{OUT}/mm23f_q05.png")


def q12():
    f = PFig((-0.3, 6.3), (-0.3, 4.3), w_hwp=12000, name="mm23f_q12")
    rects = [
        [(0, 2.6), (2, 2.6), (2, 4), (0, 4)],      # A
        [(2, 2), (4, 2), (4, 4), (2, 4)],          # B
        [(4, 2), (6, 2), (6, 4), (4, 4)],          # C
        [(0, 0), (2, 0), (2, 2.6), (0, 2.6)],      # E
        [(2, 0), (6, 0), (6, 2), (2, 2)],          # D
    ]
    for pts in rects:
        for p, q in zip(pts, pts[1:] + pts[:1]):
            f.line(p, q)
    f.text('$A$', (1, 3.3), fs=11)
    f.text('$B$', (3, 3), fs=11)
    f.text('$C$', (5, 3), fs=11)
    f.text('$E$', (1, 1.3), fs=11)
    f.text('$D$', (4, 1), fs=11)
    return f.save(f"{OUT}/mm23f_q12.png")


if __name__ == '__main__':
    print(q03())
    print(q05())
    print(q12())
