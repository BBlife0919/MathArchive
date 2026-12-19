# -*- coding: utf-8 -*-
"""소하고 공수2 그림: q21 원 C, 접선, 직선 l과 y=3/4 x.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 점 마커는 생략하고 라벨만 유지)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import math
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    O = (0, 0)
    A = (6.4, 4.8); r = 4.0
    d = np.array([-0.6, 0.8])
    P1, P2 = np.array([3.2, 2.4]), np.array([9.6, 7.2])
    s = math.sqrt(7500)
    m1, m2 = (96 - s) / 78, (96 + s) / 78

    def onl(c):   # n·X=c 와 y=m1 x 의 교점
        x = c / (0.8 + 0.6 * m1); return (x, m1 * x)
    Q1, Q2 = onl(4), onl(12)
    f = PFig((-1.8, 18.2), (-2.5, 11.2), w_hwp=15000, name='sh26_q21')
    f.arrow_axes(-1.2, 16.4, -1.2, 10.5, origin=False)
    f.circle(A, r)
    f.line(O, (13.2, 9.9))                              # y = 3/4 x
    f.line(O, (15.0, 15.0 * m1))                        # l
    f.line(tuple(P1 + 5 * d), tuple(P1 - 3 * d))        # P1 접선
    f.line(tuple(P2 + 3 * d), tuple(P2 - 9 * d))        # P2 접선
    f.line(A, Q1, lw=0.8); f.line(A, Q2, lw=0.8)
    f.point('O', O, -7, -8)
    f.point('A', A, -7, 6)
    f.text('$\\mathrm{P}_{1}$', (1.3, 2.5), 0, 0)
    f.text('$\\mathrm{P}_{2}$', (9.7, 9.2), 0, 0)
    f.text('$\\mathrm{Q}_{1}$', (Q1[0], -1.35), 0, 0)
    f.text('$\\mathrm{Q}_{2}$', (14.1, 3.1), 0, 0)
    f.text('$C$', (2.9, 8.4), 0, 0)
    f.text('$l$', (15.0, 15.0 * m1), 9, 8)
    f.text('$y=\\frac{3}{4}x$', (13.2, 9.9), 4, 2, ha='left')
    f.ngd_on(O, (15.0, 15.0 * m1), 0.64)
    return _save(f, 'sh26_q21')


if __name__ == '__main__':
    print(make())
