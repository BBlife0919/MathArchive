# -*- coding: utf-8 -*-
"""광명북고 서답형2 그림: 삼각형 ABC, 수선의 발 O(원점), F, 수선 교점 H, 삼각형 HBC 빗금.
2026-12-04: 평가원 스타일(PFig)로 재작도(batch 9).
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    A, B, C, O = (6, -2), (-3, 1), (2, 6), (0, 0)
    H, F = (1, 3), (3, 4)
    f = PFig((-9.8, 9.8), (-4.6, 8.2), w_hwp=14500, name="gb26_e2")

    from matplotlib.patches import Polygon
    import matplotlib.pyplot as plt
    plt.rcParams['hatch.linewidth'] = 0.5
    f.ax.add_patch(Polygon([B, C, H], closed=True, fill=False, hatch='/////', edgecolor='k', lw=0, zorder=1))
    f.arrow_axes(-4.2, 8.0, -3.6, 7.3, origin=False)

    for p, q in zip([A, B, C], [B, C, A]):
        f.line(p, q, lw=LW_LINE)
    f.line(C, O, lw=LW_LINE)  # 수선 CO (O는 AB 위의 발)
    f.line(B, F, lw=LW_LINE)  # 수선 BF (F는 AC 위의 발)
    pt_per_unit = f.pt_per_unit
    size_pt = 0.35 * pt_per_unit
    f.right_angle(O, C, A, size_pt)
    f.right_angle(F, B, C, size_pt)

    f.text(r"$\mathrm{C}(2,\ 6)$", C, dx=4, dy=9, ha="left")
    f.text(r"$\mathrm{B}(-3,\ 1)$", B, dx=-6, dy=9, ha="right")
    f.text(r"$\mathrm{A}(6,\ -2)$", A, dx=0, dy=-13, ha="center")
    f.text("H", H, dx=8, dy=-3, ha="left", roman=True)
    f.text("O", O, dx=-7, dy=-8, roman=True)
    f.ngd_on((-0.9, 0.3), (4.5, -1.5), 0.62)
    return _save(f, "gb26_e2")


if __name__ == '__main__':
    print(make())
