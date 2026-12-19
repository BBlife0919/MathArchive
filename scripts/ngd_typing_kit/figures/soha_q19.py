# -*- coding: utf-8 -*-
"""소하고 그림: q19 포물선 y=4x^2-1, 직선 l, 삼각형 OAB.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 점 마커는 생략하고 라벨만 유지)."""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_CURVE


def unit(v):
    v = np.asarray(v, dtype=float)
    return v / np.linalg.norm(v)


OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    f = PFig((-2.05, 1.9), (-1.3, 2.8), w_hwp=13000, name='soha_q19')
    xs = np.linspace(-1.75, 1.75, 300)
    ys = 4 * xs ** 2 - 1
    mask = ys <= 2.75
    f.ax.plot(xs[mask], ys[mask], color='k', lw=LW_CURVE, zorder=2)
    f.text('$y=4x^{2}-1$', (-1.55, 1.95), -4, 10, ha='right')

    m = 1.5
    a, b, c = 4.0, -m, -2.0
    disc = b * b - 4 * a * c
    xA = (-b + np.sqrt(disc)) / (2 * a)
    xB = (-b - np.sqrt(disc)) / (2 * a)
    A = np.array([xA, m * xA + 1]); B = np.array([xB, m * xB + 1])
    dirv = unit(A - B)
    L1 = A + dirv * 0.45
    L2 = B - dirv * 0.55
    f.line(tuple(L2), tuple(L1))
    f.text('$l$', tuple(L1), 10, 6)

    O = (0, 0)
    f.fill_poly([tuple(A), tuple(B), O], fc='#dce6f2')
    f.line(O, tuple(A), lw=0.9); f.line(O, tuple(B), lw=0.9)

    f.point('A', tuple(A), 11, 5)
    f.text('$\\mathrm{B}$', tuple(B), -12, 2, ha='right')
    f.text('$\\mathrm{O}$', O, -3, -12, ha='right')
    f.text('$1$', (0, 1), -9, 3, ha='right')

    f.ngd_on(O, tuple(A), 0.62)
    return _save(f, 'soha_q19')


if __name__ == '__main__':
    print(make())
