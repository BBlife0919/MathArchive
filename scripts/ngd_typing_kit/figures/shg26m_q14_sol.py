# -*- coding: utf-8 -*-
"""소하고 shg26m Q14 해설용 그림: y=5cos(pi x/4) 그래프 일부.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 점 마커는 생략하고 안내선+라벨만 유지).
실행: python3 shg26m_q14_sol.py"""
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
    f = PFig((-1.7, 17.6), (-6.6, 7.0), w_hwp=22000, name='shg26m_q14_sol')
    PI = np.pi
    xs = np.linspace(0, 16, 300)
    ys = 5 * np.cos(PI * xs / 4)
    f.ax.plot(xs, ys, color='k', lw=LW_CURVE, zorder=3)
    f.dashed((-0.8, 5), (16.3, 5))
    f.arrow_axes(-1.0, 17.2, -6.4, 6.8, xl=None, yl=None, origin=False)
    f.text('$x$', (17.2, 0), dx=10, dy=-10, fs=10)
    f.text('$y$', (0.85, 6.5), fs=10)
    f.text('$O$', (0, 0), dx=-11, dy=-11, fs=10)
    f.text('$5$', (0, 5), dx=-13, dy=0, fs=9)
    f.text('$2$', (2, 0), dx=0, dy=-14, fs=9)
    f.text('$6$', (6, 0), dx=0, dy=-14, fs=9)
    f.text('$8$', (8, 0), dx=-4, dy=14, fs=9)
    f.text('$y=5\\cos\\left(\\frac{\\pi}{4}x\\right)$', (11.3, 1.9), fs=9.5, ha='left')
    return _save(f, 'shg26m_q14_sol')


if __name__ == '__main__':
    print(make())
    print('done')
