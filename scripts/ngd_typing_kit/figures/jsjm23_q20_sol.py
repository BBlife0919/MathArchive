# -*- coding: utf-8 -*-
"""jsjm23 Q20 해설용 그림: f(x)=|x^2/2-2| 모양(바깥 포물선+안쪽 봉우리), 꺾이는 점 x=-2,2.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 점 마커는 PFig 규칙상 생략하고 라벨만 유지).
실행: python3 jsjm23_q20_sol.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    f = PFig((-4.6, 4.6), (-1.0, 6.4), w_hwp=20000, name='jsjm23_q20_sol')
    xs_out_l = np.linspace(-4.3, -2, 100)
    xs_in = np.linspace(-2, 2, 100)
    xs_out_r = np.linspace(2, 4.3, 100)

    def fout(x):
        return x ** 2 / 2 - 2

    def fin(x):
        return 2 - x ** 2 / 2

    f.ax.plot(xs_out_l, fout(xs_out_l), color='k', lw=LW_CURVE, zorder=3)
    f.ax.plot(xs_in, fin(xs_in), color='k', lw=LW_CURVE, zorder=3)
    f.ax.plot(xs_out_r, fout(xs_out_r), color='k', lw=LW_CURVE, zorder=3)
    f.arrow_axes(-4.5, 4.5, -0.9, 6.1, xl='$x$', yl='$y$', origin=False)
    f.text('$O$', (0, 0), dx=-11, dy=-11, fs=10, roman=True)
    f.text('$-2$', (-2, 0), dx=-6, dy=-15, fs=9)
    f.text('$2$', (2, 0), dx=6, dy=-15, fs=9)
    f.text('$2$', (0, 2), dx=-13, dy=0, fs=9)
    f.text('$y=f(x)$', (2.9, 4.2), fs=9.5, ha='right')
    return _save(f, 'jsjm23_q20_sol')


if __name__ == '__main__':
    print('make', make())
