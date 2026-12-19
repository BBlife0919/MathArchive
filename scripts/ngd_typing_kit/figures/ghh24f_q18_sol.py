# -*- coding: utf-8 -*-
"""ghh24f Q18 해설용 그림: y=3tan((x-pi)/6), 0<=x<=15pi, 점근선 x=4pi,10pi,
직선 y=sqrt(3)과 세 교점(2pi,8pi,14pi), 점 P(9pi,3sqrt3).
x축은 pi 단위로 압축 표시(실제 x/pi 값을 데이터좌표로 사용).
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 교점·점 P 의 점 마커는 PFig 규칙상 생략).
실행: python3 ghh24f_q18_sol.py"""
import os, json, math
import numpy as np
from pyeongga_style import PFig, LW_CURVE, LW_AX, ARROW_L, ARROW_W
from matplotlib.patches import Polygon

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def _arrow(f, p, q):
    p, q = np.array(p, float), np.array(q, float)
    d = q - p; d /= np.hypot(*d)
    n = np.array([-d[1], d[0]])
    L = ARROW_L / f.pt_per_unit; W = ARROW_W / f.pt_per_unit
    tip = q; base = tip - d * L
    back = tip - d * L * 0.78
    f.ax.plot([p[0], q[0]], [p[1], q[1]], color='k', lw=LW_AX, solid_capstyle='butt', zorder=2)
    f.ax.add_patch(Polygon([tip, base + n * W / 2, back, base - n * W / 2], closed=True,
                           fc='k', ec='k', lw=0.2, zorder=3))


def make():
    f = PFig((-1.9, 16.4), (-7.0, 7.6), w_hwp=24000, name='ghh24f_q18_sol')
    PI = math.pi
    cap = 3.6
    xcap = (6 / PI * math.atan(cap)) / PI   # pi 단위

    def seg(x0, x1):
        xs = np.linspace(x0, x1, 150)
        ys = 3 * np.tan((xs * PI - PI) / 6)
        f.ax.plot(xs, ys, color='k', lw=LW_CURVE, zorder=3)

    seg(0, 4 - xcap)
    seg(4 + xcap, 10 - xcap)
    seg(10 + xcap, 15)
    for xa in [4, 10]:
        f.dashed((xa, -6.4), (xa, 6.4))
    f.dashed((-0.8, math.sqrt(3)), (15.9, math.sqrt(3)))
    _arrow(f, (-0.8, 0), (16.1, 0))
    _arrow(f, (0, -6.7), (0, 7.3))
    f.text('$x$', (15.9, -0.6), fs=10)
    f.text('$y$', (0.45, 7.0), fs=10)
    f.text('O', (0, 0), dx=-11, dy=-11, fs=10, roman=True)
    f.text(r'$\sqrt{3}$', (0, math.sqrt(3)), dx=-18, dy=0, fs=9)
    f.text(r'$2\pi$', (2, 0), dx=0, dy=-14, fs=9)
    f.text(r'$4\pi$', (4, 0), dx=-4, dy=14, fs=9)
    f.text(r'$8\pi$', (8, 0), dx=0, dy=-14, fs=9)
    f.text(r'$9\pi$', (9, 0), dx=0, dy=14, fs=9)
    f.text(r'$10\pi$', (10, 0), dx=6, dy=14, fs=9)
    f.text(r'$14\pi$', (14, 0), dx=0, dy=-14, fs=9)
    f.text(r'$\mathrm{P}(9\pi,\,3\sqrt{3})$', (9.15, 3 * math.sqrt(3) - 0.15), fs=9, ha='left', va='top')
    return _save(f, 'ghh24f_q18_sol')


if __name__ == '__main__':
    print(make())
    print('done')
