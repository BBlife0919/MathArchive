# -*- coding: utf-8 -*-
"""명문고 mm26 Q17 그림: 꺾은선+포물선 조각 y=f(x), 끝점 2개 닫힘·1개 닫힘·1개 열림.
2026-12-17: 평가원 스타일(PFig)로 재작도(gbm26_common 의 PFig 기반 axes/curve 재사용, 구간 끝점 포함 여부는
open_point/closed_point 로 유지).
실행: python3 mm26_q17.py"""
import os, json
import numpy as np
from gbm26_common import axes, curve

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def P(x, y):
    return np.array([x, y], float)


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    from pyeongga_style import PFig
    f = PFig((-0.9, 6.6), (-0.75, 3.85), w_hwp=14400, name='mm26_q17')
    axes(f, -0.6, 5.95, -0.55, 3.6)
    f.line(P(0, 0), P(1, 1)); f.line(P(1, 1), P(2, 1)); f.line(P(4, 1), P(5, 0))
    curve(f, lambda x: 2 - (x - 3) ** 2, 2.0, 4.0)
    for x in (1, 2, 4):
        f.dashed(P(x, 0), P(x, 1))
    f.dashed(P(3, 0), P(3, 3)); f.dashed(P(0, 1), P(4, 1)); f.dashed(P(0, 2), P(3, 2)); f.dashed(P(0, 3), P(3, 3))
    f.closed_point(P(0, 0)); f.closed_point(P(5, 0)); f.closed_point(P(3, 3)); f.open_point(P(3, 2))
    f.text('O', P(0, 0), -7, -9, roman=True)
    for x in range(1, 6):
        f.text(str(x), P(x, 0), 0, -10)
    for y in (1, 2, 3):
        f.text(str(y), P(0, y), -8, 0)
    f.ngd_on(P(4, 1), P(5, 0), 0.5)
    return _save(f, 'mm26_q17')


if __name__ == '__main__':
    print(make())
