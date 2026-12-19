# -*- coding: utf-8 -*-
"""운산고 1학년 2024 2학기기말(수학하) 그림 3종 (Q1 사상그림, Q8 유리함수그래프, Q20 무리함수그래프).
2026-12-04: 평가원 스타일(PFig)로 재작도. 좌표/함수식/정답은 content.py의 sol과 대조해 그대로 유지
(q01: f(1)=b,f(2)=c,f(3)=d,f(4)=a,f(5)=e — sol과 일치 확인. q08: a=1,b=2,k=-2 => y=-2/(x-1)+2,
점근선 x=1,y=2, y절편4, x절편2 — sol과 일치 확인. q20: a=4,b=5 => y=-sqrt(x+4)+5, 정의역 시작점(-4,5) — sol과 일치 확인).
실행: python3 ws24_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.patches as mpatches
from pyeongga_style import PFig, LW_AX, LW_LINE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q01():
    f = PFig((-1.3, 9.3), (-4.4, 5.3), w_hwp=14000, name="ws24_q01")
    centers = {'X1': 0.0, 'X2': 7.5}
    ell_cy, ell_h, ell_w = 0.0, 8.0, 2.2
    for cx in centers.values():
        f.ax.add_patch(mpatches.Ellipse((cx, ell_cy), ell_w, ell_h, fill=False, ec="k", lw=LW_AX))
    top = ell_cy + ell_h / 2
    f.text("$X$", (centers['X1'], top + 0.5), fs=11)
    f.text("$X$", (centers['X2'], top + 0.5), fs=11)
    f.text("$f$", (3.75, top + 0.25), fs=10)
    arrow_y = top + 0.25
    f.ax.annotate('', xy=(5.7, arrow_y), xytext=(1.8, arrow_y),
                  arrowprops=dict(arrowstyle='-|>', lw=LW_LINE, color='k'))
    ysL = {'1': 2.6, '2': 1.3, '3': 0.0, '4': -1.3, '5': -2.6}
    ysR = {'a': 2.6, 'b': 1.3, 'c': 0.0, 'd': -1.3, 'e': -2.6}
    for k, v in ysL.items():
        f.text(k, (centers['X1'], v), dx=-5, fs=9.5)
    for k, v in ysR.items():
        f.text(k, (centers['X2'], v), dx=5, fs=9.5)
    mapping = {'1': 'b', '2': 'c', '3': 'd', '4': 'a', '5': 'e'}  # f(1)=b,f(2)=c,f(3)=d,f(4)=a,f(5)=e — sol과 일치

    def arrow(n1, n2):
        p = (centers['X1'] + 0.6, ysL[n1])
        q = (centers['X2'] - 0.6, ysR[n2])
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=LW_LINE, color='k'))
    for src, dst in mapping.items():
        arrow(src, dst)
    return _save(f, "ws24_q01")


def q08():
    f = PFig((-1.3, 4.6), (-1.1, 6.6), w_hwp=12500, name="ws24_q08")
    f.arrow_axes(-1.1, 4.4, -0.9, 6.4, origin=True)
    f.dashed((1, -0.5), (1, 6.2))
    f.dashed((-0.9, 2), (4.0, 2))
    f.dashed((-0.9, 4), (1, 4))
    f.dashed((2, 0), (2, 2))
    xs1 = np.linspace(-1.1, 0.565, 200)
    f.curve(lambda x: -2 / (x - 1) + 2, -1.1, 0.565)
    f.curve(lambda x: -2 / (x - 1) + 2, 1.645, 4.0)
    f.text('$y=\\frac{k}{x-a}+b$', (2.0, 4.8), dx=0, dy=0, fs=9, ha='left')
    f.text('4', (0, 4), dx=-10, dy=0, fs=10)
    f.text('2', (0, 2), dx=-10, dy=0, fs=10)
    f.text('1', (1, 0), dx=-9, dy=-13, fs=10)
    f.text('2', (2, 0), dx=13, dy=-13, fs=10)
    return _save(f, "ws24_q08")


def q20():
    f = PFig((-6.6, 8.2), (-2.0, 7.4), w_hwp=14000, name="ws24_q20")
    f.arrow_axes(-5.5, 7.2, -1.2, 6.3, origin=True)
    f.dashed((-4, 0), (-4, 5))
    f.dashed((-5.5, 5), (-4, 5))
    f.curve(lambda x: -np.sqrt(x + 4) + 5, -4, 7.0)
    f.closed_point((-4, 5))
    f.text('5', (-5.9, 5), fs=10)
    f.text('-4', (-4, -0.6), fs=10)
    f.text('$y=-\\sqrt{x+a}+b$', (-1.0, 0.9), dx=0, dy=0, fs=7.5, ha='left')
    return _save(f, "ws24_q20")


if __name__ == '__main__':
    print('q01', q01())
    print('q08', q08())
    print('q20', q20())
