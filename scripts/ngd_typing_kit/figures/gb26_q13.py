# -*- coding: utf-8 -*-
"""광명북고 공수2 q13 그림: 마름모 ABCD + 점 E, 반사 최단경로 P,Q.
2026-12-04: 평가원 스타일(PFig)로 재작도(batch 9).
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    A, B, C, D = (6, 4), (7, 3), (6, 2), (5, 3)
    E = (1, 0)
    Pp = (5.4, 3.4)
    Qq = (1.8, 1.8)
    f = PFig((-1.4, 9.7), (-1.2, 6.1), w_hwp=13500, name="gb26_q13")
    f.arrow_axes(-0.9, 8.3, -0.8, 5.4, origin=False)
    f.text("O", (0, 0), dx=-9, dy=-10, roman=True)
    f.text("E", E, dx=3, dy=-8, roman=True)

    f.line((-0.25, -0.25), (5.5, 5.5), lw=LW_LINE)  # y = x
    for p, q in zip([A, B, C, D], [B, C, D, A]):
        f.line(p, q, lw=LW_LINE)
    f.line(E, Qq, lw=LW_LINE)
    f.line(Qq, Pp, lw=LW_LINE)

    f.text("A", A, dx=0, dy=9, roman=True)
    f.text("B", B, dx=9, dy=0, roman=True)
    f.text("C", C, dx=0, dy=-9, roman=True)
    f.text("D", D, dx=-6, dy=-11, roman=True)
    f.text("P", Pp, dx=-3, dy=9, roman=True)
    f.text("Q", Qq, dx=-9, dy=3, roman=True)
    f.ngd_on((-0.25, -0.25), (5.5, 5.5), 0.2)
    return _save(f, "gb26_q13")


if __name__ == '__main__':
    print(make())
