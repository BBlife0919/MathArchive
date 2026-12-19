"""인쇄물(광북1 Inevitable vol.1/vol.2·실전동형테스트 2회) 본문/해설용 그림 — f(x,y) 도형 문항 3종 (/타이핑 그림 규칙: 검정·STIX·regular, 점이름 로만).
2026-12-17: 평가원 스타일(PFig)로 재작도(점 마커는 PFig 규칙상 생략하고 안내선+라벨만 유지)."""
import os, json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from pyeongga_style import PFig, LW_LINE, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def axes(f, xr, yr, xl='$x$', yl='$y$'):
    ax = f.ax
    ax.annotate('', xy=(xr[1], 0), xytext=(xr[0], 0), arrowprops=dict(arrowstyle='-|>', lw=1.0, color='k'))
    ax.annotate('', xy=(0, yr[1]), xytext=(0, yr[0]), arrowprops=dict(arrowstyle='-|>', lw=1.0, color='k'))
    f.text(xl, (xr[1], 0), 7, -3); f.text(yl, (0, yr[1]), 8, 3)


HAT_L, HAT_R = '/////', '\\\\\\\\\\'


# ------------------------------------------------------------ vol.2 22번 (f(x,y)=y-x^2)
def v2_q():
    f = PFig((-3.6, 3.4), (-1.1, 2.0), w_hwp=16500, name='gbp_v2_q22'); ax = f.ax
    plt.rcParams['hatch.linewidth'] = 0.5
    xl = np.linspace(-1, 0, 100)
    ax.fill_between(xl, 0, xl ** 2, facecolor='none', hatch=HAT_L, edgecolor='k', lw=0, zorder=1)
    axes(f, (-1.9, 2.7), (-0.5, 1.7))
    xs = np.linspace(-1, 1, 200); ax.plot(xs, xs ** 2, color='k', lw=LW_CURVE, zorder=3)
    f.line((-1, -0.4), (-1, 1.4)); f.dashed((-1, 1), (1, 1)); f.dashed((1, 0), (1, 1))
    f.text('O', (0, 0), 6, -8, roman=True); f.text('$-1$', (-1, 0), -3, -9, ha='right', va='top'); f.text('$1$', (1, 0), 4, -9, va='top')
    f.text('$1$', (0, 1), -6, 4, ha='right'); f.text('C', (1, 1), 9, 4, roman=True)
    f.text(r'$\frac{1}{3}$', (-0.5, 0), 0, -17, fs=9.5)
    f.text('$x=-1$', (-1, 1.4), -3, 4, ha='right', va='bottom', fs=9)
    return _save(f, 'gbp_v2_q22')


def v2_s(p=2.5):
    f = PFig((-2.2, 3.6), (-p - 1.0, p + 1.0), w_hwp=15500, name='gbp_v2_s22'); ax = f.ax
    plt.rcParams['hatch.linewidth'] = 0.5
    u = np.linspace(-1, 1, 200)
    ax.fill_between(u, 0, p - u ** 2, facecolor='none', hatch=HAT_L, edgecolor='k', lw=0, zorder=1)
    ax.fill_between(u, u ** 2 - p, 0, facecolor='none', hatch=HAT_R, edgecolor='k', lw=0, zorder=1)
    axes(f, (-1.7, 2.7), (-p - 0.6, p + 0.7), xl='$u$', yl='$y$')
    ax.plot(u, p - u ** 2, color='k', lw=LW_CURVE, zorder=3); ax.plot(u, u ** 2 - p, color='k', lw=LW_CURVE, zorder=3)
    ax.plot(u, u ** 2, color='k', lw=LW_CURVE * 0.75, ls=(0, (3, 2)), zorder=3)
    f.line((-1, -p - 0.3), (-1, p + 0.3)); f.line((1, -p - 0.3), (1, p + 0.3))
    f.dashed((-1, p), (1, p)); f.dashed((-1, -p), (1, -p))
    f.text('O', (0, 0), 6, -8, roman=True); f.text('$-1$', (-1, 0), -3, -9, ha='right', va='top'); f.text('$1$', (1, 0), 4, -9, va='top')
    f.text('$p$', (-1, p), -6, 0, ha='right'); f.text('$-p$', (-1, -p), -6, 0, ha='right')
    f.text('$y=p-u^{2}$', (1, p - 1), 6, 5, ha='left', fs=9); f.text('$y=u^{2}-p$', (1, 1 - p), 6, -5, ha='left', fs=9)
    f.text('$y=u^{2}$', (1, 1), 6, -5, ha='left', fs=9)
    return _save(f, 'gbp_v2_s22')


# ------------------------------------------------------------ 동형 2회 21번 (f(x,y)=y-(2-|x|))
def m_q():
    f = PFig((-2.3, 3.4), (-0.7, 2.9), w_hwp=13000, name='gbp_m21_q'); ax = f.ax
    axes(f, (-1.9, 2.6), (-0.4, 2.7))
    f.line((-1, 1), (0, 2)); f.line((0, 2), (1, 1))
    f.dashed((-1, 0), (-1, 1)); f.dashed((1, 0), (1, 1)); f.dashed((0, 1), (1, 1))
    f.text('O', (0, 0), 6, -8, roman=True); f.text('$-1$', (-1, 0), -3, -9, ha='right', va='top'); f.text('$1$', (1, 0), 4, -9, va='top')
    f.text('$1$', (0, 1), -6, 0, ha='right'); f.text('$2$', (0, 2), -6, 3, ha='right'); f.text('C', (0.6, 1.75), 8, 6, roman=True)
    return _save(f, 'gbp_m21_q')


def m_s():
    f = PFig((-2.4, 9.2), (-3.4, 3.5), w_hwp=19500, name='gbp_m21_s'); ax = f.ax
    plt.rcParams['hatch.linewidth'] = 0.5
    axes(f, (-1.8, 5.2), (-2.6, 2.7))
    # 원래 도형 C
    f.line((-1, 1), (0, 2)); f.line((0, 2), (1, 1)); f.text('C', (-0.55, 1.6), -6, 6, fs=9.5, roman=True)
    # 이동된 두 도형
    for a, b, c in (((2, 2), (3, 1), (4, 2)), ((2, -2), (3, -1), (4, -2))):
        f.line(a, b); f.line(b, c)
    f.dashed((2, 2), (4, 2)); f.dashed((2, -2), (4, -2))
    f.line((2, -2), (2, 2)); f.line((4, -2), (4, 2))
    ax.add_patch(Polygon([(2, 2), (3, 1), (4, 2)], closed=True, fill=False, hatch=HAT_L, edgecolor='k', lw=0, zorder=1))
    ax.add_patch(Polygon([(2, -2), (3, -1), (4, -2)], closed=True, fill=False, hatch=HAT_R, edgecolor='k', lw=0, zorder=1))
    f.text('O', (0, 0), 6, -8, roman=True); f.text('$2$', (2, 0), -4, -9, ha='right', va='top'); f.text('$4$', (4, 0), 4, -9, ha='left', va='top')
    ax.text(3, 0.58, '$(3,\\ 1)$', ha='center', va='center', fontsize=8, zorder=7)
    ax.text(3, -0.58, '$(3,\\ -1)$', ha='center', va='center', fontsize=8, zorder=7)
    f.text('$(2,\\ 2)$', (2, 2), 0, 8, va='bottom', fs=8.5); f.text('$(4,\\ 2)$', (4, 2), 0, 8, va='bottom', fs=8.5)
    f.text('$(2,\\ -2)$', (2, -2), -2, -8, ha='right', va='top', fs=8.5); f.text('$(4,\\ -2)$', (4, -2), 2, -8, ha='left', va='top', fs=8.5)
    f.text('$y=1+|x-3|$', (4, 2.0), 8, 0, ha='left', fs=8.5); f.text('$y=-1-|x-3|$', (4, -2.0), 8, 0, ha='left', fs=8.5)
    return _save(f, 'gbp_m21_s')


# ------------------------------------------------------------ vol.1 43번 (f(x,y)=x^2+(y-r)^2-r^2)
def v1_q(r=2.0):
    f = PFig((-4.0, 3.6), (-1.3, 3.1), w_hwp=16500, name='gbp_v1_q43'); ax = f.ax
    plt.rcParams['hatch.linewidth'] = 0.5
    xl = np.linspace(-r, 0, 200); yl = r - np.sqrt(np.maximum(r * r - xl * xl, 0))
    ax.fill_between(xl, 0, yl, facecolor='none', hatch=HAT_L, edgecolor='k', lw=0, zorder=1)
    axes(f, (-2.5, 2.9), (-0.5, 2.6))
    th = np.linspace(1.0 * np.pi, 2.0 * np.pi, 400)
    ax.plot(r * np.cos(th), r + r * np.sin(th), color='k', lw=LW_CURVE, zorder=3)
    f.line((-r, -0.3), (-r, r + 0.3)); f.dashed((-r, r), (r, r)); f.dashed((r, 0), (r, r))
    f.text('O', (0, 0), 6, -8, roman=True); f.text('$-r$', (-r, 0), -3, -9, ha='right', va='top'); f.text('$r$', (r, 0), 4, -9, va='top')
    f.text('$r$', (0, r), -6, 4, ha='right'); f.text('C', (r, r), 9, 4, roman=True)
    f.text('$x=-r$', (-r, r + 0.3), -3, 4, ha='right', va='bottom', fs=9)
    f.text(r'$4-\pi$', (-1.25, 0.2), 0, -16, fs=9)
    return _save(f, 'gbp_v1_q43')


def v1_s1(r=2.0):
    f = PFig((-3.0, 3.6), (-1.1, 3.0), w_hwp=10200, name='gbp_v1_s43a'); ax = f.ax
    plt.rcParams['hatch.linewidth'] = 0.5
    xl = np.linspace(-r, 0, 200); yl = r - np.sqrt(np.maximum(r * r - xl * xl, 0))
    ax.fill_between(xl, 0, yl, facecolor='none', hatch=HAT_L, edgecolor='k', lw=0, zorder=1)
    axes(f, (-2.6, 2.6), (-0.5, 2.7))
    th = np.linspace(1.0 * np.pi, 1.5 * np.pi, 200)
    ax.plot(r * np.cos(th), r + r * np.sin(th), color='k', lw=LW_CURVE, zorder=3)
    f.line((-r, 0), (-r, r)); f.dashed((-r, r), (0, r)); f.dashed((0, r), (0, 0))
    f.text('O', (0, 0), 6, -8, roman=True); f.text('$-r$', (-r, 0), -3, -9, ha='right', va='top')
    f.text(r'$(0,\ r)$', (0, r), 6, -8, ha='left', va='top', fs=8.5)
    f.text('$r$', (-r, r / 2), -5, 0, ha='right')
    return _save(f, 'gbp_v1_s43a')


def v1_s2(r=2.0):
    f = PFig((-1.3, 8.6), (-5.0, 5.0), w_hwp=9000, name='gbp_v1_s43b'); ax = f.ax
    plt.rcParams['hatch.linewidth'] = 0.5
    xu = np.linspace(2, 6, 300)
    up = 2 + np.sqrt(np.maximum(4 - (xu - 4) ** 2, 0)); dn = -2 - np.sqrt(np.maximum(4 - (xu - 4) ** 2, 0))
    ax.fill_between(xu, -2, up, facecolor='none', hatch=HAT_L, edgecolor='k', lw=0, zorder=1)
    ax.fill_between(xu, dn, 2, facecolor='none', hatch=HAT_L, edgecolor='k', lw=0, zorder=1)
    axes(f, (-0.3, 7.7), (-4.5, 4.6))
    ax.plot(xu, up, color='k', lw=LW_CURVE, zorder=3); ax.plot(xu, dn, color='k', lw=LW_CURVE, zorder=3)
    f.line((2, -2), (2, 2)); f.line((6, -2), (6, 2))
    f.dashed((2, 2), (6, 2)); f.dashed((2, -2), (6, -2))
    f.text('O', (0, 0), -7, -8, roman=True); f.text('$2$', (2, 0), -2, -9, va='top', ha='right'); f.text('$6$', (6, 0), 4, -9, va='top', ha='left')
    BB = dict(boxstyle='square,pad=0.15', fc='white', ec='none')
    ax.text(4.25, 2.55, '$(4,\\ 2)$', ha='left', va='center', fontsize=9, zorder=7, bbox=BB)
    ax.text(4.25, -2.55, '$(4,\\ -2)$', ha='left', va='center', fontsize=9, zorder=7, bbox=BB)
    f.text('$x=2$', (2, -4.4), -2, 0, ha='right', fs=9); f.text('$x=6$', (6, -4.4), 3, 0, ha='left', fs=9)
    return _save(f, 'gbp_v1_s43b')


if __name__ == '__main__':
    for fn in (v2_q, v2_s, m_q, m_s, v1_q, v1_s1, v1_s2):
        print(fn()['name'])
