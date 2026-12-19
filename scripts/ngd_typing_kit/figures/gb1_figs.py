# -*- coding: utf-8 -*-
"""광북1 기말대비 프린트 해설 그림: Q6 벤다이어그램, Q8(a)(b) 수직선, Q10 [그림1~4], Q16 수직선, Q19 그래프.
흑백 + 연회색(#D9D9D9) 음영만. 2026-12-17: 평가원 스타일(PFig)로 재작도.
실행: python3 gb1_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE, LW_CURVE
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')
GRAY = '#D9D9D9'
FS = 8.5


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def IT(s):
    """이탤릭(변수·영역명): mathtext는 홑글자를 기본 이탤릭으로 그린다."""
    return f'${s}$'


def _mt(parts):
    """[(텍스트, 이탤릭여부), ...] 조각을 하나의 mathtext 문자열로 합친다."""
    out = ''
    for s, it in parts:
        if it or not any(c.isalpha() for c in s):
            out += s
        else:
            out += r'\mathrm{' + s + '}'
    return '$' + out + '$'


# 구간 끝점 표시(작도보강 C-9): 원본 ms=4.6(open)/3.8(closed) 시각크기 보존용 r_pt
def open_dot(f, p):
    f.open_point(p, r_pt=2.3)


def closed_dot(f, p):
    f.closed_point(p, r_pt=1.9)


def L(f, xs, ys, lw=LW_LINE, z=3):
    f.ax.plot(xs, ys, color='k', lw=lw, zorder=z, solid_joinstyle='miter')


def axis_x(f, x0, x1, y=0.0):
    f.ax.annotate('', xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k', shrinkA=0, shrinkB=0), zorder=2)
    f.ax.annotate('', xy=(x0, y), xytext=(x1, y), arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k', shrinkA=0, shrinkB=0), zorder=2)
    f.text('$x$', (x1, y), 8, -1, fs=FS + 0.5)


def lbl(f, parts, x, y, fs=FS, dy=-10):
    f.text(_mt(parts), (x, y), 0, dy, ha='center', va='top', fs=fs)


def gap_label(f, text_parts, x, y, fs=FS):
    f.text(_mt(text_parts), (x, y), 0, -3, ha='center', va='baseline', fs=fs)


def caption(f, text, x, y, fs=FS):
    f.text_kr(text, (x, y), 0, 0, va='top', fs=fs)


# ---------------------------------------------------------------- Q6 벤다이어그램
def s06():
    f = PFig((-2.0, 2.0), (-1.9, 2.0), w_hwp=11500, name='gb1_s06')
    f.ax.add_patch(FancyBboxPatch((-1.85, -1.75), 3.7, 3.6, boxstyle='round,pad=0,rounding_size=0.22',
                                  fc='none', ec='k', lw=1.0, zorder=2))
    r = 0.95
    ca, cb, cc = (0.0, 0.55), (-0.55, -0.4), (0.55, -0.4)
    for c in (ca, cb, cc):
        f.ax.add_patch(Circle(c, r, fill=False, ec='k', lw=1.0, zorder=3))

    def wb(p, rad):   # 흰 배경(선 끊기)
        f.ax.add_patch(Circle(p, rad, fc='white', ec='none', zorder=5.5))
    # 라벨 자리: U(사각형 위 왼쪽), A(원 위), B(원 왼쪽 아래), C(원 오른쪽 아래)
    ua = (-1.25, 1.85)
    f.ax.add_patch(Rectangle((ua[0] - 0.18, ua[1] - 0.15), 0.36, 0.3, fc='white', ec='none', zorder=5.5))
    f.text(IT('U'), ua, 0, 0, fs=FS + 1)
    pa = (0.0, 0.55 + r)
    wb(pa, 0.2); f.text(IT('A'), pa, 0, 0, fs=FS + 1)
    pb = (-0.55 + r * np.cos(np.radians(225)), -0.4 + r * np.sin(np.radians(225)))
    wb(pb, 0.2); f.text(IT('B'), pb, 0, 0, fs=FS + 1)
    pc = (0.55 + r * np.cos(np.radians(315)), -0.4 + r * np.sin(np.radians(315)))
    wb(pc, 0.2); f.text(IT('C'), pc, 0, 0, fs=FS + 1)
    # 영역 값
    f.text(IT('d'), (-1.4, 1.0), 0, 0, fs=FS + 1)
    f.text(IT('a'), (0.0, 1.0), 0, 0, fs=FS + 1)
    f.text(IT('b'), (-0.55, 0.2), 0, 0, fs=FS + 1)
    f.text(IT('c'), (0.55, 0.2), 0, 0, fs=FS + 1)
    f.text('$1$', (0.0, 0.0), 0, 0, fs=FS + 1)
    f.text('$0$', (-1.05, -0.65), 0, 0, fs=FS + 1)
    f.text('$1$', (0.0, -0.8), 0, 0, fs=FS + 1)
    f.text('$1$', (1.05, -0.65), 0, 0, fs=FS + 1)
    return _save(f, 'gb1_s06')


# ---------------------------------------------------------------- Q8 수직선
def s08(name, a):
    f = PFig((0.9, 15.0), (-2.1, 2.0), w_hwp=15000, name=name)
    axis_x(f, 1.2, 13.6)
    bm4, b, bp4 = 3.0, 7.34, 11.7
    p1, p3 = (4.1, 6.3) if a else (8.4, 10.56)
    # 큰 구간(원본: b 위치에서 V자 홈)
    L(f, [bm4, bm4, 7.14], [0, 1.42, 1.42])
    L(f, [7.14, b, b + 0.2], [1.42, 0.0, 1.42])
    L(f, [b + 0.2, bp4, bp4], [1.42, 1.42, 0])
    # P=[1,3]
    L(f, [p1, p1, p3, p3], [0, 0.88, 0.88, 0])
    for x in (bm4, p1, p3, bp4):
        closed_dot(f, (x, 0))
    open_dot(f, (b, 0))
    sub = lambda s: [('b', True), (s, False)]
    lbl(f, sub('-4'), bm4 - 0.3, 0)
    lbl(f, [('1', False)], p1 + 0.15, 0)
    lbl(f, [('3', False)], p3 - (0 if a else 0.3), 0)
    lbl(f, [('b', True)], b, 0)
    lbl(f, sub('+4'), bp4 + (0 if a else 0.45), 0)
    return _save(f, name)


def _arrow(f, p, q):
    f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=1.0, color='k', shrinkA=0, shrinkB=0), zorder=3)


def _qc_label(f, x, y):
    f.text('$Q^{C}$', (x, y), 0, 0, ha='center', va='center', fs=FS)


def qcl(f, xv, y, gx, xend=0.7, hw=0.8):
    """Q^C 왼쪽: 세로선(xv)→왼쪽으로 가다 라벨 자리에서 끊기고 화살표로 끝"""
    L(f, [xv, xv], [0, y]); L(f, [xv, gx + hw], [y, y])
    _arrow(f, (gx - hw, y), (xend, y)); _qc_label(f, gx, y)


def qcr(f, xv, y, gx, xend=14.0, hw=0.8):
    L(f, [xv, xv], [0, y]); L(f, [xv, gx - hw], [y, y])
    _arrow(f, (gx + hw, y), (xend, y)); _qc_label(f, gx, y)


# ---------------------------------------------------------------- Q10 [그림 1~4]
def s10_1():
    f = PFig((0.2, 14.9), (-3.1, 2.25), w_hwp=15000, name='gb1_s10_1')
    axis_x(f, 0.6, 13.8)
    km2, m1, kp2, five = 2.14, 3.6, 7.94, 12.28
    f.ax.add_patch(Rectangle((m1, 0), kp2 - m1, 0.88, fc=GRAY, ec='none', zorder=1))
    L(f, [km2, km2, 4.5], [0, 0.88, 0.88]); L(f, [5.5, kp2, kp2], [0.88, 0.88, 0])
    L(f, [m1, m1, 7.4], [0, 1.4, 1.4]); L(f, [8.5, five, five], [1.4, 1.4, 0])
    gap_label(f, [('P', True)], 5.0, 0.88); gap_label(f, [('Q', True)], 7.95, 1.4)
    for x in (km2, m1, kp2, five):
        closed_dot(f, (x, 0))
    lbl(f, [('k', True), ('-2', False)], km2 - 0.3, 0); lbl(f, [('-1', False)], m1 + 0.35, 0)
    lbl(f, [('k', True), ('+2', False)], kp2, 0); lbl(f, [('5', False)], five, 0)
    caption(f, '[그림 1]', 7.0, -2.2)
    return _save(f, 'gb1_s10_1')


def s10_2():
    f = PFig((0.2, 14.9), (-3.1, 2.25), w_hwp=15000, name='gb1_s10_2')
    axis_x(f, 0.6, 13.8)
    km2, m1, kp2, five = 3.14, 5.3, 7.46, 11.8
    f.ax.add_patch(Rectangle((km2, 0), m1 - km2, 0.94, fc=GRAY, ec='none', zorder=1))
    qcl(f, m1, 1.48, 2.2); qcr(f, five, 1.48, 13.2, xend=14.4)
    # P
    L(f, [km2, km2, 3.8], [0, 0.94, 0.94]); L(f, [4.8, kp2, kp2], [0.94, 0.94, 0])
    gap_label(f, [('P', True)], 4.3, 0.94)
    for x in (km2, kp2):
        closed_dot(f, (x, 0))
    for x in (m1, five):
        open_dot(f, (x, 0))
    lbl(f, [('k', True), ('-2', False)], km2, 0); lbl(f, [('-1', False)], m1, 0)
    lbl(f, [('k', True), ('+2', False)], kp2, 0); lbl(f, [('5', False)], five, 0)
    caption(f, '[그림 2]', 7.0, -2.2)
    return _save(f, 'gb1_s10_2')


def s10_3():
    f = PFig((0.2, 14.9), (-3.1, 2.25), w_hwp=15000, name='gb1_s10_3')
    axis_x(f, 0.6, 13.8)
    m1, km2, five, kp2 = 2.14, 6.5, 10.82, 12.28
    f.ax.add_patch(Rectangle((km2, 0), five - km2, 0.8, fc=GRAY, ec='none', zorder=1))
    L(f, [m1, m1, 6.0], [0, 1.36, 1.36]); L(f, [7.1, five, five], [1.36, 1.36, 0])
    gap_label(f, [('Q', True)], 6.55, 1.36)
    L(f, [km2, km2, 9.4], [0, 0.8, 0.8]); L(f, [10.4, kp2, kp2], [0.8, 0.8, 0])
    gap_label(f, [('P', True)], 9.9, 0.8)
    for x in (m1, km2, five, kp2):
        closed_dot(f, (x, 0))
    lbl(f, [('-1', False)], m1, 0); lbl(f, [('k', True), ('-2', False)], km2, 0)
    lbl(f, [('5', False)], five - 0.15, 0); lbl(f, [('k', True), ('+2', False)], kp2 + 0.25, 0)
    caption(f, '[그림 3]', 7.0, -2.2)
    return _save(f, 'gb1_s10_3')


def s10_4():
    f = PFig((0.2, 14.9), (-3.1, 2.25), w_hwp=15000, name='gb1_s10_4')
    axis_x(f, 0.6, 13.8)
    m1, km2, five, kp2 = 2.14, 6.5, 10.82, 12.28
    f.ax.add_patch(Rectangle((five, 0), kp2 - five, 0.88, fc=GRAY, ec='none', zorder=1))
    qcl(f, m1, 1.56, 2.0); qcr(f, five, 1.56, 12.6, xend=14.2)
    L(f, [km2, km2, 9.4], [0, 0.88, 0.88]); L(f, [10.4, kp2, kp2], [0.88, 0.88, 0])
    gap_label(f, [('P', True)], 9.9, 0.88)
    for x in (m1, km2, kp2):
        closed_dot(f, (x, 0))
    open_dot(f, (five, 0))
    lbl(f, [('-1', False)], m1, 0); lbl(f, [('k', True), ('-2', False)], km2, 0)
    lbl(f, [('5', False)], five - 0.15, 0); lbl(f, [('k', True), ('+2', False)], kp2 + 0.25, 0)
    caption(f, '[그림 4]', 7.0, -2.2)
    return _save(f, 'gb1_s10_4')


# ---------------------------------------------------------------- Q16 수직선
def s16():
    f = PFig((-1.3, 7.2), (-1.5, 1.4), w_hwp=14000, name='gb1_s16')
    axis_x(f, -0.9, 6.1)
    a, m2, six, b = 0.0, 1.44, 3.8, 5.08
    f.ax.add_patch(Rectangle((a, 0), b - a, 1.12, fc=GRAY, ec='k', lw=1.0, zorder=1))
    for x in (a, m2, six, b):
        closed_dot(f, (x, 0))
    lbl(f, [('3-', False), ('k', True)], a - 0.15, 0); lbl(f, [('-2', False)], m2 + 0.12, 0)
    lbl(f, [('6', False)], six, 0); lbl(f, [('3+', False), ('k', True)], b + 0.05, 0)
    return _save(f, 'gb1_s16')


# ---------------------------------------------------------------- Q19 그래프
def s19():
    f = PFig((-1.0, 6.1), (-1.4, 5.8), w_hwp=11000, name='gb1_s19')
    f.ax.annotate('', xy=(5.2, 0), xytext=(-0.8, 0), arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k', shrinkA=0, shrinkB=0))
    f.ax.annotate('', xy=(0, 5.0), xytext=(0, -0.5), arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k', shrinkA=0, shrinkB=0))
    f.text('$x$', (5.2, 0), 7, -3, fs=FS + 0.5)
    f.text('$y$', (0, 5.0), -6, 3, fs=FS + 0.5)
    f.text('O', (0, 0), -5, -6, fs=FS, ha='right', va='top', roman=True)
    f.dashed((0, 1), (3, 1)); f.dashed((3, 0), (3, 1)); f.dashed((4, 0), (4, 1))
    xs = np.linspace(0, 3, 200)
    L(f, xs, -xs ** 2 / 3 + 4, lw=LW_CURVE)
    L(f, [3, 4], [0, 1], lw=LW_CURVE)
    closed_dot(f, (0, 4)); open_dot(f, (3, 1)); closed_dot(f, (3, 0)); closed_dot(f, (4, 1))
    f.text('$4$', (0, 4), -6, 0, fs=FS, ha='right')
    f.text('$1$', (0, 1), -6, 0, fs=FS, ha='right')
    f.text('$3$', (3, 0), 0, -8, fs=FS, va='top')
    f.text('$4$', (4, 0), 0, -8, fs=FS, va='top')
    f.text('$y=f(x)$', (2.85, 2.05), 0, 0, fs=FS, ha='left')
    return _save(f, 'gb1_s19')


if __name__ == '__main__':
    out = [s06(), s08('gb1_s08a', True), s08('gb1_s08b', False), s10_1(), s10_2(), s10_3(), s10_4(), s16(), s19()]
    for o in out:
        print(o['name'], o['w_hwp'], o['h_hwp'])
