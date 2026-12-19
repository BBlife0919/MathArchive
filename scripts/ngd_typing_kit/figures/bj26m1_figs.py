# -*- coding: utf-8 -*-
"""부산진고 2026 1학기중간 공통수학1 그림: q13 마차 좌석(4행x2열, 마부 칸 회색).
2026-12-17: 평가원 스타일(PFig)로 재작도(좌표·구성은 원본 그대로). 실행: python3 bj26m1_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE
from matplotlib.patches import Rectangle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q13():
    f = PFig((-0.1, 5.75), (-0.1, 2.75), w_hwp=15500, name='bj26m1_q13')
    cw, ch = 1.0, 0.66
    # 마부 칸(1행 오른쪽) 회색
    f.ax.add_patch(Rectangle((cw, 3 * ch), cw, ch, fc='#CCCCCC', ec='none', zorder=0.5))
    for r in range(5):
        f.line((0, r * ch), (2 * cw, r * ch), lw=LW_LINE)
    for c in range(3):
        f.line((c * cw, 0), (c * cw, 4 * ch), lw=LW_LINE)
    f.text_kr('마부', (1.5 * cw, 3.5 * ch))
    for i in range(4):
        y = (3.5 - i) * ch
        f.ax.annotate('', xy=(2 * cw + 0.12, y), xytext=(2 * cw + 0.55, y),
                      arrowprops=dict(arrowstyle='->', lw=0.7, color='k', shrinkA=0, shrinkB=0), zorder=5)
        f.text_kr(f'{i + 1}번 2인용 의자', (2 * cw + 0.68, y), ha='left')
    f.ngd_on((0, 0), (2 * cw, 0), frac=0.5)
    return _save(f, 'bj26m1_q13')


if __name__ == '__main__':
    print('q13', q13())
