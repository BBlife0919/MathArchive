# -*- coding: utf-8 -*-
"""충현고(공통수학2) ch26m2_2 Q12, Q15 본문 그림.
2026-12-04: 평가원 스타일(PFig)로 재작도. 실행: python3 ch26m2_2_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q12():
    f = PFig((-15.5, 13.5), (-4.5, 8.8), w_hwp=20000, name='ch26m2_2_q12')
    A = (9, 3)
    B = (-12, 6)
    C = (4, -2)
    O = (0, 0)
    f.line((-14, -14 / 3), (13.5, 4.5), lw=0.9)
    f.line((-14.3, 7.15), (9, -4.5), lw=0.9)
    f.line(A, B, lw=1.1)
    f.line(A, C, lw=1.1)
    f.line(B, C, lw=1.1)
    f.line(A, O, lw=0.9)
    f.text("A", A, dx=-2, dy=16, fs=10, roman=True)
    f.text("B", B, dx=8, dy=-14, fs=10, roman=True)
    f.text("C", C, dx=6, dy=-10, fs=10, roman=True)
    f.text("O", O, dx=-13, dy=-13, fs=10, roman=True)
    f.arrow_axes(-15.3, 13.3, -4.3, 8.6, xl="", yl="", origin=False)
    f.text("$x$", (13.3, 0), dx=-2, dy=-14, fs=10, ha='right')
    f.text("$y$", (0, 8.6), dx=11, dy=-4, fs=10)
    f.text(r'$y=\frac{1}{3}x$', (6, 2), dx=-4, dy=20, fs=9)
    f.text(r'$y=-\frac{1}{2}x$', (-9, 4.5), dx=0, dy=-16, fs=9, ha='center')
    return _save(f, 'ch26m2_2_q12')


def q15():
    f = PFig((-1.5, 6.3), (-1.0, 7.0), w_hwp=20000, name='ch26m2_2_q15')
    P1 = (3, 0)
    P2 = (0, 4)
    k_top = ((6.5 * 3 + 12) / 4, 6.5)
    f.line(k_top, P1, lw=1.1)
    f.line(P1, P2, lw=1.1)
    m_pts = (3.2, 4.0 / 3 * 3.2 + 4)
    f.line(P2, m_pts, lw=1.1)
    n_end = (117 / 25, 56 / 25)
    f.line(P2, n_end, lw=1.1)
    f.arrow_axes(-1.5, 6.3, -0.8, 6.8, xl="", yl="", origin=False)
    f.text("O", (0, 0), dx=-11, dy=-13, fs=9, roman=True)
    f.text("$k$", (4.8, (4 * 4.8 - 12) / 3), dx=14, dy=10, fs=10)
    f.text("$l$", (1.5, 2.0), dx=6, dy=4, fs=10)
    f.text("$m$", (1.0, 4.0 / 3 * 1.0 + 4), dx=-14, dy=0, fs=10)
    f.text("$n$", n_end, dx=10, dy=-10, fs=10)
    return _save(f, 'ch26m2_2_q15')


if __name__ == '__main__':
    print('q12', q12())
    print('q15', q15())
    print('done')
