# -*- coding: utf-8 -*-
"""명문고 1학년 2023 2학기기말 수학(하) 그림 3종 (Q3, Q5, Q12).
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 점 마커는 PFig 규칙상 생략하고 라벨만 유지).
실행: python3 mm23_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig, LW_CURVE, LW_AX

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q03():
    f = PFig((-0.9, 7.0), (-0.9, 8.5), w_hwp=15000, name='mm23_q03')
    f.line((0, -0.3), (0, 8.0), lw=LW_AX)
    f.line((-0.3, 0), (6.6, 0), lw=LW_AX)
    f.dashed((1, 0), (1, 8.0))
    f.dashed((-0.3, 2), (6.6, 2))
    xs = np.linspace(1.35, 6.6, 400)
    ys = 9 / (xs - 1) + 2
    keep = ys <= 8.3   # 점근선 근처로 치솟는 구간은 의도된 보기창(ylim<=8.5) 밖이라 잘라낸다(autofit 과대 캔버스 방지)
    f.ax.plot(xs[keep], ys[keep], color='k', lw=LW_CURVE)
    Px, Py = 4.0, 9 / (4.0 - 1) + 2
    f.line((1, Py), (Px, Py), lw=0.9)
    f.line((Px, 2), (Px, Py), lw=0.9)
    f.right_angle((1, Py), (1, Py - 0.3), (Px, Py))
    f.right_angle((Px, 2), (Px - 0.3, 2), (Px, Py))
    f.text('P', (Px, Py), dx=8, dy=6, fs=10, roman=True)
    f.text('R', (1, Py), dx=8, dy=-14, fs=10, roman=True)
    f.text('Q', (Px, 2), dx=13, dy=-2, fs=10, roman=True)
    f.text('O', (0, 0), dx=-9, dy=-9, fs=10, roman=True)
    f.text('1', (1, 0), dx=0, dy=-13, fs=9)
    f.text('2', (0, 2), dx=-9, dy=0, fs=9)
    f.text('x', (6.8, 0), dx=8, dy=0, fs=10)
    f.text('y', (0, 8.1), dx=0, dy=8, fs=10)
    f.text('$y=\\frac{9}{x-1}+2$', (4.6, 7.3), fs=9.5)
    f.text('$(x>1)$', (5.3, 5.3), fs=9)
    return _save(f, 'mm23_q03')


def q05():
    f = PFig((-0.9, 3.0), (-0.9, 4.0), w_hwp=11000, name='mm23_q05')
    f.line((0, -0.5), (0, 3.7), lw=LW_AX)
    f.line((-0.5, 0), (2.8, 0), lw=LW_AX)
    xs = np.linspace(0, 2, 150)
    ys = np.sqrt(4 - 2 * xs) + 1
    f.ax.plot(xs, ys, color='k', lw=LW_CURVE)
    f.dashed((0, 1), (2, 1))
    f.dashed((2, 0), (2, 1))
    f.text('3', (0, 3), dx=-9, dy=0, fs=10)
    f.text('1', (0, 1), dx=-9, dy=0, fs=10)
    f.text('2', (2, 0), dx=0, dy=-13, fs=10)
    f.text('O', (0, 0), dx=-9, dy=-9, fs=10, roman=True)
    f.text('x', (3.0, 0), dx=8, dy=0, fs=10)
    f.text('y', (0, 3.8), dx=0, dy=8, fs=10)
    return _save(f, 'mm23_q05')


def q12():
    f = PFig((-0.3, 7.3), (-0.3, 5.3), w_hwp=13000, name='mm23_q12')
    # A top-left, B top-mid, C top-right, E bottom-left, D bottom-right(wide)
    f.poly([(0, 2.6), (2.6, 2.6), (2.6, 5), (0, 5)], close=True)   # A
    f.poly([(2.6, 3.4), (4.6, 3.4), (4.6, 5), (2.6, 5)], close=True)  # B
    f.poly([(4.6, 3.4), (7, 3.4), (7, 5), (4.6, 5)], close=True)  # C
    f.poly([(0, 0), (2.6, 0), (2.6, 2.6), (0, 2.6)], close=True)  # E
    f.poly([(2.6, 0), (7, 0), (7, 3.4), (2.6, 3.4)], close=True)  # D
    f.text('$A$', (1.3, 3.8), fs=11)
    f.text('$B$', (3.6, 4.2), fs=11)
    f.text('$C$', (5.8, 4.2), fs=11)
    f.text('$E$', (1.3, 1.3), fs=11)
    f.text('$D$', (4.8, 1.7), fs=11)
    return _save(f, 'mm23_q12')


if __name__ == '__main__':
    print('q03', q03())
    print('q05', q05())
    print('q12', q12())
    print('done')
