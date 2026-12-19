# -*- coding: utf-8 -*-
"""소하고 그림: q1 조각함수 그래프(열린/닫힌 점 포함).
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로)."""
import sys, os, json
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
    f = PFig((-2.5, 2.9), (-1.5, 3.55), w_hwp=15500, name='soha_q1')
    f.arrow_axes(-2.35, 2.6, -1.3, 3.25, xl=None, yl=None, origin=False)
    f.text('$x$', (2.6, 0), 6, -2)
    f.text('$y$', (0, 3.25), 8, 4)
    f.text('$O$', (0, 0), -9, -9)
    f.text('$-1$', (-1, 0), -10, -14, ha='right')

    a1 = 1.5   # a+1
    a0 = 0.5   # a
    am1 = -0.5  # a-1

    # horizontal ray for x < -1 at height a+1
    f.line((-2.15, a1), (-1, a1))
    f.text('$y=f(x)$', (-2.15, a1), 4, 14, ha='left')

    # dashed guide lines to y-axis
    f.dashed((-1, a1), (0, a1))
    f.dashed((-1, a0), (0, a0))
    f.dashed((-1, am1), (0, am1))
    f.dashed((-1, am1), (-1, a1))
    f.text('$a+1$', (0, a1), 10, 2, ha='left')
    f.text('$a$', (0, a0), 10, 2, ha='left')
    f.text('$a-1$', (0, am1), 12, 2, ha='left')

    # open circle at (-1, a+1), filled dot at (-1,a), open circle at (-1,a-1)
    f.open_point((-1, a1), r_pt=2.5)
    f.closed_point((-1, a0))
    f.open_point((-1, am1), r_pt=2.5)

    # curve for -1 <= x <= 0 : from open circle (-1,a-1) down to a trough then rising to origin area
    xs1 = np.linspace(-1, 0.05, 100)
    ys1 = 0.55 * (xs1 + 0.15) ** 2 - 0.62
    f.ax.plot(xs1, ys1, color='k', lw=LW_CURVE, zorder=2.5)

    # curve for x>=0 rising steeply (parabola-like) through to upper right
    xs2 = np.linspace(0.0, 2.25, 100)
    ys2 = 0.78 * xs2 ** 2 - 0.05
    f.ax.plot(xs2, ys2, color='k', lw=LW_CURVE, zorder=2.5)

    f.ngd_on((-1.75, a1), (-1, a1), 0.5)
    return _save(f, 'soha_q1')


if __name__ == '__main__':
    print(make())
