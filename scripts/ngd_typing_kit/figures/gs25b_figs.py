# -*- coding: utf-8 -*-
"""구성고 2025 2학기 기말(1-2-b) 공통수학2 그림.
 문제 그림: q02(무리함수 그래프) / q04(벤다이어그램) / q05(역함수 관계 그래프)
 해설 그림: s06(유리함수 k=10) / s08(이차함수 a=3) / s13(f(f(x))=f(x)) / s15(g와 직선) / e2(두 곡선) / e3(h의 그래프)
규칙(/타이핑 좌표평면·그래프 그림): 검정 단색, 평가원 스타일(pyeongga_style.PFig), 숫자·변수 이탤릭, 점 이름 로만, 선·글자 겹침 금지.
2026-12-17: 평가원 스타일(PFig)로 재작도. 교점·극값 등 일반 점은 라벨만(점 마커 생략), 조각함수 정의역 끝점(폐구간)은
closed_point 유지(s08, e3 — NGD 킷 규칙 C-9: 정의역 끝점 포함 여부 표시는 '점 없음' 규칙의 예외).
실행: python3 gs25b_figs.py"""
import os, json
import numpy as np
from scipy.interpolate import PchipInterpolator
from pyeongga_style import PFig, LW_CURVE, LW_AX, ARROW_L, ARROW_W
from matplotlib.patches import FancyBboxPatch, Polygon

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def P(x, y):
    return np.array([x, y], float)


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def _arrow(f, p, q):
    p, q = np.array(p, float), np.array(q, float)
    d = q - p; d /= np.hypot(*d)
    n = np.array([-d[1], d[0]])
    L = ARROW_L / f.pt_per_unit; W = ARROW_W / f.pt_per_unit
    tip = q; base = tip - d * L
    back = tip - d * L * 0.78
    f.ax.plot([p[0], q[0]], [p[1], q[1]], color='k', lw=LW_AX, solid_capstyle='butt', zorder=2)
    f.ax.add_patch(Polygon([tip, base + n * W / 2, back, base - n * W / 2], closed=True,
                           fc='k', ec='k', lw=0.2, zorder=3))


def axes(f, x0, x1, y0, y1, xl='$x$', yl='$y$', org=True):
    _arrow(f, (x0, 0), (x1, 0))
    _arrow(f, (0, y0), (0, y1))
    f.text(xl, (x1, 0), 7, -3)
    f.text(yl, (0, y1), 7, 2)
    if org:
        f.text('O', (0, 0), -6, -7, ha='right', va='top', roman=True)


def curve(f, xs, ys, lw=LW_CURVE, ls='-', z=3):
    f.ax.plot(xs, ys, color='k', lw=lw, ls=ls, solid_capstyle='round', zorder=z)


# ---------------------------------------------------------------- 문제 2: y=sqrt(-x+a)+b
def q02():
    f = PFig((-4.7, 4.9), (-2.2, 3.3), w_hwp=12500, name='gs25b_q02')
    axes(f, -4.4, 4.0, -1.9, 2.6, org=False)
    xs = np.linspace(-4.0, 3.0, 400)
    curve(f, xs, np.sqrt(3 - xs) - 1)
    f.text('O', (0, 0), -6, 6, ha='right', roman=True)
    f.text('$3$', (3, 0), 0, 8)
    f.dashed(P(3, 0), P(3, -1))
    f.dashed(P(0, -1), P(3, -1))
    f.text('$-1$', (0, -1), -4, 0, ha='right')
    f.ngd_on(P(-4.3, 0), P(-1.2, 0), 0.5)
    return _save(f, 'gs25b_q02')


# ---------------------------------------------------------------- 문제 4: 벤다이어그램
def q04():
    f = PFig((-3.9, 3.9), (-2.75, 2.95), w_hwp=14500, name='gs25b_q04')
    ax = f.ax
    ax.add_patch(FancyBboxPatch((-3.6, -2.45), 7.2, 5.1, boxstyle='round,pad=0,rounding_size=0.45',
                                fill=False, ec='k', lw=1.1, zorder=2))
    f.circle(P(-1.0, -0.15), 1.95, lw=1.1)       # P
    f.circle(P(1.35, -0.15), 1.75, lw=1.1)       # Q
    f.circle(P(-1.75, -0.2), 0.78, lw=1.1)       # R
    box = dict(boxstyle='square,pad=0.12', fc='white', ec='none')
    ax.text(-2.55, 2.65, '$U$', ha='left', va='center', fontsize=11, bbox=box, zorder=7)
    ax.text(-1.15, 1.80, '$P$', ha='center', va='center', fontsize=11, bbox=box, zorder=7)
    ax.text(1.55, 1.60, '$Q$', ha='center', va='center', fontsize=11, bbox=box, zorder=7)
    ax.text(-1.55, 0.58, '$R$', ha='center', va='center', fontsize=10.5, bbox=box, zorder=7)
    f.ngd_on(P(-3.6, -2.45), P(3.6, -2.45), 0.5)
    return _save(f, 'gs25b_q04')


# ---------------------------------------------------------------- 문제 5: y=x, f, g (f=g^{-1})
A, Bv, C, D, E = 0.55, 1.15, 1.85, 2.25, 2.5


def _g_interp():
    X = [0, A, Bv, C, E, 2.95]
    Y = [0, Bv, C, D, E, 2.62]
    return PchipInterpolator(X, Y)


def q05():
    f = PFig((-1.0, 4.9), (-0.95, 3.75), w_hwp=16500, name='gs25b_q05')
    axes(f, -0.75, 3.55, -0.6, 3.25, org=False)
    g = _g_interp()
    xs = np.linspace(0, 2.95, 300)
    gy = g(xs)
    curve(f, xs, gy, lw=1.25)                      # y=g(x)
    # y=f(x): 원본대로 x=b, c, e에서 꺾이는 일차함수 3개(+e 이후 가파른 연장). 꼭짓점 (b,a),(c,b),(e,e)
    fx = [0, Bv, C, E, E + 0.2]
    fy = [0, A, Bv, E, E + 0.8]
    curve(f, fx, fy, lw=1.25)
    f.line(P(-0.62, -0.62), P(3.05, 3.05), lw=1.0)    # y=x
    for p, q in [((0, A), (Bv, A)), ((0, Bv), (C, Bv)), ((0, C), (Bv, C)), ((0, D), (C, D)), ((0, E), (E, E)),
                 ((A, 0), (A, Bv)), ((Bv, 0), (Bv, C)), ((C, 0), (C, D)), ((D, 0), (D, D)), ((E, 0), (E, E))]:
        f.dashed(P(*p), P(*q))
    f.text('O', (0, 0), 3, -7, ha='left', va='top', roman=True)
    for t, v, ddy in zip('abcde', (A, Bv, C, D, E), (0, 0, 0, 8, -8)):
        f.text(f'${t}$', (v, 0), 0, -8, va='top')
        f.text(f'${t}$', (0, v), -5, ddy, ha='right')
    f.text('$y=f(x)$', (E + 0.2, E + 0.8), -4, 6, ha='right', fs=9)
    f.text('$y=x$', (3.05, 3.05), 6, 3, ha='left', fs=9)
    f.text('$y=g(x)$', (2.95, 2.62), 6, -2, ha='left', fs=9)
    f.ngd_on(P(2.75, 0), P(3.5, 0), 0.5)
    return _save(f, 'gs25b_q05')


# ---------------------------------------------------------------- 해설 그림 공통: y축 방향 비율(sy) 보정 래퍼
class G:
    """데이터 y좌표를 sy배로 그려 그림 높이를 줄인다(직선의 평행·접선 관계는 그대로 유지)."""

    def __init__(self, name, w, xlim, ylim, sy=1.0):
        self.sy = sy
        self.f = PFig(xlim, (ylim[0] * sy, ylim[1] * sy), w_hwp=w, name=name)

    def Y(self, y):
        return np.asarray(y, float) * self.sy

    def axes(self, x0, x1, y0, y1, org=None):
        sy = self.sy
        _arrow(self.f, (x0, 0), (x1, 0))
        _arrow(self.f, (0, y0 * sy), (0, y1 * sy))
        self.f.text('$x$', (x1, 0), 7, -3)
        self.f.text('$y$', (0, y1 * sy), 7, 3)
        if org:
            self.f.text('O', (0, 0), org[0], org[1], ha=org[2], va='top', roman=True)

    def curve(self, xs, ys, lw=1.3, ls='-'):
        curve(self.f, xs, self.Y(ys), lw=lw, ls=ls)

    def seg(self, p, q, lw=LW_CURVE):
        self.f.line(P(p[0], p[1] * self.sy), P(q[0], q[1] * self.sy), lw=lw)

    def dashed(self, p, q):
        self.f.dashed(P(p[0], p[1] * self.sy), P(q[0], q[1] * self.sy))

    def closed(self, p):
        self.f.closed_point(P(p[0], p[1] * self.sy))

    def lab(self, text, p, dx=0, dy=0, **kw):
        self.f.text(text, (p[0], p[1] * self.sy), dx, dy, **kw)

    def ngd(self, p, q, frac=0.5):
        self.f.ngd_on(P(p[0], p[1] * self.sy), P(q[0], q[1] * self.sy), frac)

    def save(self):
        return _save(self.f, self.f.name)


# ---------------------------------------------------------------- 해설 6: y=3x/(x+1)  (k=10)
def s06():
    g = G('gs25b_s06', 11500, (-4.7, 7.2), (-3.6, 6.4))
    g.axes(-3.6, 5.8, -3.2, 5.0)
    g.dashed(P(-1, -3.0), P(-1, 4.4))
    g.dashed(P(-3.5, 3), P(5.6, 3))
    xr = np.linspace(-0.62, 5.6, 400)
    g.curve(xr, 3 * xr / (xr + 1))
    xl = np.linspace(-3.6, -2.1, 300)
    g.curve(xl, 3 * xl / (xl + 1))
    g.lab('O', (0, 0), 5, -7, ha='left', va='top', roman=True)
    g.lab('$x=-1$', (-1, -3.0), -3, 0, ha='right', fs=9)
    g.lab('$y=3$', (5.6, 3), 0, 7, ha='right', fs=9)
    g.lab(r'$y=\frac{3x}{x+1}$', (6.9, -2.0), 0, 0, ha='right', fs=8.5)
    g.ngd(P(-3.4, 0), P(-1.5, 0), 0.5)
    return g.save()


# ---------------------------------------------------------------- 해설 8: y=(x-3)^2-1, x<=3
def s08():
    g = G('gs25b_s08', 11500, (-1.6, 7.2), (-2.8, 5.4))
    g.axes(-1.2, 5.9, -2.0, 4.1)
    xl = np.linspace(0.95, 3, 200)
    xr = np.linspace(3, 5.05, 200)
    g.curve(xl, (xl - 3) ** 2 - 1, lw=1.8)
    g.curve(xr, (xr - 3) ** 2 - 1, lw=0.8, ls=(0, (3, 2.4)))
    g.closed(P(3, -1))
    g.dashed(P(3, 0), P(3, -1))
    g.lab('O', (0, 0), -5, -6, ha='right', va='top', roman=True)
    g.lab('$3$', (3, 0), 0, 8)
    g.lab('$(3,\\ -1)$', (3, -1), 5, -8, ha='left', fs=9)
    g.ngd(P(0.12, 0), P(1.85, 0), 0.5)
    return g.save()


# ---------------------------------------------------------------- 해설 13: f(f(x))=f(x), f(x)=|2x-8|, y=x
def s13():
    g = G('gs25b_s13', 15000, (-1.6, 12.8), (-2.9, 11.0), sy=0.8)
    g.axes(-1.0, 10.8, -1.6, 9.5)
    g.curve([0, 4, 8], [8, 0, 8], lw=1.4)
    g.seg(P(0, 0), P(9.0, 9.0), lw=0.9)
    g.dashed(P(0, 8), P(8, 8))
    g.dashed(P(0, 8 / 3), P(16 / 3, 8 / 3))
    for xv, yv in ((8 / 3, 8 / 3), (16 / 3, 8 / 3), (8, 8)):
        g.dashed(P(xv, 0), P(xv, yv))
    g.lab('O', (0, 0), -5, -6, ha='right', va='top', roman=True)
    g.lab('$4$', (4, 0), 0, -7, va='top')
    g.lab(r'$\frac{8}{3}$', (8 / 3, 0), 0, -7, va='top')
    g.lab(r'$\frac{16}{3}$', (16 / 3, 0), 3, -7, va='top')
    g.lab('$8$', (8, 0), 3, -7, va='top')
    g.lab('$8$', (0, 8), -5, 0, ha='right')
    g.lab(r'$\frac{8}{3}$', (0, 8 / 3), -5, 0, ha='right')
    g.lab('$y=|2x-8|$', (7.1, 5.6), 12, -4, ha='left', fs=9)
    g.lab('$y=x$', (9.0, 9.0), 5, 3, ha='left', fs=9)
    g.ngd(P(8.5, 0), P(10.1, 0), 0.5)
    return g.save()


# ---------------------------------------------------------------- 해설 15: g와 직선 y=x+k
def s15():
    g = G('gs25b_s15', 15500, (-2.9, 17.4), (-3.6, 11.5), sy=0.8)
    g.axes(-1.0, 11.6, -3.3, 10.0)
    al = 5 + 3 * np.sqrt(2)
    x1 = np.linspace(2, al, 300)
    x2 = np.linspace(al, 10.0, 300)
    g.curve(x1, (x1 - 2) ** 2 / 6 + 0.5, lw=1.5)
    g.curve(x2, np.sqrt(6 * x2 - 3) + 2, lw=1.5)
    g.dashed(P(1.3, -1.7), P(10.0, 7.0))               # y=x-3
    g.dashed(P(1.2, -0.3), P(10.0, 8.5))               # y=x-3/2
    g.dashed(P(5, 0), P(5, 2)); g.dashed(P(0, 2), P(5, 2))
    g.dashed(P(0, 0.5), P(2, 0.5)); g.dashed(P(2, 0), P(2, 0.5))
    g.lab('O', (0, 0), -5, -6, ha='right', va='top', roman=True)
    g.lab('$2$', (2, 0), 4, -7, va='top')
    g.lab('$5$', (5, 0), 0, -7, va='top')
    g.lab('$2$', (0, 2), -5, 8, ha='right')
    g.lab(r'$\frac{1}{2}$', (0, 0.5), -9, 0, ha='right')
    g.lab('$y=g(x)$', (10.0, 10.0), 6, 3, ha='left', fs=9)
    g.lab(r'$y=x-\frac{3}{2}$', (10.0, 8.2), 6, -2, ha='left', fs=9)
    g.lab('$y=x-3$', (10.0, 6.4), 6, -2, ha='left', fs=9)
    g.ngd(P(7.0, 0), P(11.0, 0), 0.5)
    return g.save()


# ---------------------------------------------------------------- 서술형2 해설: k=12
def e2():
    k = 12.0
    g = G('gs25b_e2', 12500, (-4.6, 5.2), (-5.2, 6.0), sy=0.9)
    g.axes(-3.7, 4.0, -4.3, 4.6)
    x1 = np.linspace(-2.6, 1, 400)
    g.curve(x1, 3 - np.sqrt(k * (1 - x1)))
    x2 = np.linspace(-1, 2.6, 400)
    g.curve(x2, np.sqrt(k * (1 + x2)) - 3)
    s3 = np.sqrt(3)
    g.lab('A', (1, 3), 3, 7, ha='left', fs=9.5)
    g.lab('B', (-1, -3), -3, -7, ha='right', fs=9.5)
    g.lab('P', (s3 / 2, s3), 7, -5, ha='left', fs=9.5)
    g.lab('Q', (-s3 / 2, -s3), -7, 5, ha='right', fs=9.5)
    g.lab('$C_{1}$', (-2.6, 3 - np.sqrt(k * 3.6)), -4, -2, ha='right', fs=9.5)
    g.lab('$C_{2}$', (2.6, np.sqrt(k * 3.6) - 3), 4, 2, ha='left', fs=9.5)
    g.lab('O', (0, 0), 8, -7, ha='left', va='top', roman=True)
    g.ngd(P(-3.6, 0), P(-1.6, 0), 0.5)
    return g.save()


# ---------------------------------------------------------------- 서술형3 해설: a=3, b=-5-sqrt(3) 일 때 h(x)
def e3():
    s3 = np.sqrt(3)
    v = 3 + s3                               # f(x+b)의 꼭짓점 x좌표 -b-2
    g = G('gs25b_e3', 12500, (-1.9, 8.2), (-7.0, 7.8), sy=0.55)
    g.axes(-0.6, 6.8, -6.0, 5.4)
    xl = np.linspace(2.05, 3, 200)
    g.curve(xl, -(xl - v) ** 2 + 2, lw=1.7)
    xr = np.linspace(3, 4.8, 200)
    g.curve(xr, (xr - 2) ** 2 - 2, lw=1.7)
    xd1 = np.linspace(3, v + 0.3, 100)
    g.curve(xd1, -(xd1 - v) ** 2 + 2, lw=0.8, ls=(0, (3, 2.4)))
    xd2 = np.linspace(1.3, 3, 100)
    g.curve(xd2, (xd2 - 2) ** 2 - 2, lw=0.8, ls=(0, (3, 2.4)))
    g.closed(P(3, -1))
    g.dashed(P(3, 0), P(3, -1))
    g.dashed(P(0, -1), P(3, -1))
    g.lab('O', (0, 0), -5, 4, ha='right', va='bottom', roman=True)
    g.lab('$a$', (3, 0), 0, 8)
    g.lab('$-1$', (0, -1), -4, 0, ha='right')
    g.lab('$y=h(x)$', (4.8, 7), 6, 0, ha='left', fs=9)
    g.lab('$y=f(x+b)$', (2.05, -5.5), 5, -2, ha='left', fs=8.5)
    g.ngd(P(5.0, 0), P(6.6, 0), 0.5)
    return g.save()


if __name__ == '__main__':
    for fn in (q02, q04, q05, s06, s08, s13, s15, e2, e3):
        print(fn.__name__, fn())
