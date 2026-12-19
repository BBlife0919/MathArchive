# -*- coding: utf-8 -*-
"""소하고 수2 그림: q10 황금분할(선분 AB 위의 점 P).
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로, 점 마커는 PFig 규칙상 생략하고 라벨만 유지)."""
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
    # 황금분할: 선분 AB 위의 점 P (일반 도형 그림, 좌표축 없음)
    f = PFig((-0.6, 10.6), (-1.6, 1.6), w_hwp=14000, name='sh2_q10')
    A = (0, 0)
    B = (10, 0)
    x = 6.18  # AP : PB = golden ratio 근사 (AP가 더 길게, 문제 표기상 AP=x, PB=1-x 스케일)
    Pt = (x, 0)
    f.line(A, B, lw=1.2)
    f.point('A', A, 0, -13)
    f.point('P', Pt, 0, 12)
    f.point('B', B, 0, -13)
    f.dimarc_pt(A, Pt, +1, '$x$', pt=11)
    f.dimarc_pt(Pt, B, +1, '$1-x$', pt=11)
    f.ngd_on(A, Pt, 0.4)
    return _save(f, 'sh2_q10')


if __name__ == '__main__':
    print(make())
