# -*- coding: utf-8 -*-
"""명문고 2학년 2024 1학기중간 그림 1종 (Q18 sin 그래프). 평가원 스타일(PFig)로 재작성.
실행: python3 mmg24s_figs.py"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "png")

C = 15 * np.pi / 16


def func(x):
    return 4 * np.sin(-8 / 5 * (x - C)) + 2


def q18():
    f = PFig((-2.0, 7.3), (-4.3, 7.8), w_hwp=16500, name="mmg24s_q18")
    f.curve(func, -0.5, 15 * np.pi / 8 + 0.4, lw=LW_CURVE)
    f.line((-2.0, 0), (7.3, 0), lw=0.8 * LW_LINE)
    f.line((0, -3.6), (0, 7.8), lw=0.8 * LW_LINE)

    pk1 = (5 * np.pi / 8, 6.0)
    tr = (5 * np.pi / 4, -2.0)
    pk2 = (15 * np.pi / 8, 6.0)

    f.dashed((pk1[0], 0), pk1)
    f.dashed((tr[0], 0), tr)
    f.dashed((pk2[0], 0), pk2)
    f.dashed((-2.0, 6.0), (pk2[0], 6.0))
    f.dashed((-2.0, -2.0), (tr[0], -2.0))

    f.text('O', (0, 0), dx=-16, dy=-16, roman=True, fs=8)
    f.text(r'$\frac{5\pi}{8}$', (pk1[0], 0), dx=0, dy=-18, fs=8)
    f.text(r'$\frac{5\pi}{4}$', (tr[0], -2.0), dx=0, dy=-18, fs=8)
    f.text(r'$\frac{15\pi}{8}$', (pk2[0], 0), dx=0, dy=-18, fs=8)
    f.text('$6$', (0, 6.0), dx=-16, dy=9, fs=8, ha='right')
    f.text(r'$-2$', (0, -2.0), dx=-16, dy=-9, fs=8, ha='right')
    return f.save(f"{OUT}/mmg24s_q18.png")


if __name__ == '__main__':
    print(q18())
