# -*- coding: utf-8 -*-
"""mm22f Q19 해설용 그림: y=3cos(theta) 한 주기(theta=pi/2^n * x, 0<=theta<=2pi)와
직선 y=1/(3n) 교점 2개(alpha, 2pi-alpha), 대칭성 설명용. x축은 theta 단위로 표시.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 점 마커는 PFig 규칙상 생략하고 라벨만 유지).
실행: python3 mm22f_q19_sol.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(OUT + f'/{name}.json', 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    f = PFig((-1.7, 7.2), (-4.1, 4.4), w_hwp=20000, name='mm22f_q19_sol')
    thetas = np.linspace(0, 2 * np.pi, 300)
    ys = 3 * np.cos(thetas)
    f.ax.plot(thetas, ys, color='k', lw=LW_CURVE, zorder=3)
    c = 0.55  # 1/(3n) 대표값
    f.dashed((-1.5, c), (6.6, c))
    alpha = np.arccos(c / 3)
    f.arrow_axes(-0.6, 7.0, -3.8, 4.1, xl=r'$\theta$', yl='$y$', origin=False)
    f.text('$O$', (0, 0), dx=-11, dy=-11, fs=10, roman=True)
    f.text(r'$\frac{1}{3n}$', (0.25, c), dx=0, dy=16, fs=9, ha='left')
    f.text(r'$\alpha$', (alpha, 0), dx=0, dy=-16, fs=10)
    f.text(r'$2\pi-\alpha$', (2 * np.pi - alpha, 0), dx=6, dy=-16, fs=9)
    f.text(r'$2\pi$', (2 * np.pi - 0.15, 0.85), fs=9, ha='right')
    f.text('$y=3\\cos\\theta$', (3.6, -3.3), fs=9.5, ha='left')
    return _save(f, 'mm22f_q19_sol')


if __name__ == '__main__':
    print('make', make())
