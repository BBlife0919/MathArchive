# -*- coding: utf-8 -*-
"""소하고 공수2 그림: q19 직각삼각형 ABC와 꺾은선 D-F-G-E.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 점 마커는 생략하고 라벨만 유지)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    A, B, C = (0, 0), (12, 0), (12, 12)
    D, E = (12, 8), (12, 3)
    F, G = (7, 7), (5.5, 0)
    f = PFig((-2.6, 15.4), (-2.8, 14.6), w_hwp=13000, name='sh26_q19')
    f.poly([A, B, C])
    f.line(D, F, lw=2.0); f.line(F, G, lw=2.0); f.line(G, E, lw=2.0)
    f.right_angle(B, A, C, size_pt=6.5)
    f.point('A', A, -8, -4)
    f.point('B', B, 8, -7)
    f.point('C', C, 0, 9)
    f.point('D', D, 8, 2)
    f.point('E', E, 8, 0)
    f.point('F', F, -4, 8)
    f.point('G', G, 0, -10)
    f.ngd_on((0.6, 0.6), (7, 7), 0.5)
    return _save(f, 'sh26_q19')


if __name__ == '__main__':
    print(make())
