# -*- coding: utf-8 -*-
"""광명북고 2학년 2026 2학기 기말 미적분Ⅰ 그림 — 평가원 스타일(pyeongga_style.PFig).
문제: q10(속도 그래프) q11(넓이 A·B) q12(사다리꼴)
해설: q07s q13s q14s q15s q16s q20s q21s
규칙: 검정 단색(음영은 무채색 회색)·점 안 찍음·곡선이 가장 굵음·점 이름 로만체·변수 이탤릭(CM). 캔버스=최종 삽입 크기(w_hwp).
      NGD 마크는 직선(축)과 나란히(ngd_on). 세로가 긴 그림은 y를 sy배로 줄여 그리고 눈금 값은 실제 값으로 적는다.
실행: python3 gbk26_figs.py [이름...]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.pyplot as plt
from pyeongga_style import PFig, LW_LINE, LW_CURVE

OUT = {}
PNG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')
PAD = 0.0


def mk(xlim, ylim, w_hwp, name):
    return PFig((xlim[0] - PAD, xlim[1] + PAD), (ylim[0] - PAD, ylim[1] + PAD), w_hwp=w_hwp, name=name)


def _auto(fn):
    import io, contextlib
    global PAD
    for pad in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.3):
        PAD = pad
        f = fn()
        with contextlib.redirect_stdout(io.StringIO()):
            w = f.check_layout()
        if not any(x.startswith('잘림') for x in w):
            break
        plt.close(f.fig)
    return fin(f)


def reg(fn):
    OUT[fn.__name__] = lambda fn=fn: _auto(fn)
    return fn


def fin(f):
    path = os.path.join(PNG, f.name + '.png')
    info = f.save(path)
    with open(os.path.join(PNG, f.name + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(info, fh, ensure_ascii=False)
    return f.name, info['w_hwp'], info['h_hwp']


# ============================================================ 문제 그림
def tk(f, s, p, dx=0, dy=0):
    f.text(s, p, dx, dy, fs=9.5)


@reg
def q10():                      # 속도 v(t) 그래프
    f = mk((-0.9, 9.3), (-2.9, 2.1), w_hwp=14500, name='gbk26_q10')
    f.arrow_axes(-0.5, 8.9, -2.6, 1.7, xl='$t$', yl='$v(t)$')
    pts = [(0, 0), (1, 1), (2, 1), (3, 0), (4, -2), (5, 0), (6, 1), (8, 0)]
    for a, b in zip(pts[:-1], pts[1:]):
        f.line(a, b, lw=LW_CURVE)
    f.dashed((0, 1), (6, 1))
    for t in (1, 2, 6):
        f.dashed((t, 0), (t, 1))
    f.dashed((0, -2), (4, -2)); f.dashed((4, 0), (4, -2))
    tk(f, '$1$', (0, 1), -6, 0); tk(f, '$-2$', (0, -2), -10, 0)
    tk(f, '$1$', (1, 0), 0, -8); tk(f, '$2$', (2, 0), 0, -8); tk(f, '$3$', (3, 0), -6, -8)
    tk(f, '$4$', (4, 0), 0, 8); tk(f, '$5$', (5, 0), 3, -8); tk(f, '$6$', (6, 0), 0, -8); tk(f, '$8$', (8, 0), 0, -8)
    f.ngd_on((6.3, 0), (7.3, 0), 0.5)
    return f


@reg
def q11():                      # 직선 y=2x/3, 곡선 y=kx^2, 직선 x=2 : 넓이 A, B
    k = 0.5
    f = mk((-1.2, 3.9), (-1.1, 3.4), w_hwp=13500, name='gbk26_q11')
    f.arrow_axes(-0.9, 3.5, -0.8, 3.1)
    xc = 2 / (3 * k)
    xs = np.linspace(0, xc, 200)
    f.fill(xs, 2 * xs / 3, k * xs ** 2)
    xs = np.linspace(xc, 2, 200)
    f.fill(xs, k * xs ** 2, 2 * xs / 3)
    f.curve(lambda x: k * x * x, -0.9, 2.4)
    f.line((-0.9, -0.6), (2.9, 2 * 2.9 / 3), lw=LW_LINE)
    f.line((2, -0.45), (2, 2.7), lw=LW_LINE)
    f.text('$x=2$', (2, -0.45), 0, -8)
    f.text('$y=kx^{2}$', (2.1, 3.0), 0, 0, ha='right', fs=9.5)
    f.text('$y=\\frac{2}{3}x$', (2.9, 2 * 2.9 / 3), 4, -2, ha='left', fs=9.5)
    f.lab_arrow('$A$', (0.95, 0.5), (0.25, 1.15), rad=0.2)
    f.lab_arrow('$B$', (1.76, 1.3), (1.2, 2.1), rad=-0.2)
    f.ngd_on((2.2, 0), (3.1, 0), 0.5)
    return f


@reg
def q12():                      # 포물선 y=-x^2+9 에 내접하는 사다리꼴 ABCD (y를 0.42배로 그림)
    s = 0.42
    f = mk((-5.2, 5.2), (-2.5, 4.9), w_hwp=14500, name='gbk26_q12')
    f.arrow_axes(-4.5, 4.6, -1.0, 4.6)
    f.curve(lambda x: s * (9 - x * x), -3.5, 3.5)
    k = 1.8
    yk = s * (9 - k * k)
    f.ax.fill([-3, 3, k, -k], [0, 0, yk, yk], fc='#D9D9D9', ec='none', zorder=0.6)
    f.line((-3, 0), (-k, yk), lw=LW_LINE); f.line((3, 0), (k, yk), lw=LW_LINE)
    f.line((-k, yk), (k, yk), lw=LW_LINE)
    f.dashed((-k, 0), (-k, yk)); f.dashed((k, 0), (k, yk))
    f.point('A', (-3, 0), -9, 7); f.point('B', (3, 0), 9, 7)
    f.point('D', (-k, yk), -9, 4); f.point('C', (k, yk), 9, 4)
    tk(f, '$-3$', (-3, 0), 0, -9); tk(f, '$3$', (3, 0), 0, -9)
    tk(f, '$-k$', (-k, 0), 0, -9); tk(f, '$k$', (k, 0), 0, -9)
    tk(f, '$9$', (0, s * 9), -7, 0)
    f.text('$y=-x^{2}+9$', (1.6, -2.0), 0, 0, ha='center', fs=9.5)
    f.ngd_on((-4.3, 0), (-3.4, 0), 0.5)
    return f


# ============================================================ 해설 그림
@reg
def q07s():                     # y=x^3-3x^2 와 y=-4
    h = lambda x: x ** 3 - 3 * x ** 2
    f = mk((-1.9, 7.6), (-5.0, 3.0), w_hwp=13000, name='gbk26_q07s')
    f.arrow_axes(-1.5, 4.2, -4.7, 2.6, origin=False)
    f.text('O', (0, 0), -7, 9, roman=True)
    f.curve(h, -0.85, 3.2)
    f.dashed((0, -4), (6.4, -4)); f.dashed((2, 0), (2, -4))
    tk(f, '$2$', (2, 0), 0, 8)
    tk(f, '$-4$', (0, -4), -10, 0)
    f.text('$y=x^{3}-3x^{2}$', (3.2, h(3.2)), 4, 0, ha='left', fs=9.5)
    f.text('$y=-k-1$', (6.4, -4), 0, 8, ha='right', fs=9.5)
    f.ngd_on((-1.4, 0), (-0.5, 0), 0.5)
    return f


@reg
def q13s():                     # f=(3/4)(x-1)^2-1, y=2
    fx = lambda x: 0.75 * (x - 1) ** 2 - 1
    f = mk((-2.5, 7.4), (-1.8, 4.3), w_hwp=13500, name='gbk26_q13s')
    f.arrow_axes(-2.0, 4.4, -1.4, 3.9, origin=False)
    xs = np.linspace(-1, 3, 200)
    f.fill(xs, np.full(200, 2.0), fx(xs))
    f.curve(fx, -1.5, 3.5)
    f.line((-2.0, 2), (4.3, 2), lw=LW_LINE)
    f.dashed((-1, 2), (-1, 0)); f.dashed((3, 2), (3, 0)); f.dashed((1, 0), (1, -1))
    tk(f, '$-1$', (-1, 0), -3, -9); tk(f, '$1$', (1, 0), 5, 8); tk(f, '$3$', (3, 0), 0, -9)
    tk(f, '$2$', (0, 2), -6, 8)
    f.text('$y=f(x)$', (3.5, fx(3.5)), 4, 0, ha='left', fs=9.5)
    f.text('$y=2$', (4.3, 2), 4, 0, ha='left', fs=9.5)
    f.ngd_on((-2.0, 2), (-1.45, 2), 0.5)
    return f


@reg
def q14s():                     # f(x)-x 가 주기 4: 호가 직선 y=x 위로 반복
    base = lambda x: -x ** 2 + 7 * x - 5          # 1<=x<=5
    F = lambda x: base(x - 4 * np.floor((x - 1) / 4)) + 4 * np.floor((x - 1) / 4)
    f = mk((-1.7, 14.4), (-1.8, 13.6), w_hwp=13000, name='gbk26_q14s')
    f.arrow_axes(-1.3, 10.7, -1.4, 12.2)
    f.line((0, 0), (10.5, 10.5), lw=LW_LINE)
    f.curve(F, 0, 1 - 1e-6)
    f.curve(F, 1, 5 - 1e-6)
    f.curve(F, 5, 9 - 1e-6)
    xs = np.linspace(1, 5, 200)
    f.fill(xs, F(xs), xs)
    for t in (1, 5, 9):
        f.dashed((t, 0), (t, t))
        tk(f, f'${t}$', (t, 0), 0, -9)
    f.text('$y=x$', (10.5, 10.5), 4, -2, ha='left', fs=9.5)
    f.text('$y=f(x)$', (7.5, F(7.5)), 0, 9, fs=9.5)
    f.ngd_on((6.2, 0), (8.2, 0), 0.5)
    return f


@reg
def q15s():                     # f, g, x+y=2, y=x
    fx = lambda x: x ** 3 / 2 + 2
    gx = lambda x: np.cbrt(2 * (x - 2))
    f = mk((-4.3, 7.6), (-4.2, 4.7), w_hwp=13500, name='gbk26_q15s')
    f.arrow_axes(-3.9, 3.3, -3.9, 4.2)
    poly_x = np.concatenate([np.linspace(-2, 0, 100), np.linspace(0, 2, 50), np.linspace(2, -2, 200)])
    poly_y = np.concatenate([fx(np.linspace(-2, 0, 100)), 2 - np.linspace(0, 2, 50), gx(np.linspace(2, -2, 200))])
    f.ax.fill(poly_x, poly_y, fc='#D9D9D9', ec='none', zorder=0.6)
    f.curve(fx, -2.2, 1.45)
    f.curve(gx, -3.3, 3.5)
    f.line((-1.7, 3.7), (3.7, -1.7), lw=LW_LINE)
    f.dashed((-3.3, -3.3), (3.0, 3.0))
    tk(f, '$2$', (0, 2), -6, 9); tk(f, '$2$', (2, 0), 5, -8)
    f.text('$y=f(x)$', (1.45, fx(1.45)), 4, 5, ha='left', fs=9)
    f.text('$y=g(x)$', (3.5, gx(3.5)), 4, 0, ha='left', fs=9)
    f.text('$x+y=2$', (3.7, -1.7), 4, -3, ha='left', fs=9)
    f.text('$y=x$', (3.0, 3.0), 4, -4, ha='left', fs=9)
    f.ngd_on((-3.7, 0), (-2.6, 0), 0.5)
    return f


@reg
def q16s():                     # g(x), 극값 4개, y를 0.3배로 그림
    s = 0.3
    gl = lambda x: -2 * x ** 3 - 9 * x ** 2 - 12 * x
    gr = lambda x: -8 * x ** 2 + 16 * x
    f = mk((-3.9, 3.6), (-3.0, 4.6), w_hwp=11500, name='gbk26_q16s')
    f.arrow_axes(-3.5, 3.2, -2.6, 4.2, origin=False)
    f.text('O', (0, 0), 7, -9, roman=True)
    f.curve(lambda x: s * gl(x), -3.2, 0)
    f.curve(lambda x: s * gr(x), 0, 2.4)
    f.dashed((0, 8 * s), (1, 8 * s)); f.dashed((1, 0), (1, 8 * s))
    tk(f, '$8$', (0, 8 * s), -6, 0)
    for t, lab in ((-2, '-2'), (-1, '-1')):
        f.dashed((t, 0), (t, s * gl(t)))
        tk(f, f'${lab}$', (t, 0), 0, -9)
    tk(f, '$1$', (1, 0), 3, -9)
    f.text('$y=g(x)$', (-3.7, 4.25), 0, 0, ha='left', fs=9.5)
    f.ngd_on((-3.4, 0), (-2.45, 0), 0.5)
    return f


@reg
def q20s():                     # g(x) = -(x-1)^2(2x-5), y=±1
    s = 0.5
    g = lambda x: -(x - 1) ** 2 * (2 * x - 5)
    f = mk((-1.8, 5.8), (-2.9, 3.6), w_hwp=11000, name='gbk26_q20s')
    f.arrow_axes(-1.2, 3.9, -2.5, 3.2, origin=False)
    f.text('O', (0, 0), -7, -9, roman=True)
    f.curve(lambda x: s * g(x), 0, 3.0)
    f.dashed((0, s), (3.2, s)); f.dashed((0, -s), (3.2, -s))
    f.dashed((2, 0), (2, s))
    tk(f, '$1$', (0, s), -7, 0); f.text('$y=-1$', (3.2, -s), 4, -2, ha='left', fs=9.5)
    tk(f, '$1$', (1, 0), 0, -9); tk(f, '$2$', (2, 0), 0, -9)
    f.text('$y=g(x)$', (3.0, s * g(3.0)), 4, -4, ha='left', fs=9.5)
    f.ngd_on((-1.1, 0), (-0.3, 0), 0.5)
    return f


@reg
def q21s():                     # f(x)=x^4-6x^2+6, y=6
    s = 0.5
    fx = lambda x: x ** 4 - 6 * x ** 2 + 6
    r3 = np.sqrt(3)
    f = mk((-3.5, 5.7), (-2.9, 4.9), w_hwp=13000, name='gbk26_q21s')
    f.arrow_axes(-3.1, 3.4, -2.2, 4.4, origin=False)
    f.text('O', (0, 0), 7, 9, roman=True)
    f.curve(lambda x: s * fx(x), -2.5, 2.5)
    f.dashed((-2.5, 6 * s), (2.5, 6 * s))
    f.dashed((r3, 0), (r3, -3 * s)); f.dashed((-r3, 0), (-r3, -3 * s)); f.dashed((0, -3 * s), (r3, -3 * s))
    tk(f, '$6$', (0, 6 * s), -6, 7)
    tk(f, '$-3$', (0, -3 * s), -10, 0)
    tk(f, '$\\sqrt{3}$', (r3, -3 * s), 0, -10)
    tk(f, '$-\\sqrt{3}$', (-r3, -3 * s), 0, -10)
    f.text('$y=f(x)$', (2.5, s * fx(2.5)), 4, 0, ha='left', fs=9.5)
    f.ngd_on((-3.0, 0), (-2.2, 0), 0.5)
    return f


if __name__ == '__main__':
    names = sys.argv[1:] or list(OUT)
    for n in names:
        print(*OUT[n]())
