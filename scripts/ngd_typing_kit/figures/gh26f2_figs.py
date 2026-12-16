# -*- coding: utf-8 -*-
"""광휘고 2026 1학기기말 대수 그림 (Q14 삼각형, Q18 반원, Q17 해설용 sin 그래프).
2026-12-15: 평가원 스타일(PFig)로 재작도(좌표·절선 형태는 원본 그대로). 실행: python3 gh26f2_figs.py"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q14():
    f = PFig((-0.9, 5.3), (-0.9, 3.3), w_hwp=13000, name='gh26f2_q14')
    B = (0.0, 0.0)
    C = (4.6, 0.0)
    D = (1.9, 0.0)
    A = (1.5, 2.6)
    f.poly([B, C, A], close=True)
    f.line(A, D)
    f.point('A', A, 0, 11)
    f.point('B', B, -11, -4)
    f.point('D', D, 0, -14)
    f.point('C', C, 9, -4)
    f.ticks((A[0], A[1] - 0.12), (D[0], D[1] + 0.12), n=1, size=0.07)
    f.ticks((D[0] + 0.12, D[1]), (C[0] - 0.1, C[1]), n=2, size=0.07)
    return _save(f, 'gh26f2_q14')


def q18():
    f = PFig((-1.2, 5.2), (-0.7, 3.0), w_hwp=14000, name='gh26f2_q18')
    R = 2.0
    cx, cy = 2.0, 0.0
    A = (cx - R, cy)
    B = (cx + R, cy)
    C = (cx, cy)
    angD = 150
    angE = 55
    D = (cx + R * math.cos(math.radians(angD)), cy + R * math.sin(math.radians(angD)))
    E = (cx + R * math.cos(math.radians(angE)), cy + R * math.sin(math.radians(angE)))
    f.arc((cx, cy), R, 0, 180)
    f.line(A, B)
    for p in (D, E):
        f.line(A, p)
        f.line(B, p)
    f.line(C, D)
    f.line(C, E)
    f.line(D, E)
    f.point('A', A, -11, -4)
    f.point('B', B, 11, -4)
    f.point('C', C, 0, -14)
    f.point('D', D, -11, 9)
    f.point('E', E, 9, 9)
    return _save(f, 'gh26f2_q18')


def q17_sol():
    f = PFig((-0.8, 8.6), (-1.9, 2.3), w_hwp=24000, name='gh26f2_q17_sol')
    PI = math.pi
    xmax = 2.5 * PI
    xs = np.linspace(0, xmax, 400)
    ys = np.sin(xs)
    f.ax.plot(xs, ys, color='k', lw=LW_CURVE, zorder=2.5)
    f.arrow_axes(-0.5, xmax + 0.45, -1.75, 2.05, xl="$x$", yl="$y$", origin=False)

    alpha = 0.3 * PI
    beta = 0.7 * PI
    gamma = 2.3 * PI
    t = math.sin(alpha)

    f.dashed((0, t), (gamma + 0.2, t))
    f.text('$t$', (0, t), dx=-13, dy=0, fs=9)

    for x0, name in [(alpha, r'$\alpha$'), (beta, r'$\beta$')]:
        f.dashed((x0, 0), (x0, math.sin(x0)))
        f.text(name, (x0, 0), dx=0, dy=-15, fs=9)
    f.dashed((gamma, 0), (gamma, math.sin(gamma)))
    f.text(r'$\gamma$', (gamma, 0), dx=-8, dy=-15, fs=9)

    xs_hump1 = np.linspace(alpha, beta, 60)
    xs_hump2 = np.linspace(gamma, xmax, 60)
    f.ax.plot(xs_hump1, np.sin(xs_hump1), color='k', lw=LW_CURVE * 2.2, zorder=3)
    f.ax.plot(xs_hump2, np.sin(xs_hump2), color='k', lw=LW_CURVE * 2.2, zorder=3)

    for xt in [0.5 * PI, PI, 1.5 * PI, 2 * PI]:
        f.line((xt, -0.05), (xt, 0.05))
    f.text(r'$\frac{\pi}{2}$', (0.5 * PI, 0), dx=0, dy=36, fs=9)
    f.text(r'$\pi$', (PI, 0), dx=0, dy=27, fs=9)
    f.text(r'$\frac{3\pi}{2}$', (1.5 * PI, 0), dx=0, dy=27, fs=9)
    f.text(r'$2\pi$', (2 * PI, 0), dx=0, dy=27, fs=9)
    f.text(r'$\frac{5\pi}{2}$', (xmax, 0), dx=8, dy=-14, fs=9)
    return _save(f, 'gh26f2_q17_sol')


if __name__ == '__main__':
    print('q14', q14())
    print('q18', q18())
    print('q17_sol', q17_sol())
    print('done')
