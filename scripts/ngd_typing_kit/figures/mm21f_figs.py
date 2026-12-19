# -*- coding: utf-8 -*-
"""명문고 2021 2학기중간 수학(하) Q5 그림: X->X 사상도(f). 평가원 스타일(PFig)로 재작성.
실행: python3 mm21f_figs.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE
from matplotlib.patches import Ellipse

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "png")


def q05():
    f = PFig((-2.2, 7.0), (-2.6, 3.0), w_hwp=20000, name="mm21f_q05")
    cx1, cx2 = 0.0, 5.0
    f.ax.add_patch(Ellipse((cx1, 0), 1.5, 4.6, fill=False, lw=LW_LINE, ec="k"))
    f.ax.add_patch(Ellipse((cx2, 0), 1.5, 4.6, fill=False, lw=LW_LINE, ec="k"))
    f.text("$X$", (cx1, 2.66), fs=11)
    f.text("$X$", (cx2, 2.66), fs=11)
    f.ax.annotate('', xy=(cx2 - 1.0, 2.15), xytext=(cx1 + 1.0, 2.15),
                  arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k'))
    f.text("$f$", ((cx1 + cx2) / 2, 2.4), fs=11)

    labs = ['1', '2', '3', '4', '5']
    ys = [1.6, 0.8, 0.0, -0.8, -1.6]
    for lab, y in zip(labs, ys):
        f.closed_point((cx1, y), r_pt=1.3)
        f.text(lab, (cx1, y), dx=-16, dy=0, ha="right")
        f.closed_point((cx2, y), r_pt=1.3)
        f.text(lab, (cx2, y), dx=16, dy=0, ha="left")

    pos = dict(zip(labs, ys))
    fmap = {'1': '2', '2': '4', '3': '1', '4': '5', '5': '3'}
    for src, dst in fmap.items():
        p = (cx1 + 0.62, pos[src])
        q = (cx2 - 0.62, pos[dst])
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k'))
    return f.save(f"{OUT}/mm21f_q05.png")


if __name__ == '__main__':
    print(q05())
