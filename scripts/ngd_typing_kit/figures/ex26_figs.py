# -*- coding: utf-8 -*-
"""2026 2학기 미적분Ⅰ 정기시험 2차 그림.
문제: q06(평균값 정리 그래프)
해설: q05s q06s q08s q12s q16s q17s s3s
규칙: 검정 단색(음영은 무채색 회색), 라벨은 평가원 스타일(pyeongga_style.PFig), 변수 이탤릭·점이름 정체, NGD 마크는 직선(축)에 나란히.
2026-12-17: dd25b_figs.G 가 PFig 기반으로 전환되어 이 파일은 재사용만으로 자동 전환됨(별도 포팅 불필요, 재실행만 확인).
실행: python3 ex26_figs.py [이름...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from dd25b_figs import G, GRAY

OUT = {}


def reg(fn):
    OUT[fn.__name__] = fn
    return fn


# ---- q06 : f'(x) = -k (x-p1)(x-p2)(x-p3)(x-b),  a<p1 이고 f(a)=f(b)
P1, P2, P3, B = -1.7, -0.42, 1.02, 2.7
_poly = -np.poly1d([1.0]) * np.poly1d([1, -P1]) * np.poly1d([1, -P2]) * np.poly1d([1, -P3]) * np.poly1d([1, -B])
_F0 = np.polyint(_poly)
# f(p2) = -0.35 가 되도록 상수·배율 조정(그림 모양 맞춤)
_sc = 1.0
_const = 0.0


def _setup():
    global _sc, _const
    # 높이 목표: f(P1) ≈ -2.0(깊은 골), f(P2) ≈ -0.5(작은 봉우리), f(P3) ≈ -1.6, f(B) ≈ +1.6
    v = [_F0(x) for x in (P1, P2, P3, B)]
    _sc = (1.6 - (-2.0)) / (v[3] - v[0])
    _const = -2.0 - _sc * v[0]


_setup()


def f6(x):
    return _sc * _F0(x) + _const


def _find_a():
    fb = f6(B)
    lo, hi = -6.0, P1
    for _ in range(80):
        mid = (lo + hi) / 2
        if f6(mid) > fb:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


A6 = _find_a()


def _graph6(name, w):
    g = G(name, w, (A6 - 0.6, 5.7), (-3.5, 3.4), 1.0, 1.0)
    g.axes(A6 - 0.5, 4.5, -3.0, 3.0, odx=8, ody=9)
    xend = 3.3
    g.curve(f6, A6, xend, n=900)
    fa = f6(A6)
    g.dash((A6, 0), (A6, fa))
    g.dash((B, 0), (B, f6(B)))
    g.lab('$a$', (A6, 0), -6, -10)
    g.lab('$b$', (B, 0), 3, -10)
    g.lab('$y=f(x)$', (3.3, 1.5), 4, 0, ha='left')
    return g, fa


@reg
def q06():
    g, fa = _graph6('ex26_q06', 14000)
    g.ngd((-1.9, 0), (-0.9, 0), 0.5)
    return g.save()


@reg
def q06s():
    g, fa = _graph6('ex26_q06s', 14000)
    g.dash((A6, fa), (B, fa))
    for x in (P1, P2, P3):
        g.seg((x - 0.45, f6(x)), (x + 0.45, f6(x)), lw=0.7)
    g.lab('$c_1$', (P1, f6(P1)), 0, -10)
    g.lab('$c_2$', (P2, f6(P2)), -5, -10)
    g.lab('$c_3$', (P3, f6(P3)), 0, -10)
    g.ngd((-1.9, 0), (-0.9, 0), 0.5)
    return g.save()


@reg
def q05s():
    f = lambda x: x ** 3 - 3 * x + 3
    g = G('ex26_q05s', 12000, (-2.9, 4.9), (-1.0, 8.2), 1.0, 0.75)
    g.axes(-2.6, 3.9, -0.8, 7.7, odx=8, ody=-8)
    g.curve(f, -2.15, 2.25)
    g.dash((-1, 0), (-1, 5)); g.dash((0, 5), (-1, 5))
    g.lab('$-1$', (-1, 0), -2, -10)
    g.lab('$5$', (0, 5), 8, 0)
    g.lab('$y=f(x)$', (2.25, f(2.25)), 6, 0, ha='left')
    g.ngd((0.3, 0), (1.5, 0), 0.5)
    return g.save()


@reg
def q08s():
    f = lambda x: abs(x * x - x)
    g = G('ex26_q08s', 12500, (-0.8, 5.8), (-1.0, 7.0), 1.0, 0.5)
    g.shade(f, lambda x: 0, 0, 3)
    g.curve(f, -0.2, 3.0)
    g.axes(-0.6, 4.2, -0.5, 6.6)
    g.dash((3, 0), (3, 6))
    g.lab('$1$', (1, 0), 0, -10)
    g.lab('$3$', (3, 0), 0, -10)
    g.lab('$6$', (0, 6), -7, 0)
    g.lab('$y=|x^2-x|$', (3.1, 4.2), 4, 0, ha='left', fs=8.5)
    g.ngd((1.3, 0), (2.5, 0), 0.5)
    return g.save()


@reg
def q12s():
    h = lambda x: -3 * x ** 4 + 24 * x ** 2
    g = G('ex26_q12s', 13000, (-3.9, 5.6), (-16, 62), 1.0, 0.07)
    g.axes(-3.5, 3.6, -14, 58)
    g.curve(h, -2.93, 2.93)
    g.dash((-2, 48), (2, 48))
    g.dash((-2, 0), (-2, 48)); g.dash((2, 0), (2, 48))
    g.lab('$-2$', (-2, 0), -3, -10)
    g.lab('$2$', (2, 0), 3, -10)
    g.lab('$48$', (0, 48), -9, 9)
    g.lab('$y=h(x)$', (2.4, 42), 6, 0, ha='left')
    g.ngd((0.5, 0), (1.5, 0), 0.5)
    return g.save()


@reg
def q16s():
    c = lambda x: abs(x * x - 4 * x)
    l = lambda x: x
    g = G('ex26_q16s', 13000, (-0.9, 7.2), (-0.9, 6.6), 1.0, 1.0)
    g.shade(c, l, 0, 3)
    g.shade(l, c, 3, 5)
    g.curve(c, -0.45, 5.15)
    g.curve(l, -0.45, 5.9)
    g.axes(-0.8, 6.4, -0.6, 6.2, odx=8, ody=-8)
    g.dash((3, 0), (3, 3)); g.dash((5, 0), (5, 5))
    g.lab('$3$', (3, 0), 0, -10)
    g.lab('$4$', (4, 0), 0, -10)
    g.lab('$5$', (5, 0), 0, -10)
    g.lab('$y=x$', (5.9, 5.9), 5, 0, ha='left')
    g.lab('$y=|x(x-4)|$', (1.0, 5.6), 0, 0, ha='left', fs=8.5)
    g.ngd((0.9, 0), (2.5, 0), 0.5)
    return g.save()


@reg
def q17s():
    f = lambda x: x ** 3 - 4 * x
    h = lambda x: -2 * x * (x - 2) * (x - 4)
    fn = lambda x: f(x) if x <= 2 else h(x)
    g = G('ex26_q17s', 14000, (-3.3, 6.6), (-5.8, 7.4), 1.0, 0.55)
    g.axes(-3.0, 5.2, -4.2, 7.0)
    g.curve(fn, -2.45, 2.0)
    g.curve(fn, 2.0, 4.38)
    g.lab('$-2$', (-2, 0), -5, 9)
    g.lab('$2$', (2, 0), 4, -10)
    g.lab('$4$', (4, 0), -4, -10)
    g.lab('$y=g(x)$', (3.9, 6.3), 0, 0, ha='left')
    g.ngd((-1.8, 0), (-0.7, 0), 0.5)
    return g.save()


@reg
def s3s():
    f = lambda x: x ** 3 - 6 * x ** 2 + 9 * x + 1
    g = G('ex26_s3s', 12500, (-0.9, 6.4), (-1.0, 8.2), 1.0, 0.75)
    g.axes(-0.6, 5.0, -0.6, 7.7)
    g.curve(f, -0.08, 4.25)
    g.dash((0, 5), (4.2, 5))
    g.lab('$M$', (0, 5), -8, 0)
    g.lab('$y=f(x)$', (4.25, f(4.25)), 6, 0, ha='left')
    g.ngd((1.8, 0), (3.4, 0), 0.5)
    return g.save()


if __name__ == '__main__':
    names = sys.argv[1:] or list(OUT)
    for n in names:
        r = OUT[n]()
        print(n, r['w_hwp'], r['h_hwp'])
