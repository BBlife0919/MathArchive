# -*- coding: utf-8 -*-
"""운산고 2026 2학기 중간 미적분Ⅰ — 3번(함수 f(x) 그래프, 좌/우극한).
평가원 스타일(pyeongga_style.PFig)로 작도(2026-12-03 포팅, 원본 figlib.Fig 버전에서 이관).
w_hwp/xlim/ylim은 기존 figlib.Fig 버전과 동일하게 유지."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def fin(f):
    path = os.path.join(OUT, f.name + '.png')
    info = f.save(path)
    with open(os.path.join(OUT, f.name + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(info, fh, ensure_ascii=False)
    return f.name, info['w_hwp'], info['h_hwp']


def make():
    f = PFig((-1.0, 5.35), (-0.85, 3.85), w_hwp=13000, name='uv26_q03')
    f.arrow_axes(-0.6, 4.55, -0.45, 3.6, origin=False)
    f.line((-0.5, 2), (0.45, 2))
    f.curve(lambda x: 2 - ((x - 0.45) / 0.55) ** 2, 0.45, 1.0)
    f.curve(lambda x: 3 * (1 - (3 - x) ** 2 / 4), 1.0, 3.0)
    f.line((3, 2), (4.1, 2))
    f.dashed((0, 3), (3, 3)); f.dashed((0, 2), (3, 2)); f.dashed((0, 1), (3, 1))
    f.dashed((1, 0), (1, 1)); f.dashed((3, 0), (3, 3))
    f.closed_point((1, 0)); f.closed_point((3, 1))
    f.open_point((1, 1)); f.open_point((3, 3)); f.open_point((3, 2))
    f.text('O', (0, 0), -7, -9, roman=True)
    f.text('1', (1, 0), 0, -10); f.text('3', (3, 0), 0, -10)
    f.text('3', (0, 3), -7, 0); f.text('2', (0, 2), -7, 4); f.text('1', (0, 1), -7, 0)
    f.text('$y=f(x)$', (3.15, 3.2), 0, 0, ha='left')
    f.ngd_on((3.3, 2), (4.0, 2), 0.5)
    return fin(f)


if __name__ == '__main__':
    print(make())
