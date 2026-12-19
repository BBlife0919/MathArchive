# -*- coding: utf-8 -*-
"""광명고 미적분1(gm26c) q14 그림: y=f'(x) 그래프, x=0,2에서 부호변화, x=3에서 접함(부호유지).
2026-12-04: 평가원 스타일(PFig)로 재작도(batch 9).
"""
import os, sys, json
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
    f = PFig((-1.0, 4.6), (-5.3, 5.8), w_hwp=13500, name="gm26c_q14")
    f.arrow_axes(-0.9, 4.3, -5.1, 5.3, origin=False)
    f.text("O", (0, 0), dx=-8, dy=-8, roman=True)
    f.text(r"$y=f\,'(x)$", (1.7, 4.8), dx=4, dy=6, ha="left", fs=10.5)

    # f'(x) = x(x-2)(x-3)^2 형태(원본 실물 확인, 2026-09-29 재확인).
    # 실제 다항식은 골 대비 언덕이 너무 작아 압축(거듭제곱)하면 x=3 접점이 뾰족해지므로,
    # 부호·교점(0,2: 부호변화 / 3: 접함, 부호유지)만 원식과 맞춘 손그림풍 3차 에르미트 스플라인으로 그린다.
    from scipy.interpolate import CubicHermiteSpline
    xk = np.array([-0.3, 0.0, 0.65, 1.4, 2.0, 2.5, 3.0, 3.35, 3.8])
    yk = np.array([5.0, 0.0, -4.8, -3.0, 0.0, 0.35, 0.0, 0.8, 5.0])
    dk = np.array([-40, -22, 0, 8, 10, 0, 0, 6, 22])
    sp = CubicHermiteSpline(xk, yk, dk)
    xs = np.linspace(-0.3, 3.8, 700)
    ys = sp(xs)
    f.ax.plot(xs, ys, color="k", lw=LW_CURVE, zorder=2)

    f.text("$2$", (2, 0), dx=-6, dy=8, va="bottom", ha="center", fs=10.5)
    f.text("$3$", (3, 0), dx=8, dy=-8, va="top", ha="left", fs=10.5)
    f.text("$+$", (-0.55, 2.2), ha="center", fs=10.5)
    f.text(r"$-$", (0.55, -2.0), ha="center", fs=10.5)
    f.dashed((3, -0.5), (3, -4.3))
    f.ngd_on((0, -4.9), (0, -4.6), 0.5)
    return _save(f, "gm26c_q14")


if __name__ == '__main__':
    print(make())
