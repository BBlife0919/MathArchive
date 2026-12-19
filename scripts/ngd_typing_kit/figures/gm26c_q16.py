# -*- coding: utf-8 -*-
"""광명고 미적분1(gm26c) q16 그림: y=2sqrt(x), 점 P, 수선의 발 H, 수직이등분선 l과 x축 교점 Q.
2026-12-04: 평가원 스타일(PFig)로 재작도(batch 9).
"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    O = (0, 0)
    Pp = (2, 2 * np.sqrt(2))
    H = (2, 0)
    Q = (3, 0)
    M = ((O[0] + Pp[0]) / 2, (O[1] + Pp[1]) / 2)
    f = PFig((-1.4, 7.0), (-1.2, 5.0), w_hwp=14500, name="gm26c_q16")
    f.arrow_axes(-0.9, 4.5, -0.9, 4.4, origin=False)
    f.text("O", O, dx=-8, dy=-8, roman=True)

    xs = np.linspace(0, 3.6, 200)
    f.ax.plot(xs, 2 * np.sqrt(xs), color="k", lw=LW_CURVE, zorder=2)
    f.text(r"$y=2\sqrt{x}$", (3.6, 2 * np.sqrt(3.6)), dx=6, dy=4, ha="left", fs=10.5)

    f.line(O, Pp, lw=LW_LINE)
    f.line((-0.75, 3.9), Q, lw=LW_LINE)
    f.text("$l$", (-0.75, 3.9), dx=-3, dy=5, ha="right", fs=10.5)
    f.dashed(Pp, H)
    size_pt = 0.16 * f.pt_per_unit
    f.right_angle(H, Pp, (H[0] - 1, 0), size_pt)
    f.right_angle(M, Pp, Q, size_pt)
    f.ticks(O, M, n=1, size=0.16)
    f.ticks(M, Pp, n=1, size=0.16)
    f.text("P", Pp, dx=6, dy=7, ha="left", fs=10.5, roman=True)
    f.text("H", H, dy=-10, va="top", fs=10.5, roman=True)
    f.text("Q", Q, dx=6, dy=-4, ha="left", va="top", fs=10.5, roman=True)
    f.ngd_on(O, H, 0.55)
    return _save(f, "gm26c_q16")


if __name__ == '__main__':
    print(make())
