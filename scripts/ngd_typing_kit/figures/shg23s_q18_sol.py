# -*- coding: utf-8 -*-
"""shg23s Q18 해설용 그림: y=6sin((x-pi)/4), 0<=x<=11pi, 직선 y=3sqrt3과 세 교점
(7/3pi, 11/3pi, 31/3pi), 점 P는 곡선의 최솟값(y=-6)에서. x축은 pi단위로 압축 표시.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 점 마커는 생략하고 안내선+라벨만 유지).
실행: python3 shg23s_q18_sol.py"""
import sys, os, json
import math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    f = PFig((-1.0, 12.0), (-7.6, 7.2), w_hwp=22000, name='shg23s_q18_sol')
    PI = math.pi
    s3 = math.sqrt(3)
    xs = np.linspace(0, 11, 400)
    ys = 6 * np.sin((xs * PI - PI) / 4)
    f.ax.plot(xs, ys, color='k', lw=LW_CURVE, zorder=3)
    f.dashed((-0.8, 3 * s3), (11.6, 3 * s3))
    xmin = 7  # theta=(x-pi)/4=3pi/2 에서 sin최소(-1) -> x=7pi (압축단위=7)
    f.arrow_axes(-0.8, 11.8, -7.3, 6.9, xl=None, yl=None, origin=False)
    f.text('$x$', (11.6, -0.6), fs=10)
    f.text('$y$', (0.4, 6.6), fs=10)
    f.text('$O$', (0, 0), dx=-11, dy=-11, fs=10)
    f.text(r'$3\sqrt{3}$', (-0.8, 3 * s3), dx=-4, dy=14, fs=9, ha='left')
    f.text(r'$\frac{7}{3}\pi$', (7 / 3, 0), dx=-2, dy=-16, fs=9)
    f.text(r'$\frac{11}{3}\pi$', (11 / 3, 0), dx=0, dy=14, fs=9)
    f.text(r'$\frac{31}{3}\pi$', (31 / 3, 0), dx=0, dy=-16, fs=9)
    f.text(r'$\mathrm{P}$', (xmin, -6), dx=0, dy=-16, fs=10)
    f.text('$y=6\\sin\\left(\\frac{x-\\pi}{4}\\right)$', (7.9, 4.2), fs=9.5, ha='left')
    return _save(f, 'shg23s_q18_sol')


if __name__ == '__main__':
    print(make())
    print('done')
