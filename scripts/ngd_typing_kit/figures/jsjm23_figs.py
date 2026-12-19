# -*- coding: utf-8 -*-
"""진성고 2학년 2023 2학기중간 그림 2종 (Q13,Q18).
2026-12-04: 평가원 스타일(PFig)로 재작도. jsjm23_content.py와 대조해 기하·라벨 전부 원본과 동일(수정 없음).
실행: python3 jsjm23_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig, LW_LINE, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q13():
    f = PFig((-1.6, 3.0), (-0.6, 4.1), w_hwp=11000, name='jsjm23_q13')
    f.line((-1.5, 0), (2.5, 0), lw=LW_LINE * 0.6)
    f.line((0, -0.3), (0, 3.6), lw=LW_LINE * 0.6)

    f.line((-1, 0), (0, 1), lw=LW_LINE)
    f.closed_point((-1, 0))
    f.closed_point((0, 1))

    xs2 = np.linspace(0.0001, 1, 100)
    ys2 = 2 + np.sqrt(xs2)
    f.ax.plot(xs2, ys2, color='k', lw=LW_CURVE, zorder=2)
    f.closed_point((1, 3))

    xs3 = np.linspace(1.0001, 2, 100)
    ys3 = 2 + np.sqrt(xs3 - 1)
    f.ax.plot(xs3, ys3, color='k', lw=LW_CURVE, zorder=2)
    f.closed_point((2, 3))

    f.open_point((0, 2))
    f.open_point((1, 2))

    for x in [-1, 1, 2]:
        f.dashed((x, 0), (x, {-1: 0, 1: 3, 2: 3}[x]))
    for y in [1, 2, 3]:
        f.dashed((0, y), ({1: 0, 2: 0, 3: 1}[y], y))

    f.text('$y$', (0, 3.6), dx=10, dy=5, fs=8)
    f.text('$x$', (2.5, 0), dx=8, dy=-8, fs=8)
    f.text('O', (0, 0), dx=-8, dy=-8, fs=8, roman=True)
    f.text('$-1$', (-1, 0), dx=0, dy=-11, fs=7)
    f.text('$1$', (1, 0), dx=0, dy=-11, fs=7)
    f.text('$2$', (2, 0), dx=0, dy=-11, fs=7)
    f.text('$1$', (0, 1), dx=-9, dy=0, fs=7)
    f.text('$2$', (0, 2), dx=-9, dy=0, fs=7)
    f.text('$3$', (0, 3), dx=-9, dy=0, fs=7)
    f.text('$y=f(x)$', (1.3, 3.0), dx=16, dy=6, fs=7)
    return _save(f, 'jsjm23_q13')


def q18():
    f = PFig((-0.4, 2.3), (-0.5, 1.9), w_hwp=11000, name='jsjm23_q18')
    t = 0.6
    P = np.array([t, t ** 2])
    A = np.array([t ** 2, t])
    Q = np.array([t / 2, 0])
    R = np.array([t, 0])
    C = np.array([t ** 2, t ** 2])
    B = np.array([t, t])

    xs = np.linspace(0, 1.3, 200)
    f.ax.plot(xs, xs ** 2, color='k', lw=LW_CURVE * 0.9, zorder=2)
    f.ax.plot(xs, np.sqrt(xs), color='k', lw=LW_CURVE * 0.9, zorder=2)

    xs_l = np.linspace(Q[0] - 0.05, 1.0, 50)
    f.ax.plot(xs_l, 2 * t * xs_l - t ** 2, color='k', lw=LW_LINE * 0.7, zorder=2)

    xs_m = np.linspace(0.15, 1.3, 50)
    f.ax.plot(xs_m, -xs_m + t + t ** 2, color='k', lw=LW_LINE * 0.7, zorder=2)

    f.line(P, R, lw=LW_LINE * 0.6)
    f.line(P, C, lw=LW_LINE * 0.8)
    f.line(C, A, lw=LW_LINE * 0.8)
    f.line(A, B, lw=LW_LINE * 0.8)
    f.line(B, P, lw=LW_LINE * 0.8)

    f.text('P', P, dx=10, dy=-4, fs=8, roman=True)
    f.text('A', A, dx=-10, dy=8, fs=8, roman=True)
    f.text('B', B, dx=-12, dy=4, fs=8, roman=True)
    f.text('C', C, dx=10, dy=6, fs=8, roman=True)
    f.text('Q', Q, dx=0, dy=-11, fs=8, roman=True)
    f.text('R', R, dx=0, dy=-11, fs=8, roman=True)
    f.text('$l$', (1.0, 2 * t * 1.0 - t ** 2), dx=8, dy=6, fs=8)
    f.text('$m$', (1.25, -1.25 + t + t ** 2), dx=10, dy=-4, fs=8)
    f.text('$y=x^{2}$', (1.15, 1.15 ** 2), dx=18, dy=10, fs=8)
    f.text(r'$y=\sqrt{x}$', (1.25, np.sqrt(1.25)), dx=18, dy=2, fs=8)
    return _save(f, 'jsjm23_q18')


if __name__ == '__main__':
    print('q13', q13())
    print('q18', q18())
    print('done')
