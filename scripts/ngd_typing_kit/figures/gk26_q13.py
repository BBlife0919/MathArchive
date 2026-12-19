# -*- coding: utf-8 -*-
"""광문고 gk26 Q13 그림: y=1/x 위의 점 B(t,1/t), A(1,1), C(1,1/t) 직각삼각형.
2026-12-17: 평가원 스타일(PFig)로 재작도(gbm26_common 의 PFig 기반 axes/curve 재사용).
실행: python3 gk26_q13.py"""
import os, json
import numpy as np
from gbm26_common import axes, curve
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def P(x, y):
    return np.array([x, y], float)


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    t = 0.5
    f = PFig((-1.0, 4.0), (-0.7, 3.3), w_hwp=13000, name='gk26_q13')
    axes(f, -0.5, 3.6, -0.4, 2.9)
    curve(f, lambda x: 1 / x, 0.36, 3.3)
    A = P(1, 1); B = P(t, 1 / t); C = P(1, 1 / t)
    f.line(A, B); f.line(A, C)
    f.dashed(P(0, 1 / t), B); f.dashed(B, C)
    f.dashed(P(0, 1), A); f.dashed(P(t, 0), B); f.dashed(P(1, 0), A)
    f.right_angle(C, B, A, 0.09 * f.pt_per_unit)
    f.text('O', P(0, 0), -7, -9, roman=True)
    f.text('$t$', P(t, 0), 0, -10); f.text('1', P(1, 0), 0, -10)
    f.text('1', P(0, 1), -7, 0); f.text(r'$\frac{1}{t}$', P(0, 1 / t), -9, 0)
    f.text('A(1, 1)', A, 6, 10, ha='left')
    f.text(r'B$(t,~\frac{1}{t})$', B, 10, 14, ha='left')
    f.text(r'C$(1,~\frac{1}{t})$', C, 7, -2, ha='left')
    f.text(r'$y=\frac{1}{x}$', P(3.3, 1 / 3.3), 0, 12, ha='right')
    f.ngd_on(P(1.0, 1.0), P(1, 2), 0.55)
    return _save(f, 'gk26_q13')


if __name__ == '__main__':
    print(make())
