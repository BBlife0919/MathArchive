# -*- coding: utf-8 -*-
"""충현고 2024 2학기중간 수학2 그림(불연속 그래프, Q18 해설용 f/f(-x) 그래프).
2026-12-04: 평가원 스타일(PFig)로 재작도. 실행: python3 chh24m3_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q05():
    f = PFig((-2.7, 3.2), (-1.0, 3.9), w_hwp=24000, name='chh24m3_q05')
    f.arrow_axes(-2.6, 2.9, -0.5, 3.6, xl="", yl="", origin=False)
    f.text('$x$', (2.9, 0), dx=4, dy=-4, fs=11, ha='left')
    f.text('$y$', (0, 3.6), dx=10, dy=0, fs=11)
    f.text('$O$', (0, 0), dx=-9, dy=-9, fs=11)
    for xt in [-2, -1, 1, 2]:
        f.text(f'${xt}$', (xt, 0), dx=0, dy=-14, fs=10)
    for yt in [1, 2, 3]:
        f.text(f'${yt}$', (0, yt), dx=-14, dy=7, fs=10)
        f.dashed((-2.6, yt), (2.8, yt))
    for xt in [-1, 1, 2]:
        f.dashed((xt, 0), (xt, 3.6))
    # 왼쪽: (-2.3,1.5) -> (-1,2) 증가, 열린점
    f.line((-2.3, 1.5), (-1, 2), lw=1.3)
    f.open_point((-1, 2))
    # (-1,1) 채움 -> (0,0)
    f.line((-1, 1), (0, 0), lw=1.3)
    f.closed_point((-1, 1))
    f.closed_point((0, 0))
    # (0,0) -> (1,3) 증가, 열린점
    f.line((0, 0), (1, 3), lw=1.3)
    f.open_point((1, 3))
    # (1,1) 채움 -> (2,2) 채움
    f.line((1, 1), (2, 2), lw=1.3)
    f.closed_point((1, 1))
    f.closed_point((2, 2))
    # (2,1) 열린점 + 오른쪽 수평선
    f.open_point((2, 1))
    f.line((2, 1), (2.8, 1), lw=1.3)
    f.text('$y=f(x)$', (1.9, 3.3), dx=6, dy=10, fs=10, ha='left')
    return _save(f, 'chh24m3_q05')


def q18_sol():
    f = PFig((-5.8, 6.6), (-3.8, 6.3), w_hwp=21000, name='chh24m3_q18_sol')
    c = 0.3

    def fx(x):
        return np.where(x < 2, c * (x + 2) ** 2, -x + 2)

    def fmx(x):  # f(-x)
        return np.where(x > -2, c * (x - 2) ** 2, x + 2)

    f.curve(fx, -5.4, 1.98, lw=1.3)
    f.curve(fx, 2.0, 5.4, lw=1.3)
    f.open_point((2, c * 16))
    f.closed_point((2, 0))

    xs3 = np.linspace(-1.98, 5.4, 160)
    xs4 = np.linspace(-5.4, -2.0, 60)
    f.ax.plot(xs3, fmx(xs3), color='k', lw=1.1, ls=(0, (5, 3)), zorder=3)
    f.ax.plot(xs4, fmx(xs4), color='k', lw=1.1, ls=(0, (5, 3)), zorder=3)
    f.open_point((-2, c * 16))
    f.closed_point((-2, 0))

    f.arrow_axes(-5.6, 5.6, -3.5, 5.6, xl="", yl="", origin=False)
    f.text('$x$', (5.6, 0), dx=10, dy=-10, fs=10)
    f.text('$y$', (0, 5.6), dx=12, dy=2, fs=10)
    f.text('$O$', (0, 0), dx=-10, dy=-11, fs=10)
    f.text('$-2$', (-2, 0), dx=-4, dy=-15, fs=9)
    f.text('$2$', (2, 0), dx=4, dy=-15, fs=9)

    f.text('$y=f(x)$', (3.5, -0.9), dx=0, dy=0, fs=9, ha='left')
    f.text(r'$y=f(-x)$', (3.7, 0.55), dx=0, dy=0, fs=9, ha='left')
    return _save(f, 'chh24m3_q18_sol')


if __name__ == '__main__':
    print('q05', q05())
    print('q18_sol', q18_sol())
    print('done')
