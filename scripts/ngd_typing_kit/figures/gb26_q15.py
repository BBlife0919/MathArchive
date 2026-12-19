# -*- coding: utf-8 -*-
"""광명북고 공수2 q15 그림: y=x^2 그래프, x=-1 수선, 영역 칠.
2026-12-04: 평가원 스타일(PFig)로 재작도(batch 9).
"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    f = PFig((-3.2, 2.8), (-1.9, 2.7), w_hwp=12000, name="gb26_q15")
    xh = np.linspace(-1, 0, 100)
    f.ax.fill_between(xh, 0, xh ** 2, color="#8c8c8c", lw=0, zorder=1)
    f.arrow_axes(-1.8, 2.2, -1.45, 2.1, origin=False)

    f.line((-1, -1.35), (-1, 2.0), lw=LW_LINE)  # x = -1
    f.curve(lambda x: x ** 2, -1, 1)
    f.dashed((-1, 1), (1, 1))
    f.dashed((1, 0), (1, 1))

    f.text("O", (0, 0), dx=6, dy=-8, roman=True)
    f.text("$1$", (0, 1), dx=-7, dy=8, ha="right", va="bottom")
    f.text("$1$", (1, 0), dx=5, dy=-9, va="top")
    f.text("$-1$", (-1, 0), dx=-3, dy=-9, ha="right", va="top")
    f.text("C", (1, 1), dx=8, dy=5, roman=True)
    f.text("$x=-1$", (-1, -1.3), dx=-5, dy=0, ha="right")
    f.ngd_on((-1, -1.35), (-1, 2.0), 0.88)
    return _save(f, "gb26_q15")


if __name__ == '__main__':
    print(make())
