# -*- coding: utf-8 -*-
"""충현고 ch26f1(1학년 공통수학1) Q12, Q19 본문 그림.
2026-12-04: 평가원 스타일(PFig)로 재작도. 실행: python3 ch26f1_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig, LW_AX, ARROW_L, ARROW_W
from matplotlib.patches import Polygon

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def _arrow(f, p, q, lw=None):
    """단일 방향 화살표(수직선용, arrow_axes의 화살촉 로직 재사용)."""
    p = np.array(p, float); q = np.array(q, float)
    f.ax.plot([p[0], q[0]], [p[1], q[1]], color='k', lw=lw or LW_AX, solid_capstyle='butt', zorder=2)
    d = q - p; d /= np.hypot(*d)
    n = np.array([-d[1], d[0]])
    L = ARROW_L / f.pt_per_unit; W = ARROW_W / f.pt_per_unit
    tip = q.copy(); base = tip - d * L; back = tip - d * L * 0.78
    f.ax.add_patch(Polygon([tip, base + n * W / 2, back, base - n * W / 2], closed=True,
                            fc='k', ec='k', lw=0.2, zorder=3))


def q12():
    f = PFig((-7.0, 5.5), (-1.9, 1.6), w_hwp=16000, name='ch26f1_q12')
    _arrow(f, (-6.8, 0), (5.0, 0), lw=0.9)
    f.ax.plot([-6.8, -4], [0.55, 0.55], color='k', lw=3.0, solid_capstyle='butt', zorder=2)
    f.ax.plot([-4, -4], [0, 0.55], color='k', lw=0.8, zorder=2)
    f.ax.plot([-4, 2], [0, 0], color='k', lw=3.0, solid_capstyle='butt', zorder=2)
    f.ax.plot([2, 2], [0, 0.55], color='k', lw=0.8, zorder=2)
    f.open_point((-4, 0))
    f.closed_point((2, 0))
    f.text('$-4$', (-4, 0), dx=0, dy=-16, fs=9)
    f.text('$3$', (2, 0), dx=0, dy=-16, fs=9)
    f.text('$x$', (5.0, 0), dx=0, dy=11, fs=10)
    return _save(f, 'ch26f1_q12')


def q19():
    f = PFig((-1.4, 11.4), (-2.1, 6.8), w_hwp=15000, name='ch26f1_q19')
    A = (0.0, 0.0)
    B = (10.0, 0.0)
    r = 5.0
    th_P = 130.0
    P = (5 + r * np.cos(np.radians(th_P)), r * np.sin(np.radians(th_P)))
    th = np.linspace(0, 180, 200)
    f.ax.plot(5 + r * np.cos(np.radians(th)), r * np.sin(np.radians(th)), color='k', lw=1.07, zorder=2)
    f.line(A, B)
    f.line(A, P)
    f.line(P, B)
    f.dashed(A, (5, 0))
    f.dashed((5, 0), P)
    f.dashed(B, P)
    f.text("A", A, dx=-12, dy=-4, fs=10, roman=True)
    f.text("B", B, dx=12, dy=-4, fs=10, roman=True)
    f.text("P", P, dx=-8, dy=14, fs=10, roman=True)
    f.text(r'$4\sqrt{5}$', (5, 0), dx=0, dy=-18, fs=9)
    f.text("$x$", ((A[0] + 5) / 2, (A[1] + 0) / 2), dx=0, dy=16, fs=9)
    f.text("$y$", ((5 + P[0]) / 2, (0 + P[1]) / 2), dx=18, dy=12, fs=9)
    return _save(f, 'ch26f1_q19')


if __name__ == '__main__':
    print('q12', q12())
    print('q19', q19())
    print('done')
