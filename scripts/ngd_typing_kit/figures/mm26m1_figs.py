# -*- coding: utf-8 -*-
"""명문고 2학년 2026 1학기중간 대수 그림 2종 (Q15 그래프 개형 5지선다, Q20 지수함수 그래프).
평가원 스타일(PFig)로 재작성. 실행: python3 mm26m1_figs.py"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "png")


def mini_axis(f, cx, cy, hx=1.1, hy=1.1):
    for (p, q) in (((cx - hx, cy), (cx + hx, cy)), ((cx, cy - hy), (cx, cy + hy))):
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=0.8, color='k'), zorder=2)
    f.text('O', (cx, cy), dx=-6, dy=-7, roman=True, fs=6.5, ha='right', va='top')
    f.text('$x$', (cx + hx, cy), dx=6, dy=0, fs=6.5, ha='left')
    f.text('$y$', (cx, cy + hy), dx=0, dy=6, fs=6.5, va='bottom')


def q15():
    f = PFig((-1.3, 5.0), (-10.6, 3.8), w_hwp=20000, name="mm26m1_q15")

    # --- 상단: 문제에 주어진 그래프 y=a^{x-2}+b (0<a<1, 점근선 y=-1, 점(2,0) 통과) ---
    for (p, q) in (((-1.2, 0), (4.6, 0)), ((0, -1.9), (0, 3.5))):
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k'), zorder=2)
    f.text('O', (0, 0), dx=-6, dy=-7, roman=True, fs=7.5, ha='right', va='top')
    f.text('$x$', (4.6, 0), dx=7, dy=-1, fs=8.5, ha='left')
    f.text('$y$', (0, 3.3), dx=-9, dy=0, fs=8.5)
    a0, b0 = 0.6, -1.0
    xs = np.linspace(-0.7, 5.6, 300)
    xs = xs[xs <= 4.5]
    ys = a0 ** (xs - 2) + b0
    f.ax.plot(xs, ys, color='k', lw=LW_LINE, zorder=3)
    f.dashed((-1.2, -1.0), (4.0, -1.0))
    f.text('$y=-1$', (3.3, -1.0), dx=0, dy=-9, fs=7.5, ha='left', va='top')
    f.text('$(2,~0)$', (2, 0), dx=4, dy=12, fs=7.5, ha='left')
    f.text(r'$y=a^{x-2}+b$', (-0.5, a0 ** (-2.5) + b0), dx=-2, dy=10, fs=7.5, ha='left')

    # --- 하단: 그래프 개형 5지선다 (2열 x 3행, ⑤는 중앙) ---
    panels = {
        '①': (0.0, -3.8), '②': (2.6, -3.8),
        '③': (0.0, -6.4), '④': (2.6, -6.4),
        '⑤': (1.3, -9.0),
    }
    for lab, (cx, cy) in panels.items():
        mini_axis(f, cx, cy, hx=1.1, hy=1.1)
        f.ax.annotate(lab, xy=(cx - 1.1, cy + 1.1), xytext=(-2, 3), textcoords='offset points',
                      fontsize=10, fontfamily='DejaVu Sans', ha='left', va='bottom', zorder=6)

    cx, cy = panels['①']
    xs = np.linspace(-0.95, -0.3, 200)
    ys = 0.5 * np.log2(-xs)
    f.ax.plot(cx + xs, cy + ys, color='k', lw=LW_LINE, zorder=3)

    cx, cy = panels['②']
    xs = np.linspace(0.3, 0.95, 200)
    ys = -0.5 * np.log2(xs)
    f.ax.plot(cx + xs, cy + ys, color='k', lw=LW_LINE, zorder=3)

    cx, cy = panels['③']
    xs = np.linspace(-0.95, -0.5, 200)
    ys = 0.5 / (-xs)
    f.ax.plot(cx + xs, cy + ys, color='k', lw=LW_LINE, zorder=3)

    cx, cy = panels['④']
    xs = np.linspace(0.5, 0.95, 200)
    ys = 0.5 / xs
    f.ax.plot(cx + xs, cy + ys, color='k', lw=LW_LINE, zorder=3)

    cx, cy = panels['⑤']
    xs = np.linspace(0.3, 0.95, 200)
    ys = 0.5 * np.log2(xs)
    f.ax.plot(cx + xs, cy + ys, color='k', lw=LW_LINE, zorder=3)

    return f.save(f"{OUT}/mm26m1_q15.png")


def q20():
    a = 1.70  # = log2(13/4), 실제 풀이값(약 1.700)을 그대로 사용한 개형도
    f = PFig((-1.5, 4.55), (-0.7, 6.1), w_hwp=25500, name="mm26m1_q20")
    for (p, q) in (((-1.4, 0), (4.1, 0)), ((0, -0.5), (0, 5.8))):
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=1.0, color='k'), zorder=2)
    f.text('O', (0, 0), dx=-6, dy=-7, roman=True, fs=8, ha='right', va='top')
    f.text('$x$', (4.1, 0), dx=10, dy=-1, fs=9, ha='left')
    f.text('$y$', (0, 5.8), dx=0, dy=3, fs=9, va='bottom')

    xs1 = np.linspace(-1.4, 2.1, 300)
    ys1 = 2 ** xs1 + 1
    f.ax.plot(xs1, ys1, color='k', lw=LW_LINE, zorder=3)
    xs2 = np.linspace(-1.4 + a, 2.3 + a, 300)
    xs2 = xs2[xs2 <= 4.0]
    ys2 = 2 ** (xs2 - a) + 1
    f.ax.plot(xs2, ys2, color='k', lw=LW_LINE, zorder=3)

    A = (a, 2 ** a + 1)
    B = (a, 2.0)
    C = (0.0, 2.0)
    D = (0.0, 2 ** (-a) + 1)
    f.dashed((a, 0), (a, A[1] + 0.15))
    f.line(C, B, lw=0.9)
    f.right_angle(B, A, C)
    f.point('A', A, dx=10, dy=8)
    f.point('B', B, dx=10, dy=-10)
    f.point('C', C, dx=-10, dy=8)
    f.point('D', D, dx=-10, dy=-9)
    f.text('$a$', (a, 0), dx=0, dy=-10, fs=8, va='top')
    f.text(r'$y=2^{x}+1$', (1.55, 2 ** 1.55 + 1), dx=16, dy=10, fs=8, ha='left')
    f.text(r'$y=2^{x-b}+1$', (1.15 + a, 2 ** 1.15 + 1), dx=10, dy=12, fs=8, ha='left')
    return f.save(f"{OUT}/mm26m1_q20.png")


if __name__ == '__main__':
    print(q15())
    print(q20())
