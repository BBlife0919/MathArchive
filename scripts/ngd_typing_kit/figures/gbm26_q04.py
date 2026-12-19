# -*- coding: utf-8 -*-
"""광명북고 미적분1 q04 그림: 구간별 정의 함수(좌극한/우극한) 그래프.
2026-12-04: 평가원 스타일(PFig)로 재작도(batch 9).
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gbm26_common import axes, curve
from pyeongga_style import PFig, LW_LINE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    f = PFig((-3.0, 3.4), (-0.95, 3.8), w_hwp=13000, name="gbm26_q04")
    axes(f, -2.75, 3.0, -0.55, 3.3)
    curve(f, lambda x: 3 - 3 * (x + 1) ** 2, -2, -1)
    curve(f, lambda x: 0.7143 * (x - 0.35) ** 2 + 0.698, -1, 1)
    f.line((1, 2), (2, 0), lw=LW_LINE)
    f.dashed((0, 3), (-1, 3))
    f.dashed((-1, 2), (1, 2))
    f.dashed((-1, 1), (1, 1))
    f.dashed((-1, 0), (-1, 3))
    f.dashed((1, 0), (1, 2))
    f.closed_point((-1, 1))
    f.closed_point((1, 2))
    f.closed_point((-2, 0))
    f.closed_point((2, 0))
    f.open_point((-1, 3))
    f.open_point((-1, 2))
    f.open_point((1, 1))

    f.text("$-2$", (-2, 0), dy=-10)
    f.text("$-1$", (-1, 0), dx=-2, dy=-10)
    f.text("O", (0, 0), dx=-7, dy=-9, roman=True)
    f.text("$1$", (1, 0), dx=2, dy=-10)
    f.text("$2$", (2, 0), dy=-10)
    f.text("$3$", (0, 3), dx=7, dy=3)
    f.text("$2$", (0, 2), dx=7, dy=6)
    f.text("$1$", (0, 1), dx=7, dy=6)
    f.text(r"$y=f(x)$", (1.25, 2.4), ha="left")
    f.ngd_on((0.12, 0), (0.88, 0), 0.5)
    return _save(f, "gbm26_q04")


if __name__ == '__main__':
    print(make())
