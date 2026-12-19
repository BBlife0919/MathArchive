# -*- coding: utf-8 -*-
"""충현고 ch26m2 그림: Q04(조각 그래프), Q17(원-직선 구성도).
2026-12-04: 평가원 스타일(PFig)로 재작도. 실행: python3 ch26m2_figs.py"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig, LW_LINE
from matplotlib.patches import Circle as MplCircle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def _circle(f, c, r, lw=None):
    f.ax.add_patch(MplCircle(c, r, fill=False, ec='k', lw=lw or LW_LINE, zorder=2))


def q04():
    f = PFig((-2.6, 2.3), (-0.6, 3.1), w_hwp=20000, name='ch26m2_q04')

    def fx1(x):
        return x + 3
    f.curve(fx1, -2.4, -1, lw=1.07)
    f.closed_point((-1, 2))

    def fx2(x):
        return x ** 2 + 1
    f.curve(fx2, -1, 1, lw=1.07)
    f.open_point((1, 2))
    f.closed_point((1, 1))

    def fx3(x):
        return 1.0
    f.curve(fx3, 1, 2.2, lw=1.07)

    f.dashed((-1, 0), (-1, 2))
    f.dashed((-2.3, 2), (1, 2))
    f.dashed((0, 0), (0, 1))
    f.dashed((1, 0), (1, 1))
    f.arrow_axes(-2.5, 2.3, -0.5, 3.0, xl="", yl="", origin=False)
    f.text("$x$", (2.3, 0), dx=-2, dy=-14, fs=10, ha='right')
    f.text("$y$", (0, 3.0), dx=12, dy=-6, fs=10)
    f.text("$O$", (0, 0), dx=-11, dy=-11, fs=10)
    f.text('$-1$', (-1, 0), dx=0, dy=-15, fs=9)
    f.text('$1$', (1, 0), dx=0, dy=-15, fs=9)
    f.text('$2$', (-2.3, 2), dx=-5, dy=0, fs=9, ha='right')
    f.text('$1$', (0, 1), dx=-14, dy=-4, fs=9)
    f.text('$y=f(x)$', (1.4, 2.1), fs=9.5, ha='left')
    return _save(f, 'ch26m2_q04')


def q17():
    scale = 0.42

    def S(p):
        return (p[0] * scale, p[1] * scale)

    f = PFig((-1.2, 7.8), (-1.2, 6.8), w_hwp=20000, name='ch26m2_q17')
    t = 4.6
    r = 2 * t - 2
    M = (r, t)
    _circle(f, S(M), r * scale, lw=1.1)
    w = math.sqrt(max(r ** 2 - t ** 2, 0.01))
    A = (r - w, 0)
    B = (r + w, 0)
    P = (0, t)
    ux, uy = 2 / math.sqrt(5), 1 / math.sqrt(5)
    Q = (M[0] + r * ux, M[1] + r * uy)
    f.line(S(M), S(Q), lw=0.9)
    xs = np.linspace(-0.5, 16.5, 2)
    ys = 0.5 * xs + 1
    f.line((xs[0] * scale, ys[0] * scale), (xs[1] * scale, ys[1] * scale), lw=1.0)
    f.line(S((0, 0)), S(A), lw=0.9)
    f.line(S((0, 0)), S(B), lw=0.9)
    f.line(S((0, 0)), S(Q), lw=0.9)
    f.line(S(P), S(Q), lw=0.9)
    f.line(S(A), S(Q), lw=0.9)
    f.line(S(B), S(Q), lw=0.9)
    f.arrow_axes(-1.0, 7.6, -1.0, 6.6, xl="", yl="", origin=False)
    f.text("$x$", (7.6, 0), dx=-10, dy=-16, fs=10, ha='right')
    f.text("$y$", (0, 6.6), dx=11, dy=-6, fs=10)
    f.text('$O$', (0, 0), dx=-12, dy=-12, fs=10)
    f.text('$P$', S(P), dx=-14, dy=0, fs=10, roman=True)
    f.text('$A$', S(A), dx=-4, dy=-15, fs=10, roman=True)
    f.text('$B$', S(B), dx=6, dy=-15, fs=10, roman=True)
    f.text('$Q$', S(Q), dx=4, dy=16, fs=10, roman=True)
    f.lab_arrow(r'$y=\frac{1}{2}x+1$', S((13.0, 0.5 * 13.0 + 1)), (6.9, 5.4), rad=-0.2, fs=9)
    return _save(f, 'ch26m2_q17')


if __name__ == '__main__':
    print('q04', q04())
    print('q17', q17())
    print('done')
