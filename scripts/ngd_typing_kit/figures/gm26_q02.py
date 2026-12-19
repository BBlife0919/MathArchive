# -*- coding: utf-8 -*-
"""광명고 공수2 q02 그림: 원 (x-3)^2+(y+1)^2=4.
2026-12-04: 평가원 스타일(PFig)로 재작도(batch 9).
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_CURVE
from matplotlib.patches import Circle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    C = (3, -1)
    r = 2
    f = PFig((-1.6, 6.3), (-3.6, 3.2), w_hwp=13000, name="gm26_q02")
    f.arrow_axes(-1.4, 5.4, -3.4, 2.4, origin=False)
    f.text("O", (0, 0), dx=-8, dy=8, roman=True)

    f.ax.add_patch(Circle(C, r, fill=False, ec="k", lw=LW_CURVE, zorder=2))
    f.dashed((C[0], 0), C)
    f.dashed((0, C[1]), C)
    f.text("$3$", (3, 0), ha="center", va="center")
    f.text("$-1$", (0, -1), dx=-11, ha="right")

    direction = (1 / (2 ** 0.5), -1 / (2 ** 0.5))
    rp = (C[0] + r * direction[0], C[1] + r * direction[1])
    f.dashed(C, rp)
    mid = ((C[0] + rp[0]) / 2, (C[1] + rp[1]) / 2)
    f.text("$2$", mid, dx=6, dy=6)
    f.ngd_on((0, 0), (5.4, 0), 0.62)
    return _save(f, "gm26_q02")


if __name__ == '__main__':
    print(make())
