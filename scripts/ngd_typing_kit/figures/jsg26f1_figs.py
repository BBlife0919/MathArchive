# -*- coding: utf-8 -*-
"""진성고 jsg26f1(1학년 공통수학1) Q25 본문 그림.
2026-12-04: 평가원 스타일(PFig)로 재작도. jsg26f1_content.py와 대조해 기하·라벨 전부 원본과 동일(수정 없음).
실행: python3 jsg26f1_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from matplotlib.patches import Circle
from pyeongga_style import PFig, LW_LINE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q25():
    f = PFig((-0.3, 6.3), (-0.3, 6.3), w_hwp=12000, name='jsg26f1_q25')
    f.line((0, 0), (6, 0), lw=LW_LINE)
    f.line((6, 0), (6, 6), lw=LW_LINE)
    f.line((6, 6), (0, 6), lw=LW_LINE)
    f.line((0, 6), (0, 0), lw=LW_LINE)
    r = 1.3
    cx, cy = 3.0, 3.0
    f.ax.add_patch(Circle((cx, cy), r, fill=False, ec='k', lw=LW_LINE))
    angs = [162, 90, 18, -54, -126]
    for a0, a1 in zip(angs, angs[1:] + [angs[0] - 360]):
        mid = (a0 + a1) / 2
        x0 = cx + r * np.cos(np.radians(a0))
        y0 = cy + r * np.sin(np.radians(a0))
        t = min((6 - cx) / (np.cos(np.radians(a0)) + 1e-9) if np.cos(np.radians(a0)) > 0 else 1e9,
                (0 - cx) / (np.cos(np.radians(a0)) - 1e-9) if np.cos(np.radians(a0)) < 0 else 1e9,
                (6 - cy) / (np.sin(np.radians(a0)) + 1e-9) if np.sin(np.radians(a0)) > 0 else 1e9,
                (0 - cy) / (np.sin(np.radians(a0)) - 1e-9) if np.sin(np.radians(a0)) < 0 else 1e9)
        x1 = cx + t * np.cos(np.radians(a0))
        y1 = cy + t * np.sin(np.radians(a0))
        f.line((x0, y0), (x1, y1), lw=LW_LINE * 0.8)
    f.text('A', (cx, cy), dx=0, dy=0, fs=11, roman=True)
    label_pos = {
        'B': (1.3, 5.0), 'C': (4.6, 5.0), 'D': (4.5, 1.7),
        'E': (1.9, 0.9), 'F': (0.75, 3.0),
    }
    for lab, pos in label_pos.items():
        f.text(lab, pos, dx=0, dy=0, fs=11, roman=True)
    return _save(f, 'jsg26f1_q25')


if __name__ == '__main__':
    print('q25', q25())
    print('done')
