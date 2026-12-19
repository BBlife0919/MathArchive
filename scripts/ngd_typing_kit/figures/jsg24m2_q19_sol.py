# -*- coding: utf-8 -*-
"""jsg24m2 Q19 해설용 그림: f(x)=3x+6+|x-2| 꺾인 그래프 (x<2: 2x+8, x>=2: 4x+4), 꺾이는 점(2,12).
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 점 마커는 PFig 규칙상 생략하고 안내선+라벨만 유지).
실행: python3 jsg24m2_q19_sol.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    f = PFig((-3.4, 4.6), (-1.5, 9.2), w_hwp=20000, name='jsg24m2_q19_sol')
    xs1 = np.linspace(-3.0, 2, 80)
    ys1 = xs1 + 5
    xs2 = np.linspace(2, 4.2, 80)
    ys2 = 2 * xs2 + 3
    f.ax.plot(xs1, ys1, color='k', lw=LW_CURVE, zorder=3)
    f.ax.plot(xs2, ys2, color='k', lw=LW_CURVE, zorder=3)
    f.dashed((-3.2, 7), (2, 7))
    f.dashed((2, -1.3), (2, 7))
    f.arrow_axes(-3.3, 4.5, -1.3, 8.9, xl='$x$', yl='$y$', origin=False)
    f.text('$O$', (0, 0), dx=-11, dy=-11, fs=10, roman=True)
    f.text('$2$', (2, 0), dx=10, dy=-13, fs=9)
    f.text('$12$', (0, 7), dx=-17, dy=0, fs=9)
    f.text('$y=f(x)$', (-3.0, 1.8), fs=9.5, ha='left')
    return _save(f, 'jsg24m2_q19_sol')


if __name__ == '__main__':
    print('make', make())
