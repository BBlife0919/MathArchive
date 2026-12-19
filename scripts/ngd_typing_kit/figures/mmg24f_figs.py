# -*- coding: utf-8 -*-
"""명문고 2학년 2024 1학기기말 그림 3종. 평가원 스타일(PFig)로 재작성. 실행: python3 mmg24f_figs.py"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE
from matplotlib.patches import Circle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "png")


def q5():
    f = PFig((-1.6, 7.3), (-1.6, 6.3), w_hwp=15000, name="mmg24f_q5")
    O = (2.8, 2.6)
    R = 3.0
    angA, angB, angC = 110, 215, 335
    A = (O[0] + R * np.cos(np.radians(angA)), O[1] + R * np.sin(np.radians(angA)))
    B = (O[0] + R * np.cos(np.radians(angB)), O[1] + R * np.sin(np.radians(angB)))
    C = (O[0] + R * np.cos(np.radians(angC)), O[1] + R * np.sin(np.radians(angC)))
    f.ax.add_patch(Circle(O, R, fill=False, ec='k', lw=0.9, zorder=2))
    f.line(A, B)
    f.line(A, C)
    f.text('A', A, dx=-12, dy=8, roman=True, fs=9, ha='right')
    f.text('B', B, dx=-12, dy=-6, roman=True, fs=9, ha='right')
    f.text('C', C, dx=16, dy=0, roman=True, fs=9)
    f.text('O', O, dx=0, dy=12, roman=True, fs=8)
    return f.save(f"{OUT}/mmg24f_q5.png")


def q15():
    f = PFig((-1.3, 7.0), (-1.3, 5.3), w_hwp=14000, name="mmg24f_q15")
    B = (0.0, 0.0)
    C = (6.0, 0.0)
    A = (1.5, 3.2)
    D = (A[0] + 0.62 * (B[0] - A[0]), A[1] + 0.62 * (B[1] - A[1]))
    E = (A[0] + 0.62 * (C[0] - A[0]), A[1] + 0.62 * (C[1] - A[1]))
    f.line(A, B)
    f.line(A, C)
    f.line(B, C)
    f.line(D, E, lw=1.2 * LW_LINE)
    f.text('A', A, dx=0, dy=12, roman=True, fs=9)
    f.text('B', B, dx=-13, dy=-6, roman=True, fs=9)
    f.text('C', C, dx=13, dy=-6, roman=True, fs=9)
    f.text('D', D, dx=-14, dy=0, roman=True, fs=8, ha='right')
    f.text('E', E, dx=14, dy=0, roman=True, fs=8)
    f.text('$60\\degree$', A, dx=0, dy=-18, fs=7.5)
    f.text('3', ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2), dx=-12, dy=2, fs=9, ha='right')
    f.text('4', ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2), dx=12, dy=2, fs=9)
    return f.save(f"{OUT}/mmg24f_q15.png")


def q18():
    f = PFig((-1.3, 8.3), (-1.3, 5.3), w_hwp=15000, name="mmg24f_q18")
    B = (0.0, 0.0)
    C = (6.5, 0.0)
    A = (1.3, 3.3)
    D = (2.6, 0.0)
    f.line(B, A)
    f.line(A, C)
    f.line(B, C)
    f.line(A, D, lw=0.9 * LW_LINE)
    f.text('A', A, dx=0, dy=12, roman=True, fs=9)
    f.text('B', B, dx=-13, dy=-6, roman=True, fs=9)
    f.text('C', C, dx=13, dy=-6, roman=True, fs=9)
    f.text('D', D, dx=0, dy=-16, roman=True, fs=8)
    f.text('4', ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2), dx=-12, dy=2, fs=9, ha='right')
    f.text('6', ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2), dx=12, dy=2, fs=9)
    f.text('$a$', ((D[0] + C[0]) / 2, 0), dx=0, dy=-16, fs=9)
    return f.save(f"{OUT}/mmg24f_q18.png")


if __name__ == '__main__':
    print(q5())
    print(q15())
    print(q18())
