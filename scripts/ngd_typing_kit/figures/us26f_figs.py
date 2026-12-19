# -*- coding: utf-8 -*-
"""운산고 us26f Q2, Q10, Q13, Q18, Q19 본문 그림.
2026-12-04: figlib.Fig -> pyeongga_style.PFig(평가원 스타일) 포팅.
실행: python3 us26f_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q02():
    """삼각형 ABC, 선분 BC 위의 점 D, AD는 각 A의 이등분선(AB=6, AD=4)."""
    f = PFig((-1.3, 10.0), (-1.9, 6.4), w_hwp=15000, name='us26f_q02')
    B = (0.0, 0.0)
    C = (8.8, 0.0)
    D = (2.3, 0.0)
    A = (2.0, 4.6)
    f.line(B, C)
    f.line(A, B)  # 원본은 AB를 점선으로 그렸으나 실제 삼각형의 변이므로 실선으로 수정
    f.line(A, D)
    f.line(A, C)
    f.point('A', A, 0, 14)
    f.point('B', B, -11, -6)
    f.point('C', C, 11, -6)
    f.point('D', D, 0, -14)
    f.text('$6$', ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2), dx=-14, dy=0, fs=9)
    f.text('$4$', ((A[0] + D[0]) / 2, (A[1] + D[1]) / 2), dx=12, dy=0, fs=9)
    return _save(f, 'us26f_q02')


def q10():
    """삼각형 ABC, AB=8√2, ∠B=60°, ∠C=45°, 사인법칙으로 AC 구하기."""
    f = PFig((-1.3, 10.6), (-1.5, 7.1), w_hwp=15000, name='us26f_q10')
    B = (0.0, 0.0)
    C = (9.2, 0.0)
    A = (3.0, 5.2)
    f.line(B, C)
    f.line(A, B)  # 원본은 AB를 점선으로 그렸으나 실제 삼각형의 변이므로 실선으로 수정
    f.line(A, C)
    f.point('A', A, 0, 14)
    f.point('B', B, -11, -6)
    f.point('C', C, 11, -6)
    f.text(r'$8\sqrt{2}$', ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2), dx=-20, dy=0, fs=9)
    f.text(r'$60^{\circ}$', B, dx=20, dy=12, fs=8.5)
    f.text(r'$45^{\circ}$', C, dx=-26, dy=10, fs=8.5)
    return _save(f, 'us26f_q10')


def q13():
    """하루 동안의 해수면 높이 y=a sin(pi/b (t-6))+120+a 그래프(최댓값 600@t=9,21, 최솟값 120@t=3,15)."""
    xlim = (-9.0, 31.0)
    ylim = (-200, 820)
    f = PFig(xlim, ylim, w_hwp=22000, name='us26f_q13')
    f.ax.set_aspect('auto')
    w_in = f.w_hwp / 7200.0
    h_in = w_in * 0.55
    f.h_hwp = round(h_in * 7200)
    f.fig.set_size_inches(w_in, h_in)
    t = np.linspace(0, 24, 400)
    y = 240 * np.sin(np.pi / 6 * (t - 6)) + 360
    f.ax.plot(t, y, color='k', lw=1.0, zorder=3)
    f.ax.annotate('', xy=(0, 750), xytext=(0, -150),
                  arrowprops=dict(arrowstyle='-|>', lw=0.7, color='k'), zorder=1)
    f.ax.annotate('', xy=(30.5, 0), xytext=(-4.5, 0),
                  arrowprops=dict(arrowstyle='-|>', lw=0.7, color='k'), zorder=1)
    f.ax.text(1.0, 760, 'y (cm)', fontsize=9, ha='left', va='center')
    f.ax.text(30.5, -60, 't', fontsize=9, ha='right', va='center', style='italic')
    f.ax.text(-1.2, -70, 'O', fontsize=9, ha='center', va='center')
    for tx in (3, 9, 15, 21, 24):
        f.ax.text(tx, -70, str(tx), fontsize=8.5, ha='center', va='center')
    f.dashed((-4.5, 600), (9, 600))
    f.dashed((9, 0), (9, 600))
    f.dashed((-4.5, 120), (3, 120))
    f.dashed((3, 0), (3, 120))
    f.ax.text(-4.8, 600, '600', fontsize=8.5, ha='right', va='center')
    f.ax.text(-4.8, 120, '120', fontsize=8.5, ha='right', va='center')
    return _save(f, 'us26f_q13')


def q18():
    """f(x)=a cos(b pi x), 직선 y=-√3와 만나는 점 A, 직선 y=√3/2와 만나는 점 B,C(정삼각형 ABC)."""
    f = PFig((-1.5, 5.3), (-2.5, 2.5), w_hwp=20000, name='us26f_q18')
    a, b = np.sqrt(3), 4 / 9
    xs = np.linspace(0, 2 / b, 400)
    ys = a * np.cos(b * np.pi * xs)
    f.ax.plot(xs, ys, color='k', lw=1.0, zorder=3)
    f.arrow_axes(-0.3, 4.9, -2.15, 2.15, origin=False)
    xB, xC = 1 / (3 * b), 5 / (3 * b)
    xA = 1 / b
    f.dashed((-0.3, np.sqrt(3) / 2), (xC, np.sqrt(3) / 2))
    f.dashed((-0.3, -np.sqrt(3)), (xA, -np.sqrt(3)))
    f.text(r'$\frac{\sqrt{3}}{2}$', (0, np.sqrt(3) / 2), dx=-26, dy=0, fs=9)
    f.text(r'$-\sqrt{3}$', (0, -np.sqrt(3)), dx=-26, dy=0, fs=9)
    f.point('B', (xB, np.sqrt(3) / 2), -10, -6)
    f.point('C', (xC, np.sqrt(3) / 2), 10, -6)
    f.point('A', (xA, -np.sqrt(3)), 0, -16)
    f.text('$y=f(x)$', (xC - 0.4, 1.7), dx=0, dy=0, fs=8.5)
    return _save(f, 'us26f_q18')


def q19():
    """반지름 r인 원에 내접하는 사각형 ADBC. B,O,D는 한 직선 위(BD=지름)."""
    f = PFig((-1.3, 1.3), (-1.5, 1.3), w_hwp=18000, name='us26f_q19')
    th = np.linspace(0, 2 * np.pi, 200)
    f.ax.plot(np.cos(th), np.sin(th), color='k', lw=1.0, zorder=3)
    A = (-0.97, 0.26)
    C = (-0.1, 1.0)
    Bp = (0.97, 0.26)
    D = (-0.1, -1.0)
    O = (0, 0)
    f.line(A, C)
    f.line(C, Bp)
    f.line(A, Bp)
    f.line(A, D)
    f.line(Bp, D)  # BD는 지름(B-O-D 동일 직선) — 원본의 중복된 O-B/O-D 선분(동일 선 위 중복, 시각효과 없음)은 생략
    f.point('A', A, -10, 4)
    f.point('C', C, 0, 10)
    f.point('B', Bp, 10, 4)
    f.point('D', D, 0, -14)
    f.point('O', O, 8, -10)  # 원본은 점(dot)만으로 중심을 표시했으나 평가원 스타일은 점을 찍지 않으므로 라벨로 대체
    return _save(f, 'us26f_q19')


if __name__ == '__main__':
    q02()
    q10()
    q13()
    q18()
    q19()
    print('done')
