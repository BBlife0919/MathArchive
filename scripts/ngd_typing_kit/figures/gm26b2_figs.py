# -*- coding: utf-8 -*-
"""광문고 2학년 2026 2학기 기말 미적분Ⅰ 그림(평가원 스타일 PFig).
문제 그림: q13(위치 그래프), q21(평행이동 전·후 두 그래프)
해설 그림: s10, s12, s16, s17, s22, s23
"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE, LW_CURVE, LW_DASH

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')
FSZ = 10.5


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def hermite(xs, ys, ds):
    """구간별 3차 Hermite 보간(극값에서 기울기 0을 정확히 지정)."""
    xs, ys, ds = map(np.asarray, (xs, ys, ds))

    def fn(x):
        i = int(np.clip(np.searchsorted(xs, x) - 1, 0, len(xs) - 2))
        h = xs[i + 1] - xs[i]
        s = (x - xs[i]) / h
        h00 = 2 * s ** 3 - 3 * s ** 2 + 1
        h10 = s ** 3 - 2 * s ** 2 + s
        h01 = -2 * s ** 3 + 3 * s ** 2
        h11 = s ** 3 - s ** 2
        return h00 * ys[i] + h10 * h * ds[i] + h01 * ys[i + 1] + h11 * h * ds[i + 1]
    return fn


# ------------------------------------------------------------------ 문제 13
def q13():
    a, b, c, d, e = 0.55, 1.40, 1.80, 2.25, 2.68
    xs = [0, a, b, c, d, e, 2.95]
    ys = [1.05, 0.0, 1.65, 0.0, -0.75, 0.0, 1.65]
    ds = [-2.2, 0, 0, -3.2, 0, 4.2, 6.0]
    fn = hermite(xs, ys, ds)
    f = PFig((-0.45, 3.9), (-1.35, 2.35), w_hwp=15000, name='gm26b2_q13')
    f.arrow_axes(-0.15, 3.45, -1.15, 2.15, xl='$t$', yl='$x$', origin=False)
    f.text('O', (0, 0), dx=-7, dy=-9, roman=True, fs=FSZ)
    f.curve(fn, 0, 2.95)
    f.text('$x=f(t)$', (2.95, 1.65), dx=6, dy=2, ha='left', fs=FSZ)
    f.dashed((b, 0), (b, 1.65))
    f.dashed((d, 0), (d, -0.75))
    for name, p, dx in (('a', a, 0), ('b', b, 0), ('c', c, -5), ('e', e, 6)):
        f.text(f'${name}$', (p, 0), dx=dx, dy=-10, fs=FSZ)
    f.text('$d$', (d, 0), dx=0, dy=10, fs=FSZ)
    f.ngd_on((2.95, 0), (3.45, 0), 0.5)
    return _save(f, 'gm26b2_q13')


# ------------------------------------------------------------------ 문제 21
def _pane(f, ox, shift, name_f, name_g, qlab, plab, xr_lab):
    """ox: 이 그림 원점의 x좌표(캔버스 좌표). shift: 곡선·직선 평행이동량(−α)."""
    al, be = 1.0, 3.0
    g = lambda x: 0.9 * (x) + 0.5
    ff = lambda x: g(x) + 0.55 * (x - al) ** 2 * (x - be)
    F = lambda x: ff(x + shift_abs)
    shift_abs = -shift
    G = lambda x: g(x + shift_abs)
    pa, pb = al - shift_abs, be - shift_abs
    f.ax.plot([ox - 0.5, ox + 3.6], [0, 0], color='k', lw=0.71, zorder=2)
    return F, G, pa, pb


def q21():
    al, be = 1.0, 3.0
    g = lambda x: 0.9 * x + 0.5
    ff = lambda x: g(x) + 0.55 * (x - al) ** 2 * (x - be)
    f = PFig((-0.9, 12.6), (-1.7, 5.3), w_hwp=22500, name='gm26b2_q21')
    # ---- 이동 전 (원점 x=0)
    def pane(ox, sh, Pn, Qn, ylab_f, ylab_g, xlab_b, show_alpha):
        F = lambda x: ff(x + sh)
        G = lambda x: g(x + sh)
        pa, pb = al - sh, be - sh
        # 축
        for (p, q) in (((ox - 0.55, 0), (ox + 4.0, 0)), ((ox, -1.05), (ox, 3.9))):
            f.ax.plot([p[0], q[0]], [p[1], q[1]], color='k', lw=0.71, zorder=2)
        # 화살촉
        for tip, dv in (((ox + 4.0, 0), (1, 0)), ((ox, 3.9), (0, 1))):
            d = np.array(dv, float); n = np.array([-d[1], d[0]])
            L = 3.8 / f.pt_per_unit; W = 2.9 / f.pt_per_unit
            tp = np.array(tip, float); base = tp - d * L; back = tp - d * L * 0.78
            from matplotlib.patches import Polygon
            f.ax.add_patch(Polygon([tp, base + n * W / 2, back, base - n * W / 2], closed=True, fc='k', ec='k', lw=0.2, zorder=3))
        f.text('$x$', (ox + 4.0, 0), dx=2, dy=7, fs=FSZ)
        f.text('$y$', (ox, 3.9), dx=-8, dy=2, fs=FSZ)
        f.text('O', (ox, 0), dx=-7, dy=-9, roman=True, fs=FSZ)
        # 영역 칠
        xs = np.linspace(pa, pb, 200)
        f.ax.fill_between(xs + ox, [F(x) for x in xs], [G(x) for x in xs], fc='#D9D9D9', ec='none', zorder=0.6)
        # 빗금 대신 회색 칠만
        # 곡선·직선
        cx = np.linspace(pa - 0.62, pb + 0.30, 300)
        f.ax.plot(cx + ox, [F(x) for x in cx], color='k', lw=LW_CURVE, zorder=2.5)
        lx = np.linspace(pa - 0.9, pb + 0.5, 50)
        f.ax.plot(lx + ox, [G(x) for x in lx], color='k', lw=LW_LINE, zorder=2.4)
        # 점선
        f.dashed((ox + pa, 0), (ox + pa, G(pa))) if abs(pa) > 1e-9 else None
        f.dashed((ox + pb, 0), (ox + pb, G(pb)))
        f.text(Pn, (ox + pa, G(pa)), dx=-9, dy=3, roman=True, fs=FSZ)
        f.text(Qn, (ox + pb, G(pb)), dx=8, dy=-2, roman=True, fs=FSZ)
        f.text('$S$', (ox + (pa + pb) / 2 + 0.05, (F((pa + pb) / 2) + G((pa + pb) / 2)) / 2 + 0.05), fs=FSZ)
        f.text(ylab_f, (ox + pb + 0.30, F(pb + 0.30)), dx=-2, dy=8, ha='right', fs=FSZ)
        f.text(ylab_g, (ox + pb + 0.5, G(pb + 0.5)), dx=4, dy=2, ha='left', fs=FSZ)
        if show_alpha:
            f.text(r'$\alpha$', (ox + pa, 0), dy=-10, fs=FSZ)
        f.text(xlab_b, (ox + pb, 0), dy=-10, fs=FSZ)
    pane(0.0, 0.0, 'P', 'Q', '$y=f(x)$', '$y=g(x)$', r'$\beta$', True)
    pane(8.0, 1.0, r"$\mathrm{P}'$", r"$\mathrm{Q}'$", r'$y=f(x+\alpha)$', r'$y=g(x+\alpha)$', r'$\beta-\alpha$', False)
    # 가운데 화살표 + 문구
    f.ax.annotate('', xy=(6.05, 1.55), xytext=(5.15, 1.55),
                  arrowprops=dict(arrowstyle='simple,head_length=0.55,head_width=0.6,tail_width=0.3', fc='white', ec='k', lw=0.8), zorder=5)
    f.text_kr('x축 방향으로', (5.6, 1.55), dy=24, fs=8)
    f.text(r'$-\alpha$', (5.6, 1.55), dx=-19, dy=11, fs=9)
    f.text_kr('평행이동', (5.6, 1.55), dx=9, dy=11, fs=8)
    f.ngd_on((3.3, 0), (3.95, 0), 0.5)
    f.text_kr('이동 전', (1.7, -1.45), fs=9.5)
    f.text_kr('이동 후', (9.7, -1.45), fs=9.5)
    return _save(f, 'gm26b2_q21')


# ------------------------------------------------------------------ 해설 그림
def s10():
    fn = lambda x: x ** 3 - 2 * x ** 2 + 7
    f = PFig((-1.3, 3.9), (-1.0, 10.8), w_hwp=9500, name='gm26b2_s10')
    f.arrow_axes(-0.9, 3.4, -0.6, 9.9, origin=False)
    f.text('O', (0, 0), dx=-7, dy=-9, roman=True, fs=FSZ)
    f.curve(fn, -0.85, 3.1)
    f.text('$y=f(x)$', (3.1, fn(3.1)), dx=-2, dy=9, ha='right', fs=FSZ)
    f.dashed((0, 7), (-0.0, 7)); f.text('7', (0, 7), dx=-7, dy=-1, fs=FSZ)
    f.line((0.0, 7), (0.0, 7))
    return _save(f, 'gm26b2_s10')


def s12():
    k = 5
    fn = lambda t: 2 * t ** 3 - 15 * t ** 2 + 24 * t + k
    f = PFig((-0.9, 6.6), (-2.6, 4.6), w_hwp=12500, name='gm26b2_s12')
    f.arrow_axes(-0.5, 5.9, -2.3, 4.2, xl='$t$', yl='$v$', origin=False)
    f.text('O', (0, 0), dx=-7, dy=-9, roman=True, fs=FSZ)
    sc = 0.2
    g = lambda t: sc * fn(t) / 1.0
    f.curve(lambda t: sc * fn(t) / 1.0 * 0.5, 0, 5.4) if False else None
    f.curve(lambda t: 0.19 * fn(t), 0, 5.2)
    f.dashed((1, 0), (1, 0.19 * fn(1))); f.dashed((4, 0), (4, 0.19 * fn(4)))
    f.text('1', (1, 0), dy=-10, fs=FSZ); f.text('4', (4, 0), dy=10, fs=FSZ)
    f.text('$v(0)=k$', (0, 0.19 * k), dx=-5, dy=0, ha='right', fs=9.5)
    f.text('$11+k$', (1, 0.19 * fn(1)), dx=5, dy=5, ha='left', fs=9.5)
    f.text('$k-16$', (4, 0.19 * fn(4)), dx=5, dy=-6, ha='left', fs=9.5)
    return _save(f, 'gm26b2_s12')


def s16():
    h = lambda x: (x - 2) ** 2 * (x + 1)
    f = PFig((-1.9, 3.7), (-0.9, 5.4), w_hwp=10500, name='gm26b2_s16')
    f.arrow_axes(-1.5, 3.2, -0.6, 4.9, origin=False)
    f.text('O', (0, 0), dx=7, dy=-9, roman=True, fs=FSZ)
    xs = np.linspace(-1, 2, 200)
    f.fill(xs, [h(x) for x in xs], [0] * len(xs))
    f.curve(h, -1.0, 2.6)
    f.text(r'$y=f(x)-l$', (2.7, h(2.7)), dx=-2, dy=10, ha='right', fs=9.5) if False else None
    f.text('$S$', (0.5, 1.6), fs=FSZ)
    f.text('$-1$', (-1, 0), dx=-7, dy=-9, fs=FSZ)
    f.text('$2$', (2, 0), dx=2, dy=-10, fs=FSZ)
    f.text('$y=(x-2)^{2}(x+1)$', (2.7, h(2.7)), dx=-3, dy=4, ha='right', fs=9.5) if False else None
    return _save(f, 'gm26b2_s16')


def s17():
    fn = lambda x: x ** 4 / 4 - x ** 3 / 3 - x ** 2
    f = PFig((-2.3, 4.2), (-3.5, 3.0), w_hwp=12500, name='gm26b2_s17')
    f.arrow_axes(-1.9, 3.6, -3.1, 2.6, origin=False)
    f.text('O', (0, 0), dx=7, dy=9, roman=True, fs=FSZ)
    f.curve(fn, -1.75, 3.05)
    f.text('$y=f(x)$', (3.05, fn(3.05)), dx=5, dy=-2, ha='left', fs=FSZ)
    f.dashed((-1.9, -0.5), (3.3, -0.5))
    f.text(r'$y=-\frac{1}{2}$', (-1.9, -0.5), dx=-3, dy=-1, ha='right', fs=9.5)
    f.dashed((0, -8 / 3), (2, -8 / 3)); f.dashed((2, 0), (2, -8 / 3))
    f.text(r'$-\frac{8}{3}$', (0, -8 / 3), dx=-4, dy=0, ha='right', fs=9.5)
    f.text('$2$', (2, 0), dy=9, fs=FSZ)
    f.text('$-1$', (-1, 0), dx=-1, dy=9, fs=FSZ)
    return _save(f, 'gm26b2_s17')


def s22():
    f = PFig((-4.2, 7.8), (-0.9, 6.8), w_hwp=15500, name='gm26b2_s22')
    f.arrow_axes(-3.3, 7.4, -0.5, 6.3, xl='$t$', yl='', origin=False)
    f.text('$g(t)$', (0, 6.3), dx=6, dy=2, ha='left', fs=FSZ)
    f.text('O', (0, 0), dx=-7, dy=-9, roman=True, fs=FSZ)
    segs = [((-3.1, 1), (-2, 1)), ((-2, 3), (0, 3)), ((0, 5), (1, 5)), ((1, 5), (3, 5)), ((3, 5), (4, 5)), ((4, 3), (6, 3)), ((6, 1), (7.2, 1))]
    for p, q in segs:
        f.line(p, q, lw=LW_CURVE)
    for pt in [(-2, 1), (-2, 3), (0, 5), (1, 5), (3, 5), (4, 5), (4, 3), (6, 3), (6, 1)]:
        f.open_point(pt)
    for pt in [(-2, 2), (0, 3), (1, 4), (3, 4), (4, 3), (6, 2)]:
        f.closed_point(pt)
    for tv in (-2, 1, 3, 4, 6):
        f.dashed((tv, 0), (tv, {-2: 3, 1: 5, 3: 5, 4: 5, 6: 3}[tv]))
        f.text(f'${tv}$' if tv >= 0 else f'$-2$', (tv, 0), dy=-10, fs=FSZ)
    f.text('$0$', (0, 0), dx=7, dy=-9, fs=FSZ) if False else None
    for yv in (1, 2, 3, 4, 5):
        f.text(f'${yv}$', (-3.5, yv), dx=0, dy=0, ha='right', fs=9.5)
    return _save(f, 'gm26b2_s22')


def s23():
    def g(x):
        if x < -1: return (x + 2) ** 2 / 2 - 1
        if x <= 0: return -x ** 2 / 2
        if x <= 2: return x ** 3 / 3 - x ** 2
        return (x - 2) ** 2 / 2 - 4 / 3
    f = PFig((-4.5, 4.9), (-2.1, 1.7), w_hwp=14000, name='gm26b2_s23')
    f.arrow_axes(-4.1, 4.5, -1.8, 1.4, xl='$x$', yl='$y$', origin=False)
    f.text('O', (0, 0), dx=-7, dy=-9, roman=True, fs=FSZ)
    f.curve(g, -3.95, 4.0, n=1200)
    f.text('$y=g(x)$', (4.0, g(4.0)), dx=-6, dy=9, ha='right', fs=FSZ)
    r1, r3 = -2 - np.sqrt(2), 2 + 2 * np.sqrt(6) / 3
    f.text(r'$-2-\sqrt{2}$', (r1, 0), dx=-26, dy=-11, fs=9.5)
    f.text(r'$2+\frac{2\sqrt{6}}{3}$', (r3, 0), dx=14, dy=-13, fs=9.5)
    return _save(f, 'gm26b2_s23')


if __name__ == '__main__':
    for fn in (q13, q21, s12, s16, s17, s22, s23):
        print(fn())
