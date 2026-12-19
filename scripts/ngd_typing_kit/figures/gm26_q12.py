# -*- coding: utf-8 -*-
"""광명고 공수2 q12 그림: 원 (x-2/3)^2+(y-1/3)^2=2, 접선 x+y=3.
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


def make():
    C = (2 / 3, 1 / 3)
    r = np.sqrt(2)
    f = PFig((-1.9, 5.0), (-1.2, 5.2), w_hwp=13000, name="gm26_q12")
    f.arrow_axes(-1.4, 4.2, -1.0, 4.4, origin=False)
    f.text("O", (0, 0), dx=-8, dy=-8, roman=True)

    f.ax.add_patch(Circle(C, r, fill=False, ec="k", lw=LW_CURVE, zorder=2))
    f.line((3.7, -0.7), (-0.7, 3.7), lw=LW_LINE)
    f.text("$3$", (3, 0), dx=6, dy=-11, va="top")
    f.text("$3$", (0, 3), dx=-11, dy=6, ha="right")
    f.dashed((C[0], 0), C)
    f.dashed((0, C[1]), C)
    f.text(r"$(\frac{2}{3},\ \frac{1}{3})$", C, dx=5, dy=9, ha="center", va="bottom", fs=9)
    f.ngd_on((3.7, -0.7), (-0.7, 3.7), 0.68)
    return _save(f, "gm26_q12")


if __name__ == '__main__':
    print(make())
