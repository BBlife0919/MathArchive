# -*- coding: utf-8 -*-
"""소하고 수2 그림: q14 원 x^2+y^2=9의 호 PQ를 접어 y축에 점(0,-1)에서 접하게 하는 그림.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, HYhwpEQ 대신 PFig 기본 수식폰트, 점 마커는 생략)."""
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


def make():
    f = PFig((-3.6, 4.3), (-4.0, 3.6), w_hwp=14500, name='sh2_q14')
    f.arrow_axes(-3.4, 4.0, -4.1, 3.3)

    # 원 x^2+y^2=9
    f.circle((0, 0), 3)

    # P, Q : 교점
    xP, yP = 2.306, 1.918
    xQ, yQ = 0.694, -2.918
    Pt = (xP, yP)
    Qt = (xQ, yQ)
    f.point('P', Pt, 6, 6)
    f.point('Q', Qt, 6, -8)

    # 접는 선 PQ (연장)
    u = (np.array(Qt) - np.array(Pt))
    u = u / np.hypot(*u)
    ext1 = np.array(Pt) + u * 0.6
    ext2 = np.array(Qt) - u * 0.6
    f.line(tuple(ext2), tuple(ext1))

    # 접힌 호 (center (3,-1), r=3) : P->Q 구간
    cx, cy = 3.0, -1.0
    aP = np.degrees(np.arctan2(yP - cy, xP - cx))
    aQ = np.degrees(np.arctan2(yQ - cy, xQ - cx))
    if aQ < aP:
        aQ += 360
    f.arc((cx, cy), 3, aP, aQ)

    # 접점 (0,-1)
    f.text('$-1$', (0, -1), -8, -3, ha='right')

    f.ngd_on(Pt, Qt, 0.5)
    return _save(f, 'sh2_q14')


if __name__ == '__main__':
    print(make())
