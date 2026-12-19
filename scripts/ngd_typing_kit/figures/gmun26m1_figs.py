# -*- coding: utf-8 -*-
"""광문고 2학년 2026 1학기중간 대수 그림 2종 (Q12 지수함수 그래프+삼각형, 서술형3 평행사변형).
실행: python3 gmun26m1_figs.py
2026-12-04: 평가원 스타일(PFig)로 재작도. 좌표·도형은 원본과 동일 유지(명백한 오류 없음)."""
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


def q12():
    f = PFig((-4.0, 1.5), (-0.6, 9.4), w_hwp=17000, name="gmun26m1_q12")
    f.arrow_axes(-3.9, 1.3, -0.4, 9.1, xl="$x$", yl="$y$", origin=False)
    f.text("O", (0, 0), dx=-6, dy=-7, fs=7.5, ha='right', va='top', roman=True)

    xs = np.linspace(-3.9, 1.1, 300)
    ys1 = (0.5) ** xs
    f.ax.plot(xs[ys1 <= 8.2], ys1[ys1 <= 8.2], color='k', lw=1.1, zorder=3)
    ys2 = (0.25) ** xs
    f.ax.plot(xs[ys2 <= 8.2], ys2[ys2 <= 8.2], color='k', lw=1.1, zorder=3)
    f.text('$y=(1/2)^{x}$', (-1.3, 0.5 ** (-1.3)), dx=-6, dy=8, fs=7, ha='right')
    f.text('$y=(1/4)^{x}$', (-1.05, 0.25 ** (-1.05)), dx=-4, dy=10, fs=7, ha='right')

    f.dashed((-3.9, 8), (0, 8))
    f.text('$y=8$', (-2.4, 8), dx=0, dy=4, fs=7.5, ha='center', va='bottom')

    A = (-3.0, 8.0)
    B = (-1.5, 8.0)
    O = (0.0, 0.0)
    f.line(O, A, lw=0.9)
    f.line(O, B, lw=0.9)
    f.text('A', A, dx=-9, dy=6, fs=8.5, roman=True)
    f.text('B', B, dx=9, dy=6, fs=8.5, roman=True)
    return _save(f, "gmun26m1_q12")


def q20():
    f = PFig((-0.8, 7.3), (-0.9, 10.2), w_hwp=20000, name="gmun26m1_q20")
    x = 6.0
    A = (2.0, 2.0)
    B = (4.0, 6.0)
    P = (x, 0.0)
    Q = (6.0 - x, 8.0)
    O = (0.0, 0.0)

    f.arrow_axes(-0.6, 7.1, -0.7, 9.9, xl="$x$", yl="$y$", origin=False)
    f.text("O", O, dx=-6, dy=-7, fs=7.5, ha='right', va='top', roman=True)

    for p, q in [(A, P), (P, B), (B, Q), (Q, A)]:
        f.line(p, q, lw=1.1)
    f.dashed(A, B)
    f.dashed(P, Q)

    f.text('A(2, 2)', A, dx=-10, dy=-10, fs=8, ha='right', roman=True)
    f.text('B(4, 6)', B, dx=10, dy=6, fs=8, ha='left', roman=True)
    f.text('P(x, 0)', P, dx=0, dy=-12, fs=8, va='top', roman=True)
    f.text('Q', Q, dx=-10, dy=8, fs=8.5, va='bottom', roman=True)
    return _save(f, "gmun26m1_q20")


if __name__ == '__main__':
    print('q12', q12())
    print('q20', q20())
    print('done')
