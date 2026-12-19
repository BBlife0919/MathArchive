# -*- coding: utf-8 -*-
"""충현고 2학년 2023 1학기기말 그림 5종 (Q13,Q15,Q16,Q17,Q19).
2026-12-04: 평가원 스타일(PFig)로 재작도. 실행: python3 chh23f_figs.py"""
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


def q13():
    f = PFig((-1.45, 1.75), (-0.5, 1.25), w_hwp=12500, name='chh23f_q13')
    th = np.linspace(0, np.pi, 200)
    f.ax.plot(np.cos(th), np.sin(th), color='k', lw=1.07, zorder=2)
    f.line((-1, 0), (1, 0), lw=1.0)

    angs = [18, 36, 54]
    labs = ['1', '2', '3']
    pts = []
    for a in angs:
        r = np.radians(a)
        pts.append((np.cos(r), np.sin(r)))

    O = (0, 0)
    for (x, y) in pts:
        f.dashed(O, (x, y))
        f.line((x, y), (x, 0), lw=0.9)
        f.right_angle((x, 0), (x, y), (x - 0.035, 0), size_pt=3.0)

    f.text("A", (-1, 0), dx=-11, dy=-5, fs=8, roman=True)
    f.text("B", (1, 0), dx=11, dy=-5, fs=8, roman=True)
    f.text("O", (0, 0), dx=-4, dy=-11, fs=7, roman=True)
    for (x, y), lab in zip(pts, labs):
        f.text(r'$\mathrm{P}_{%s}$' % lab, (x, y), dx=6, dy=6, ha='left', va='bottom', fs=6.5)
    q_dx = [15, 0, -15]
    for (x, y), lab, dx in zip(pts, labs, q_dx):
        f.text(r'$\mathrm{Q}_{%s}$' % lab, (x, 0), dx=dx, dy=-13, ha='center', fs=6.5)
    f.text(r'$\cdots$', (-0.55, 0.45), fs=9)
    return _save(f, 'chh23f_q13')


def q15():
    f = PFig((-1.0, 4.2), (-3.3, 6.1), w_hwp=11500, name='chh23f_q15')
    xs = np.linspace(-0.3, 4.0, 400)
    ys = 3 * np.sin(2 * xs + np.pi / 6) + 1
    f.curve(lambda x: 3 * np.sin(2 * x + np.pi / 6) + 1, -0.3, 4.0, lw=1.0)
    f.arrow_axes(-0.45, 4.2, -3.0, 5.3, xl="", yl="", origin=False)
    f.text("O", (0, 0), dx=-8, dy=-9, fs=7, roman=True)

    p16 = np.pi / 6
    p76 = 7 * np.pi / 6
    f.dashed((p16, 0), (p16, 4))
    f.dashed((p76, 0), (p76, 4))
    f.dashed((-0.3, 4), (p76 + 0.3, 4))
    f.dashed((-0.3, -2), (p76 + 0.3, -2))

    f.text("$y$", (0, 5.3), dx=9, dy=5, fs=8)
    f.text("$x$", (4.2, 0), dx=-2, dy=-12, fs=8, ha='right')
    f.text("$4$", (0, 4), dx=-9, dy=0, fs=7)
    f.text(r'$-2$', (0, -2), dx=-11, dy=8, fs=7)
    f.text(r'$\frac{5}{2}$', (0, 2.5), dx=-16, dy=0, fs=7)
    f.text(r'$\frac{\pi}{6}$', (p16, 0), dx=0, dy=-11, fs=7)
    f.text(r'$\frac{7}{6}\pi$', (p76, 0), dx=0, dy=-11, fs=7)
    f.text(r'$y=a\sin\left(bx+\frac{\pi}{c}\right)+d$', (1.0, 5.7), dx=0, dy=0, fs=7.5, ha='left')
    return _save(f, 'chh23f_q15')


def q16():
    f = PFig((-0.6, 5.7), (-0.8, 2.9), w_hwp=11500, name='chh23f_q16')
    f.curve(lambda x: np.sin(np.pi / 4 * x), 0, 4.3, lw=1.0)
    f.arrow_axes(-0.6, 5.7, -0.6, 2.1, xl="", yl="", origin=False)
    f.dashed((-0.6, 1), (5.4, 1))

    Bx, Cx = 2 / 3, 2 + 4 / 3
    h = np.sin(np.pi / 4 * Bx)
    A, D = (Bx, h), (Cx, h)
    B, C = (Bx, 0), (Cx, 0)
    f.line(B, C, lw=0.9)
    f.line(C, D, lw=0.9)
    f.line(D, A, lw=0.9)
    f.line(A, B, lw=0.9)

    f.text("A", A, dx=-9, dy=14, fs=8, roman=True)
    f.text("D", D, dx=9, dy=14, fs=8, roman=True)
    f.text("B", B, dx=-4, dy=-11, fs=8, roman=True)
    f.text("C", C, dx=4, dy=-11, fs=8, roman=True)
    f.text("O", (0, 0), dx=-8, dy=-9, fs=7, roman=True)
    f.text("$1$", (0, 1), dx=-5, dy=8, fs=7)
    f.text("$y$", (0, 2.1), dx=9, dy=5, fs=8)
    f.text("$x$", (5.7, 0), dx=-2, dy=-9, fs=8, ha='right')
    f.text(r'$y=\sin\frac{\pi}{4}x$', (1.6, np.sin(np.pi / 4 * 1.6)), dx=10, dy=30, fs=7.5)
    return _save(f, 'chh23f_q16')


def q17():
    f = PFig((-0.6, 11.6), (-1.3, 3.6), w_hwp=11500, name='chh23f_q17')
    r = 0.42

    def tri(cx, n):
        rows = []
        for row in range(n):
            y = (n - 1 - row) * r * 1.73
            cnt = row + 1
            x0 = cx - (cnt - 1) * r
            for i in range(cnt):
                rows.append((x0 + i * 2 * r, y))
        return rows

    stages = [(1, 1), (5.2, 2), (9.4, 3)]
    labels = ['<1단계>', '<2단계>', '<3단계>']
    for (cx, n), lab in zip(stages, labels):
        for (x, y) in tri(cx, n):
            _circle(f, (x, y), r * 0.92, lw=0.6)
        f.text_kr(lab, (cx, -0.9), fs=7.5)
    f.text(r'$\cdots$', (10.9, 1.4), fs=10)
    return _save(f, 'chh23f_q17')


def q19():
    f = PFig((-1.4, 9.4), (-3.6, 5.8), w_hwp=11000, name='chh23f_q19')
    B, C = (0.0, 0.0), (8.0, 0.0)
    A = (5.5, np.sqrt(49 - 5.5 ** 2))
    D = (6.0, 0.0)

    f.line(B, C, lw=1.0)
    f.line(C, A, lw=1.0)
    f.line(A, B, lw=1.0)
    f.line(A, D, lw=0.9)

    th = np.linspace(0, np.pi, 200)
    bulge = 1.1
    xs = B[0] + (C[0] - B[0]) * (th / np.pi)
    ys = -bulge * np.sin(th)
    f.ax.plot(xs, ys, color='k', lw=0.56, ls=(0, (3.2, 2.4)), zorder=1)
    ys2 = -bulge * 1.9 * np.sin(th)
    f.ax.plot(xs, ys2, color='k', lw=0.56, ls=(0, (3.2, 2.4)), zorder=1)

    f.text("A", A, dx=0, dy=10, fs=9, roman=True)
    f.text("B", B, dx=-10, dy=-4, fs=9, roman=True)
    f.text("C", C, dx=10, dy=-4, fs=9, roman=True)
    f.text("D", D, dx=10, dy=12, fs=8, roman=True)
    f.text('$7$', ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2), dx=-12, dy=4, fs=8)
    f.text('$5$', ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2), dx=12, dy=4, fs=8)
    f.text('$8$', ((B[0] + C[0]) / 2, 0), dx=0, dy=-28, fs=8)
    return _save(f, 'chh23f_q19')


if __name__ == '__main__':
    print('q13', q13())
    print('q15', q15())
    print('q16', q16())
    print('q17', q17())
    print('q19', q19())
    print('done')
