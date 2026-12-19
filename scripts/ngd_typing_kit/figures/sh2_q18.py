# -*- coding: utf-8 -*-
"""소하고 수2 그림: q18 부채꼴 AOB.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 점 마커는 생략하고 라벨만 유지)."""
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
    # 부채꼴 AOB (일반 도형 그림, 좌표축 없음)
    f = PFig((-0.3, 2.6), (-0.3, 2.6), w_hwp=12000, name='sh2_q18')
    O = (0, 0)
    B = (2, 0)
    A = (2 * np.cos(np.radians(45)), 2 * np.sin(np.radians(45)))
    M = (1, 0)
    Nn = (2 - np.sqrt(2), 2 - np.sqrt(2))

    # 부채꼴 호 (반지름 2, 0~45도)
    f.arc((0, 0), 2, 0, 45)
    f.line(O, A)
    f.line(O, B)
    f.line(M, Nn)

    f.point('O', O, -9, -9)
    f.point('A', A, 4, 10)
    f.point('B', B, 8, -4)
    f.point('M', M, 0, -13)
    f.text('N', Nn, -11, 5, ha='right', roman=True)

    f.angle(O, B, A, 0.55, text='$45\\,°$', fs=8.5)
    f.ngd_on(O, A, 0.62)
    return _save(f, 'sh2_q18')


if __name__ == '__main__':
    print(make())
