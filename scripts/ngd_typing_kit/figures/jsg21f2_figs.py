# -*- coding: utf-8 -*-
"""진성고 2021 2학기중간 수학2 그림: Q8(f,g 그래프), Q15(무리함수 접선 도형), Q21(계단형 넓이).
2026-12-04: 평가원 스타일(PFig)로 재작도. jsg21f2_content.py와 대조해 기하·라벨 전부 원본과 동일(수정 없음).
실행: python3 jsg21f2_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.patches as mpatches
from pyeongga_style import PFig, LW_LINE, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def _axes(f, xr, yr):
    f.ax.annotate('', xy=(xr, 0), xytext=(-xr, 0), arrowprops=dict(arrowstyle='-|>', lw=0.8, color='k'))
    f.ax.annotate('', xy=(0, yr), xytext=(0, -yr), arrowprops=dict(arrowstyle='-|>', lw=0.8, color='k'))
    f.text('$x$', (xr, 0), dx=7, dy=-2, fs=8)
    f.text('$y$', (0, yr), dx=3, dy=5, fs=8)
    f.text('O', (0, 0), dx=-6, dy=-6, fs=7.5, ha='right', va='top', roman=True)


def q08():
    f = PFig((-2.2, 6.6), (-2.0, 2.0), w_hwp=28000, name='jsg21f2_q08')

    def axes_at(cx):
        """소형 다중 좌표축: 전역 원점이 아니라 cx를 중심으로 하므로 arrow_axes() 대신 직접 그린다."""
        f.ax.annotate('', xy=(cx + 1.8, 0), xytext=(cx - 1.8, 0), arrowprops=dict(arrowstyle='-|>', lw=0.8, color='k'))
        f.ax.annotate('', xy=(cx, 1.7), xytext=(cx, -1.7), arrowprops=dict(arrowstyle='-|>', lw=0.8, color='k'))
        f.text('$x$', (cx + 1.8, 0), dx=7, dy=-2, fs=8)
        f.text('$y$', (cx, 1.7), dx=3, dy=5, fs=8)
        f.text('O', (cx, 0), dx=-6, dy=-6, fs=7.5, ha='right', va='top', roman=True)

    # 왼쪽: y=f(x), 중심 cx=0
    cx = 0.0
    axes_at(cx)
    for v in (-1, 1):
        f.dashed((cx + v, 0), (cx + v, 1)); f.text(f'${v}$', (cx + v, 0), dx=0, dy=-9, fs=7, ha='center', va='top')
    f.dashed((cx, 1), (cx + 1, 1)); f.dashed((cx, -1), (cx + 1, -1))
    f.text('$1$', (cx, 1), dx=-7, dy=0, fs=7, ha='right'); f.text('$-1$', (cx, -1), dx=-10, dy=0, fs=7, ha='right')
    f.line((cx - 1.8, 1), (cx - 1, 1), lw=LW_LINE)
    f.closed_point((cx - 1, 1))
    f.line((cx - 1, -1), (cx + 1, 1), lw=LW_LINE)
    f.open_point((cx - 1, -1)); f.open_point((cx + 1, 1))
    f.line((cx + 1, -1), (cx + 1.8, -1), lw=LW_LINE)
    f.closed_point((cx + 1, -1))
    f.text('$y=f(x)$', (cx + 1.0, 1.2), dx=4, dy=4, fs=8, ha='left')

    # 오른쪽: y=g(x), 중심 cx=4.4
    cx = 4.4
    axes_at(cx)
    for v in (-1, 1):
        f.dashed((cx + v, 0), (cx + v, 1)); f.text(f'${v}$', (cx + v, 0), dx=0, dy=-9, fs=7, ha='center', va='top')
    f.dashed((cx, 1), (cx + 1, 1)); f.dashed((cx, -1), (cx + 1, -1))
    f.text('$1$', (cx, 1), dx=-7, dy=0, fs=7, ha='right'); f.text('$-1$', (cx, -1), dx=-10, dy=0, fs=7, ha='right')
    f.line((cx - 1.8, -1), (cx - 1, -1), lw=LW_LINE)
    f.closed_point((cx - 1, -1))
    xs = np.linspace(-1, 1, 200)
    ys = 1 - 2 * xs ** 2
    f.ax.plot(cx + xs, ys, color='k', lw=LW_CURVE, zorder=3)
    f.open_point((cx + 1, -1))
    f.line((cx + 1, 1), (cx + 1.8, 1), lw=LW_LINE)
    f.closed_point((cx + 1, 1))
    f.text('$y=g(x)$', (cx + 1.0, 1.2), dx=4, dy=4, fs=8, ha='left')

    return _save(f, 'jsg21f2_q08')


def q15():
    f = PFig((-1.5, 6.8), (-1.3, 4.2), w_hwp=14000, name='jsg21f2_q15')
    _axes(f, 5.8, 3.5)
    xs = np.linspace(0, 5.8, 200)
    f.ax.plot(xs, np.sqrt(xs), color='k', lw=LW_CURVE, zorder=3)
    f.text(r'$y=\sqrt{x}$', (4.3, 4.3 ** 0.5), dx=0, dy=14, fs=9, ha='center', va='bottom')

    a = 1.2
    A = (a, a ** 0.5)
    L = (a ** 2 + a) ** 0.5
    B = (0, L)
    # BA 연장선과 x축 교점 C
    slope = (A[1] - B[1]) / (A[0] - B[0])
    xC = -B[1] / slope
    C = (xC, 0)

    f.text('A', A, dx=6, dy=8, fs=8.5, ha='left', roman=True)
    f.text('B', B, dx=-8, dy=2, fs=8.5, ha='right', roman=True)
    f.text('C', C, dx=0, dy=-9, fs=8.5, ha='center', va='top', roman=True)
    f.line(B, C, lw=LW_LINE)
    return _save(f, 'jsg21f2_q15')


def q21():
    f = PFig((-0.6, 5.6), (-0.9, 4.2), w_hwp=13000, name='jsg21f2_q21')
    _axes(f, 4.8, 3.6)
    for v in (1, 2, 3, 4):
        f.text(f'${v}$', (v, 0), dx=0, dy=-9, fs=7.5, ha='center', va='top')
    for v in (1, 2, 3):
        f.text(f'${v}$', (0, v), dx=-7, dy=0, fs=7.5, ha='right', va='center')
    f.dashed((0, 3), (3, 3)); f.dashed((0, 2), (2, 2))
    f.dashed((1, 0), (1, 1)); f.dashed((2, 0), (2, 2)); f.dashed((3, 0), (3, 3))

    xs = [0, 1, 2, 3, 3, 4]
    ys = [1, 1, 2, 2, 3, 3]
    poly = [(0, 0)] + list(zip(xs, ys)) + [(4, 0)]
    f.ax.add_patch(mpatches.Polygon(poly, closed=True, fc='#D9D9D9', ec='none', zorder=0.4))
    f.line((0, 1), (1, 1), lw=LW_LINE)
    f.line((1, 1), (2, 2), lw=LW_LINE)
    f.line((2, 2), (3, 2), lw=LW_LINE)
    f.line((3, 2), (3, 3), lw=LW_LINE)
    f.line((3, 3), (4, 3), lw=LW_LINE)
    f.line((0, 0), (0, 1), lw=LW_LINE)
    f.line((4, 0), (4, 3), lw=LW_LINE)
    return _save(f, 'jsg21f2_q21')


if __name__ == '__main__':
    print('q08', q08())
    print('q15', q15())
    print('q21', q21())
    print('done')
