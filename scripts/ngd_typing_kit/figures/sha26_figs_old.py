# -*- coding: utf-8 -*-
"""소하고 1학년 공통수학2 2026 2학기 2차 그림.
문제: q03(보기 ㄱ~ㄹ 그래프 4개) q08(벤 다이어그램)
해설: q11s q13s q15s q16s q19s q20s q22s
규칙: 검정 단색(음영은 무채색 회색), 라벨은 STIX 수식 폰트(figlib.lab), 변수 이탤릭·점이름 정체, NGD 마크는 직선(축)에 나란히.
실행: python3 sha26_figs.py [이름...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from matplotlib.patches import FancyBboxPatch, Circle
from matplotlib.font_manager import FontProperties
from figlib import Fig, P, LW, LW_D
from dd25b_figs import G, GRAY, AX

OUT = {}
KO = FontProperties(fname='/System/Library/Fonts/Supplemental/AppleGothic.ttf')


def reg(fn):
    OUT[fn.__name__] = fn
    return fn


def _arrow(ax, p, q):
    ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=AX, color='k', mutation_scale=6,
                                                     shrinkA=0, shrinkB=0), zorder=3)


# ============================================================ 문제 그림
@reg
def q03():
    """<보기> ㄱ~ㄹ: 2x2 그래프. 한 셀 = 가로 10, 세로 5.6 (논리 단위)."""
    W, H = 20.6, 12.0
    f = Fig('sha26_q03', 21600, (-0.6, W), (0, H))
    ax = f.ax
    cells = {'ㄱ': (5.0, 8.9), 'ㄴ': (15.0, 8.9), 'ㄷ': (5.0, 3.0), 'ㄹ': (15.0, 3.0)}

    def cell_axes(cx, cy, xl=3.9, yb=2.2, yt=2.4):
        _arrow(ax, (cx - xl, cy), (cx + xl, cy))
        _arrow(ax, (cx, cy - yb), (cx, cy + yt))
        f.lab('$x$', (cx + xl, cy), 2, -8)
        f.lab('$y$', (cx, cy + yt), 6, 1)
        f.lab('$O$', (cx, cy), 6, -7)

    for nm, (cx, cy) in cells.items():
        cell_axes(cx, cy)
        ax.text(cx - 4.3, cy + 2.1, nm + '.', fontproperties=KO, fontsize=9.5, ha='center', va='center', zorder=6)
    # ㄱ: 직선
    cx, cy = cells['ㄱ']
    xs = np.array([-3.2, 2.3])
    ax.plot(cx + xs, cy + (xs + 0.9) * 1.0, color='k', lw=LW, zorder=2.5)
    # ㄴ: 왼쪽으로 열린 포물선 x = 1.7 - 0.5 y^2
    cx, cy = cells['ㄴ']
    ys = np.linspace(-2.1, 2.1, 400)
    ax.plot(cx + 1.7 - 0.5 * ys ** 2, cy + ys, color='k', lw=LW, zorder=2.5)
    # ㄷ: 아래로 볼록한 포물선
    cx, cy = cells['ㄷ']
    xs = np.linspace(-3.0, 2.3, 400)
    ax.plot(cx + xs, cy + 0.4 * (xs + 0.3) ** 2 - 1.9, color='k', lw=LW, zorder=2.5)
    # ㄹ: 증가하다가 상수
    cx, cy = cells['ㄹ']
    ax.plot([cx - 3.2, cx - 0.2], [cy - 2.0, cy + 1.3], color='k', lw=LW, zorder=2.5)
    ax.plot([cx - 0.2, cx + 3.0], [cy + 1.3, cy + 1.3], color='k', lw=LW, zorder=2.5)
    # NGD: ㄴ 셀 x축의 곡선 오른쪽 빈 구간(축과 나란히)
    cx, cy = cells['ㄴ']
    f.ngd_on((cx + 2.1, cy), (cx + 3.3, cy), 0.5)
    return f.save()


@reg
def q08():
    f = Fig('sha26_q08', 8500, (-3.0, 3.0), (-2.9, 2.9))
    ax = f.ax
    ax.add_patch(FancyBboxPatch((-2.6, -2.5), 5.2, 5.0, boxstyle='round,pad=0,rounding_size=0.5', fc='none', ec='k', lw=LW, zorder=2))
    ax.add_patch(Circle((0, 0), 2.0, fc='none', ec='k', lw=LW, zorder=2))
    ax.add_patch(Circle((0, -0.25), 1.45, fc='none', ec='k', lw=LW, zorder=2))
    ax.add_patch(Circle((0, -0.5), 0.9, fc='none', ec='k', lw=LW, zorder=2))
    # U 라벨: 상자 윗변 왼쪽에 흰 바탕으로 걸침
    ax.text(-1.95, 2.5, '$U$', ha='center', va='center', fontsize=9.5, zorder=6,
            bbox=dict(fc='white', ec='none', pad=1.2))
    f.lab('$P$', (1.15, 1.22))
    f.lab('$R$', (0, 0.8))
    f.lab('$Q$', (0, -0.5))
    f.ngd_on((-2.55, -1.2), (-2.55, 1.0), 0.5)
    return f.save()


# ============================================================ 해설 그림
def _axes_g(name, w, xr, yr, sx, sy, x0, x1, y0, y1, **kw):
    g = G(name, w, xr, yr, sx, sy)
    g.axes(x0, x1, y0, y1, **kw)
    return g


@reg
def q11s():
    f = lambda x: np.sqrt(-2 * x + 4) + 2
    g = G('sha26_q11s', 13000, (-7.8, 3.4), (-1.0, 7.6), 1.0, 0.8)
    g.axes(-7.2, 3.0, -0.6, 6.4, odx=7, ody=-8)
    g.curve(f, -6.0, 2.0)
    g.dot((2, 2))
    g.dash((2, 0), (2, 2)); g.dash((0, 2), (2, 2))
    g.lab('$2$', (2, 0), 0, -10)
    g.lab('$2$', (0, 2), -7, 0)
    g.lab('$y=\\sqrt{-2x+4}+2$', (-7.5, 7.0), 0, 0, ha='left', fs=8.5)
    g.ngd((-6.2, 0), (-3.4, 0), 0.5)
    return g.save()


@reg
def q13s():
    f = lambda x: np.sqrt(4 * x - 7) + 1
    fi = lambda x: (x - 1) ** 2 / 4 + 7 / 4
    g = G('sha26_q13s', 12500, (-0.9, 7.6), (-0.9, 6.3), 1.0, 1.0)
    g.axes(-0.6, 6.2, -0.6, 5.8, odx=-8, ody=6)
    g.curve(f, 1.75, 5.4)
    g.curve(fi, 1.0, 4.45)
    g.dash((-0.3, -0.3), (5.2, 5.2))
    for p in ((2, 2), (4, 4)):
        g.dot(p)
    g.lab('$\\mathrm{P}$', (2, 2), 9, -7)
    g.lab('$\\mathrm{Q}$', (4, 4), 9, -7)
    g.lab('$y=f(x)$', (5.4, f(5.4)), 3, -3, ha='left', fs=8.5)
    g.lab('$y=f^{-1}(x)$', (4.45, fi(4.45)), -3, 6, ha='right', fs=8.5)
    g.lab('$y=x$', (5.2, 5.2), 2, 6, ha='left', fs=8.5)
    g.ngd((0.3, 0), (1.6, 0), 0.5)
    return g.save()


@reg
def q15s():
    h = lambda x: 2 - 8 / (x + 2)
    s2 = 2 * np.sqrt(2)
    pa = -2 - s2
    g = G('sha26_q15s', 14500, (-8.4, 5.6), (-4.6, 8.2), 1.0, 1.0)
    g.axes(-8.0, 4.2, -4.2, 7.8, odx=-8, ody=-8)
    g.curve(h, -0.65, 3.9)
    g.curve(h, -7.6, -3.4)
    g.dash((-2, -4.0), (-2, 7.4))
    g.dash((-8.0, 2), (4.0, 2))
    g.dot((-2, 2)); g.dot((pa, h(pa)))
    g.dash((-2, 2), (pa, h(pa)))
    g.lab('$\\mathrm{C}$', (-2, 2), 8, -7)
    g.lab('$\\mathrm{P}$', (pa, h(pa)), -8, 5)
    g.lab('$-2$', (-2, 0), -9, -9)
    g.lab('$2$', (0, 2), 7, 6)
    g.lab('$y=f(x)$', (-6.1, 2.85), 0, 0, fs=8.5)
    g.ngd((-7.4, 0), (-4.2, 0), 0.5)
    return g.save()


@reg
def q16s():
    f = lambda x: 5 - 4 * np.sqrt(1 - x)
    g = G('sha26_q16s', 14500, (-9.4, 6.6), (-7.0, 7.6), 1.0, 0.55)
    g.axes(-9.0, 3.6, -6.4, 6.6, odx=8, ody=-8)
    g.curve(f, -7.6, 1.0)
    g.dot((0, 1)); g.dot((1, 5))
    g.seg((-0.9, -2.6), (1.3, 6.2), lw=0.8)                       # y=4x+1
    g.lab('$y=4x+1$', (1.3, 5.6), 5, 0, ha='left', fs=8.5)
    g.lab('$\\mathrm{A}$', (0, 1), -7, 6)
    g.lab('$\\mathrm{B}$', (1, 5), 8, -6)
    g.f.lab_arrow('$y=5-4\\sqrt{1-x}$', g.p(-4.2, f(-4.2)), g.p(-6.0, 2.6), rad=0.25, fs=8.5)
    g.ngd((-8.4, 0), (-6.6, 0), 0.5)
    return g.save()


@reg
def q19s():
    h = lambda x: -4 / x
    g = G('sha26_q19s', 14000, (-6.6, 5.6), (-4.4, 5.6), 1.0, 1.0)
    g.axes(-4.0, 5.2, -4.0, 5.2, odx=-7, ody=-8)
    g.curve(h, 1.0, 4.6)
    g.curve(h, -4.0, -0.95)
    g.seg((-1.9, 4.9), (4.6, -1.6), lw=0.8)
    g.dot((-1, 4)); g.dot((4, -1))
    g.dash((0, 0), (-1, 4)); g.dash((0, 0), (4, -1))
    g.lab('$\\mathrm{P}$', (-1, 4), -9, -1)
    g.lab('$\\mathrm{Q}$', (4, -1), 5, -10)
    g.f.lab_arrow('$y=-\\frac{4}{x}$', g.p(-3.0, h(-3.0)), g.p(-3.7, 2.8), rad=-0.25, fs=8.5)
    g.lab('$y=-x+k$', (-1.9, 4.9), -3, 4, ha='right', fs=8.5)
    g.ngd((-4.8, 0), (-3.0, 0), 0.5)
    return g.save()


@reg
def q20s():
    fq = lambda x: -0.5 * x * x + 2.5 * x + 6
    g = G('sha26_q20s', 13500, (-6.4, 7.4), (-9.6, 12.9), 1.0, 0.5)
    g.axes(-5.9, 4.0, -9.0, 12.2, odx=8, ody=-8)
    g.curve(lambda x: x - 3, -5.3, -3.0)
    g.curve(fq, -3.0, 2.0)
    g.curve(lambda x: 2 * x + 5, 2.0, 3.35)
    g.dot((-3, -6)); g.dot((2, 9))
    g.dash((-3, 0), (-3, -6)); g.dash((0, -6), (-3, -6))
    g.dash((2, 0), (2, 9)); g.dash((0, 9), (2, 9))
    g.lab('$-3$', (-3, 0), 0, 9)
    g.lab('$2$', (2, 0), 0, -10)
    g.lab('$-6$', (0, -6), 9, 0)
    g.lab('$9$', (0, 9), -7, 0)
    g.lab('$y=g(x)$', (3.35, 11.7), 3, 2, ha='left', fs=8.5)
    g.ngd((-5.0, 0), (-3.4, 0), 0.5)
    return g.save()


@reg
def q22s():
    a, b, c = 2.0, -2.0, 1.0
    fl = lambda x: b + a * b / (x - a)
    pr = lambda x: -(x - a) * (x - 3 * a) + c
    g = G('sha26_q22s', 15500, (-4.4, 8.6), (-3.6, 6.2), 1.0, 1.0)
    g.axes(-3.0, 7.6, -3.2, 5.8, odx=7, ody=-8)
    g.curve(fl, -2.9, 1.25)
    g.curve(pr, a, 6.3)
    g.dash((-3.0, b), (7.0, b))
    g.dash((2 * a, 0), (2 * a, pr(2 * a)))
    g.dash((0, c), (3 * a, c))
    g.dash((0, pr(2 * a)), (2 * a, pr(2 * a)))
    for p in ((a, c), (3 * a, c), (2 * a, pr(2 * a))):
        g.dot(p)
    g.lab('$a$', (a, 0), 0, -10)
    g.lab('$2a$', (2 * a, 0), 0, -10)
    g.lab('$3a$', (3 * a, 0), 0, -10)
    g.lab('$c$', (0, c), -7, 0)
    g.lab('$a^{2}+c$', (0, pr(2 * a)), -15, 0)
    g.lab('$b$', (7.0, b), 7, 0)
    g.f.lab_arrow('$y=f(x)$', g.p(-2.2, fl(-2.2)), g.p(-2.2, 2.7), rad=0.25, fs=8.5)
    g.f.ngd_on(g.p(0, -2.9), g.p(0, -0.9), 0.5)
    return g.save()


if __name__ == '__main__':
    names = sys.argv[1:] or list(OUT)
    for n in names:
        r = OUT[n]()
        print(n, r['w_hwp'], r['h_hwp'])
