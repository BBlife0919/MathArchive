# -*- coding: utf-8 -*-
"""광휘고 gh26f1(1학년 공통수학1) Q11 본문 그림 (계단형 정육면체 5개, 입체 느낌의 2.5D), Q18 (3x2 번호칸).
2026-12-04: 평가원 스타일(PFig)로 재작도. 좌표·도형은 원본과 동일 유지(명백한 오류 없음).
실행: python3 gh26f1_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')

SK = 0.42  # 입체감을 위한 평행사변형 스큐 비율


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def _poly(f, pts, lw=1.0):
    xs = [p[0] for p in pts] + [pts[0][0]]
    ys = [p[1] for p in pts] + [pts[0][1]]
    f.ax.plot(xs, ys, color='k', lw=lw, solid_joinstyle='round', zorder=2)


def cube_front(f, x, y, s=1.0):
    """정면에서 본 정사각형 + 윗면/옆면을 평행사변형으로 덧붙여 입체감을 낸다."""
    p00 = (x, y)
    p10 = (x + s, y)
    p11 = (x + s, y + s)
    p01 = (x, y + s)
    _poly(f, [p00, p10, p11, p01], lw=0.85)
    # 윗면(평행사변형)
    q00 = p01
    q10 = p11
    q11 = (p11[0] + s * SK, p11[1] + s * SK)
    q01 = (p01[0] + s * SK, p01[1] + s * SK)
    _poly(f, [q00, q10, q11, q01], lw=0.85)
    # 옆면(평행사변형)
    r00 = p10
    r10 = (p10[0] + s * SK, p10[1] + s * SK)
    r11 = (p11[0] + s * SK, p11[1] + s * SK)
    r01 = p11
    _poly(f, [r00, r10, r11, r01], lw=0.85)


def q11():
    f = PFig((-0.6, 4.4), (-0.9, 3.5), w_hwp=15000, name="gh26f1_q11")
    cells = [(0, 0), (1, 0), (1, 1), (2, 0), (2, 1)]
    for (cx, cy) in cells:
        cube_front(f, cx, cy, s=1.0)
    f.text(r'$x\mathrm{~cm}$', (0.5, 0), dx=0, dy=-14, fs=9)
    return _save(f, "gh26f1_q11")


def q18():
    f = PFig((-0.4, 3.4), (-0.4, 2.4), w_hwp=13000, name="gh26f1_q18")
    labels = {(0, 1): '1', (1, 1): '2', (2, 1): '3', (0, 0): '4', (1, 0): '5', (2, 0): '6'}
    for cx in range(3):
        for cy in range(2):
            _poly(f, [(cx, cy), (cx + 1, cy), (cx + 1, cy + 1), (cx, cy + 1)], lw=0.95)
    for (cx, cy), lab in labels.items():
        f.text(f'${lab}$', (cx + 0.5, cy + 0.5), dx=0, dy=0, fs=10)
    return _save(f, "gh26f1_q18")


if __name__ == '__main__':
    print('q11', q11())
    print('q18', q18())
    print('done')
