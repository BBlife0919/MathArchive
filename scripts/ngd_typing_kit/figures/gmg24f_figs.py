# -*- coding: utf-8 -*-
"""광문고 2학년 2024 1학기기말 그림 1종. 실행: python3 gmg24f_figs.py
2026-12-04: 평가원 스타일(PFig)로 재작도. 좌표·도형은 원본과 동일 유지(명백한 오류 없음)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q16():
    f = PFig((-1.3, 7.3), (-2.3, 6.9), w_hwp=15000, name="gmg24f_q16")
    A = (0.0, 0.0)
    B = (3.0, 0.0)
    C = (6.5, 0.0)
    P = (4.3, 5.6)
    f.line(A, B)
    f.line(B, C)
    f.dashed(P, A)
    f.dashed(P, C)
    f.line(P, B)
    f.text('P', P, dx=0, dy=12, roman=True)
    f.text('A', A, dx=-6, dy=-16, roman=True)
    f.text('B', B, dx=0, dy=-16, roman=True)
    f.text('C', C, dx=6, dy=-16, roman=True)
    f.text('$100m$', ((A[0] + B[0]) / 2, 0), dx=0, dy=-26, fs=7.5)
    f.text('$120m$', ((B[0] + C[0]) / 2, 0), dx=0, dy=-26, fs=7.5)
    f.text('$100m$', ((P[0] + C[0]) / 2, (P[1] + C[1]) / 2), dx=16, dy=4, fs=7.5)
    return _save(f, "gmg24f_q16")


if __name__ == '__main__':
    print('q16', q16())
    print('done')
