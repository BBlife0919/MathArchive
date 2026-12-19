# -*- coding: utf-8 -*-
"""광명북고 1학년 2023 2학기중간(제1회고사) 수학(하) 그림 2종 (Q10, Q24). 실행: python3 gbz23_figs.py
2026-12-04: 평가원 스타일(PFig)로 재작도. 좌표·도형은 원본과 동일 유지(명백한 오류 없음)."""
import sys, os, json
import numpy as np
import matplotlib.patches as mpatches
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_CURVE, LW_LINE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q10():
    f = PFig((-1.0, 8.6), (-0.6, 5.3), w_hwp=13000, name="gbz23_q10")
    centers = {'X': 0.0, 'Y': 3.3, 'Z': 6.6}
    for name, cx in centers.items():
        f.ax.add_patch(mpatches.Ellipse((cx, 2.2), 1.6, 4.6, fill=False, lw=LW_LINE))
        f.point(name, (cx, 4.75), 0, 0)
    f.text('$f$', (1.65, 4.3), ha='center')
    f.text('$g$', (4.95, 4.3), ha='center')
    f.ax.annotate('', xy=(2.95, 3.9), xytext=(0.35, 3.9), arrowprops=dict(arrowstyle='-|>', lw=LW_LINE, color='k'))
    f.ax.annotate('', xy=(6.25, 3.9), xytext=(3.65, 3.9), arrowprops=dict(arrowstyle='-|>', lw=LW_LINE, color='k'))

    xys = {'X': {'1': 3.3, '2': 2.2, '3': 1.1}, 'Y': {'2': 3.3, '3': 2.2, '4': 1.1}, 'Z': {'3': 3.3, '4': 2.2, '5': 1.1}}
    for grp, d in xys.items():
        cx = centers[grp]
        for k, v in d.items():
            f.point(k, (cx, v), 3, 0)

    def arrow(g1, n1, g2, n2):
        p = (centers[g1] + 0.35, xys[g1][n1])
        q = (centers[g2] - 0.35, xys[g2][n2])
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=LW_LINE, color='k'))

    arrow('X', '1', 'Y', '2')
    arrow('Y', '4', 'Z', '5')
    return _save(f, "gbz23_q10")


def q24():
    # a>0: schematic, normalized so min=0 at x=-2, value at x=0 (peak)=4, at x=1 =1
    f = PFig((-3.6, 1.6), (-0.8, 5.9), w_hwp=15000, name="gbz23_q24_sol")
    f.ax.axvline(0, color='k', lw=LW_LINE)
    f.ax.annotate('', xy=(0, 5.4), xytext=(0, -0.3), arrowprops=dict(arrowstyle='-|>', lw=LW_LINE, color='k'))
    xs1 = np.linspace(-3, 0, 60)
    ys1 = (xs1 + 2) ** 2
    xs2 = np.linspace(0, 1, 60)
    ys2 = (xs2 - 2) ** 2
    f.ax.plot(xs1, ys1, color='k', lw=LW_CURVE, zorder=3)
    f.ax.plot(xs2, ys2, color='k', lw=LW_CURVE, zorder=3)
    f.text('$y$', (0, 5.4), dx=7, dy=6)
    f.text('$a>0$', (-3.5, 5.1), ha='left', fs=8.5)
    f.text('$-2$', (-2, 0), dy=-11, va='top')
    _save(f, "gbz23_q24_sol")

    # a<0: mirror shape, min at x=0 (boundary), schematic normalized min=0 at x=0
    g = PFig((-3.6, 1.6), (-4.0, 1.4), w_hwp=15000, name="gbz23_q24_sol2")
    g.ax.axvline(0, color='k', lw=LW_LINE)
    g.ax.annotate('', xy=(0, 0.9), xytext=(0, -3.9), arrowprops=dict(arrowstyle='-|>', lw=LW_LINE, color='k'))
    xs1 = np.linspace(-3, 0, 60)
    ys1 = -(xs1 + 2) ** 2 + 1
    xs2 = np.linspace(0, 1, 60)
    ys2 = -(xs2 - 2) ** 2 + 1
    g.ax.plot(xs1, ys1, color='k', lw=LW_CURVE, zorder=3)
    g.ax.plot(xs2, ys2, color='k', lw=LW_CURVE, zorder=3)
    g.closed_point((0, 0))
    g.text('$y$', (0, 0.9), dx=7, dy=4)
    g.text('$a<0$', (-3.5, 0.7), ha='left', fs=8.5)
    g.text('$0$', (0, 0), dx=9, dy=-2, ha='left', va='top')
    _save(g, "gbz23_q24_sol2")


if __name__ == '__main__':
    print('q10', q10())
    q24()
    print('done')
