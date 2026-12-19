# -*- coding: utf-8 -*-
"""광휘고 gh26f Q14, Q18 본문 그림.
2026-12-04: 평가원 스타일(PFig)로 재작도. 좌표·도형은 원본과 동일 유지(명백한 오류 없음).
실행: python3 gh26f_figs.py"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q14():
    f = PFig((-1.0, 9.6), (-1.3, 5.8), w_hwp=16000, name="gh26f_q14")
    B = (0.0, 0.0)
    C = (8.3, 0.0)
    D = (3.1, 0.0)
    A = (3.1, 4.3)
    f.line(B, C, lw=0.95)
    f.line(A, B, lw=0.85)
    f.line(A, D, lw=0.75)
    f.line(A, C, lw=0.85)
    f.text('A', A, dx=0, dy=14, fs=10, roman=True)
    f.text('B', B, dx=-11, dy=-6, fs=10, roman=True)
    f.text('C', C, dx=11, dy=-6, fs=10, roman=True)
    f.text('D', D, dx=0, dy=-14, fs=10, roman=True)
    return _save(f, "gh26f_q14")


def q18():
    f = PFig((-1.3, 1.3), (-0.3, 1.5), w_hwp=18000, name="gh26f_q18")
    th = np.linspace(0, np.pi, 200)
    f.ax.plot(np.cos(th), np.sin(th), color='k', lw=1.07, zorder=3)
    f.line((-1, 0), (1, 0), lw=0.85)
    A = (-1, 0)
    B = (1, 0)
    C = (0, 0)
    thD = np.radians(141)
    thE = np.radians(58)
    D = (np.cos(thD), np.sin(thD))
    E = (np.cos(thE), np.sin(thE))
    f.line(A, D, lw=0.7)
    f.line(A, E, lw=0.7)
    f.line(D, B, lw=0.7)
    f.line(E, B, lw=0.7)
    f.line(C, D, lw=0.56)
    f.line(C, E, lw=0.56)
    f.line(D, E, lw=0.7)
    f.text('A', A, dx=-10, dy=-8, fs=10, roman=True)
    f.text('B', B, dx=10, dy=-8, fs=10, roman=True)
    f.text('C', C, dx=0, dy=-14, fs=10, roman=True)
    f.text('D', D, dx=-10, dy=8, fs=10, roman=True)
    f.text('E', E, dx=10, dy=8, fs=10, roman=True)
    return _save(f, "gh26f_q18")


if __name__ == '__main__':
    print('q14', q14())
    print('q18', q18())
    print('done')
