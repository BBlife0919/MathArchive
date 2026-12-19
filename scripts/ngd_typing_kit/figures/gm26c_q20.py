# -*- coding: utf-8 -*-
"""광명고 gm26c Q20 그림: 직육면체 전개도(귀퉁이 정사각형을 잘라낸 십자 모양 종이) + 치수선.
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로).
실행: python3 gm26c_q20.py"""
import os, json
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    W, H, s = 24.0, 30.0, 4.0
    f = PFig((-11.0, 30.0), (-3.0, 39.0), w_hwp=16500, name='gm26c_q20')
    fs = 9.5

    # 종이 외곽(귀퉁이 정사각형을 잘라낸 십자 모양)
    outline = [
        (s, 0), (W - s, 0), (W - s, s), (W, s), (W, H - s), (W - s, H - s),
        (W - s, H), (s, H), (s, H - s), (0, H - s), (0, s), (s, s),
    ]
    f.poly(outline, lw=1.1)

    # 접는 선(안쪽 밑면 사각형, 점선) + 옅은 음영
    f.fill_poly([(s, s), (W - s, s), (W - s, H - s), (s, H - s)], fc="#ededed", z=0.3)
    f.dashed((s, s), (W - s, s))
    f.dashed((W - s, s), (W - s, H - s))
    f.dashed((W - s, H - s), (s, H - s))
    f.dashed((s, H - s), (s, s))

    # 24cm 치수선(위)
    y0 = H + 2.0
    f.line((0, y0), (W, y0), lw=0.7)
    f.line((0, H), (0, y0), lw=0.6)
    f.line((W, H), (W, y0), lw=0.6)
    f.text('$24$cm', (W / 2, y0), 0, 9, ha='center', va='bottom', fs=fs)

    # 30cm 치수선(왼쪽)
    x0 = -3.0
    f.line((x0, 0), (x0, H), lw=0.7)
    f.line((0, 0), (x0, 0), lw=0.6)
    f.line((0, H), (x0, H), lw=0.6)
    f.text('$30$cm', (x0, H / 2), -6, 0, ha='right', va='center', fs=fs)

    # x cm 라벨(오른쪽 위 귀퉁이 정사각형)
    f.text('$x$cm', (W, H), 8, -4, ha='left', va='top', fs=fs)

    f.ngd_on((s, s), (W - s, s), 0.7)
    return _save(f, 'gm26c_q20')


if __name__ == '__main__':
    print(make())
