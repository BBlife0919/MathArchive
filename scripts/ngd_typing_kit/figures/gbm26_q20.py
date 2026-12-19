# -*- coding: utf-8 -*-
"""광명북고 미적분1 q20 그림: 두 곡선 y=x^2-x, y=sqrt(3x+1)-1과 수직선 x=t, 삼각형 OPH/OHQ 칠.
2026-12-04: 평가원 스타일(PFig)로 재작도(batch 9).
"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gbm26_common import axes, curve
from pyeongga_style import PFig, LW_LINE, LW_DASH

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    t = 0.62
    f = PFig((-1.25, 4.75), (-1.4, 2.95), w_hwp=15000, name="gbm26_q20")
    Pp = (t, t * t - t)
    Qq = (t, np.sqrt(3 * t + 1) - 1)
    H = (t, 0)
    O = (0, 0)
    f.ax.fill([O[0], Pp[0], H[0]], [O[1], Pp[1], H[1]], fc="#D9D9D9", ec="none", zorder=0.6)
    f.ax.fill([O[0], H[0], Qq[0]], [O[1], H[1], Qq[1]], fc="#D9D9D9", ec="none", zorder=0.6)
    axes(f, -1.05, 2.9, -1.2, 2.3)
    curve(f, lambda x: x ** 2 - x, -0.8, 2.05)
    curve(f, lambda x: np.sqrt(3 * x + 1) - 1, -0.15, 2.4)
    f.line((t, -0.75), (t, 2.35), lw=LW_LINE)
    f.line(O, Pp, lw=LW_DASH)
    f.line(O, Qq, lw=LW_DASH)

    f.text("O", (0, 0), dx=-10, dy=-8, roman=True, fs=7.6)
    f.text("$x=t$", (t, 2.35), dy=9, fs=7.6)
    f.text("P", Pp, dx=7, dy=-8, roman=True, fs=7.6)
    f.text("Q", Qq, dx=-8, dy=9, roman=True, fs=7.6)
    f.text("H", H, dx=8, dy=7, roman=True, fs=7.6)
    f.text(r"$y=x^{2}-x$", (2.15, 2.32), dx=2, dy=1, ha="left", fs=7.6)
    f.text(r"$y=\sqrt{3x+1}-1$", (2.05, 0.95), ha="left", fs=7.6)
    f.ngd_on((-1.0, 0), (-0.45, 0), 0.5)
    return _save(f, "gbm26_q20")


if __name__ == '__main__':
    print(make())
