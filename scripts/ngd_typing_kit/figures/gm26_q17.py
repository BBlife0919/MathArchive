# -*- coding: utf-8 -*-
"""광명고 공수2 q17 그림: 원 x^2+y^2=16, 두 현 AB, AC(수직), 점 C'.
2026-12-04: 평가원 스타일(PFig)로 재작도(batch 9).
"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE, LW_CURVE
from matplotlib.patches import Circle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def _unit(v):
    v = np.array(v, float)
    return v / np.hypot(*v)


def make():
    r = 4
    A = (4, 0)
    B = (-2, -2 * np.sqrt(3))
    Cc = (2, 2 * np.sqrt(3))
    Cp = (2, -2 * np.sqrt(3))
    f = PFig((-5.8, 6.3), (-6.2, 6.3), w_hwp=14000, name="gm26_q17")
    f.arrow_axes(-5.2, 4.9, -5.2, 4.4, xl="", origin=False)
    f.text("$x$", (4.9, 0), dx=7, dy=-9, ha="left", va="top")
    f.text("O", (0, 0), dx=-8, dy=-8, roman=True)

    f.ax.add_patch(Circle((0, 0), r, fill=False, ec="k", lw=LW_CURVE, zorder=2))
    f.text(r"$x^{2}+y^{2}=16$", (-5.6, 4.4), ha="left")

    d = _unit(np.subtract(B, A))
    p1 = np.subtract(A, d * 1.6)
    p2 = np.add(B, d * 1.0)
    f.line(tuple(p1), tuple(p2), lw=LW_LINE)
    d2 = _unit(np.subtract(Cc, A))
    q1 = np.subtract(A, d2 * 1.3)
    q2 = np.add(Cc, d2 * 0.5)
    f.line(tuple(q1), tuple(q2), lw=LW_LINE)
    f.dashed(Cc, Cp)
    size_pt = 0.55 * f.pt_per_unit
    f.right_angle(A, Cc, B, size_pt)
    for pt, lab, dx, dy in [(A, 'A', -8, -14), (Cc, 'C', 8, 4), (Cp, "C'", 14, -4)]:
        f.text(lab, pt, dx=dx, dy=dy, roman=True)
    f.text(r"B$(-2,\ -2\sqrt{3})$", (-2.9, -4.6), ha="center", va="center")
    f.ngd_on(A, Cc, 0.35)
    return _save(f, "gm26_q17")


if __name__ == '__main__':
    print(make())
