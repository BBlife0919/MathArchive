# -*- coding: utf-8 -*-
"""진성고 1학년 2023 1학기중간 그림 2종 (Q13 부채꼴, Q19 분수 포물선+레이저).
2026-12-03: 평가원 스타일(PFig)로 재작도. js23m_content.py와 대조:
 - Q13: 부채꼴 OAB(반지름5,중심각90도), 호 위 점 P에서 OA,OB에 내린 수선의 발 H,I — 원본과 동일.
 - Q19: y=3x-x^2(x in[0,3], 최고점(1.5,9/4)), 레이저 시작(-1,0)~접점(1,2) 기울기1 — 원본과 동일.
   원본은 물줄기/레이저를 파랑·초록 컬러로 그렸으나(색각 규칙 위반) 전부 무채색 검정으로 교체.
실행: python3 js23m_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pyeongga_style import PFig, LW_LINE, LW_DASH

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q13():
    f = PFig((-1.4, 6.5), (-1.4, 6.5), w_hwp=9800, name='js23m_q13')
    O = (0, 0)
    A = (5, 0)
    B = (0, 5)
    theta = np.deg2rad(55)
    P = (5 * np.cos(theta), 5 * np.sin(theta))
    H = (P[0], 0)
    I = (0, P[1])

    f.angle(O, A, B, r=5)                 # 부채꼴 호(반지름5, 중심각90도)
    f.line(O, A)
    f.line(O, B)
    f.line(P, H)
    f.line(P, I)
    f.line(H, I)

    f.point('O', O, -9, -9)
    f.point('A', A, 9, -4)
    f.point('B', B, -4, 9)
    f.point('P', P, 9, 4)
    f.point('H', H, 4, -11)
    f.point('I', I, -11, 2)
    return _save(f, 'js23m_q13')


def q19():
    f = PFig((-1.8, 4.3), (-1.4, 3.3), w_hwp=11000, name='js23m_q19')
    fx = lambda x: 3 * x - x ** 2
    f.line((-1.8, 0), (4.0, 0), lw=LW_LINE)   # 수면(지면)
    f.curve(fx, 0, 3)                          # 물줄기(포물선)
    f.line((-1, 0), (1, 2))                    # 레이저(물줄기와 접하는 구간)
    f.dashed((1, 2), (2.6, 3.2))                # 레이저 연장(접점 너머, 실제 물줄기 아님)

    f.closed_point((0, 0))
    f.closed_point((3, 0))
    f.closed_point((-1, 0))
    f.dashed((1.5, 0), (1.5, 2.25))
    f.right_angle((1.5, 0), (1.5, 2.25), (4.0, 0), size_pt=3.0)

    f.text('$1\\mathrm{m}$', (-0.5, 0), 0, -9, va='top')
    f.text('$3\\mathrm{m}$', (1.5, 0), 0, -9, va='top')
    f.text('$\\frac{9}{4}\\mathrm{m}$', (1.75, 1.1), 10, 10)
    return _save(f, 'js23m_q19')


if __name__ == '__main__':
    print('q13', q13())
    print('q19', q19())
    print('done')
