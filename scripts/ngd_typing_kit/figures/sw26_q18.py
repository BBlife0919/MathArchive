# -*- coding: utf-8 -*-
"""소하고 sw26 그림: q18 정삼각형 ABC와 내부 직사각형(회색 음영), 변 치수선 12cm, 2a cm.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로)."""
import sys, os, json
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    s3 = math.sqrt(3)
    A, B, C = (0, 0), (12, 0), (6, 6 * s3)
    a = 3.4
    x0, x1, h = 6 - a, 6 + a, s3 * (6 - a)
    f = PFig((-1.6, 14.0), (-2.4, 11.4), w_hwp=11500, name='sw26_q18')
    f.fill_poly([(x0, 0), (x1, 0), (x1, h), (x0, h)], fc='#808080')
    f.poly([A, B, C])
    f.poly([(x0, 0), (x1, 0), (x1, h), (x0, h)], lw=0.8)
    f.dimarc_pt(B, C, -1, '12cm', pt=20)
    f.dimarc_pt((x0, 0), (x1, 0), -1, '$2a$cm', pt=11)
    f.ngd_on(A, C, 0.2)
    return _save(f, 'sw26_q18')


if __name__ == '__main__':
    print(make())
