# -*- coding: utf-8 -*-
"""mm26 Q19 해설용 그림: h(x)=|x^2-4x|-2x 그래프.
2026-12-17: 평가원 스타일(PFig)로 재작도(일반 핵심점 마커는 생략, 안내선+라벨만 유지).
실행: python3 mm26_q19_sol.py"""
import os, json
import numpy as np
from pyeongga_style import PFig, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    f = PFig((-2.8, 7.2), (-9.3, 6.2), w_hwp=22000, name='mm26_q19_sol')

    def h(x):
        return np.where((x <= 0) | (x >= 4), x ** 2 - 6 * x, -x ** 2 + 2 * x)

    xs1 = np.linspace(-0.75, 0, 60)
    xs2 = np.linspace(0, 4, 60)
    xs3 = np.linspace(4, 4.75, 60)
    for xs in (xs1, xs2, xs3):
        f.ax.plot(xs, h(xs), color='k', lw=LW_CURVE, zorder=3)

    f.arrow_axes(-2.6, 7.0, -9.0, 6.0, xl='$x$', yl='$y$', origin=False)
    f.text('O', (0, 0), dx=-11, dy=-11, fs=10, roman=True)
    f.text('$1$', (1, 0), dx=0, dy=-14, fs=9)
    f.text('$4$', (4, 0), dx=0, dy=-14, fs=9)
    f.text(r'$(1,\,1)$', (1, 1), dx=10, dy=10, fs=9)
    f.text(r'$(4,\,-8)$', (4, -8), dx=14, dy=0, fs=9, ha='left')
    f.text('$y=h(x)$', (-0.75, -0.3), dx=-10, dy=18, fs=9.5, ha='right')
    return _save(f, 'mm26_q19_sol')


if __name__ == '__main__':
    print(make())
