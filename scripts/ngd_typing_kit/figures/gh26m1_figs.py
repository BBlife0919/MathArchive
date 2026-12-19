# -*- coding: utf-8 -*-
"""광휘고 gh26m1 Q07 본문 그림: y=a*cos(bx-c), 진폭7, 주기8pi, 최댓값 x=2pi,10pi.
2026-12-04: 평가원 스타일(PFig)로 재작도. 좌표·도형은 원본과 동일 유지(명백한 오류 없음).
실행: python3 gh26m1_figs.py"""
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


def q07():
    xmin, xmax0 = -2 * np.pi - 3.0, 10 * np.pi + 6.0
    xmax = xmax0 + 2.6
    f = PFig((xmin, xmax), (-10.3, 10.8), w_hwp=20000, name="gh26m1_q07")
    xs = np.linspace(xmin + 0.3, xmax0 - 0.3, 400)
    ys = 7 * np.cos((1 / 4) * xs - np.pi / 2)
    f.ax.plot(xs, ys, color='k', lw=1.07, zorder=3)
    f.arrow_axes(xmin + 0.5, xmax0 - 2.0, -9.2, 9.8, xl="$x$", yl="$y$", origin=False)
    f.dashed((-2 * np.pi, 0), (-2 * np.pi, 7))
    f.dashed((-2 * np.pi, 7), (2 * np.pi, 7))
    f.dashed((2 * np.pi, 0), (2 * np.pi, 7))
    f.dashed((6 * np.pi, 0), (6 * np.pi, -7))
    f.dashed((10 * np.pi, 0), (10 * np.pi, 7))
    f.text('O', (0, 0), dx=-9, dy=-11, fs=8, roman=True, ha='right', va='top')
    f.text('$-2\\pi$', (-2 * np.pi, 0), dx=-4, dy=-14, fs=9)
    f.text('$2\\pi$', (2 * np.pi, 0), dx=4, dy=-14, fs=9)
    f.text('$6\\pi$', (6 * np.pi, 0), dx=4, dy=-14, fs=9)
    f.text('$10\\pi$', (10 * np.pi, 0), dx=10, dy=-14, fs=9)
    f.text('$7$', (0, 7), dx=-10, dy=0, fs=9)
    f.text('$-7$', (0, -7), dx=-14, dy=-6, fs=9)
    return _save(f, "gh26m1_q07")


if __name__ == '__main__':
    print('q07', q07())
    print('done')
