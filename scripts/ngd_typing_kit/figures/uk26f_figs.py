# -*- coding: utf-8 -*-
"""공통수학2 2026 2학기 기말(학교 미상) 본문 그림 4개: Q4(대응도), Q10(무리함수 그래프), Q22(벤다이어그램), Q24(꺾은선 그래프).
평가원 스타일(pyeongga_style.PFig, 최종 삽입 크기 그대로, 흑백, 점 안 찍음)로 작도. 원본에 인쇄된 것만 재현(학생 필기 제외).
실행: python3 uk26f_figs.py"""
import sys, os, json
import numpy as np
import matplotlib
matplotlib.rcParams['hatch.color']='k'; matplotlib.rcParams['hatch.linewidth']=0.5
from matplotlib.patches import Ellipse, Rectangle, Circle, PathPatch
from matplotlib.path import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE, LW_DASH, LW_CURVE, LW_AX

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')
os.makedirs(OUT, exist_ok=True)


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q04():
    f = PFig((0.0, 10.4), (0.0, 8.0), w_hwp=11500, name='uk26f_q04')
    f.ax.add_patch(Ellipse((2.3, 3.3), 3.4, 5.6, fc='none', ec='k', lw=LW_LINE, zorder=2))
    f.ax.add_patch(Ellipse((8.2, 3.3), 4.0, 5.6, fc='none', ec='k', lw=LW_LINE, zorder=2))
    f.text('$X$', (1.1, 6.6), fs=10)
    f.text('$Y$', (9.4, 6.6), fs=10)
    # f 화살표
    f.ax.annotate('', xy=(7.0, 6.9), xytext=(3.4, 6.9),
                  arrowprops=dict(arrowstyle='-|>', color='k', lw=LW_AX, shrinkA=0, shrinkB=0, mutation_scale=7))
    f.text('$f$', (5.2, 7.45), fs=10)
    X = {1: (2.3, 4.4), 2: (2.3, 3.2), 3: (2.3, 2.0)}
    Y = {'ㄱ': (7.5, 5.0), 'ㄴ': (7.5, 4.0), 'ㄷ': (7.5, 2.9), 'ㄹ': (7.5, 1.8)}
    for k, p in X.items():
        f.closed_point(p, 1.3)
        f.text(f'${k}$', p, dx=-9, dy=0, fs=10)
    for k, p in Y.items():
        f.closed_point(p, 1.3)
        f.text_kr(k, p, dx=9, dy=0, fs=9.5)
    f.line(X[1], Y['ㄴ'], lw=LW_LINE)
    f.line(X[2], Y['ㄷ'], lw=LW_LINE)
    f.line(X[3], Y['ㄱ'], lw=LW_LINE)
    f.ngd_on(X[1], Y['ㄴ'], frac=0.26)
    return _save(f, 'uk26f_q04')


def q10():
    f = PFig((-1.2, 7.4), (-1.7, 4.9), w_hwp=14500, name='uk26f_q10')
    f.arrow_axes(-0.7, 7.0, -0.7, 4.5)
    sx, sy = 2.2, 1.6          # 시작점 (-b/a, -c)
    f.curve(lambda x: sy + 1.25 * np.sqrt(x - sx), sx, 6.4)
    f.dashed((0, sy), (sx, sy))
    f.dashed((sx, 0), (sx, sy))
    f.text('$-c$', (0, sy), dx=-13, dy=0)
    f.text(r'$-\frac{b}{a}$', (sx, 0), dx=0, dy=-13)
    f.text(r'$y=\sqrt{ax+b}-c$', (4.8, 1.55), dx=0, dy=0, fs=9.5)
    f.ngd_on((4.3, 0), (6.5, 0), frac=0.5)
    return _save(f, 'uk26f_q10')


def q22():
    f = PFig((0.0, 8.6), (0.0, 5.7), w_hwp=13000, name='uk26f_q22')
    f.ax.add_patch(Rectangle((0.15, 0.2), 8.3, 5.3, fc='none', ec='k', lw=LW_LINE, zorder=2))
    f.text('$U$', (0.75, 5.0))
    A, B, r = (3.3, 2.75), (5.4, 2.75), 1.95
    # 빗금: A - B
    th = np.linspace(0, 2 * np.pi, 400)
    rect = Path([(0, 0), (9, 0), (9, 6), (0, 6), (0, 0)], [1, 2, 2, 2, 79])
    cb = Path(np.c_[B[0] + r * np.cos(th[::-1]), B[1] + r * np.sin(th[::-1])])
    comp = Path.make_compound_path(rect, cb)
    patch = Circle(A, r, fc='#E6E6E6', ec='none', hatch='//////', lw=0, zorder=1)
    f.ax.add_patch(patch)
    patch.set_clip_path(PathPatch(comp, transform=f.ax.transData))
    f.ax.add_patch(Circle(A, r, fc='none', ec='k', lw=LW_LINE, zorder=3))
    f.ax.add_patch(Circle(B, r, fc='none', ec='k', lw=LW_LINE, zorder=3))
    f.text('$A$', (2.45, 4.95))
    f.text('$B$', (6.1, 4.95))
    f.text('$2$', (4.35, 3.2), fs=10)
    f.text('$4$', (4.35, 2.3), fs=10)
    for v, y in ((3, 3.65), (5, 2.75), (9, 1.85)):
        f.text(f'${v}$', (5.95, y), fs=10)
    f.ngd_on((0.15, 0.2), (8.45, 0.2), frac=0.5)
    return _save(f, 'uk26f_q22')


def q24():
    f = PFig((-0.35, 1.5), (-0.5, 1.4), w_hwp=12000, name='uk26f_q24')
    f.arrow_axes(-0.15, 1.38, -0.15, 1.28, origin=False)
    f.text('$O$', (0, 0), dx=-7, dy=-9, roman=True)
    for p, q in (((0, 1), (1, 1)), ((1 / 3, 0), (1 / 3, 1)), ((2 / 3, 0), (2 / 3, 1)), ((1, 0), (1, 1))):
        f.dashed(p, q)
    pts = [(0, 0), (1 / 3, 1), (2 / 3, 0), (1, 1)]
    for p, q in zip(pts[:-1], pts[1:]):
        f.line(p, q, lw=LW_CURVE)
    f.text('$1$', (0, 1), dx=-8, dy=0)
    f.text(r'$\frac{1}{3}$', (1 / 3, 0), dx=0, dy=-12)
    f.text(r'$\frac{2}{3}$', (2 / 3, 0), dx=0, dy=-12)
    f.text('$1$', (1, 0), dx=0, dy=-9)
    f.ngd_on((1 / 3, 1), (2 / 3, 0), frac=0.5)
    return _save(f, 'uk26f_q24')


if __name__ == '__main__':
    for fn in (q04, q10, q22, q24):
        print(fn.__name__, fn())
