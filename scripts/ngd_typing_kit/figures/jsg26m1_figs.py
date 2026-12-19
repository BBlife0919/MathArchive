# -*- coding: utf-8 -*-
"""진성고 jsg26m1 Q14, Q21, Q22, Q23 본문 그림.
2026-12-04: 평가원 스타일(PFig)로 재작도. jsg26m1_content.py와 대조해 기하·라벨 전부 원본과 동일(수정 없음).
실행: python3 jsg26m1_figs.py"""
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


def q14():
    f = PFig((-0.5, 5.8), (-1.6, 1.9), w_hwp=20000, name='jsg26m1_q14')
    xs = np.linspace(0, 4, 400)
    ys = np.cos(np.pi * xs)
    f.ax.plot(xs, ys, color='k', lw=LW_CURVE, zorder=3)
    k = -0.55
    f.line((-0.3, k), (4.5, k), lw=LW_LINE * 0.8)
    f.arrow_axes(-0.4, 4.6, -1.5, 1.4)
    f.text('$1$', (0, 1), dx=-10, dy=0, fs=9)
    f.text('$4$', (4, 0), dx=0, dy=-14, fs=9)
    f.text(r'$y=\cos\pi x$', (2.0, 1.05), dx=0, dy=14, fs=8.5)
    f.text('$y=k$', (4.5, k), dx=18, dy=0, fs=8.5)
    # roots of cos(pi x) = k near x=1 (alpha,beta) and x=3 (gamma,delta)
    ang = np.arccos(k)
    alpha = 1 - ang / np.pi
    beta = 1 + ang / np.pi
    gamma = 3 - ang / np.pi
    delta = 3 + ang / np.pi
    for x0, name in [(alpha, r'$\alpha$'), (beta, r'$\beta$'), (gamma, r'$\gamma$'), (delta, r'$\delta$')]:
        f.dashed((x0, 0), (x0, k))
        f.text(name, (x0, 0), dx=0, dy=10, fs=9)
    return _save(f, 'jsg26m1_q14')


def q21():
    f = PFig((-5.2, 7.9), (-9.5, 10.6), w_hwp=20000, name='jsg26m1_q21')
    xs = np.linspace(-5.0, 2.95, 300)
    ys_f = (xs + 4) * (xs - 2)
    f.ax.plot(xs, ys_f, color='k', lw=LW_CURVE, zorder=3)
    xg = np.linspace(-0.3, 6.3, 300)
    yg = -1.0 * xg * (xg - 6)
    f.ax.plot(xg, yg, color='k', lw=LW_CURVE, zorder=3)
    f.arrow_axes(-5.0, 7.3, -9.3, 10.0)
    f.text('$-4$', (-4, 0), dx=0, dy=-14, fs=9)
    f.text('$2$', (2, 0), dx=0, dy=-14, fs=9)
    f.text('$6$', (6, 0), dx=0, dy=-14, fs=9)
    f.text('$y=f(x)$', (2.6, 2.9), dx=10, dy=10, fs=8.5)
    f.text('$y=g(x)$', (5.0, 7.3), dx=14, dy=6, fs=8.5)
    return _save(f, 'jsg26m1_q21')


def q22():
    f = PFig((-4.8, 2.6), (-1.0, 7.2), w_hwp=20000, name='jsg26m1_q22')
    xs = np.linspace(-4.5, 2.0, 300)
    y1 = (2 / 3) ** (xs + 3) + 1
    y2 = (2 / 3) ** (xs + 1) + 8 / 3
    f.ax.plot(xs, y1, color='k', lw=LW_CURVE, zorder=3)
    f.ax.plot(xs, y2, color='k', lw=LW_CURVE, zorder=3)
    k = 17 / 3
    xl = np.linspace(-3.2, -0.3, 10)
    f.ax.plot(xl, 2 * xl + k, color='k', lw=LW_CURVE, zorder=3)
    f.arrow_axes(-4.7, 2.1, -0.8, 6.6)
    P = (-2, 5 / 3)
    Qp = (-1, 11 / 3)
    f.text('P', P, dx=-11, dy=-5, fs=9, roman=True)
    f.text('Q', Qp, dx=8, dy=6, fs=9, roman=True)
    f.text(r'$y=\left(\frac{2}{3}\right)^{x+1}+\frac{8}{3}$', (-3.6, 4.4), dx=0, dy=0, fs=7.5)
    f.text(r'$y=\left(\frac{2}{3}\right)^{x+3}+1$', (-3.9, 1.1), dx=0, dy=0, fs=7.5)
    f.text('$y=2x+k$', (-0.3, 2 * -0.3 + k), dx=14, dy=6, fs=8)
    return _save(f, 'jsg26m1_q22')


def q23():
    xlim = (-0.55, 3.75)
    ylim = (-1.8, 6.5)
    f = PFig(xlim, ylim, w_hwp=26000, name='jsg26m1_q23')
    # 스케마틱 그래프: 가로세로 동일축척 대신 보기 좋은 와이드 비율로 강제 조정(원본 figlib 설계 유지)
    w_in = f.unit * (xlim[1] - xlim[0])
    h_in = w_in * 0.58
    f.fig.set_size_inches(w_in, h_in)
    f.h_hwp = round(h_in * 7200)
    a, b, c = 3, 4, 2
    xs = np.linspace(xlim[0], xlim[1], 1200)
    ys = np.abs(a * np.sin(b * xs) + c)
    f.ax.plot(xs, ys, color='k', lw=LW_CURVE, zorder=3)
    f.arrow_axes(-0.4, 3.3, -0.3, 5.8)
    f.dashed((-0.4, 5), (np.pi / 8, 5))
    f.dashed((np.pi / 8, 0), (np.pi / 8, 5))
    f.text('$5$', (0, 5), dx=-12, dy=0, fs=9)
    f.text('$2$', (0, 2), dx=-12, dy=0, fs=9)
    f.text('$1$', (0, 1), dx=-12, dy=0, fs=9)
    f.text(r'$\frac{\pi}{8}$', (np.pi / 8, 0), dx=0, dy=-24, fs=9)
    f.text(r'$\frac{7}{8}\pi$', (7 * np.pi / 8, 0), dx=0, dy=-24, fs=9)
    f.text(r'$y=\left|f(x)\right|$', (2.1, 5.3), dx=0, dy=0, fs=8.5)
    return _save(f, 'jsg26m1_q23')


if __name__ == '__main__':
    print('q14', q14())
    print('q21', q21())
    print('q22', q22())
    print('q23', q23())
    print('done')
