# -*- coding: utf-8 -*-
"""명문고 mm26 Q01 그림: 구간별 정의된 y=f(x) (일부 구간 상수, 일부 포물선 조각, 불연속점 2개).
2026-12-17: 평가원 스타일(PFig)로 재작도(gbm26_common 의 PFig 기반 axes/curve 재사용, 구간 끝점 포함 여부는
open_point/closed_point 로 유지 — 일반 핵심점과 달리 이건 그래프 읽기 문제의 필수 표기).
실행: python3 mm26_q01.py"""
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
    f = PFig((-3.2, 3.5), (-0.95, 4.05), w_hwp=11800, name='mm26_q01')
    axes(f, -2.85, 2.95, -0.6, 3.6)
    f.line(P(-2, 1), P(-1, 2))
    f.line(P(-1, 1), P(1, 1))
    curve(f, lambda x: 3 * (x - 2) ** 2, 1.0, 2.0)
    f.dashed(P(-2, 0), P(-2, 1)); f.dashed(P(-1, 0), P(-1, 2)); f.dashed(P(0, 2), P(-1, 2))
    f.dashed(P(-2, 1), P(-1, 1)); f.dashed(P(0, 3), P(1, 3)); f.dashed(P(1, 0), P(1, 3))
    f.closed_point(P(-2, 1)); f.closed_point(P(-1, 2)); f.closed_point(P(1, 1)); f.closed_point(P(2, 0))
    f.open_point(P(-1, 1)); f.open_point(P(1, 3))
    f.text('O', P(0, 0), -7, -9, roman=True)
    f.text('$-2$', P(-2, 0), 0, -10); f.text('$-1$', P(-1, 0), -2, -10)
    f.text('1', P(1, 0), 0, -10); f.text('2', P(2, 0), 0, -10)
    f.text('1', P(0, 1), -10, 4); f.text('2', P(0, 2), -10, 0); f.text('3', P(0, 3), -7, 0)
    f.text('$y=f(x)$', P(1, 2.6), 6, 0, ha='left')
    f.ngd_on(P(-2, 1), P(-1, 2), 0.5)
    return _save(f, 'mm26_q01')


if __name__ == '__main__':
    print(make())
