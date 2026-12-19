# -*- coding: utf-8 -*-
"""소하고 수2 그림: q19 이차함수 그래프 + 정사각형 APBQ.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, HYhwpEQ 대신 PFig 기본 수식폰트, 점 마커는 생략)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    f = PFig((-1.0, 8.0), (-3.3, 7.3), w_hwp=15000, name='sh2_q19')
    f.arrow_axes(-0.8, 7.6, -3.0, 6.9)

    k, b6, a = 2.0, 6.0, 0.5
    xs = np.linspace(0.2, 7.6, 300)
    ys = a * (xs - k) * (xs - b6)
    mask = (ys >= -3.0) & (ys <= 6.9)
    f.ax.plot(xs[mask], ys[mask], color='k', lw=LW_CURVE, zorder=2.5)

    A = (k, 0); Bp = (b6, 0); C = (0, 6 * a * k)
    Pv = ((k + b6) / 2, -a * ((b6 - k) / 2) ** 2)
    Qp = ((k + b6) / 2, a * ((b6 - k) / 2) ** 2)

    # 정사각형 APBQ
    f.line(A, Pv); f.line(Pv, Bp); f.line(Bp, Qp); f.line(Qp, A)
    # 직선 BC
    f.dashed(Bp, C)
    f.right_angle(Qp, A, Bp, size_pt=4.6)

    for pt, name, dx, dy, ha, va in [
        (A, 'A', -16, 20, 'right', 'bottom'), (Bp, 'B', 16, 20, 'left', 'bottom'), (C, 'C', -9, -8, 'right', 'top'),
        (Pv, 'P', -10, -3, 'right', 'top'), (Qp, 'Q', -17, 8, 'right', 'bottom'),
    ]:
        f.text(name, pt, dx, dy, ha=ha, va=va, roman=True)

    f.text('$k$', (k, 0), 0, -14, ha='center', va='top')
    f.text('$6$', (b6, 0), 0, -14, ha='center', va='top')

    f.ngd_on(A, Bp, 0.35)
    return _save(f, 'sh2_q19')


if __name__ == '__main__':
    print(make())
