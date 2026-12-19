# -*- coding: utf-8 -*-
"""광휘고 2학년 2024 1학기기말 그림 3종 (Q7 원에 내접하는 사각형, Q10 반원 위의 삼각형, Q15 평행사변형).
2026-12-04: 평가원 스타일(PFig)로 재작도. 도형은 좌표를 실측값에 맞추지 않는 개략도(원래 각/좌표 그대로 유지,
값은 알제브라적으로 계산되므로 작도는 참고용) — content.py의 sol과 대조해 그대로 유지. 실행: python3 ghh24f_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.patches as mpatches
from pyeongga_style import PFig, LW_AX, LW_LINE, LW_DASH

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q7():
    f = PFig((-1.6, 5.6), (-1.6, 5.6), w_hwp=13000, name="ghh24f_q7")
    O = (2.0, 2.0)
    R = 2.6
    angA, angB, angC, angD = 90, 195, 255, 335
    A = (O[0] + R * np.cos(np.radians(angA)), O[1] + R * np.sin(np.radians(angA)))
    B = (O[0] + R * np.cos(np.radians(angB)), O[1] + R * np.sin(np.radians(angB)))
    D = (O[0] + R * np.cos(np.radians(angD)), O[1] + R * np.sin(np.radians(angD)))
    C = (O[0] + R * np.cos(np.radians(angC)), O[1] + R * np.sin(np.radians(angC)))
    f.ax.add_patch(mpatches.Circle(O, R, fill=False, ec='k', lw=LW_AX))
    f.line(A, B)
    f.line(B, D)
    f.line(D, A)
    f.line(A, C)
    f.line(B, C)
    f.line(C, D)
    f.point('A', A, 0, 12)
    f.point('B', B, -13, 0)
    f.point('C', C, 0, -16)
    f.point('D', D, 13, 0)
    return _save(f, "ghh24f_q7")


def q10():
    f = PFig((-1.3, 7.3), (-1.3, 5.3), w_hwp=14000, name="ghh24f_q10")
    A = (0.0, 0.0)
    B = (6.0, 0.0)
    R = 3.0
    O = (3.0, 0.0)
    angP = 65
    P = (O[0] + R * np.cos(np.radians(angP)), O[1] + R * np.sin(np.radians(angP)))
    th = np.linspace(0, 180, 100)
    f.ax.plot(O[0] + R * np.cos(np.radians(th)), O[1] + R * np.sin(np.radians(th)), color='k', lw=LW_AX, zorder=1)
    f.line(A, B)
    f.line(A, P)
    f.line(B, P)
    thA = np.linspace(0, np.degrees(np.arctan2(P[1] - A[1], P[0] - A[0])), 30)
    f.ax.plot(A[0] + 0.7 * np.cos(np.radians(thA)), A[1] + 0.7 * np.sin(np.radians(thA)), color='k', lw=LW_DASH, zorder=1)
    angBP = np.degrees(np.arctan2(P[1] - B[1], P[0] - B[0]))
    thB = np.linspace(180, angBP, 30)
    f.ax.plot(B[0] + 0.7 * np.cos(np.radians(thB)), B[1] + 0.7 * np.sin(np.radians(thB)), color='k', lw=LW_DASH, zorder=1)
    f.point('P', P, 0, 12)
    f.point('A', A, -13, -5)
    f.point('B', B, 13, -5)
    f.text(r'$\alpha$', (1.1, 0.15), fs=8)
    f.text(r'$\beta$', (4.9, 0.15), fs=8)
    return _save(f, "ghh24f_q10")


def q15():
    f = PFig((-1.3, 8.0), (-1.6, 4.9), w_hwp=15000, name="ghh24f_q15")
    A = (0.0, 2.8)
    B = (3.5, 3.6)
    D = (1.1, 0.0)
    C = (B[0] + D[0] - A[0], B[1] + D[1] - A[1])
    O = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    f.line(A, B)
    f.line(B, C)
    f.line(C, D)
    f.line(D, A)
    f.line(A, C, lw=LW_DASH)
    f.line(B, D, lw=LW_DASH)
    f.point('A', A, -13, 4)
    f.point('B', B, 0, 12)
    f.point('C', C, 13, -2)
    f.point('D', D, -4, -16)
    f.text(r'$120\degree$', O, dx=-10, dy=14, fs=8, ha='right')
    return _save(f, "ghh24f_q15")


if __name__ == '__main__':
    print('q7', q7())
    print('q10', q10())
    print('q15', q15())
