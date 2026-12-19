# -*- coding: utf-8 -*-
"""진성고 2023 2학기중간(1회고사) 그림: Q13(삼각형OCA), Q23(원+접선l,m+B,C).
2026-12-04: 평가원 스타일(PFig)로 재작도. 좌표/함수식/정답은 content.py의 sol과 대조해 그대로 유지
(q13: O(0,0),A(0,7),B(-7,0),C(7,0), 삼각형BOA 색칠+삼각형OAC 윤곽 — sol과 일치 확인.
q23: 원 반지름2, 접선 l 기울기-1/sqrt3, 수직선 m 기울기sqrt3, B(1,sqrt3),C(-1,-sqrt3) — sol과 일치 확인).
실행: python3 jsm23m_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.patches as mpatches
from pyeongga_style import PFig, LW_AX, LW_LINE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q13():
    f = PFig((-9.6, 9.6), (-3.2, 10.6), w_hwp=11000, name="jsm23m_q13")
    O, A, B, C = (0, 0), (0, 7), (-7, 0), (7, 0)
    f.arrow_axes(-9.0, 9.0, -2.4, 10.2, origin=False)
    f.ax.add_patch(mpatches.Polygon([B, O, A], closed=True, fc='#D9D9D9', ec='none', zorder=1))
    f.line(B, O); f.line(O, A); f.line(A, B)
    f.line(O, A); f.line(A, C); f.line(C, O)
    f.point('A', A, 0, 9)
    f.point('B', B, -3, -5)
    f.point('O', O, 3, -5)
    f.point('C', C, 3, -5)
    return _save(f, "jsm23m_q13")


def q23():
    f = PFig((-3.6, 5.8), (-3.6, 4.6), w_hwp=11500, name="jsm23m_q23")
    f.ax.add_patch(mpatches.Circle((0, 0), 2, fill=False, ec='k', lw=LW_AX))
    m_l = -1 / (3 ** 0.5)
    f.curve(lambda x: m_l * (x - 4), -2.3, 5.5, lw=LW_LINE)
    m_m = 3 ** 0.5
    f.curve(lambda x: m_m * x, -1.8, 1.8, lw=LW_LINE)
    f.arrow_axes(-3.4, 5.6, -3.4, 4.0, origin=False)
    f.text('$l$', (-2.3, m_l * (-2.3 - 4)), dx=-10, dy=4, fs=10)
    f.text('$m$', (1.8, m_m * 1.8), dx=6, dy=6, fs=10)
    f.text('A', (4, 0), dx=10, dy=10, fs=9, roman=True)
    f.text('B', (1, 3 ** 0.5), dx=10, dy=6, fs=9, roman=True)
    f.text('C', (-1, -(3 ** 0.5)), dx=-14, dy=0, fs=9, roman=True)
    f.text('O', (0, 0), dx=-12, dy=-12, fs=9, roman=True)
    return _save(f, "jsm23m_q23")


if __name__ == '__main__':
    print('q13', q13())
    print('q23', q23())
