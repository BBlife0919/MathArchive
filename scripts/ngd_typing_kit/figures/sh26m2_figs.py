# -*- coding: utf-8 -*-
"""소하고 sh26m2 Q06 해설용(본문) 그림: 불연속점 x=-1,0,1을 갖는 조각함수 그래프.
f(x)=-x (x<-1), f(-1)=0(고립), 혹모양(-1<x<0, 양끝 열린원 (-1,1)~(0,-1)),
f(x)=2 (0<=x<1), f(x)=(x-1)^2+1 (x>=1).
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로). 실행: python3 sh26m2_figs.py"""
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


def q06():
    f = PFig((-2.6, 2.6), (-2.3, 4.6), w_hwp=20000, name='sh26m2_q06')
    xs1 = np.linspace(-2.4, -1, 80)
    f.ax.plot(xs1, -xs1, color='k', lw=LW_CURVE, zorder=3)
    f.open_point((-1, 1), r_pt=2.3)
    f.closed_point((-1, 0))
    xs2a = np.linspace(-1, -0.5, 60)
    xs2b = np.linspace(-0.5, 0, 60)
    ys2a = 1 + (xs2a + 1) * ((1.6 - 1) / 0.5)
    ys2b = 1.6 + (xs2b + 0.5) * ((-1 - 1.6) / 0.5)
    f.ax.plot(xs2a, ys2a, color='k', lw=LW_CURVE, zorder=3)
    f.ax.plot(xs2b, ys2b, color='k', lw=LW_CURVE, zorder=3)
    f.open_point((0, -1), r_pt=2.3)
    f.line((0, 2), (1, 2))
    f.closed_point((0, 2))
    f.open_point((1, 2), r_pt=2.3)
    xs4 = np.linspace(1, 2.2, 80)
    f.ax.plot(xs4, (xs4 - 1) ** 2 + 1, color='k', lw=LW_CURVE, zorder=3)
    f.closed_point((1, 1))
    f.arrow_axes(-2.5, 2.5, -2.1, 4.4, xl=None, yl=None, origin=False)
    f.text('$x$', (2.5, 0), dx=10, dy=-10, fs=10)
    f.text('$y$', (0.3, 4.1), fs=10)
    f.text('$O$', (0, 0), dx=-11, dy=-11, fs=10)
    f.text('$-1$', (-1, 0), dx=0, dy=-15, fs=9)
    f.text('$1$', (1, 0), dx=0, dy=-15, fs=9)
    f.text('$2$', (0, 2), dx=-13, dy=0, fs=9)
    f.text('$y=f(x)$', (1.5, 2.9), fs=9.5, ha='left')
    return _save(f, 'sh26m2_q06')


if __name__ == '__main__':
    print(q06())
    print('done')
