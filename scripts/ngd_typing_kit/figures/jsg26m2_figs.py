# -*- coding: utf-8 -*-
"""진성고 jsg26m2 Q16, Q25 본문 그림.
2026-12-04: 평가원 스타일(PFig)로 재작도. jsg26m2_content.py와 대조해 기하·라벨 전부 원본과 동일(수정 없음).
실행: python3 jsg26m2_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig, LW_LINE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q16():
    f = PFig((-2.0, 4.5), (-6.0, 5.3), w_hwp=20000, name='jsg26m2_q16')
    A = (3.2, 2.6)
    B = (2, -4.5)
    D = (0.8, 1.8)
    C = (0, -1.0)
    xs = np.linspace(-1.8, 4.3, 10)
    f.ax.plot(xs, xs + 1, color='k', lw=0.9, zorder=2)
    f.arrow_axes(-1.8, 4.3, -5.8, 4.3)
    f.line(A, D, lw=LW_LINE)
    f.line(D, C, lw=LW_LINE)
    f.line(C, B, lw=LW_LINE)
    f.text('A', A, dx=10, dy=4, fs=10, roman=True)
    f.text('B', B, dx=10, dy=-4, fs=10, roman=True)
    f.text('D', D, dx=-14, dy=8, fs=10, roman=True)
    f.text('C', C, dx=-13, dy=0, fs=10, roman=True)
    f.text(r'$y=x+1$', (3.6, 4.6), dx=0, dy=8, fs=9)
    return _save(f, 'jsg26m2_q16')


def q25():
    f = PFig((-4.5, 4.5), (-1.0, 7.1), w_hwp=20000, name='jsg26m2_q25')
    xs = np.linspace(-3.8, 4.3, 200)
    f.ax.plot(xs, 0.5 * xs ** 2, color='k', lw=1.0, zorder=2)
    O = (0.0, 0.0)
    A = (-1.0, 0.5)
    B = (3.6, 6.48)
    xs2 = np.linspace(-1.6, 4.0, 10)
    slope = (B[1] - A[1]) / (B[0] - A[0])
    intercept = A[1] - slope * A[0]
    f.ax.plot(xs2, slope * xs2 + intercept, color='k', lw=0.9, zorder=2)
    cx, cy = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2
    rad = ((B[0] - A[0]) ** 2 + (B[1] - A[1]) ** 2) ** 0.5 / 2
    th = np.linspace(0, 2 * np.pi, 200)
    f.ax.plot(cx + rad * np.cos(th), cy + rad * np.sin(th), color='k', lw=0.9, zorder=1)
    P = (-2.6, 3.38)
    f.line(O, A, lw=LW_LINE * 0.7)
    f.line(O, B, lw=LW_LINE * 0.7)
    f.line(A, P, lw=LW_LINE * 0.7)
    f.line(B, P, lw=LW_LINE * 0.7)
    f.text('O', O, dx=10, dy=-10, fs=10, roman=True)
    f.text('A', A, dx=-12, dy=-10, fs=10, roman=True)
    f.text('B', B, dx=8, dy=8, fs=10, roman=True)
    f.text('P', P, dx=-12, dy=6, fs=10, roman=True)
    f.text('C', (cx + rad * 0.65, cy + rad * 0.55), dx=6, dy=6, fs=10, roman=True)
    f.text(r'$y=f(x)$', (-3.6, 4.6), dx=0, dy=10, fs=9)
    f.text(r'$y=g(x)$', (2.2, 6.1), dx=0, dy=10, fs=9)
    return _save(f, 'jsg26m2_q25')


if __name__ == '__main__':
    print('q16', q16())
    print('q25', q25())
    print('done')
