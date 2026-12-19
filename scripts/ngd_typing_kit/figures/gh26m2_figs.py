# -*- coding: utf-8 -*-
"""광휘고 gh26m2 Q05 해설용(본문) 그림: 조각함수 그래프(3군데 특이점).
line (x<0, slope~3.5) -> (0,3) filled; open(0,1)-filled line to open(1,2);
filled(1,1) start increasing curve.
2026-12-04: 평가원 스타일(PFig)로 재작도. 좌표·도형은 원본과 동일 유지(명백한 오류 없음).
실행: python3 gh26m2_figs.py"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q05():
    f = PFig((-2.0, 2.3), (-2.8, 3.6), w_hwp=20000, name="gh26m2_q05")
    xs1 = np.linspace(-1.75, 0, 60)
    f.ax.plot(xs1, 3 + 3.5 * xs1, color='k', lw=1.07, zorder=3)
    f.closed_point((0, 3))
    f.open_point((0, 1))
    xs2 = np.linspace(0, 1, 60)
    f.ax.plot(xs2, 1 + xs2, color='k', lw=1.07, zorder=3)
    f.open_point((1, 2))
    f.closed_point((1, 1))
    xs3 = np.linspace(1, 2.1, 60)
    f.ax.plot(xs3, 1 + 0.9 * (xs3 - 1) ** 2, color='k', lw=1.07, zorder=3)
    f.dashed((-1.9, 1), (0, 1))
    f.dashed((0, 2), (1, 2))
    f.dashed((1, 0), (1, 2))
    f.arrow_axes(-2.0, 2.2, -2.6, 3.4, xl="$x$", yl="$y$", origin=False)
    f.text('$O$', (0, 0), dx=-11, dy=-11, fs=10)
    f.text('$-1$', (-1, 0), dx=-4, dy=-15, fs=9)
    f.text('$1$', (1, 0), dx=0, dy=-15, fs=9)
    f.text('$3$', (0, 3), dx=-13, dy=0, fs=9)
    f.text('$2$', (0, 2), dx=-13, dy=0, fs=9)
    f.text('$1$', (0, 1), dx=-13, dy=0, fs=9)
    return _save(f, "gh26m2_q05")


if __name__ == '__main__':
    print('q05', q05())
    print('done')
