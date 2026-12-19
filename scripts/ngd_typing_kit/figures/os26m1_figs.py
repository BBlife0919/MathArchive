# -*- coding: utf-8 -*-
"""오성고 2026 1학기중간 공통수학1 Q2 그림: 조립제법 표.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로).
실행: python3 os26m1_figs.py"""
import os, json
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q02():
    f = PFig((-0.2, 5.6), (-0.5, 3.0), w_hwp=13500, name='os26m1_q02')
    xs = [1.3, 2.5, 3.7, 4.7]
    # 첫 줄
    f.text('$a$', (0.15, 2.3))
    for x, t in zip(xs, ['$2$', '$-3$', '$-4$', '$-1$']):
        f.text(t, (x, 2.3))
    # 둘째 줄
    for x, t in zip(xs[1:], ['$-2$', '$5$', '$-1$']):
        f.text(t, (x, 1.3))
    # 셋째 줄
    for x, t in zip(xs, ['$2$', '$b$', '$1$', '$c$']):
        f.text(t, (x, 0.3))
    # 세로선(a 오른쪽), 가로선(둘째 줄 아래)
    f.line((0.65, 2.75), (0.65, 0.85), lw=1.0)
    f.line((0.65, 0.85), (5.3, 0.85), lw=1.0)
    # c 칸 테두리(나머지 자리)
    f.line((4.15, 0.85), (4.15, -0.2), lw=1.0)
    f.line((4.15, -0.2), (5.3, -0.2), lw=1.0)
    f.line((5.3, -0.2), (5.3, 0.85), lw=1.0)
    f.ngd_on((0.65, 0.85), (5.3, 0.85), frac=0.3)
    return _save(f, 'os26m1_q02')


if __name__ == '__main__':
    print(q02())
