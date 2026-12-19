# -*- coding: utf-8 -*-
"""진성고 2025 2학기기말 공통수학2 Q12 그림: 이차함수 f(x)=x^2-2ax와 직선 g(x)=x/a.
2026-12-04: 평가원 스타일(PFig)로 재작도. jsg25f2_content.py와 대조해 기하·라벨 전부 원본과 동일(수정 없음).
실행: python3 jsg25f2_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE, LW_CURVE
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q12():
    # 대표값 a=1로 형태만 재현: f(x)=x^2-2x (꼭짓점 (1,-1)), g(x)=x, 교점 O(0,0), A(3,3)
    f = PFig((-1.0, 4.6), (-1.8, 4.8), w_hwp=17000, name='jsg25f2_q12')
    f.arrow_axes(-0.8, 4.0, -1.6, 4.2, origin=False)

    xs = np.linspace(-0.6, 3.6, 300)
    ys = xs ** 2 - 2 * xs
    f.ax.plot(xs, ys, color='k', lw=LW_CURVE, zorder=3)
    f.text('$f(x)$', (2.5, 2.5 ** 2 - 2 * 2.5), dx=8, dy=-4, fs=8, ha='left')

    ls = np.linspace(-0.6, 3.6, 50)
    f.ax.plot(ls, ls, color='k', lw=LW_LINE, zorder=3)
    f.text('$g(x)$', (1.8, 1.8), dx=-6, dy=10, fs=8, ha='right')

    f.text('O', (0, 0), dx=-8, dy=-2, fs=9, ha='right', roman=True)
    f.text('A', (3, 3), dx=6, dy=6, fs=9, ha='left', roman=True)
    return _save(f, 'jsg25f2_q12')


if __name__ == '__main__':
    print('q12', q12())
    print('done')
