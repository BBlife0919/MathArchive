# -*- coding: utf-8 -*-
"""소하고 shg24s Q16 해설용 그림: 두 로그곡선 y=log_a x, y=log_3a x 와 y=±1 교점 A,B,C,D.
a=1/sqrt(3) 예시(ㄷ 조건 성립 케이스)로 직사각형 모양을 보여줌.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 점 마커는 생략하고 라벨만 유지).
실행: python3 shg24s_q16_sol.py"""
import sys, os, json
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
    f = PFig((-1.0, 3.2), (-2.6, 2.6), w_hwp=20000, name='shg24s_q16_sol')
    a = 1 / np.sqrt(3)
    xs = np.linspace(0.15, 3.0, 200)
    ys1 = np.log(xs) / np.log(a)
    ys2 = np.log(xs) / np.log(3 * a)
    f.ax.plot(xs, ys1, color='k', lw=LW_CURVE, zorder=3)
    f.ax.plot(xs, ys2, color='k', lw=LW_CURVE, zorder=3)
    f.dashed((-0.8, 1), (3.0, 1))
    f.dashed((-0.8, -1), (3.0, -1))
    A = (a, 1); B = (3 * a, 1); C = (1 / a, -1); D = (1 / (3 * a), -1)
    f.line(A, D, lw=0.8)
    f.line(B, C, lw=0.8)
    f.arrow_axes(-0.9, 3.1, -2.0, 2.0, xl=None, yl=None, origin=False)
    f.text('$x$', (3.1, 0), dx=10, dy=-10, fs=10)
    f.text('$y$', (0.17, 1.95), fs=10)
    f.text('$O$', (0, 0), dx=-11, dy=-11, fs=10)
    f.text('$1$', (0, 1), dx=-12, dy=0, fs=9)
    f.text('$-1$', (0, -1), dx=-17, dy=0, fs=9)
    f.point('A', A, -12, 10)
    f.point('B', B, 14, -10)
    f.point('C', C, 14, -17)
    f.point('D', D, -14, -13)
    f.text('$y=\\log_a x$', (2.0, 0.55), fs=9.5, ha='left')
    f.text('$y=\\log_{3a} x$', (2.25, 1.15), fs=9.5, ha='left')
    return _save(f, 'shg24s_q16_sol')


if __name__ == '__main__':
    print(make())
    print('done')
