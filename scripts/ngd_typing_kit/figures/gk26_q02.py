# -*- coding: utf-8 -*-
"""광문고 gk26 Q02 그림: 구간별 정의된 y=f(x) (0<=x<=1 포물선 조각 + 불연속점 2개).
2026-12-17: 평가원 스타일(PFig)로 재작도(gbm26_common 의 PFig 기반 axes/curve 재사용). 구간 끝점 포함 여부는
closed_point/open_point 유지(일반 교점·정점과 달리 조각함수 정의역 끝점 표시는 '점 없음' 규칙의 예외, gbm26_q04 전례 참고).
실행: python3 gk26_q02.py"""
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
    f = PFig((-3.3, 3.4), (-1.0, 4.0), w_hwp=11500, name='gk26_q02')
    axes(f, -2.6, 2.75, -0.6, 3.55)
    f.line(P(-2.4, 1.6), P(-1, 3.0))
    f.line(P(-1, 2), P(0, 2))
    curve(f, lambda x: 3 * (x - 1) ** 2, 0.0, 1.95)
    f.dashed(P(-1, 0), P(-1, 3)); f.dashed(P(1, 0), P(1, 3)); f.dashed(P(-1, 3), P(1, 3))
    f.closed_point(P(-1, 3)); f.closed_point(P(0, 2)); f.closed_point(P(1, 3))
    f.open_point(P(-1, 2)); f.open_point(P(0, 3)); f.open_point(P(1, 0))
    f.text('O', P(0, 0), 8, -9, roman=True)
    f.text('$-1$', P(-1, 0), 0, -10); f.text('1', P(1, 0), 1, -10)
    f.text('3', P(0, 3), -9, -3); f.text('2', P(0, 2), -8, -9)
    f.text('$y=f(x)$', P(3.3, 3.6), 0, 0, ha='right')
    f.ngd_on(P(-2.4, 1.6), P(-1.4, 2.6), 0.5)
    return _save(f, 'gk26_q02')


if __name__ == '__main__':
    print(make())
