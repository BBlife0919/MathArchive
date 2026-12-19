# -*- coding: utf-8 -*-
"""광명북고 미적분1 q07 그림: y=f(x)=x^2와 y=x의 교점 구간 [a,b] 구성.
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
    f = PFig((-1.3, 3.55), (-1.05, 2.9), w_hwp=13000, name="gbm26_q07")
    axes(f, -1.05, 2.65, -0.9, 2.65)
    f.line((-0.9, -0.9), (1.62, 1.62), lw=LW_LINE)
    curve(f, lambda x: x ** 2, -0.3, 1.5)
    a, b = 0.55, 1.4
    for x in (a, 1, b):
        f.dashed((x, 0), (x, x ** 2))
        f.dashed((0, x ** 2), (x, x ** 2))

    f.text("O", (0, 0), dx=7, dy=-9, roman=True)
    f.text("$a$", (a, 0), dy=-10)
    f.text("$1$", (1, 0), dx=1, dy=-10)
    f.text("$b$", (b, 0), dy=-10)
    f.text("$f(a)$", (0, a ** 2), dx=-4, dy=3, ha="right")
    f.text("$1$", (0, 1), dx=-7, dy=0)
    f.text("$f(b)$", (0, b ** 2), dx=-4, dy=0, ha="right")
    f.text(r"$y=f(x)$", (1.45, 2.5), ha="left")
    f.text(r"$y=x$", (1.72, 1.55), dx=3, ha="left")
    f.ngd_on((-0.9, -0.9), (-0.4, -0.4), 0.5)
    return _save(f, "gbm26_q07")


if __name__ == '__main__':
    print(make())
