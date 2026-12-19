# -*- coding: utf-8 -*-
"""진성고 jsg26f Q5, Q7, Q8 본문 그림.
2026-12-04: 평가원 스타일(PFig)로 재작도. jsg26f_content.py와 대조해 기하·라벨 전부 원본과 동일(수정 없음).
실행: python3 jsg26f_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from matplotlib.patches import Circle
from pyeongga_style import PFig, LW_LINE, LW_DASH

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q05():
    f = PFig((-1.5, 1.5), (-1.6, 1.4), w_hwp=15000, name='jsg26f_q05')
    th_D, th_C, th_A, th_B = 150, 70, -140, -30
    D = (np.cos(np.radians(th_D)), np.sin(np.radians(th_D)))
    C = (np.cos(np.radians(th_C)), np.sin(np.radians(th_C)))
    A = (np.cos(np.radians(th_A)), np.sin(np.radians(th_A)))
    B = (np.cos(np.radians(th_B)), np.sin(np.radians(th_B)))
    f.ax.add_patch(Circle((0, 0), 1.0, fill=False, ec='k', lw=LW_LINE))
    f.line(A, B, lw=LW_LINE * 0.85)
    f.line(B, C, lw=LW_LINE * 0.85)
    f.line(A, C, lw=LW_LINE * 0.85)
    f.line(A, D, lw=LW_LINE * 0.85)
    f.dashed(D, C)
    f.text('A', A, dx=-12, dy=-6, fs=10, roman=True)
    f.text('B', B, dx=12, dy=-8, fs=10, roman=True)
    f.text('C', C, dx=12, dy=8, fs=10, roman=True)
    f.text('D', D, dx=-14, dy=4, fs=10, roman=True)
    f.text('$3$', ((A[0] + D[0]) / 2, (A[1] + D[1]) / 2), dx=-10, dy=2, fs=8.5)
    f.text('$6$', ((D[0] + C[0]) / 2, (D[1] + C[1]) / 2), dx=0, dy=12, fs=8.5)
    return _save(f, 'jsg26f_q05')


def q07():
    f = PFig((-2.8, 2.8), (-1.0, 6.3), w_hwp=15000, name='jsg26f_q07')
    cy = 0.0
    rx, ry = 2.0, 0.55
    h = 5.2
    O = (0, h)
    A = (-rx, cy)
    B = (rx, cy)
    Ap = (O[0] + 0.5 * (A[0] - O[0]), O[1] + 0.5 * (A[1] - O[1]))
    th_back = np.linspace(0, 180, 100)
    th_front = np.linspace(180, 360, 100)
    f.ax.plot(rx * np.cos(np.radians(th_back)), cy + ry * np.sin(np.radians(th_back)),
              color='k', lw=LW_DASH, ls=(0, (2.5, 2.2)), zorder=2)
    f.ax.plot(rx * np.cos(np.radians(th_front)), cy + ry * np.sin(np.radians(th_front)),
              color='k', lw=LW_LINE * 0.9, zorder=2)
    f.dashed(O, A)
    f.line(O, B, lw=LW_LINE)
    f.text('O', O, dx=0, dy=14, fs=10, roman=True)
    f.text('A', A, dx=-12, dy=-8, fs=10, roman=True)
    f.text('B', B, dx=12, dy=-8, fs=10, roman=True)
    f.text("A'", Ap, dx=-22, dy=-4, fs=9, roman=True)
    f.text('$6$', ((O[0] + A[0]) / 2, (O[1] + A[1]) / 2), dx=18, dy=6, fs=9)
    f.text('$2$', (-rx / 2, cy), dx=0, dy=-14, fs=8.5)
    return _save(f, 'jsg26f_q07')


def q08():
    f = PFig((-1.2, 7.6), (-1.2, 3.4), w_hwp=17000, name='jsg26f_q08')
    B = (0, 0)
    A = (1.3077, 2.2822)
    C = (6.0, 0)
    P = (2.2222, 0.6565)
    Qpt = (20 / 9 * (1.3077) / 3, 20 / 9 * (2.2822) / 3)
    f.line(B, C, lw=LW_LINE)
    f.line(B, A, lw=LW_LINE)
    f.line(A, C, lw=LW_LINE)
    f.line(B, P, lw=LW_LINE * 0.8)
    r1c = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    r1 = ((A[0] - B[0]) ** 2 + (A[1] - B[1]) ** 2) ** 0.5 / 2
    r2c = ((P[0] + B[0]) / 2, (P[1] + B[1]) / 2)
    r2 = ((P[0] - B[0]) ** 2 + (P[1] - B[1]) ** 2) ** 0.5 / 2
    f.ax.add_patch(Circle(r1c, r1, fill=False, ec='k', lw=LW_LINE * 0.8))
    f.ax.add_patch(Circle(r2c, r2, fill=False, ec='k', lw=LW_LINE * 0.8))
    f.text('A', A, dx=-4, dy=14, fs=10, roman=True)
    f.text('B', B, dx=-4, dy=-14, fs=10, roman=True)
    f.text('C', C, dx=14, dy=-10, fs=10, roman=True)
    f.text('P', P, dx=14, dy=8, fs=10, roman=True)
    f.text('Q', Qpt, dx=-14, dy=8, fs=10, roman=True)
    return _save(f, 'jsg26f_q08')


if __name__ == '__main__':
    print('q05', q05())
    print('q07', q07())
    print('q08', q08())
    print('done')
