# -*- coding: utf-8 -*-
"""운산고 2025 2학기기말 공통수학2 그림: Q1(사상도), Q2(함수그래프 5종),
Q13(계단형/거미줄 다이어그램), Q15(유리함수 점근선+수선).
2026-12-04: figlib.Fig에서 평가원 스타일(pyeongga_style.PFig)로 재작도.
실행: python3 us25f2_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_AX, LW_LINE, LW_CURVE
import matplotlib.patches as mpatches
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q01():
    f = PFig((-2.2, 7.0), (-2.6, 3.0), w_hwp=20000, name='us25f2_q01')
    cx1, cx2 = 0.0, 5.0
    f.ax.add_patch(mpatches.Ellipse((cx1, 0), 1.5, 4.6, fill=False, lw=1.1))
    f.ax.add_patch(mpatches.Ellipse((cx2, 0), 1.5, 4.6, fill=False, lw=1.1))
    f.text('$X$', (cx1, 2.66), fs=11)
    f.text('$Y$', (cx2, 2.66), fs=11)
    f.ax.annotate('', xy=(cx2 - 1.0, 2.15), xytext=(cx1 + 1.0, 2.15),
                  arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k'))
    f.text('$f$', ((cx1 + cx2) / 2, 2.4), fs=11)

    xs_lab = ['1', '2', '3', '4', '5']
    xs_y = [1.6, 0.8, 0.0, -0.8, -1.6]
    for lab, y in zip(xs_lab, xs_y):
        f.closed_point((cx1, y), r_pt=1.3)
        f.text(f'${lab}$', (cx1, y), dx=-16, fs=9.5, ha='right')

    ys_lab = ['1', '3', '5', '7', '9']
    ys_y = [1.6, 0.8, 0.0, -0.8, -1.6]
    for lab, y in zip(ys_lab, ys_y):
        f.closed_point((cx2, y), r_pt=1.3)
        f.text(f'${lab}$', (cx2, y), dx=16, fs=9.5, ha='left')

    xpos = dict(zip(xs_lab, xs_y))
    ypos = dict(zip(ys_lab, ys_y))
    fmap = {'1': '3', '2': '5', '3': '7', '4': '1', '5': '9'}
    for src, dst in fmap.items():
        p = (cx1 + 0.62, xpos[src])
        q = (cx2 - 0.62, ypos[dst])
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k'))
    return _save(f, 'us25f2_q01')


def q02():
    f = PFig((-1.6, 27.0), (-2.0, 3.1), w_hwp=28500, name='us25f2_q02')
    panels = [(0, '1'), (6, '2'), (12, '3'), (18, '4'), (24, '5')]
    for ox, num in panels:
        f.ax.annotate('', xy=(ox + 1.5, 0), xytext=(ox - 1.1, 0), arrowprops=dict(arrowstyle='-|>', lw=LW_AX, color='k'))
        f.ax.annotate('', xy=(ox, 1.6), xytext=(ox, -1.1), arrowprops=dict(arrowstyle='-|>', lw=LW_AX, color='k'))
        f.text('$y$', (ox, 1.6), dx=10, dy=4, fs=8)
        f.text('$x$', (ox + 1.5, 0), dx=8, dy=-11, fs=8)
        f.text(num, (ox - 1.3, 1.9), dx=0, dy=0, fs=9, ha='left', va='bottom')
        if num == '1':
            # x=3 자리에 y=1, y=3 두 값이 대응(수직선 판정법 위반, 함수 아님)
            f.dashed((ox + 1, -1.0), (ox + 1, 1.3))
            f.closed_point((ox + 1, 0.3))
            f.closed_point((ox + 1, 0.9))
            f.text('1', (ox + 1, 0.3), dx=16, dy=-3, fs=7.5, ha='left')
            f.text('3', (ox + 1, 0.9), dx=16, dy=3, fs=7.5, ha='left')
            f.text('3', (ox + 1, 0), dx=0, dy=-13, fs=7.5, ha='center', va='top')
        elif num == '2':
            circ = mpatches.Circle((ox, 0), 0.95, fill=False, lw=LW_CURVE)
            f.ax.add_patch(circ)
        elif num == '3':
            f.line((ox + 1.0, -1.0), (ox + 1.0, 1.4), lw=LW_LINE)
            f.text('1', (ox + 1.0, 0), dx=-6, dy=-14, fs=7.5, ha='right')
        elif num == '4':
            f.line((ox - 1.1, -1.1), (ox + 1.1, 1.1), lw=LW_LINE)
        elif num == '5':
            ys = np.linspace(-1.2, 1.2, 60)
            xs = 0.55 * ys ** 2 - 0.2
            f.ax.plot(ox + xs, ys, color='k', lw=LW_CURVE, solid_capstyle='butt', zorder=3)
    return _save(f, 'us25f2_q02')


def q13():
    f = PFig((-1.0, 10.6), (-1.3, 10.1), w_hwp=20000, name='us25f2_q13')
    f.arrow_axes(-0.5, 10.3, -0.5, 9.3, origin=True)

    # y=x
    f.line((0, 0), (8.3, 8.3))
    f.text('$y=x$', (8.3, 8.3), dx=8, dy=2, fs=8, ha='left')

    # 점 a<b<c<d<e, f(b)=a, f(c)=b, f(d)=c (증가함수 y=f(x))
    pts = {'a': 1.0, 'b': 2.3, 'c': 3.9, 'd': 5.8, 'e': 8.0}
    # 곡선: 각 x=t에서 f(t)를 아래 staircase 구조에 맞게 통과하는 매끈한 증가곡선
    xs = np.array([pts['a'], pts['b'], pts['c'], pts['d'], pts['e']])
    ys = np.array([0.3, pts['a'], pts['b'], pts['c'], pts['d']])

    def curve_fn(x):
        return np.interp(x, xs, ys)

    f.curve(curve_fn, xs[0], xs[-1], n=300)
    f.text('$y=f(x)$', (xs[-1], ys[-1]), dx=8, dy=-4, fs=8, ha='left')

    for lab, x in pts.items():
        f.dashed((x, 0), (x, x))
        f.text(f'${lab}$', (x, 0), dx=0, dy=-9, fs=8.5, ha='center', va='top')

    # 계단선: e -> d(곡선) -> d위에서 y=x로 수평 -> d(x축) ... 반복 (f(e)=d,f(d)=c,f(c)=b,f(b)=a)
    chain = ['e', 'd', 'c', 'b']
    for i in range(len(chain) - 1):
        hi, lo = chain[i], chain[i + 1]
        xh = pts[hi]
        yv = pts[lo]
        f.dashed((xh, 0), (xh, yv))
        f.dashed((xh, yv), (yv, yv))
    return _save(f, 'us25f2_q13')


def q15():
    f = PFig((-2.0, 12.3), (-2.0, 14.0), w_hwp=18000, name='us25f2_q15')
    f.arrow_axes(-1.6, 11.2, -1.6, 13.3, origin=True)

    # f(x)=8x/(x-2)=8+16/(x-2), 점근선 x=2,y=8
    f.dashed((2, 0), (2, 13.3))
    f.dashed((0, 8), (11.2, 8))
    f.text('2', (2, 0), dx=0, dy=-9, fs=7.5, ha='center', va='top')
    f.text('8', (0, 8), dx=-6, dy=0, fs=7.5, ha='right', va='center')

    f.curve(lambda x: 8 + 16 / (x - 2), 2.35, 11.0, n=300)

    # 점 P: t=4 -> x=6, y=8+16/4=12
    P = (6, 12)
    Q = (2, 12)   # 가로점근선 위 수선의 발
    R = (6, 8)    # 세로점근선 위 수선의 발
    f.dashed(P, Q)
    f.dashed(P, R)
    f.point('P', P, 7, 7)
    f.point('Q', Q, -8, 4)
    f.point('R', R, 6, -10)
    return _save(f, 'us25f2_q15')


if __name__ == '__main__':
    print('q01', q01())
    print('q02', q02())
    print('q13', q13())
    print('q15', q15())
    print('done')
