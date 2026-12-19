# -*- coding: utf-8 -*-
"""광명고 공수2 q18 그림: 두 원 x^2+y^2=4, (x-6)^2+(y-8)^2=9, 외부 점 P에서의 두 접선 중 하나, 접점 Q.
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


def _rot(v, deg):
    a = np.radians(deg)
    c, s = np.cos(a), np.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def make():
    O = (0, 0)
    rO = 2
    Cc = (6, 8)
    rC = 3
    Pp = (2 * np.cos(np.radians(58)), 2 * np.sin(np.radians(58)))
    d = np.hypot(*(np.subtract(Cc, Pp)))
    beta = np.arccos(rC / d)
    u = _unit(np.subtract(Pp, Cc))
    T1 = np.add(Cc, rC * _rot(u, np.degrees(beta)))
    T2 = np.add(Cc, rC * _rot(u, -np.degrees(beta)))
    Qq = T1 if T1[1] > T2[1] else T2

    f = PFig((-2.6, 11.8), (-3.1, 13.6), w_hwp=14000, name="gm26_q18")
    f.arrow_axes(-2.4, 10.2, -2.9, 12.8, origin=False)
    for xv in range(-2, 10):
        if xv == 0 or xv == 6:
            continue
        f.text(f"${xv}$", (xv, 0), dy=-8, va="top", fs=7)
    for yv in range(1, 12):
        if yv == 8:
            continue
        f.text(f"${yv}$", (0, yv), dx=-8, ha="right", fs=7)

    f.ax.add_patch(Circle(O, rO, fill=False, ec="k", lw=LW_CURVE, zorder=2))
    f.text(r"$x^{2}+y^{2}=4$", (-1.8, -2.0), ha="left", va="top", fs=7.5)
    f.ax.add_patch(Circle(Cc, rC, fill=False, ec="k", lw=LW_CURVE, zorder=2))
    f.text(r"$C:(x-6)^{2}+(y-8)^{2}=9$", (Cc[0], Cc[1] + rC), dy=10, fs=8)
    f.dashed((Cc[0], 0), Cc)
    f.dashed((0, Cc[1]), Cc)
    f.text("$6$", (6, 0), dy=-11, va="top")
    f.text("$8$", (0, 8), dx=-11, ha="right")

    f.line(Pp, tuple(Qq), lw=LW_LINE)
    size_pt = 0.35 * f.pt_per_unit
    f.right_angle(tuple(Qq), Pp, Cc, size_pt)
    f.text("P", Pp, dx=9, dy=9, ha="left", va="bottom")
    f.text("Q", tuple(Qq), dx=8, dy=4)
    f.ngd_on(Pp, tuple(Qq), 0.4)
    return _save(f, "gm26_q18")


if __name__ == '__main__':
    print(make())
