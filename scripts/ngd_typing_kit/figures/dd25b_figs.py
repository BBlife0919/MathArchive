# -*- coding: utf-8 -*-
"""동덕여고 2학년 수학Ⅱ 2025 2학기 기말 그림.
문제: q04(f' 그래프) q07(S1,S2) q12(포물선·접선·음영) s2(단답형2) s4(서술형4)
해설: q05s q08s q11s q13s q14s q16s q17s q18s s2s s3s s4s s5s s6s
규칙: 검정 단색(음영은 무채색 회색), 라벨은 평가원 스타일(pyeongga_style.PFig), 변수 이탤릭·점이름 정체, NGD 마크는 직선(축)에 나란히.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 점 마커는 PFig 규칙상 생략하고 안내선+라벨만 유지).
실행: python3 dd25b_figs.py [이름...]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig, LW_CURVE, LW_AX, ARROW_L, ARROW_W

GRAY = '#BDBDBD'

OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUTDIR, f'{name}.png'))
    with open(os.path.join(OUTDIR, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


class G:
    """PFig 래퍼: 논리 좌표(x,y) -> 표시 좌표(x*sx, y*sy). pad=(좌,우,하,상) pt 여백을 한계에 더해 라벨 잘림 방지."""
    def __init__(self, name, w, xr, yr, sx=1.0, sy=1.0, pad=(10, 16, 16, 12)):
        self.sx, self.sy = sx, sy
        w_in = w / 7200.0
        dx0 = (xr[1] - xr[0]) * sx
        dx = dx0 / (1 - (pad[0] + pad[1]) / (72 * w_in))
        ppu = 72 * w_in / dx
        x0 = xr[0] * sx - pad[0] / ppu
        x1 = xr[1] * sx + pad[1] / ppu
        y0 = yr[0] * sy - pad[2] / ppu
        y1 = yr[1] * sy + pad[3] / ppu
        self.f = PFig((x0, x1), (y0, y1), w_hwp=w, name=name)
        self.name = name

    def p(self, x, y):
        return np.array([x * self.sx, y * self.sy], float)

    def _arrow(self, p, q):
        d = np.array(q, float) - np.array(p, float); d /= np.hypot(*d)
        n = np.array([-d[1], d[0]])
        L = ARROW_L / self.f.pt_per_unit; W = ARROW_W / self.f.pt_per_unit
        tip = np.array(q, float); base = tip - d * L
        back = tip - d * L * 0.78
        from matplotlib.patches import Polygon
        self.f.ax.plot([p[0], q[0]], [p[1], q[1]], color='k', lw=LW_AX, solid_capstyle='butt', zorder=2)
        self.f.ax.add_patch(Polygon([tip, base + n * W / 2, back, base - n * W / 2], closed=True,
                                    fc='k', ec='k', lw=0.2, zorder=3))

    def axes(self, x0, x1, y0, y1, xl='$x$', yl='$y$', origin='O', odx=-6, ody=-8, yaxis=True, xaxis=True):
        if xaxis:
            self._arrow(self.p(x0, 0), self.p(x1, 0))
            if xl:
                self.f.text(xl, self.p(x1, 0), 1, -9, ha='center')
        if yaxis:
            self._arrow(self.p(0, y0), self.p(0, y1))
            if yl:
                self.f.text(yl, self.p(0, y1), 7, 1, ha='center')
        if origin:
            self.f.text(origin, self.p(0, 0), odx, ody, roman=True)

    def curve(self, fn, xa, xb, n=700, lw=LW_CURVE, ls='-', z=2.5):
        xs = np.linspace(xa, xb, n)
        ys = np.array([fn(x) for x in xs], float)
        self.f.ax.plot(xs * self.sx, ys * self.sy, color='k', lw=lw, ls=ls, zorder=z, solid_capstyle='round')

    def shade(self, fup, flo, xa, xb, n=500, fc=GRAY):
        xs = np.linspace(xa, xb, n)
        up = np.array([fup(x) for x in xs], float) * self.sy
        lo = np.array([flo(x) for x in xs], float) * self.sy
        self.f.ax.fill_between(xs * self.sx, lo, up, fc=fc, ec='none', zorder=0.6)

    def seg(self, a, b, **kw):
        self.f.line(self.p(*a), self.p(*b), **kw)

    def dash(self, a, b):
        self.f.dashed(self.p(*a), self.p(*b))

    def lab(self, text, xy, dx=0, dy=0, **kw):
        self.f.text(text, self.p(*xy), dx, dy, **kw)

    def ngd(self, a, b, frac=0.5):
        self.f.ngd_on(self.p(*a), self.p(*b), frac)

    def save(self):
        return _save(self.f, self.name)


OUT = {}


def reg(fn):
    OUT[fn.__name__] = fn
    return fn


# ============================================================ 문제 그림
@reg
def q04():
    # y=f'(x). x<=d: 극값 기울기 0 + 코사인 호 곡률의 5차 조각(C2). x>=d: 한 개의 3차식 p(x-d)^2(x-e)
    # (d 에서 접하고 e 에서 통과, d~e 는 아래로 볼록한 매끈한 곡선). 이음매 d 에서 값·1계·2계 도함수가 모두 같다.
    # 영점 a=0, b=1.3, c=3.5, d=5.0(접함), e=6.7 이 정확히 맞도록 극값 위치를 최적화해 둔 값.
    from scipy.interpolate import BPoly
    d_, e_, xend, yend = 5.0, 6.7, 7.05, 2.3
    pc = yend / ((xend - d_) ** 2 * (xend - e_))
    kx = np.array([-0.55, 0.646, 1.965, 4.299, d_])
    ky = np.array([2.3, -2.0, 1.7, -0.55, 0.0])
    dy = [-3.764, 0, 0, 0, 0]
    h = np.diff(kx)
    dd = np.zeros(len(kx))
    for i in range(1, len(kx) - 1):
        amps = [abs(ky[i] - ky[i - 1]) / 2 * (np.pi / h[i - 1]) ** 2, abs(ky[i + 1] - ky[i]) / 2 * (np.pi / h[i]) ** 2]
        dd[i] = (1 if ky[i] < min(ky[i - 1], ky[i + 1]) else -1) * np.mean(amps)
    dd[0], dd[-1] = 2.0, 2 * pc * (d_ - e_)
    left = BPoly.from_derivatives(kx, [[ky[i], dy[i], dd[i]] for i in range(len(kx))])
    fn = lambda x: float(left(x)) if x <= d_ else pc * (x - d_) ** 2 * (x - e_)
    g = G('dd25b_q04', 14500, (-0.9, 7.6), (-2.3, 2.7))
    g.curve(fn, -0.55, xend, n=1200)
    g.axes(-0.9, 7.5, 0, 0, xl='$x$', yl=None, origin=None, yaxis=False)
    g.lab("$y=f\\,'(x)$", (5.2, 1.7))
    # a~e 는 x축 아래에 둔다. 곡선이 지나가지 않는 쪽: a(좌하) b(우하) c(좌하) d(바로 아래) e(우하, 축끝 x와 안 겹치게 가깝게)
    for nm, r, dx, dy_ in (('$a$', 0.0, -4, -11), ('$b$', 1.3, 4, -11), ('$c$', 3.5, -4, -11),
                           ('$d$', 5.0, 0, -12), ('$e$', 6.7, 3, -11)):
        g.lab(nm, (r, 0), dx, dy_)
    g.ngd((1.55, 0), (3.2, 0), 0.5)
    return g.save()


@reg
def q07():
    al, be = 1.0, 5.0
    f = lambda x: (x - al) * (x - be)
    g = G('dd25b_q07', 14000, (-0.8, 6.8), (-4.3, 8.4), 1.0, 0.62)
    g.shade(f, lambda x: 0, 0, al)
    g.shade(lambda x: 0, f, al, be)
    g.curve(f, -0.12, 6.12)                      # 그래프 끝(y≈5.5)보다 y축 화살표(7.8)가 더 길게
    g.axes(-0.8, 6.5, -4.2, 7.8)
    g.lab('$S_1$', (0.40, 0.62))
    g.lab('$S_2$', (3.0, -1.7))
    g.lab('$\\alpha$', (al, 0), -7, -9)
    g.lab('$\\beta$', (be, 0), 8, -9)
    g.lab('$f(x)=(x-\\alpha)(x-\\beta)$', (3.6, 6.9), fs=8)
    g.ngd((5.2, 0), (6.4, 0), 0.5)
    return g.save()


@reg
def q12():
    c = lambda x: -(x - 2) ** 2 + 2
    l = lambda x: -2 * x + 7
    g = G('dd25b_q12', 13500, (-0.9, 8.6), (-5.0, 9.6), 1.0, 0.56)
    g.shade(l, c, 0, 3)
    g.curve(c, -0.15, 4.3)
    g.curve(l, -0.15, 4.5)                       # 접선을 더 길게(x축 아래까지)
    g.axes(-0.9, 8.2, -4.6, 9.0)                 # y축을 그래프·접선 끝보다 길게
    g.lab('A', (3, 1), 9, 3)
    g.lab('$l$', (4.5, l(4.5)), 8, -4)
    g.lab('$y=-(x-2)^2+2$', (3.3, 4.4), 0, 0, ha='left', fs=8.5)
    g.ngd((4.8, 0), (7.6, 0), 0.5)
    return g.save()


@reg
def s2():
    a, b = 0.2, 0.8
    f = lambda x: a * x * x + b
    gg = lambda x: np.sqrt((x - b) / a) if x >= b else 0.0
    g = G('dd25b_s2', 13000, (-0.6, 5.0), (-0.6, 4.6))
    xs = np.linspace(0, 1, 300)
    g.f.ax.fill_between(xs, 0, [f(x) for x in xs], fc=GRAY, ec='none', zorder=0.6)
    g.f.ax.fill_between(xs, 0, [gg(x) for x in xs], fc='white', ec='none', zorder=0.8)
    g.shade(gg, f, 1, 4)
    g.curve(f, 0, 4.0)
    g.curve(gg, b, 4.0)
    g.axes(-0.5, 4.8, -0.5, 4.5)
    g.dash((1, 0), (1, 1)); g.dash((4, 0), (4, 4))
    g.lab('$1$', (1, 0), 5, -9); g.lab('$4$', (4, 0), 0, -9)
    g.lab('$y=g(x)$', (1.8, 3.4), 0, 0, ha='right')
    g.lab('$y=f(x)$', (3.85, 1.5), 0, 0, ha='right')
    g.lab('$A$', (0.42, 0.5)); g.lab('$B$', (2.55, 2.5))
    g.ngd((1.6, 0), (3.7, 0), 0.5)
    return g.save()


@reg
def s4():
    f = lambda x: 9 - x * x
    g = G('dd25b_s4', 13500, (-4.4, 6.6), (-3.6, 12.8), 1.0, 0.6)
    t = 1.7
    g.f.ax.fill([-3 * g.sx, 3 * g.sx, t * g.sx, -t * g.sx], [0, 0, f(t) * g.sy, f(t) * g.sy], fc=GRAY, ec='none', zorder=0.6)
    g.curve(f, -3.35, 3.35)
    g.axes(-4.2, 6.3, -3.2, 12.2)               # y축을 포물선 끝보다 위아래로 길게
    g.seg((-t, f(t)), (t, f(t)))
    g.seg((-3, 0), (-t, f(t))); g.seg((3, 0), (t, f(t)))
    g.lab('A', (-3, 0), -6, -9); g.lab('B', (3, 0), 7, -9)
    g.lab('C', (t, f(t)), 9, 4); g.lab('D', (-t, f(t)), -9, 4)
    g.lab('$y=9-x^2$', (3.0, 3.6), 0, 0, ha='left')
    g.ngd((3.6, 0), (6.1, 0), 0.5)
    return g.save()


# ============================================================ 해설 그림
@reg
def q05s():
    h = lambda x: 2 * x ** 3 - 3 * x ** 2 - 12 * x
    g = G('dd25b_q05s', 14000, (-3.0, 4.2), (-23, 12), 1.0, 0.17)
    g.axes(-2.6, 3.9, -22, 10.5)
    g.curve(h, -2.05, 3.55)
    g.dash((-2.3, 7), (-1, 7)); g.dash((-2.3, -20), (2, -20))
    g.dash((-1, 0), (-1, 7)); g.dash((2, 0), (2, -20))
    g.lab('$-1$', (-1, 0), -9, -9); g.lab('$2$', (2, 0), 7, 8)
    g.lab('$7$', (-2.3, 7), -8, 0); g.lab('$-20$', (-2.3, -20), -12, 0)
    g.lab('$y=h(x)$', (1.9, 7.6), 0, 0)
    g.ngd((2.6, 0), (3.7, 0), 0.5)
    return g.save()


@reg
def q08s():
    h = lambda x: -x ** 4 - (8 / 3) * x ** 3
    g = G('dd25b_q08s', 14500, (-3.6, 3.8), (-6.4, 7.4), 1.0, 0.42)
    g.axes(-3.4, 3.4, -6.0, 6.9)
    g.curve(h, -2.9, 1.05)
    g.dash((-3.0, 16 / 3), (-2, 16 / 3)); g.dash((-2, 0), (-2, 16 / 3))
    g.lab('$-2$', (-2, 0), 0, -9)
    g.lab('$\\frac{16}{3}$', (-3.0, 16 / 3), -9, 0)
    g.lab('$y=-x^4-\\frac{8}{3}x^3$', (0.45, 3.2), 0, 0, ha='left', fs=8.5)
    g.ngd((1.8, 0), (3.2, 0), 0.5)
    return g.save()


@reg
def q11s():
    h = lambda x: 2 * x ** 3 + 3 * x ** 2 - 12 * x + 4
    g = G('dd25b_q11s', 14500, (-4.2, 3.4), (-9, 30), 1.0, 0.16)
    g.axes(-3.8, 3.0, -8, 28)
    g.curve(h, -3.5, 2.35)
    g.dash((-2, 0), (-2, 24)); g.dash((-2, 24), (-3.6, 24))
    g.dash((1, 0), (1, -3))
    g.dash((-3.6, 4), (2.9, 4))
    g.lab('$24$', (-3.6, 24), -9, 0); g.lab('$-3$', (1, -3), 0, -10); g.lab('$a$', (-3.6, 4), -8, 0)
    g.lab('$-2$', (-2, 0), 0, -9); g.lab('$1$', (1, 0), 9, -9)
    g.lab('$y=h(x)$', (0.45, 21.5), 0, 0, ha='left')
    g.ngd((1.6, 0), (2.8, 0), 0.5)
    return g.save()


@reg
def q13s():
    f = lambda x: (x + 3) ** 2 * (x - 3)
    g = G('dd25b_q13s', 14500, (-4.4, 5.8), (-62, 38), 1.0, 0.075)
    g.shade(lambda x: 0, f, -3, 3)
    g.axes(-4.0, 5.4, -60, 34)
    g.curve(f, -4.0, 3.55)
    g.lab('$-3$', (-3, 0), -3, 9); g.lab('$3$', (3, 0), 7, 8)
    g.lab('$y=f(x)$', (3.7, 26), 0, 0, ha='left')
    g.ngd((3.8, 0), (5.2, 0), 0.5)
    return g.save()


@reg
def q14s():
    p = lambda x: x ** 3 - 3 * x ** 2 + 4
    g = G('dd25b_q14s', 14500, (-1.8, 5.0), (-1.6, 5.6), 1.0, 0.62)
    g.axes(-1.5, 4.7, -1.2, 4.9)
    g.curve(p, 0, 3.1, lw=0.7, ls=(0, (3.2, 2.6)))
    g.curve(p, -1, 0, lw=1.4)
    g.seg((0, 4), (2, 4), lw=1.4)
    g.dash((2, 0), (2, 4))
    g.lab('$4$', (0, 4), -8, 0)
    g.lab('$-1$', (-1, 0), 0, -10); g.lab('$2$', (2, 0), 5, -9)
    g.lab('$y=f(x)$', (0.95, 4), 0, 10, ha='left')
    g.lab('$y=p(x)$', (3.0, 2.4), 0, 0, ha='left')
    g.ngd((3.2, 0), (4.5, 0), 0.5)
    return g.save()


@reg
def q16s():
    f = lambda x: x ** 4 - 4 * x ** 3 - 2 * x ** 2 + 12 * x + 10
    g = G('dd25b_q16s', 14500, (-2.4, 6.4), (-3, 21), 1.0, 0.25)
    g.axes(-2.1, 5.8, -2, 19.5)
    g.curve(f, -1.75, 3.85)
    g.dash((-2.0, 1), (3.6, 1)); g.dash((1, 0), (1, 17))
    g.dash((-1, 0), (-1, 1)); g.dash((3, 0), (3, 1))
    g.lab('$-1$', (-1, 0), -6, -9); g.lab('$3$', (3, 0), 6, -9); g.lab('$1$', (1, 0), 7, -9)
    g.lab('$1$', (-2.0, 1), -7, 4); g.lab('$17$', (1, 17), 12, 0)
    g.lab('$y=f(x)$', (4.0, 17), 0, 0, ha='left')
    g.ngd((4.1, 0), (5.6, 0), 0.5)
    return g.save()


@reg
def q17s():
    gl = lambda x: x * x / 2 + 3 * x + 2
    fr = lambda x: x ** 3 / 3 - 2 * x ** 2 + 3 * x + 2
    g = G('dd25b_q17s', 14500, (-7.6, 5.4), (-4.4, 5.6), 0.8, 0.8)
    g.axes(-7.2, 4.9, -4.0, 5.0)
    g.curve(gl, -6.4, 0)
    g.curve(fr, 0, 4.2)
    g.dash((-6, 2), (3, 2))
    g.lab('$-6$', (-6, 0), -6, 9); g.lab('$-3$', (-3, 0), 0, 9)
    g.lab('$1$', (1, 0), 0, -9); g.lab('$3$', (3, 0), 0, -9)
    g.lab('$2$', (0, 2), -7, 5)
    g.lab('$-\\frac{5}{2}$', (-3, -2.5), 0, -11)
    g.lab('$y=g(x)$', (-4.6, 4.1), 0, 0)
    g.ngd((-6.9, 0), (-6.2, 0), 0.5)
    return g.save()


@reg
def q18s():
    gl = lambda x: 2 * (x + 2)
    fr = lambda x: (x + 2) * (x - 1) * (x - 4) / 9
    g = G('dd25b_q18s', 14500, (-3.6, 8.6), (-3.4, 8.2), 1.0, 0.55)
    g.axes(-3.2, 8.0, -3.0, 7.8)
    g.curve(gl, -3.0, -2)
    g.curve(fr, -2, 5.8)
    g.lab('$-2$', (-2, 0), -6, 9); g.lab('$1$', (1, 0), 0, -9); g.lab('$4$', (4, 0), -4, -9)
    g.lab('$y=g(x)$', (6.1, 6.6), 0, 0, ha='left')
    g.ngd((5.0, 0), (7.8, 0), 0.5)
    return g.save()


@reg
def s2s():
    a, b = 0.2, 0.8
    f = lambda x: a * x * x + b
    gg = lambda x: np.sqrt((x - b) / a) if x >= b else 0.0
    g = G('dd25b_s2s', 13000, (-0.7, 5.6), (-0.7, 5.0))
    g.axes(-0.5, 5.2, -0.5, 4.8)
    g.curve(f, 0, 4.0); g.curve(gg, b, 4.0)
    g.dash((0, 0), (4.5, 4.5))
    g.dash((1, 0), (1, 1)); g.dash((4, 0), (4, 4)); g.dash((0, 1), (1, 1)); g.dash((0, 4), (4, 4))
    g.lab('$1$', (1, 0), 5, -9); g.lab('$4$', (4, 0), 0, -9)
    g.lab('$\\frac{4}{5}$', (0, b), -10, 3); g.lab('$\\frac{4}{5}$', (b, 0), -6, -14)
    g.lab('$y=g(x)$', (1.0, 4.4), 0, 0, ha='left'); g.lab('$y=f(x)$', (3.9, 1.4), 0, 0, ha='right')
    g.lab('$y=x$', (4.5, 4.5), 4, 2, ha='left')
    g.ngd((1.4, 0), (3.7, 0), 0.5)
    return g.save()


@reg
def s3s():
    h = lambda x: 3 * x ** 4 - 4 * x ** 3 - 12 * x ** 2 + 2.5
    fa = lambda x: abs(h(x))
    g = G('dd25b_s3s', 14500, (-2.0, 3.3), (-3, 36), 1.0, 0.105)
    g.axes(-1.8, 3.0, -2, 34)
    g.curve(fa, -1.7, 2.95)                      # 마지막 영점(x≈2.75) 뒤 다시 올라가는 가지까지(교점 6개)
    g.dash((-1.8, 2.5), (2.9, 2.5))
    g.lab('$-1$', (-1, 0), 0, -9); g.lab('$2$', (2, 0), 0, -9)
    g.lab('$\\frac{5}{2}$', (2.9, 2.5), 9, 8)
    g.lab('$\\frac{59}{2}$', (2, 29.5), 14, 0)
    g.lab('$y=|f(x)|$', (-1.0, 18), 0, 0)
    g.ngd((0.6, 0), (1.5, 0), 0.5)
    return g.save()


@reg
def s4s():
    f = lambda x: 9 - x * x
    g = G('dd25b_s4s', 13500, (-4.4, 6.6), (-3.6, 12.8), 1.0, 0.6)
    t = 1.0
    g.f.ax.fill([-3 * g.sx, 3 * g.sx, t * g.sx, -t * g.sx], [0, 0, f(t) * g.sy, f(t) * g.sy], fc=GRAY, ec='none', zorder=0.6)
    g.curve(f, -3.35, 3.35)
    g.axes(-4.2, 6.3, -3.2, 12.2)               # y축을 포물선 끝보다 위아래로 길게
    g.seg((-t, f(t)), (t, f(t))); g.seg((-3, 0), (-t, f(t))); g.seg((3, 0), (t, f(t)))
    g.dash((t, 0), (t, f(t)))
    g.lab('A', (-3, 0), -6, -9); g.lab('B', (3, 0), 7, -9)
    g.lab('C', (t, f(t)), 9, 4); g.lab('D', (-t, f(t)), -9, 4)
    g.lab('$t$', (t, 0), 5, -9)
    g.ngd((3.6, 0), (6.1, 0), 0.5)
    return g.save()


@reg
def s5s():
    v = lambda t: 3 * t * t - 3
    g = G('dd25b_s5s', 12500, (-0.5, 3.4), (-3.6, 11.4), 1.0, 0.25)
    g.shade(lambda t: 0, v, 0, 1)
    g.shade(v, lambda t: 0, 1, 2)
    g.axes(-0.3, 3.1, -3.3, 10.6, xl='$t$', yl='$v$')
    g.curve(v, 0, 2.1)
    g.dash((2, 0), (2, 9))
    g.lab('$1$', (1, 0), -2, 10); g.lab('$2$', (2, 0), 0, -9); g.lab('$-3$', (0, -3), -11, 0)
    g.lab('$v=v_2(t)$', (0.2, 8.5), 0, 0, ha='left')
    g.ngd((2.2, 0), (3.0, 0), 0.5)
    return g.save()


@reg
def s6s():
    F = lambda x: x ** 3 - 12 * x
    t = 1.0
    g = G('dd25b_s6s', 14500, (-4.4, 6.8), (-18, 18), 1.0, 0.2)
    g.axes(-4.0, 6.4, -17, 17)
    g.curve(F, -3.9, 3.9)
    g.dash((-3.9, F(t)), (4.0, F(t)))
    a = (-t - np.sqrt(48 - 3 * t * t)) / 2
    b = (-t + np.sqrt(48 - 3 * t * t)) / 2
    for x in (a, t, b):
        g.dash((x, 0), (x, F(t)))
    for nm, x in (('$a$', a), ('$t$', t), ('$b$', b)):
        g.lab(nm, (x, F(t)), 0, -11)
    g.lab('$F(t)$', (4.0, F(t)), 3, 0, ha='left')
    g.lab('$y=F(x)$', (4.2, 13.5), 0, 0, ha='left')
    g.ngd((-3.8, 0), (-1.2, 0), 0.5)
    return g.save()


if __name__ == '__main__':
    names = sys.argv[1:] or list(OUT)
    for n in names:
        r = OUT[n]()
        print(n, r['w_hwp'], r['h_hwp'])
