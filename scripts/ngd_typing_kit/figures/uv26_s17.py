# -*- coding: utf-8 -*-
"""그림: s17 계단형 함수 y=f(t) 그래프(t=1,3에서 불연속).
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 열린원·닫힌점 전부 유지 — (1,1)/(3,1)은 실제 함숫값이라 생략 금지)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    f = PFig((-0.9, 5.6), (-0.8, 3.0), w_hwp=11500, name='uv26_s17')
    f.arrow_axes(-0.55, 5.0, -0.45, 2.75, xl=None, yl=None, origin=False)
    f.line((-0.4, 2), (1, 2)); f.line((3, 2), (4.6, 2))
    f.line((1, 0), (3, 0), lw=2.2)
    f.dashed((1, 0), (1, 2)); f.dashed((3, 0), (3, 2)); f.dashed((0, 1), (3, 1)); f.dashed((0, 2), (1, 2))
    f.open_point((1, 2)); f.open_point((1, 0)); f.open_point((3, 0)); f.open_point((3, 2))
    f.closed_point((1, 1)); f.closed_point((3, 1))
    f.text('$O$', (0, 0), -7, -9); f.text('$1$', (1, 0), 0, -11); f.text('$3$', (3, 0), 0, -11)
    f.text('$1$', (0, 1), -10, 0); f.text('$2$', (0, 2), -10, 2)
    f.text('$t$', (5.0, 0), 6, -7); f.text('$y$', (0, 2.75), -7, 2)
    f.text('$y=f(t)$', (3.2, 2.5), 0, 0, ha='left')
    f.ngd_on((3.35, 2), (4.45, 2), 0.5)
    return _save(f, 'uv26_s17')


if __name__ == '__main__':
    print(make())
