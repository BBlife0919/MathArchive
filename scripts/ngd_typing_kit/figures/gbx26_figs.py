# -*- coding: utf-8 -*-
"""광명북고 1학년 2026 2학기 기말 공통수학2 그림 — 평가원 스타일(pyeongga_style.PFig).
문제: q14(계단 그림) q17(병렬 저항 회로)
해설: q04s(벤 다이어그램) q05s(유리함수) q08s(무리함수) q15s(세 집합 그래프) q16s(함수 그래프)
규칙: 검정 단색·점 안 찍음·곡선이 가장 굵음·점 이름 로만체·변수 이탤릭(CM). 캔버스=최종 삽입 크기(w_hwp).
      NGD 마크는 직선(축·선분)과 나란히(ngd_on). 구간 끝점은 ○/●.
실행: python3 gbx26_figs.py [이름...]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
from pyeongga_style import PFig, LW_LINE, LW_CURVE, LW_AX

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
    os.makedirs(PNG, exist_ok=True)
    path = os.path.join(PNG, f.name + '.png')
    info = f.save(path)
    with open(os.path.join(PNG, f.name + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(info, fh, ensure_ascii=False)
    return f.name, info['w_hwp'], info['h_hwp']


def tk(f, s, p, dx=0, dy=0):
    f.text(s, p, dx, dy, fs=9.5)


# ============================================================ 문제 그림
@reg
def q14():                      # 직선 y=x 와 y=f(x): f(b)=a, f(c)=b, f(d)=c, f(e)=d
    F = lambda x: 0.08 * x * x + 0.3 * x
    e = 7.0
    d = F(e); c = F(d); b = F(c); a = F(b)
    f = mk((-1.3, 10.4), (-1.1, 9.9), w_hwp=14500, name='gbx26_q14')
    f.arrow_axes(-0.9, 9.8, -0.9, 9.3)
    f.line((0, 0), (9.2, 9.2), lw=LW_LINE)
    f.curve(F, 0, 9.0)
    # 점선: y축의 값 -> 곡선, 곡선 -> x축
    for lv, xv in ((a, b), (b, c), (c, d), (d, e)):
        f.dashed((0, lv), (xv, lv))
        f.dashed((xv, 0), (xv, lv))
    f.dashed((0, e), (e, e))
    f.dashed((e, d), (e, e))
    f.dashed((a, 0), (a, F(a)))
    for nm, v in zip('abcde', (a, b, c, d, e)):
        tk(f, f'${nm}$', (v, 0), 0, -8)
        tk(f, f'${nm}$', (0, v), -7, 0)
    f.text('$y=f(x)$', (8.6, F(8.6)), -3, 9, ha='right', fs=9.5)
    f.text('$y=x$', (9.2, 9.2), 4, 0, ha='left', fs=9.5)
    f.ngd_on((7.5, 0), (8.9, 0), 0.5)
    return f


@reg
def q17():                      # 병렬 연결 회로
    f = mk((-0.5, 5.2), (-0.7, 3.3), w_hwp=8800, name='gbx26_q17')
    W, H = 4.7, 2.6
    x0, x1 = 1.75, 3.0
    for y in (0.0, H):
        f.line((0, y), (x0, y), lw=LW_LINE)
        f.line((x1, y), (W, y), lw=LW_LINE)
        n = 6
        xs = np.linspace(x0, x1, n + 1)
        pts = [(x0, y)]
        for i in range(n):
            xm = (xs[i] + xs[i + 1]) / 2
            pts.append((xm, y + (0.22 if i % 2 == 0 else -0.22)))
        pts.append((x1, y))
        for p, q in zip(pts[:-1], pts[1:]):
            f.line(p, q, lw=LW_LINE)
    f.line((0, 0), (0, H), lw=LW_LINE)
    f.line((W, 0), (W, H), lw=LW_LINE)
    f.text('$R_{1}$', ((x0 + x1) / 2, H + 0.22), 0, 8, fs=10)
    f.text('$R_{2}$', ((x0 + x1) / 2, 0.22), 0, 8, fs=10)
    f.ngd_on((0, 0.3), (0, H - 0.3), 0.5)
    return f


# ============================================================ 해설 그림
@reg
def q04s():                     # n(A∩B∩C)=2, B−A=1, C−A=2 (A는 B∩C 안에 있음)
    f = mk((-3.3, 3.3), (-2.4, 3.0), w_hwp=10500, name='gbx26_q04s')
    ax = f.ax
    ax.add_patch(Rectangle((-3.0, -2.1), 6.0, 4.8, fc='none', ec='k', lw=LW_AX, zorder=2))
    f.text('$U$', (-2.7, -1.75), 0, 0, fs=10)
    ax.add_patch(Circle((-1.0, 0), 1.8, fc='none', ec='k', lw=LW_LINE, zorder=2))
    ax.add_patch(Circle((1.0, 0), 1.8, fc='none', ec='k', lw=LW_LINE, zorder=2))
    ax.add_patch(Circle((0, 0), 0.66, fc='none', ec='k', lw=LW_CURVE, zorder=2))
    f.text('$B$', (-2.35, 1.6), 0, 0, fs=10)
    f.text('$C$', (2.35, 1.6), 0, 0, fs=10)
    f.lab_arrow('$A$', (0.0, 0.66), (0.0, 2.3), rad=0.0)
    tk(f, '$2$', (0, 0), 0, 0)
    tk(f, '$1$', (-1.8, 0), 0, 0)
    tk(f, '$2$', (1.8, 0), 0, 0)
    tk(f, '$0$', (0, -1.05), 0, 0)
    f.ngd_on((0.4, -2.1), (2.2, -2.1), 0.5)
    return f


@reg
def q05s():                     # f(x)=-2/(x-2)+2
    fx = lambda x: 2 - 2 / (x - 2)
    f = mk((-1.6, 6.4), (-2.4, 6.3), w_hwp=11500, name='gbx26_q05s')
    f.arrow_axes(-1.3, 6.0, -2.0, 5.9, origin=False)
    f.text('O', (0, 0), -7, -9, roman=True)
    f.dashed((2, -2.0), (2, 5.7)); f.dashed((-1.3, 2), (5.8, 2))
    f.curve(fx, -1.2, 1.5)
    f.curve(fx, 2.5, 5.7)
    f.dashed((0, 4), (1, 4)); f.dashed((1, 0), (1, 4))
    tk(f, '$1$', (1, 0), 0, -8); tk(f, '$2$', (2, 0), -7, -8)
    tk(f, '$2$', (0, 2), -7, -9); tk(f, '$4$', (0, 4), -7, 0)
    f.text('$y=f(x)$', (2.5, 5.0), 0, 0, ha='left', fs=9.5)
    f.ngd_on((3.5, 0), (5.3, 0), 0.5)
    return f


@reg
def q08s():                     # y=√(2-x)+3
    fx = lambda x: np.sqrt(2 - x) + 3
    f = mk((-6.0, 3.6), (-1.1, 6.8), w_hwp=12500, name='gbx26_q08s')
    f.arrow_axes(-5.6, 3.2, -0.8, 6.4)
    f.curve(fx, -4.6, 2.0)
    f.closed_point((2, 3))
    f.dashed((2, 0), (2, 3)); f.dashed((0, 3), (2, 3))
    tk(f, '$2$', (2, 0), 0, -8); tk(f, '$3$', (0, 3), -7, 0)
    f.text('$y=\\sqrt{2-x}+3$', (-5.4, 4.0), 0, 0, ha='left', fs=9.5)
    f.ngd_on((-4.8, 0), (-3.0, 0), 0.5)
    return f


@reg
def q15s():                     # y=√(1+x), y=√(1-x), 직선 y=x+a (a=-1, 0, 1)
    A = lambda x: np.sqrt(1 + x)
    B = lambda x: np.sqrt(1 - x)
    f = mk((-3.4, 4.2), (-1.7, 3.5), w_hwp=13500, name='gbx26_q15s')
    f.arrow_axes(-3.0, 3.8, -1.4, 3.2, origin=False)
    f.curve(A, -1, 2.3)
    f.curve(B, -2.3, 1)
    f.line((-2.3, -1.3), (1.9, 2.9), lw=LW_LINE)
    f.line((-1.4, -1.4), (2.3, 2.3), lw=LW_LINE)
    f.line((-0.4, -1.4), (2.3, 1.3), lw=LW_LINE)
    f.text('$y=x+a$', (1.9, 2.9), 5, 4, ha='left', fs=9.5)
    f.text('$A$', (2.3, A(2.3)), 8, 3, fs=10)
    f.text('$B$', (-2.3, B(-2.3)), -8, 3, fs=10)
    tk(f, '$-1$', (-1, 0), -12, 8); tk(f, '$1$', (1, 0), 10, -8)
    f.ngd_on((-2.9, 0), (-1.6, 0), 0.5)
    return f


@reg
def q16s():                     # f(x)=4-√(3x) (0≤x<3), x-3 (3≤x≤4)
    g = lambda x: 4 - np.sqrt(3 * x)
    f = mk((-0.8, 5.2), (-0.9, 4.9), w_hwp=11500, name='gbx26_q16s')
    f.arrow_axes(-0.5, 4.8, -0.5, 4.5)
    f.curve(g, 0, 3)
    f.open_point((3, 1))
    f.line((3, 0), (4, 1), lw=LW_CURVE)
    f.closed_point((3, 0)); f.closed_point((4, 1))
    f.closed_point((0, 4))
    f.dashed((0, 2), (4 / 3, 2)); f.dashed((4 / 3, 0), (4 / 3, 2))
    f.dashed((0, 1), (3, 1))
    tk(f, '$1$', (0, 1), -7, 0); tk(f, '$2$', (0, 2), -7, 0); tk(f, '$4$', (0, 4), -7, 0)
    tk(f, '$\\frac{4}{3}$', (4 / 3, 0), 0, -10); tk(f, '$3$', (3, 0), 0, -8); tk(f, '$4$', (4, 0), 4, -8)
    f.text('$y=f(x)$', (1.9, g(1.9)), 9, 8, ha='left', fs=9.5)
    f.ngd_on((0.15, 0), (1.05, 0), 0.5)
    return f


if __name__ == '__main__':
    names = sys.argv[1:] or list(OUT)
    for n in names:
        print(*OUT[n]())
