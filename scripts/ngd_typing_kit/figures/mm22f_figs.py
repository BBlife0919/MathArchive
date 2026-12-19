# -*- coding: utf-8 -*-
"""명문고 2학년 2022 1학기기말 그림: Q7 삼각함수 그래프, Q17 삼각형(ADE), Q20 원에 내접하는 사각형.
평가원 스타일(PFig)로 재작성."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE, LW_DASH
from matplotlib.patches import Circle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "png")


def q07():
    f = PFig((-3.0, 4.6), (-1.4, 6.2), w_hwp=15000, name="mm22f_q07")
    for (p, q) in (((-2.9, 0), (4.4, 0)), ((0, -1.2), (0, 6.0))):
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k'), zorder=3)
    f.curve(lambda x: -2 * np.cos(3 * x) + 2, -2.8, 4.3)
    f.dashed((-2.9, 4), (4.3, 4))
    for xv in (-np.pi / 3, np.pi / 3, np.pi):
        f.dashed((xv, 0), (xv, 4))
    f.text('$x$', (4.2, 0), dx=0, dy=-10)
    f.text('$y$', (0, 5.5), dx=-10, dy=0)
    f.text('4', (0, 4), dx=-9, dy=9)
    f.text(r'$-\pi/3$', (-np.pi / 3, 0), dy=-16, fs=9)
    f.text(r'$\pi/3$', (np.pi / 3, 0), dy=-16, fs=9)
    f.text(r'$\pi$', (np.pi, 0), dy=-16, fs=9)
    return f.save(f"{OUT}/mm22f_q07.png")


def q17():
    f = PFig((-1.4, 9.0), (-1.4, 5.6), w_hwp=10500, name="mm22f_q17")
    A = np.array([3.0, 4.2])
    B = np.array([0.0, 0.0])
    C = np.array([7.2, 0.0])
    uAB = (B - A) / np.linalg.norm(B - A)
    uAC = (C - A) / np.linalg.norm(C - A)
    D = A + uAB * 1.5
    E = A + uAC * 2.0
    f.line(A, B); f.line(B, C); f.line(C, A)
    f.line(D, E, lw=LW_LINE)
    t = np.linspace(0, 1, 60)
    mid = (D + E) / 2 + np.array([0, -0.35])
    bez = (1 - t[:, None]) ** 2 * D + 2 * (1 - t[:, None]) * t[:, None] * mid + t[:, None] ** 2 * E
    arcB = (1 - t[:, None]) ** 2 * B + 2 * (1 - t[:, None]) * t[:, None] * (np.array([3.6, -0.9])) + t[:, None] ** 2 * C
    f.ax.plot(arcB[:, 0], arcB[:, 1], ls=(0, (3.2, 2.4)), lw=LW_DASH, color='k', zorder=2)
    f.angle(A, D, E, 0.45, text='120°', fs=7, tr=0.95)
    f.point('A', A, dx=0, dy=8)
    f.point('B', B, dx=-10, dy=-4)
    f.text('D', D, dx=-10, dy=4, roman=True, fs=9)
    f.text('E', E, dx=10, dy=4, roman=True, fs=9)
    f.point('C', C, dx=10, dy=-4)
    f.text('4', B + (A - B) * 0.35, dx=-9, dy=0, fs=9)
    f.text('6', A + (C - A) * 0.55, dx=9, dy=0, fs=9)
    return f.save(f"{OUT}/mm22f_q17.png")


def q20():
    f = PFig((-1.6, 1.6), (-1.6, 1.6), w_hwp=10000, name="mm22f_q20")
    angs = {'C': 100, 'D': 190, 'A': 260, 'B': 340}
    pts = {k: (np.cos(np.radians(v)), np.sin(np.radians(v))) for k, v in angs.items()}
    f.ax.add_patch(Circle((0, 0), 1, fill=False, ec='k', lw=LW_LINE, zorder=2))
    f.line(pts['A'], pts['B'])
    f.line(pts['B'], pts['C'])
    f.line(pts['C'], pts['D'])
    f.line(pts['D'], pts['A'])
    f.dashed(pts['A'], pts['C'])
    f.dashed(pts['B'], pts['D'])
    f.point('C', pts['C'], dx=0, dy=11)
    f.point('D', pts['D'], dx=-11, dy=2)
    f.point('A', pts['A'], dx=-4, dy=-11)
    f.point('B', pts['B'], dx=11, dy=-4)
    f.text('3', ((pts['C'][0] + pts['D'][0]) / 2, (pts['C'][1] + pts['D'][1]) / 2), dx=-14, dy=9, fs=9)
    f.text('6', ((pts['B'][0] + pts['C'][0]) / 2, (pts['B'][1] + pts['C'][1]) / 2), dx=7, dy=2, fs=9)
    f.text('4', ((pts['A'][0] + pts['B'][0]) / 2, (pts['A'][1] + pts['B'][1]) / 2), dx=10, dy=-10, fs=9)
    return f.save(f"{OUT}/mm22f_q20.png")


if __name__ == '__main__':
    print(q07())
    print(q17())
    print(q20())
