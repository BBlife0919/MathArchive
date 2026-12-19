# -*- coding: utf-8 -*-
"""충현고 ch26f Q15, Q16 본문 그림.
2026-12-04: 평가원 스타일(PFig)로 재작도. 실행: python3 ch26f_figs.py"""
import sys, os, json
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


def q15():
    f = PFig((-1.9, 10.9), (-1.7, 7.6), w_hwp=18000, name='ch26f_q15')
    n2, n2b = 4.0, 8.0
    n, n2v = 2.0, 4.0
    f.arrow_axes(-0.9, 9.8, -1.0, 7.0, xl="$x$", yl="$y$", origin=False)
    xs = np.linspace(0, 7.0, 2)
    slope = n2v / n2
    f.line((0, 0), (7.0, slope * 7.0), lw=1.0)
    f.text(r'$y=\frac{1}{m}x$', (5.3, slope * 5.3), dx=22, dy=0, fs=9, ha='left')
    f.line((n2, n), (n2b, n), lw=1.1)
    f.line((n2b, n), (n2b, n2v), lw=1.1)
    f.line((n2b, n2v), (n2, n2v), lw=1.1)
    f.line((n2, n2v), (n2, n), lw=1.1)
    f.dashed((-0.8, n), (n2, n))
    f.dashed((-0.8, n2v), (n2b, n2v))
    f.dashed((n2, -1.0), (n2, n2v))
    f.dashed((n2b, -1.0), (n2b, n2v))
    f.text('$n$', (-0.9, n), dx=-4, dy=0, fs=9, ha='right')
    f.text('$2n$', (-0.9, n2v), dx=-4, dy=0, fs=8, ha='right')
    f.text('$n^{2}$', (n2, -0.2), dx=0, dy=-16, fs=9)
    f.text('$2n^{2}$', (n2b, -0.2), dx=0, dy=-16, fs=9)
    return _save(f, 'ch26f_q15')


def q16():
    f = PFig((-1.5, 1.5), (-1.6, 1.4), w_hwp=15000, name='ch26f_q16')
    th_A, th_B, th_C, th_D = -115, 165, 100, 30
    A = (np.cos(np.radians(th_A)), np.sin(np.radians(th_A)))
    B = (np.cos(np.radians(th_B)), np.sin(np.radians(th_B)))
    C = (np.cos(np.radians(th_C)), np.sin(np.radians(th_C)))
    D = (np.cos(np.radians(th_D)), np.sin(np.radians(th_D)))
    _circle(f, (0, 0), 1.0)
    f.line(A, B, lw=0.9)
    f.line(B, C, lw=0.9)
    f.line(C, D, lw=0.9)
    f.line(D, A, lw=0.9)
    f.line(A, C, lw=0.9)
    f.text("A", A, dx=-6, dy=-14, fs=10, roman=True)
    f.text("B", B, dx=-14, dy=2, fs=10, roman=True)
    f.text("C", C, dx=-4, dy=14, fs=10, roman=True)
    f.text("D", D, dx=14, dy=6, fs=10, roman=True)
    return _save(f, 'ch26f_q16')


if __name__ == '__main__':
    print('q15', q15())
    print('q16', q16())
    print('done')
