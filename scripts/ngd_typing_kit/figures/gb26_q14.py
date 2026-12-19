# -*- coding: utf-8 -*-
"""광명북고 공수2 q14 그림: 삼각형 AOB, 내분점 P, 직선 CP.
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
    A, B, C, O = (-6, 6), (6, 4), (-6, 0), (0, 0)
    Pp = (3, 4.5)
    f = PFig((-10.0, 12.2), (-3.0, 9.2), w_hwp=14500, name="gb26_q14")
    f.arrow_axes(-8.4, 9.2, -2.2, 8.0, origin=False)

    for p, q in zip([A, O, B], [O, B, A]):
        f.line(p, q, lw=LW_LINE)
    f.line((-8.0, -1.0), (8.4, 7.2), lw=LW_LINE)  # 직선 CP

    f.text(r"$\mathrm{A}(-6,\ 6)$", A, dx=0, dy=12, ha="center")
    f.text(r"$\mathrm{B}(6,\ a)$", B, dx=4, dy=8, ha="left")
    f.text(r"$\mathrm{C}(-6,\ 0)$", C, dx=0, dy=-10, ha="left")
    f.text("O", O, dx=7, dy=-8, roman=True)
    f.text("P", Pp, dx=-3, dy=9, roman=True)
    f.ngd_on((3, 4.5), (8.4, 7.2), 0.62)
    return _save(f, "gb26_q14")


if __name__ == '__main__':
    print(make())
