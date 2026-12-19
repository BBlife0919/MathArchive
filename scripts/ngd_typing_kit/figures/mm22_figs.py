# -*- coding: utf-8 -*-
"""명문고 1학년 2022 2학기기말 수학(하) 그림 4종 (Q7, Q11, Q18, Q18sol). 평가원 스타일(PFig)로 재작성.
실행: python3 mm22_figs.py
(q18sol은 mm22_content.py에서 실제로 참조되지 않는 미사용 그림 — 호환을 위해 함께 포팅만 해 둔다.)"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "png")


def q07():
    f = PFig((-0.9, 6.5), (-0.9, 7.5), w_hwp=15000, name="mm22_q07")
    f.arrow_axes(0, 5.9, 0, 6.8, origin=True)
    f.dashed((1, 0), (1, 6.5))
    f.dashed((0, 2), (5.8, 2))
    f.curve(lambda x: 4 / (x - 1) + 2, 1.35, 5.8)
    Px, Py = 2.5, 4 / (2.5 - 1) + 2
    f.line((1, Py), (Px, Py), lw=LW_LINE)
    f.line((Px, 2), (Px, Py), lw=LW_LINE)
    f.right_angle((1, Py), (1, Py - 0.3), (Px, Py), size_pt=4.5)
    f.right_angle((Px, 2), (Px, 2.3), (Px, Py), size_pt=4.5)
    f.point('P', (Px, Py), dx=8, dy=6)
    f.point('R', (1, Py), dx=8, dy=-14)
    f.point('Q', (Px, 2), dx=13, dy=5)
    f.text('1', (1, 0), dx=0, dy=-9)
    f.text('2', (0, 2), dx=-9, dy=0)
    f.text('$y=\\dfrac{4}{x-1}+2$', (3.9, 5.75), fs=9.5)
    f.text('$(x>1)$', (4.8, 4.0), fs=9)
    return f.save(f"{OUT}/mm22_q07.png")


def q11():
    f = PFig((-1.1, 5.9), (-1.2, 3.1), w_hwp=13000, name="mm22_q11")
    A, B, C, D = (0, 1.1), (2.6, 2.4), (2.6, -0.2), (5.0, 1.1)
    f.line(A, B); f.line(B, C); f.line(C, D); f.line(B, D)
    # A-C 2개 곡선(렌즈 모양 2중 도로)
    t = np.linspace(0, 1, 60)
    mid = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    nrm = np.array([-(C[1] - A[1]), C[0] - A[0]])
    nrm = nrm / np.hypot(*nrm)
    for s in (0.35, -0.35):
        ctrl = np.array(mid) + nrm * s
        pts = (1 - t)[:, None] ** 2 * np.array(A) + 2 * (1 - t)[:, None] * t[:, None] * ctrl + t[:, None] ** 2 * np.array(C)
        f.ax.plot(pts[:, 0], pts[:, 1], color='k', lw=LW_LINE)
    # B-D 2개 곡선 + 직선 1개 = 총 3개
    mid2 = ((B[0] + D[0]) / 2, (B[1] + D[1]) / 2)
    nrm2 = np.array([-(D[1] - B[1]), D[0] - B[0]])
    nrm2 = nrm2 / np.hypot(*nrm2)
    for s in (0.3, -0.55):
        ctrl = np.array(mid2) + nrm2 * s
        pts = (1 - t)[:, None] ** 2 * np.array(B) + 2 * (1 - t)[:, None] * t[:, None] * ctrl + t[:, None] ** 2 * np.array(D)
        f.ax.plot(pts[:, 0], pts[:, 1], color='k', lw=LW_LINE)
    f.point('A', A, dx=-13, dy=0)
    f.point('B', B, dx=0, dy=7)
    f.point('C', C, dx=0, dy=-11)
    f.point('D', D, dx=13, dy=0)
    return f.save(f"{OUT}/mm22_q11.png")


def q18():
    f = PFig((-1.0, 6.0), (-2.2, 6.5), w_hwp=13000, name="mm22_q18")
    f.line((0, -2.0), (0, 6.3))
    f.line((-0.8, 0), (5.8, 0))
    f.dashed((2, -2.0), (2, 6.3))
    f.dashed((-0.8, 4), (5.8, 4))
    f.curve(lambda x: 4 / (x - 2) + 4, -0.6, 1.85)
    f.curve(lambda x: 4 / (x - 2) + 4, 2.15, 5.8)
    f.text('4', (0, 4), dx=-9, dy=9)
    f.text('2', (0, 2), dx=-9, dy=0)
    f.text('2', (2, 0), dx=9, dy=-13)
    f.point('O', (0, 0), dx=-9, dy=-9)
    f.text('$x$', (5.3, 0), dx=0, dy=9)
    f.text('$y$', (0, 6.0), dx=-9, dy=0)
    return f.save(f"{OUT}/mm22_q18.png")


def q18sol():
    f = PFig((-7.5, 14), (-7, 3), w_hwp=13000, name="mm22_q18sol")
    f.line((0, -5.8), (0, 1.8))
    f.line((-5.8, 0), (13.8, 0))
    f.curve(lambda x: np.sqrt(x + 4) - 4, -4, 12)
    f.closed_point((-4, -4))
    f.text('$(-4,-4)$', (-4, -4), dx=0, dy=-12, fs=8.5)
    f.text('$(0,-2)$', (0, -2), dx=26, dy=-8, fs=8.5)
    f.text('$(12,0)$', (12, 0), dx=-8, dy=10, fs=8.5)
    return f.save(f"{OUT}/mm22_q18sol.png")


if __name__ == '__main__':
    for info in (q07(), q11(), q18(), q18sol()):
        print(info)
