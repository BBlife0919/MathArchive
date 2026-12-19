# -*- coding: utf-8 -*-
"""진성고 2024 2학기중간 수학2 그림 2종.
2026-12-04: 평가원 스타일(PFig)로 재작도. jsg24m2_content.py와 대조해 기하·라벨 전부 원본과 동일(수정 없음).
실행: python3 jsg24m2_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.patches as mpatches
from pyeongga_style import PFig, LW_LINE, LW_DASH

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')
OPEN_R = 0.07


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q01():
    f = PFig((-1.0, 7.0), (-1.0, 4.6), w_hwp=17000, name='jsg24m2_q01')
    f.line((-0.6, 0), (6.0, 0), lw=LW_LINE * 0.7)
    f.line((0, -0.6), (0, 3.6), lw=LW_LINE * 0.7)
    for xg in range(1, 6):
        f.line((xg, -0.05), (xg, 0.05), lw=LW_DASH)
        f.text(f'${xg}$', (xg, 0), dx=0, dy=-12, fs=8)
    for yg in [1, 2, 3]:
        f.line((-0.05, yg), (0.05, yg), lw=LW_DASH)
        f.text(f'${yg}$', (0, yg), dx=-12, dy=0, fs=8, ha='right')
    f.line((0, 0), (2, 2), lw=LW_LINE)
    f.line((2, 2), (3, 1), lw=LW_LINE)
    f.line((3, 1), (4, 2), lw=LW_LINE)
    f.line((4, 3), (5, 1), lw=LW_LINE)
    f.ax.add_patch(mpatches.Circle((0, 0), OPEN_R, fc='white', ec='k', lw=LW_DASH, zorder=4))
    f.ax.add_patch(mpatches.Circle((3, 1), OPEN_R, fc='white', ec='k', lw=LW_DASH, zorder=4))
    f.ax.add_patch(mpatches.Circle((4, 2), OPEN_R, fc='white', ec='k', lw=LW_DASH, zorder=4))
    f.ax.add_patch(mpatches.Circle((5, 1), OPEN_R, fc='white', ec='k', lw=LW_DASH, zorder=4))
    f.closed_point((3, 2))
    f.closed_point((4, 3))
    f.text('$x$', (6.0, 0), dx=10, dy=0, fs=9, ha='left')
    f.text('$y$', (0, 3.6), dx=0, dy=10, fs=9, va='bottom')
    f.text('O', (0, 0), dx=-10, dy=-12, fs=8, roman=True)
    f.text('$y=f(x)$', (4.1, 3.05), dx=18, dy=4, fs=8.5, ha='left')
    return _save(f, 'jsg24m2_q01')


def q20():
    f = PFig((-1.6, 5.6), (-1.6, 5.6), w_hwp=20000, name='jsg24m2_q20')
    xs1 = np.linspace(2, 4.3, 300)
    f.ax.plot(xs1, (xs1 - 2) ** 2, color='k', lw=1.1, zorder=2)
    xs2 = np.linspace(0, 4.3, 300)
    f.ax.plot(xs2, np.sqrt(xs2) + 2, color='k', lw=1.1, zorder=2)
    t = 3.0
    P = (t, (t - 2) ** 2)
    A = ((t - 2) ** 2, t)
    B = (0.0, 2.0)
    C = (2.0, 0.0)
    slope_l = 2 * (t - 2)
    Q = ((t + 2) / 2, 0.0)
    xs_l = np.linspace(Q[0] - 0.3, 4.0, 50)
    f.ax.plot(xs_l, P[1] + slope_l * (xs_l - P[0]), color='#555555', lw=0.8, zorder=1.5)
    xs_m = np.linspace(-0.3, 3.3, 50)
    f.ax.plot(xs_m, P[1] - (xs_m - P[0]), color='#555555', lw=0.8, zorder=1.5)
    f.line(P, A, lw=LW_LINE)
    f.line(A, B, lw=LW_LINE)
    f.line(B, C, lw=LW_LINE)
    f.line(C, P, lw=LW_LINE)
    f.text('P', P, dx=14, dy=-8, fs=9, ha='left', roman=True)
    f.text('A', A, dx=-8, dy=14, fs=9, roman=True)
    f.text('B', B, dx=-14, dy=4, fs=9, ha='right', roman=True)
    f.text('C', C, dx=-4, dy=-16, fs=9, ha='right', roman=True)
    f.text('Q', Q, dx=12, dy=-16, fs=9, roman=True)
    f.text('O', (0, 0), dx=-12, dy=-14, fs=8, roman=True)
    f.text('$l$', (4.0, P[1] + slope_l * (4.0 - P[0])), dx=8, dy=0, fs=9, ha='left')
    f.text('$m$', (-0.3, P[1] - (-0.3 - P[0])), dx=-6, dy=0, fs=9, ha='right')
    f.text('$y=(x-2)^{2}$', (4.0, (4.0 - 2) ** 2), dx=-6, dy=12, fs=8, ha='right')
    f.text(r'$y=\sqrt{x}+2$', (3.0, np.sqrt(3.0) + 2), dx=-6, dy=10, fs=8, ha='right')
    return _save(f, 'jsg24m2_q20')


if __name__ == '__main__':
    print('q01', q01())
    print('q20', q20())
    print('done')
