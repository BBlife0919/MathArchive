# -*- coding: utf-8 -*-
"""소하고 1학년 공통수학2 2026 2학기 기말 그림 — 평가원 스타일(pyeongga_style.PFig)로 작도.
문제: q03g/q03n/q03d/q03r (<보기> ㄱ~ㄹ 그래프 4개, 양식지 그림보기틀 칸마다 1개) / q08 (벤 다이어그램)
해설: q11s q13s q15s q16s q19s q20s q22s
규칙: 검정 단색·점 안 찍음·곡선이 가장 굵음·점 이름 로만체·변수 이탤릭(CM). 캔버스=최종 삽입 크기(w_hwp).
      NGD 마크는 직선(축)과 나란히(ngd_on). 실행: python3 sha26_figs.py [이름...]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle
from pyeongga_style import PFig, LW_LINE, LW_CURVE

OUT = {}
PNG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


PAD = 0.0


def mk(xlim, ylim, w_hwp, name):
    """캔버스 여백(PAD, 데이터 단위)을 자동 확대하는 PFig 생성(잘림 경고가 사라질 때까지 _auto가 PAD를 키움)."""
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
    """저장 + 조립기가 읽는 json(w_hwp,h_hwp) 기록."""
    path = os.path.join(PNG, f.name + '.png')
    info = f.save(path)
    with open(os.path.join(PNG, f.name + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(info, fh, ensure_ascii=False)
    return f.name, info['w_hwp'], info['h_hwp']


# ============================================================ 문제 그림 (보기 ㄱ~ㄹ, 칸마다 1개)
def _cell(name):
    f = mk((-3.7, 3.7), (-2.7, 2.9), w_hwp=8300, name=name)
    f.arrow_axes(-3.4, 3.4, -2.4, 2.6)
    return f


@reg
def q03g():                     # ㄱ 직선
    f = _cell('sha26_q03g')
    f.line((-2.6, -1.7), (1.7, 2.6), lw=LW_CURVE)
    f.ngd_on((-3.2, 0), (-1.9, 0), 0.5)
    return f


@reg
def q03n():                     # ㄴ 왼쪽으로 열린 포물선
    f = _cell('sha26_q03n')
    ys = np.linspace(-2.1, 2.1, 400)
    f.ax.plot(1.7 - 0.55 * ys ** 2, ys, color='k', lw=LW_CURVE, solid_capstyle='butt', zorder=2.5)
    f.ngd_on((-3.2, 0), (-1.9, 0), 0.5)
    return f


@reg
def q03d():                     # ㄷ 아래로 볼록한 포물선
    f = _cell('sha26_q03d')
    f.curve(lambda x: 0.45 * (x + 0.4) ** 2 - 1.9, -3.0, 2.2)
    f.ngd_on((-3.2, 0), (-1.9, 0), 0.5)
    return f


@reg
def q03r():                     # ㄹ 증가하다 상수
    f = _cell('sha26_q03r')
    f.curve(lambda x: x + 1.5, -3.0, 0.0)
    f.line((0.0, 1.5), (3.0, 1.5), lw=LW_CURVE)
    f.ngd_on((-3.2, 0), (-1.9, 0), 0.5)
    return f


@reg
def q08():                      # P ⊃ R ⊃ Q 벤 다이어그램
    f = mk((-3.1, 3.1), (-2.9, 2.9), w_hwp=9000, name='sha26_q08')
    ax = f.ax
    x0, x1, y0, y1, rr = -2.7, 2.7, -2.5, 2.5, 0.5
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle=f'round,pad=0,rounding_size={rr}', fc='none',
                                ec='k', lw=LW_LINE, zorder=2))
    ax.add_patch(Circle((0, 0), 2.0, fc='none', ec='k', lw=LW_LINE, zorder=2))
    ax.add_patch(Circle((0, -0.3), 1.45, fc='none', ec='k', lw=LW_LINE, zorder=2))
    ax.add_patch(Circle((0, -0.55), 0.9, fc='none', ec='k', lw=LW_LINE, zorder=2))
    # U: 상자 윗변이 글자 자리에서 끊긴 모양(벤다이어그램 관례) — 흰 바탕으로 윗변을 비운다
    ax.text(x0 + 0.95, y1, '$U$', ha='center', va='center', fontsize=10.0, zorder=6,
            bbox=dict(fc='white', ec='none', pad=1.6))
    f.text('$P$', (0, 1.58), dx=0, dy=0)
    f.text('$R$', (0, 0.72), dx=0, dy=0)
    f.text('$Q$', (0, -0.55), dx=0, dy=0)
    f.ngd_on((x0 + 0.12, -1.3), (x0 + 0.12, 1.1), 0.5)
    return f


# ============================================================ 해설 그림
@reg
def q11s():
    h = lambda x: np.sqrt(-2 * x + 4) + 2
    f = mk((-8.4, 3.6), (-1.2, 8.4), w_hwp=11500, name='sha26_q11s')
    f.arrow_axes(-7.8, 3.2, -0.8, 7.7)
    f.curve(h, -6.5, 2.0)
    f.dashed((2, 0), (2, 2)); f.dashed((0, 2), (2, 2))
    f.text('$2$', (2, 0), 0, -9)
    f.text('$2$', (0, 2), -7, 2)
    f.text('$y=\\sqrt{-2x+4}+2$', (-8.3, 3.4), 0, 0, ha='left', fs=9)
    f.ngd_on((-7.2, 0), (-4.2, 0), 0.5)
    return f


@reg
def q13s():
    fx = lambda x: np.sqrt(4 * x - 7) + 1
    gx = lambda x: (x - 1) ** 2 / 4 + 7 / 4
    f = mk((-0.9, 7.8), (-0.9, 6.4), w_hwp=11000, name='sha26_q13s')
    f.arrow_axes(-0.5, 7.2, -0.5, 5.9)
    f.curve(fx, 1.75, 5.5)
    f.curve(gx, 1.0, 4.5)
    f.dashed((-0.3, -0.3), (5.3, 5.3))
    f.text('$\\mathrm{P}$', (2, 2), 7, -8)
    f.text('$\\mathrm{Q}$', (4, 4), 7, -8)
    f.text('$y=f(x)$', (5.5, fx(5.5)), 4, -8, ha='left', fs=9)
    f.text('$y=f^{-1}(x)$', (4.95, 5.85), 0, 0, ha='right', fs=9)
    f.text('$y=x$', (5.3, 5.3), 6, 6, ha='left', fs=9)
    f.ngd_on((0.3, 0), (1.6, 0), 0.5)
    return f


@reg
def q15s():
    h = lambda x: 2 - 8 / (x + 2)
    s2 = 2 * np.sqrt(2)
    pa = -2 - s2
    f = mk((-8.6, 5.6), (-4.8, 8.4), w_hwp=12500, name='sha26_q15s')
    f.arrow_axes(-8.0, 4.4, -4.3, 7.8)
    f.curve(h, -0.65, 3.9)
    f.curve(h, -7.6, -3.4)
    f.dashed((-2, -4.0), (-2, 7.3))
    f.dashed((-8.0, 2), (4.0, 2))
    f.dashed((-2, 2), (pa, h(pa)))
    f.text('$\\mathrm{C}$', (-2, 2), 8, -8)
    f.text('$\\mathrm{P}$', (pa, h(pa)), -8, 5)
    f.text('$-2$', (-2, 0), -9, -9)
    f.text('$2$', (0, 2), 7, 7)
    f.text('$y=f(x)$', (-5.6, 0.95), 0, 0, fs=9.5)
    f.ngd_on((-7.4, 0), (-4.2, 0), 0.5)
    return f


@reg
def q16s():
    h = lambda x: 5 - 4 * np.sqrt(1 - x)
    f = mk((-7.8, 5.0), (-6.4, 7.8), 13500, 'sha26_q16s')
    f.arrow_axes(-7.2, 3.8, -5.9, 7.0, origin=False)
    f.text('O', (0, 0), 8, -9, roman=True)
    f.curve(h, -5.6, 1.0)
    f.line((-0.9, -2.6), (1.3, 6.2), lw=LW_LINE)
    f.text('$\\mathrm{A}$', (0, 1), -9, 6)
    f.text('$\\mathrm{B}$', (1, 5), 9, -7)
    f.text('$y=4x+1$', (1.3, 6.2), 4, 3, ha='left', fs=9.5)
    f.lab_arrow('$y=5-4\\sqrt{1-x}$', (-3.0, h(-3.0)), (-5.2, 3.4), rad=0.25, fs=9)
    f.ngd_on((-6.6, 0), (-5.0, 0), 0.5)
    return f


@reg
def q19s():
    h = lambda x: -4 / x
    f = mk((-7.4, 7.4), (-4.4, 5.8), w_hwp=12500, name='sha26_q19s')
    f.arrow_axes(-4.2, 6.8, -4.0, 5.3)
    f.curve(h, 1.0, 4.6)
    f.curve(h, -4.0, -0.95)
    f.line((-1.9, 4.9), (4.6, -1.6), lw=LW_LINE)
    f.dashed((0, 0), (-1, 4)); f.dashed((0, 0), (4, -1))
    f.text('$\\mathrm{P}$', (-1, 4), -9, 0)
    f.text('$\\mathrm{Q}$', (4, -1), -3, -11)
    f.lab_arrow('$y=-\\frac{4}{x}$', (-3.0, h(-3.0)), (-5.6, 2.6), rad=-0.25, fs=9.5)
    f.text('$y=-x+k$', (1.9, 2.2), 0, 0, ha='left', fs=9.5)
    f.ngd_on((-3.9, 0), (-2.1, 0), 0.5)
    return f


@reg
def q20s():                     # (i) f(-3)=-6, f(2)=9 인 경우
    fq = lambda x: -0.5 * x * x + 2.5 * x + 6
    f = mk((-6.8, 10.4), (-9.8, 13.2), w_hwp=10500, name='sha26_q20s')
    f.arrow_axes(-6.2, 4.2, -9.2, 12.4)
    f.curve(lambda x: x - 3, -5.3, -3.0)
    f.curve(fq, -3.0, 2.0)
    f.curve(lambda x: 2 * x + 5, 2.0, 3.35)
    f.dashed((-3, 0), (-3, -6)); f.dashed((0, -6), (-3, -6))
    f.dashed((2, 0), (2, 9)); f.dashed((0, 9), (2, 9))
    f.text('$-3$', (-3, 0), 0, 9)
    f.text('$2$', (2, 0), 0, -9)
    f.text('$-6$', (0, -6), 9, 0)
    f.text('$9$', (0, 9), -7, 0)
    f.text('$y=g(x)$', (3.35, 11.7), 5, -9, ha='left', fs=9)
    f.ngd_on((-5.4, 0), (-3.6, 0), 0.5)
    return f


@reg
def q22s():
    a, b, c = 2.0, -2.0, 1.0
    fl = lambda x: b + a * b / (x - a)
    pr = lambda x: -(x - a) * (x - 3 * a) + c
    f = mk((-4.6, 8.8), (-3.8, 6.4), w_hwp=12500, name='sha26_q22s')
    f.arrow_axes(-3.2, 7.8, -3.4, 6.0, origin=False)
    f.text('O', (0, 0), 8, -9, roman=True)
    f.curve(fl, -2.9, 1.25)
    f.curve(pr, a, 6.3)
    f.dashed((-3.0, b), (7.0, b))
    f.dashed((2 * a, 0), (2 * a, pr(2 * a)))
    f.dashed((0, c), (3 * a, c))
    f.dashed((0, pr(2 * a)), (2 * a, pr(2 * a)))
    f.text('$a$', (a, 0), 0, -9)
    f.text('$2a$', (2 * a, 0), 0, -9)
    f.text('$3a$', (3 * a, 0), 0, -9)
    f.text('$c$', (0, c), -7, 0)
    f.text('$a^{2}+c$', (0, pr(2 * a)), -15, 0)
    f.text('$b$', (7.0, b), 7, 0)
    f.lab_arrow('$y=f(x)$', (-2.2, fl(-2.2)), (-3.4, 2.7), rad=0.25, fs=9.5)
    f.ngd_on((0, -3.0), (0, -1.0), 0.5)
    return f


if __name__ == '__main__':
    names = sys.argv[1:] or list(OUT)
    for n in names:
        print(*OUT[n]())
