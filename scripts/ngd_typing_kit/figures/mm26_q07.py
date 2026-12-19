# -*- coding: utf-8 -*-
"""명문고 mm26 Q07 그림: 구간별 정의된 y=f(x), 불연속점 5개(지그재그 꺾은선+평행 조각).
2026-12-17: 평가원 스타일(PFig)로 재작도(gbm26_common 의 PFig 기반 axes/curve 재사용, 구간 끝점 포함 여부는
open_point/closed_point 로 유지 — 일반 핵심점과 달리 이건 그래프 읽기 문제의 필수 표기).
실행: python3 mm26_q07.py"""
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
    f = PFig((-3.4, 4.7), (-1.75, 2.85), w_hwp=14000, name='mm26_q07')
    axes(f, -3.0, 4.0, -1.5, 2.55)
    f.line(P(-2.9, 1), P(-2, 1)); f.line(P(3, 1), P(3.9, 1))
    f.line(P(-2, 2), P(-1, 0)); f.line(P(-1, 0), P(0, 1)); f.line(P(0, 1), P(2, -1)); f.line(P(2, 0), P(3, 2))
    f.dashed(P(-2, 0), P(-2, 2)); f.dashed(P(-2, 2), P(3, 2)); f.dashed(P(-2, 1), P(3, 1))
    f.dashed(P(-1, 0), P(-1, 1)); f.dashed(P(3, 0), P(3, 2)); f.dashed(P(2, -1), P(2, 0)); f.dashed(P(0, -1), P(2, -1))
    for p in [(-2, 2), (-1, 1), (0, 2), (2, 0), (3, 1)]:
        f.closed_point(P(*p))
    for p in [(-2, 1), (-1, 0), (0, 1), (2, -1), (3, 2)]:
        f.open_point(P(*p))
    f.text('O', P(0, 0), -7, -9, roman=True)
    f.text('$-2$', P(-2, 0), 0, -10); f.text('$-1$', P(-1, 0), -3, -10)
    f.text('1', P(1, 0), 0, -10); f.text('3', P(3, 0), 0, -10)
    f.text('2', P(2, 0), -3, 9)
    f.text('2', P(0, 2), 8, 7); f.text('1', P(0, 1), 8, 7); f.text('$-1$', P(0, -1), -10, -8)
    f.text('$y=f(x)$', P(3, 2), 0, 11, ha='center')
    f.ngd_on(P(0, 1), P(2, -1), 0.3)
    return _save(f, 'mm26_q07')


if __name__ == '__main__':
    print(make())
