# -*- coding: utf-8 -*-
"""광문고 2025 1학기기말 수학1 그림(Q5 사각형, Q15 원, Q17 해설용 조각 tan 그래프). 실행: python3 gmg25f_figs.py
2026-12-04: 평가원 스타일(PFig)로 재작도. 좌표·도형은 원본과 동일 유지(명백한 오류 없음)."""
import sys, os, json, math
import numpy as np
from matplotlib.patches import Arc
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_DASH

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q05():
    f = PFig((-0.6, 5.0), (-0.6, 3.0), w_hwp=17000, name="gmg25f_q05")
    A = (1.1, 2.1)
    D = (3.2, 2.3)
    B = (0.0, 0.0)
    C = (4.3, 0.0)
    for p, q in [(A, D), (D, C), (C, B), (B, A)]:
        f.line(p, q)
    f.dashed(A, C)
    f.dashed(B, D)
    # 교점(근사)
    ix, iy = 1.75, 1.15
    f.ax.add_patch(Arc((ix, iy), 0.8, 0.8, theta1=20, theta2=140, lw=LW_DASH, ec="k", zorder=2))
    f.text(r'$120^{\circ}$', (ix, iy), dx=0, dy=-16)
    f.text('$7$', (1.4, 1.75), dx=-13, dy=6)
    f.text('$8$', (2.5, 1.7), dx=13, dy=6)
    f.text('A', A, dx=-10, dy=10, roman=True)
    f.text('D', D, dx=6, dy=10, roman=True)
    f.text('B', B, dx=-12, dy=-10, roman=True)
    f.text('C', C, dx=10, dy=-10, roman=True)
    return _save(f, "gmg25f_q05")


def q15():
    f = PFig((-1.3, 1.3), (-1.3, 1.3), w_hwp=16000, name="gmg25f_q15")
    R = 1.0
    # 호 중심각: AB=60, BC=135, CD=120, DA=45 (합 360), A를 90도(위쪽 기준 약간 좌측)부터 시계방향 배치
    angA = 100
    angB = angA - 60
    angC = angB - 135
    angD = angC - 120
    pts = {}
    for name, ang in [('A', angA), ('B', angB), ('C', angC), ('D', angD)]:
        r = math.radians(ang)
        pts[name] = (R * math.cos(r), R * math.sin(r))
    th = np.linspace(0, 2 * np.pi, 200)
    f.ax.plot(R * np.cos(th), R * np.sin(th), color='k', lw=1.1, zorder=1)
    f.text('O', (0, 0), dx=13, dy=11, roman=True)
    for p in ['A', 'B', 'C', 'D']:
        f.line((0, 0), pts[p])
    f.line(pts['A'], pts['D'])
    f.line(pts['C'], pts['D'])
    offs = {'A': (0, 14), 'B': (6, 10), 'C': (0, -14), 'D': (-16, 2)}
    for p in ['A', 'B', 'C', 'D']:
        dx, dy = offs[p]
        f.text(p, pts[p], dx=dx, dy=dy, roman=True)
    return _save(f, "gmg25f_q15")


def q17_sol():
    f = PFig((-1.8, 23.2), (-5.3, 5.9), w_hwp=24000, name="gmg25f_q17_sol")
    PI = math.pi
    cap = 4.0
    xcap = 10 / PI * math.atan(cap)  # tan 값이 cap이 되는 x 오프셋

    def seg_plot(x0, x1, fn, n=120):
        xs = np.linspace(x0, x1, n)
        f.ax.plot(xs, fn(xs), color='k', lw=1.2, zorder=3)

    seg_plot(0, xcap, lambda x: np.tan(PI * x / 10))
    seg_plot(10 - xcap, 10, lambda x: -np.tan(PI * x / 10))
    seg_plot(10, 10 + xcap, lambda x: -np.tan(PI * x / 10))
    seg_plot(20 - xcap, 20, lambda x: np.tan(PI * x / 10))

    for xa in [5, 15]:
        f.dashed((xa, -4.5), (xa, 4.5))
    f.arrow_axes(-1.2, 21.5, -4.8, 4.8, xl="$x$", yl="$y$", origin=False)
    f.text("O", (0, 0), dx=-11, dy=-11, roman=True)
    for xt in [5, 10, 15, 20]:
        f.line((xt, -0.08), (xt, 0.08))
        dx_ = -11 if xt in (5, 15) else 0
        f.text(f'${xt}$', (xt, 0), dx=dx_, dy=-13, fs=9)
    return _save(f, "gmg25f_q17_sol")


if __name__ == '__main__':
    print('q05', q05())
    print('q15', q15())
    print('q17_sol', q17_sol())
    print('done')
