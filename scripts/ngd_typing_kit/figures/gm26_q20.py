# -*- coding: utf-8 -*-
"""광명고 공수2 q20 그림: 마름모 ABCD와 대각선 연장, 점 P.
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
    A, B, Cc, D, Pp = (-3, 0), (0, -4), (3, 0), (0, 4), (5, 4)
    f = PFig((-4.4, 8.0), (-5.2, 6.0), w_hwp=14500, name="gm26_q20")
    f.arrow_axes(-4.2, 6.2, -5.0, 5.4, origin=False)
    f.text("O", (0, 0), dx=-8, dy=-8, roman=True)

    for p, q in zip([A, B, Cc, D], [B, Cc, D, A]):
        f.line(p, q, lw=LW_LINE)
    f.dashed(D, Pp)
    f.dashed((5, 0), Pp)
    for pt, lab, dx, dy, ha in [(A, 'A', -8, 10, 'right'), (B, 'B', 10, -6, 'left'),
                                (Cc, 'C', 8, 9, 'left'), (D, 'D', 8, 10, 'left'), (Pp, 'P', 12, 6, 'left')]:
        f.text(lab, pt, dx=dx, dy=dy, ha=ha, roman=True)

    f.text("$-3$", (-3, 0), dx=0, dy=-12, va="top")
    f.text("$-4$", (0, -4), dx=-8, ha="right")
    f.text("$3$", (3, 0), dy=-8, va="top")
    f.text("$4$", (0, 4), dx=-14, ha="right")
    f.text("$5$", (5, 0), dy=-8, va="top")
    f.ngd_on(A, D, 0.45)
    return _save(f, "gm26_q20")


if __name__ == '__main__':
    print(make())
