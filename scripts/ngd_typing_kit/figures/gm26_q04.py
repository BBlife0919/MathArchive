# -*- coding: utf-8 -*-
"""광명고 공수2 q04 그림: 두 포물선(원점 대칭) y=x^2, y=-x^2, 점 P,P'.
2026-12-04: 평가원 스타일(PFig)로 재작도(batch 9).
"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    f = PFig((-2.6, 5.1), (-5.7, 6.6), w_hwp=12500, name="gm26_q04")
    f.arrow_axes(-2.4, 4.2, -5.1, 5.4, origin=False)
    f.text("O", (0, 0), dx=-9, dy=-20, ha="right", va="top", roman=True)

    xs = np.linspace(-0.75, 2.15, 200)
    f.ax.plot(xs, xs ** 2, color="k", lw=LW_CURVE, zorder=2)
    f.ax.plot(xs, -xs ** 2, color="k", lw=LW_CURVE, zorder=2)
    f.text(r"$f(x,\ y)=0$", (2.3, 6.15), ha="center")
    f.text(r"$y=-x^{2}$", (0.3, -5.35), ha="left")

    Pp, Pq, Pm = (2, 4), (2, -4), (2, 0)
    f.dashed(Pp, Pm)
    f.dashed(Pm, Pq)
    size_pt = 0.22 * f.pt_per_unit
    f.right_angle(Pm, (2, 4), (3, 0), size_pt)
    f.ticks(Pp, Pm, n=1, size=0.12)
    f.ticks(Pm, Pq, n=1, size=0.12)
    f.text(r"P$(2,\ 4)$", Pp, dx=8, dy=6, ha="left")
    f.text(r"P'$(a,\ b)$", Pq, dx=10, dy=-10, ha="left", va="top")
    f.ngd_on((1.3, 1.69), (1.9, 3.61), 0.5)
    return _save(f, "gm26_q04")


if __name__ == '__main__':
    print(make())
