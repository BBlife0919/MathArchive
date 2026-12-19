# -*- coding: utf-8 -*-
"""광휘고 1학년 2023 2학기기말 수학(하) 그림 3종 (Q5, Q6, Q13).
2026-12-04: 평가원 스타일(PFig)로 재작도. 좌표·도형은 원본과 동일 유지(명백한 오류 없음).
실행: python3 ghh23_figs.py"""
import sys, os, json
import numpy as np
import matplotlib.patches as mpatches
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q05():
    f = PFig((-1.0, 8.6), (-0.6, 5.0), w_hwp=15000, name="ghh23_q05")
    centers = {'X': 0.0, 'Y': 3.3, 'Z': 6.6}
    for name, cx in centers.items():
        f.ax.add_patch(mpatches.Ellipse((cx, 2.2), 1.6, 4.6, fill=False, ec='k', lw=0.95))
        f.text(name, (cx, 4.7), fs=9, roman=True)
    f.text('$f$', (1.65, 4.3), ha='center', fs=9)
    f.text('$g$', (4.95, 4.3), ha='center', fs=9)
    f.ax.annotate('', xy=(2.95, 3.9), xytext=(0.35, 3.9), arrowprops=dict(arrowstyle='-|>', lw=0.85, color='k'))
    f.ax.annotate('', xy=(6.25, 3.9), xytext=(3.65, 3.9), arrowprops=dict(arrowstyle='-|>', lw=0.85, color='k'))

    xys = {'X': {'1': 3.3, '2': 2.2, '3': 1.1}, 'Y': {'2': 3.3, '4': 2.2, '6': 1.1}, 'Z': {'1': 3.3, '3': 2.2, '5': 1.1}}
    for grp, d in xys.items():
        cx = centers[grp]
        for k, v in d.items():
            f.text(f'${k}$', (cx, v), fs=9)

    def arrow(g1, n1, g2, n2):
        p = (centers[g1] + 0.35, xys[g1][n1])
        q = (centers[g2] - 0.35, xys[g2][n2])
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=0.85, color='k'))

    # f: 1->6, 2->2, 3->4
    arrow('X', '1', 'Y', '6')
    arrow('X', '2', 'Y', '2')
    arrow('X', '3', 'Y', '4')
    # g: 2->5, 4->3, 6->1
    arrow('Y', '2', 'Z', '5')
    arrow('Y', '4', 'Z', '3')
    arrow('Y', '6', 'Z', '1')
    return _save(f, "ghh23_q05")


def q06():
    f = PFig((-1.3, 1.3), (-1.3, 1.3), w_hwp=9000, name="ghh23_q06")
    ang = np.linspace(0, 2 * np.pi, 300)
    f.ax.plot(np.cos(ang), np.sin(ang), color='k', lw=1.07, zorder=1)
    return _save(f, "ghh23_q06")


def q13():
    f = PFig((-0.2, 9.2), (-0.2, 1.2), w_hwp=16000, name="ghh23_q13")
    for i in range(9):
        x0 = i
        f.ax.add_patch(mpatches.Rectangle((x0, 0), 1, 1, fill=False, ec='k', lw=0.95))
        f.text(f'${i + 1}$', (x0 + 0.5, 0.5), fs=11)
    return _save(f, "ghh23_q13")


if __name__ == '__main__':
    print('q05', q05())
    print('q06', q06())
    print('q13', q13())
    print('done')
