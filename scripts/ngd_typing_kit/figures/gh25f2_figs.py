# -*- coding: utf-8 -*-
"""광휘고 2025 2학기기말 공통수학2 Q9 그림(무리함수 f(x)=-sqrt(x-2)+4, 원본 PDF 그래프 누락으로 재구성).
2026-12-04: 평가원 스타일(PFig)로 재작도. 좌표·도형은 원본과 동일 유지(명백한 오류 없음).
실행: python3 gh25f2_figs.py"""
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


def q09():
    f = PFig((-0.8, 10.5), (-1.3, 6.3), w_hwp=17000, name="gh25f2_q09")
    f.arrow_axes(-0.6, 10.0, -0.6, 5.85, xl="$x$", yl="$y$", origin=False)
    f.text('O', (0, 0), dx=-6, dy=-7, fs=7.5, ha='right', va='top', roman=True)

    xs = np.linspace(2.0, 10.3, 300)
    ys = -np.sqrt(xs - 2) + 4
    f.ax.plot(xs, ys, color='k', lw=1.07, zorder=3)

    f.text('$(2,~4)$', (2, 4), dx=-4, dy=8, fs=7.5, ha='right')
    f.dashed((0, 4), (2, 4))
    f.text('$4$', (0, 4), dx=-6, dy=0, fs=7.5, ha='right', va='center')
    f.dashed((2, 0), (2, 4))
    f.text('$2$', (2, 0), dx=0, dy=-9, fs=7.5, ha='center', va='top')

    # x=6일 때 y=-sqrt(4)+4=2 참고점
    f.text('$(6,~2)$', (6, 2), dx=6, dy=-10, fs=7.5, ha='left')
    return _save(f, "gh25f2_q09")


if __name__ == '__main__':
    print('q09', q09())
    print('done')
