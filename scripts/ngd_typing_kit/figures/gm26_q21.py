# -*- coding: utf-8 -*-
"""광명고 공수2 q21 그림: 원 C1, 직선 y=x, 사각형 ABCD, 점 M,N.
2026-12-04: 평가원 스타일(PFig)로 재작도(batch 9).
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE, LW_CURVE
from matplotlib.patches import Circle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    C1 = (-3, 1)
    A, B, Cc, D = (2, 4), (0.5, 3), (1, 2), (2.5, 3)
    M, N = (-2 / 3, 0), (0.5, 0.5)
    f = PFig((-5.9, 4.1), (-2.1, 6.0), w_hwp=19500, name="gm26_q21")
    f.arrow_axes(-4.7, 3.4, -1.4, 5.2, origin=False)
    f.text("O", (0, 0), dx=9, dy=-9, ha="left", roman=True)

    f.line((-1.1, -1.1), (3.8, 3.8), lw=LW_LINE)
    f.text(r"$y=x$", (2.6, 2.6), dx=4, dy=5, ha="left", fs=9.5)

    f.ax.add_patch(Circle(C1, 1, fill=False, ec="k", lw=LW_CURVE, zorder=2))
    f.text(r"$C_{1}$", C1, dx=-2, dy=-12)
    f.text(r"$(x+3)^{2}+(y-1)^{2}=1$", (-3.0, 2.35), ha="center", fs=8)

    for p, q in zip([A, B, Cc, D], [B, Cc, D, A]):
        f.line(p, q, lw=LW_LINE)
    for pt, lab, dx, dy, ha in [(A, 'A', 6, 8, 'left'), (B, 'B', 3, 12, 'left'),
                                (Cc, 'C', -2, -12, 'right'), (D, 'D', 16, -14, 'left')]:
        f.text(lab, pt, dx=dx, dy=dy, ha=ha, roman=True)
    f.text("M", M, dx=-10, dy=-6, ha="right", roman=True)
    f.text("N", N, dx=8, dy=-2, roman=True)
    f.ngd_on((-1.3, -1.3), (3.3, 3.3), 0.72)
    return _save(f, "gm26_q21")


if __name__ == '__main__':
    print(make())
