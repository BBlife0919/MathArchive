# -*- coding: utf-8 -*-
"""광문고 2022 2학기기말 그림: Q17 유리함수 그래프 + 수선의 발 P,Q,R.
2026-12-04: 평가원 스타일(PFig)로 재작도. 좌표·도형은 원본과 동일 유지(명백한 오류 없음)."""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q17():
    f = PFig((-1.3, 7.8), (-1.3, 6.9), w_hwp=13500, name="gm22_q17")
    xs = np.linspace(2.4, 6.8, 200)
    ys = 4 / (xs - 2)
    f.ax.plot(xs, ys, color='k', lw=1.1, zorder=3)
    px, py = 4.0, 2.0
    f.dashed((px, 0), (px, py))
    f.dashed((0, py), (px, py))
    f.right_angle((px, 0), (px, py), (px - 1, 0), size_pt=3.4)
    f.right_angle((0, py), (px, py), (0, py - 1), size_pt=3.4)
    f.arrow_axes(-0.5, 6.8, -0.5, 6.3, xl="$x$", yl="$y$", origin=False)
    f.text("O", (0, 0), dx=-10, dy=-10, roman=True)
    f.text("P", (px, py), dx=10, dy=10, roman=True)
    f.text("Q", (px, 0), dx=0, dy=-14, roman=True)
    f.text("R", (0, py), dx=-14, dy=0, roman=True)
    return _save(f, "gm22_q17")


if __name__ == '__main__':
    print('q17', q17())
    print('done')
