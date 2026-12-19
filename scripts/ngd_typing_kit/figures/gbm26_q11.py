# -*- coding: utf-8 -*-
"""광명북고 미적분1 q11 그림: y=f'(x)=x^2+x-2 그래프.
2026-12-04: 평가원 스타일(PFig)로 재작도(batch 9).
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gbm26_common import axes, curve
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    f = PFig((-3.4, 3.7), (-2.85, 3.0), w_hwp=12500, name="gbm26_q11")
    axes(f, -3.1, 2.65, -2.6, 2.5)
    curve(f, lambda x: x ** 2 + x - 2, -2.55, 1.55)

    f.text("O", (0, 0), dx=-8, dy=-9, roman=True)
    f.text("$-2$", (-2, 0), dx=-9, dy=-9)
    f.text("$1$", (1, 0), dx=6, dy=-9)
    f.text(r"$y=f'(x)$", (0.25, 2.62), ha="left")
    f.ngd_on((1.2, 0), (2.0, 0), 0.5)
    return _save(f, "gbm26_q11")


if __name__ == '__main__':
    print(make())
