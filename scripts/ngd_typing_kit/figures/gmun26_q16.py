# -*- coding: utf-8 -*-
"""광문고 gmun26 Q16 그림: 두 직선 PB, QA 와 교점 R.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로).
실행: python3 gmun26_q16.py"""
import os, json
import numpy as np
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def P(x, y):
    return np.array([x, y], float)


def unit(v):
    v = np.asarray(v, float)
    return v / np.hypot(*v)


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    A = P(3, 0); B = P(0, 2); Pp = P(9, 0); Q = P(0, 6)
    # 직선 PB: x/9 + y/2 = 1, 직선 QA: x/3 + y/6 = 1 의 교점 R
    sol = np.linalg.solve(np.array([[1 / 9, 1 / 2], [1 / 3, 1 / 6]]), np.array([1.0, 1.0]))
    R = P(*sol)
    f = PFig((-2.3, 11.6), (-1.5, 8.1), w_hwp=13000, name='gmun26_q16')
    f.arrow_axes(-1.0, 10.2, -1.0, 7.1)
    d = unit(Pp - Q)
    f.line(Q - d * 1.0, Pp + d * 1.2)
    f.line(A, B)
    f.line(B, Pp)
    f.line(Q, A)
    f.text('$l$', Q - d * 1.0, -6, 5)
    f.point('Q', Q, -10, -4)
    f.point('B', B, -9, 2)
    f.point('A', A, 0, -11)
    f.point('P', Pp, 0, -11)
    f.point('R', R, 7, 6)
    f.ngd_on(Q + d * 0.5, Pp - d * 0.2, 0.55)
    return _save(f, 'gmun26_q16')


if __name__ == '__main__':
    print(make())
