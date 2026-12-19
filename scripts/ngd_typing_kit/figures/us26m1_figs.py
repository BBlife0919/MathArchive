# -*- coding: utf-8 -*-
"""운산고 us26m1 Q8, Q15, Q17 본문 그림.
2026-12-04: figlib.Fig에서 pyeongga_style.PFig(평가원 스타일)로 포팅.
 - Q15: 원래 '27' 라벨 좌표가 A+H의 합(sum)으로 계산되어 있어 AH 선분에서 멀리 떨어져 찍히던
   오류를 발견, A·H의 중점(평균)으로 수정했다.
 - 점에는 동그라미를 찍지 않는 평가원 스타일 규칙에 따라 dot() 호출은 모두 제거했다.
실행: python3 us26m1_figs.py"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q08():
    f = PFig((-2.5, 9.5), (-4.3, 5.4), w_hwp=20000, name='us26m1_q08')  # ylim 상단 소폭 확장(A 라벨 잘림 방지, 2026-12-04)
    # cone (left)
    apex = (0.5, 4.0)
    bl = (-1.5, -4.0)
    br = (2.5, -4.0)
    f.line(apex, bl, lw=1.1)
    f.line(apex, br, lw=1.1)
    f.dashed(bl, br)
    f.text('$3$', (0.5, -4.0), dx=-18, dy=4, fs=9)
    # unfolded sector (right)
    cx, cy = 6.3, 1.5
    R = 2.8
    ang0, ang1 = -70, 70
    th = np.linspace(np.radians(ang0), np.radians(ang1), 100)
    xs = cx + R * np.cos(th)
    ys = cy + R * np.sin(th)
    f.ax.plot(xs, ys, color='k', lw=1.1, zorder=3)
    A = (cx + R * np.cos(np.radians(ang1)), cy + R * np.sin(np.radians(ang1)))
    B = (cx + R * np.cos(np.radians(ang0)), cy + R * np.sin(np.radians(ang0)))
    f.line((cx, cy), A, lw=1.0)
    f.line((cx, cy), B, lw=1.0)
    f.point('O', (cx, cy), -6, 10)
    f.point('A', A, 8, 10)
    f.point('B', B, 0, -14)
    return _save(f, 'us26m1_q08')


def q15():
    f = PFig((-1.0, 9.0), (-2.2, 4.6), w_hwp=20000, name='us26m1_q15')  # xlim/ylim 소폭 확장(A·B·C·x·y 라벨 잘림 방지, 2026-12-04)
    B = (0.0, 0.0)
    C = (8.0, 0.0)
    H = (1.5, 0.0)
    A = (1.5, 3.6)
    f.line(B, C, lw=1.1)
    f.line(A, B, lw=1.0)
    f.line(A, C, lw=1.0)
    f.line(A, H, lw=0.9)
    f.point('A', A, 0, 14)
    f.point('B', B, -11, -6)
    f.point('C', C, 11, -6)
    f.point('H', H, 0, -14)
    mid_AH = ((A[0] + H[0]) / 2, (A[1] + H[1]) / 2)  # 중점(원본은 합(sum)으로 잘못 계산되어 선에서 멀리 떨어져 찍히던 오류 수정
    f.text('$27$', mid_AH, dx=10, dy=0, fs=9)
    f.text('$x$', ((B[0] + H[0]) / 2, 0), dx=0, dy=-32, fs=9)
    f.text('$y$', ((H[0] + C[0]) / 2, 0), dx=0, dy=-32, fs=9)
    return _save(f, 'us26m1_q15')


def q17():
    f = PFig((-2.0, 2.3), (-1.6, 2.9), w_hwp=20000, name='us26m1_q17')
    th = np.linspace(0, 2 * np.pi, 200)
    f.ax.plot(np.cos(th), np.sin(th), color='k', lw=1.0, zorder=2.5)
    P = (-np.sqrt(2), np.sqrt(6))
    Pp = (-0.5, np.sqrt(3) / 2)
    A = (1, 0)
    B = (-1, 0)
    H = (-0.5, 0)
    O = (0, 0)
    f.line(O, P, lw=0.8)
    f.line(Pp, H, lw=0.7)
    f.arrow_axes(-1.9, 2.1, -1.4, 2.7, origin=False)
    f.point('O', O, 8, -10)
    f.point('A', A, 8, 6)
    f.point('B', B, -10, 6)
    f.point('H', H, -10, -10)
    f.text(r"$P'$", Pp, dx=15, dy=13, fs=9)  # 원래 offset(-8,10)은 선분 OP와 겹침, 선이 비어있는 쪽으로 더 이동(2026-12-04)
    f.text(r'$P(-\sqrt{2},\sqrt{6})$', P, dx=4, dy=10, fs=8)
    return _save(f, 'us26m1_q17')


if __name__ == '__main__':
    print('q08', q08())
    print('q15', q15())
    print('q17', q17())
    print('done')
