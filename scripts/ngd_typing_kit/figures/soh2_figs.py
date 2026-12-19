# -*- coding: utf-8 -*-
"""소하고 2025 2학기 기말 수학2 그림 1종 (Q20).
2026-12-04: 평가원 스타일(PFig)로 재작도. 좌표/함수식/정답은 content.py의 sol과 대조해 그대로 유지
(f(x)=x^2/4, 직선 l: y=-x+3 (A(2,1) 지남), B(3,0), C(0,3), 직선 k: y=3, D(2sqrt3,3),
S1=곡선[0,2]+직선[2,3] 아래 영역, S2=직선k 아래·직선l[0,2]+곡선[2,2sqrt3] 위 영역 — sol과 일치 확인).
실행: python3 soh2_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q20():
    f = PFig((-1.9, 5.1), (-1.2, 5.3), w_hwp=14500, name="soh2_q20")

    def upper(x):
        return np.where(x <= 2.0, x ** 2 / 4.0, -x + 3.0)

    def lower(x):
        return np.where(x <= 2.0, -x + 3.0, x ** 2 / 4.0)

    xs1 = np.linspace(0, 3, 200)
    f.ax.fill_between(xs1, upper(xs1), 0, color='#D9D9D9', zorder=0.5)
    xs2 = np.linspace(0, 2 * np.sqrt(3), 200)
    f.ax.fill_between(xs2, 3, lower(xs2), color='#D9D9D9', zorder=0.5)

    f.curve(lambda x: x ** 2 / 4.0, -1.9, 4.3)
    f.curve(lambda x: -x + 3.0, -1.5, 4.3, lw=LW_CURVE * 0.9)
    f.curve(lambda x: 3.0, -1.5, 4.5, lw=LW_CURVE * 0.9)

    f.arrow_axes(-1.7, 4.6, -0.9, 5.0, origin=True)

    f.text('A', (2, 1), dx=9, dy=9, fs=8.5, roman=True)
    f.text('$(2,1)$', (2, 1), dx=16, dy=9, fs=7.5, ha='left')
    f.text('B', (3, 0), dx=9, dy=-10, fs=8.5, roman=True)
    f.text('C', (0, 3), dx=-10, dy=0, fs=8.5, roman=True)
    f.text('D', (2 * np.sqrt(3), 3), dx=9, dy=8, fs=8.5, roman=True)
    f.text('$S_{1}$', (1.0, 0.35), fs=8)
    f.text('$S_{2}$', (2.1, 2.1), fs=8)
    f.text('$l$', (-1.5, 4.25), dx=-2, dy=6, fs=9)
    f.text('$k$', (4.3, 3), dx=12, dy=0, fs=9)
    f.text('$y=f(x)$', (3.5, 4.7), dx=0, dy=0, fs=8.5, ha='left')
    return _save(f, "soh2_q20")


if __name__ == '__main__':
    print('q20', q20())
