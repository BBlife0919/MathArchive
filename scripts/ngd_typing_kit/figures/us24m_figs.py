# -*- coding: utf-8 -*-
"""운산고 2024 2학기중간 그림: Q5(X->X 사상, 5원소), Q12(계단형 함수그래프).
2026-12-04: 평가원 스타일(PFig)로 재작도.
 - Q12: 원본 그림에 점 (0,4)(즉 f(0)=4)가 빠져 있던 오류를 바로잡아 추가
   (해설 "f(0)=4,~f(1)=2,~f(2)=0,~f(3)=2,~f(4)=4"와 불일치했음 — X={0,1,2,3,4} 5개 원소 중 1개가 그림에서 누락).
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig
import matplotlib.patches as mpatches

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q05():
    f = PFig((-2.0, 7.5), (-2.8, 3.6), w_hwp=15000, name='us24m_q05')
    cx1, cx2 = 0, 5.0
    labs = ['1', '2', '3', '4', '5']
    ys = [2.0, 1.0, 0.0, -1.0, -2.0]
    f.ax.add_patch(mpatches.Ellipse((cx1, 0), 1.5, 5.2, fill=False, lw=1.1))
    f.ax.add_patch(mpatches.Ellipse((cx2, 0), 1.5, 5.2, fill=False, lw=1.1))
    f.text('$X$', (cx1, 2.9), fs=11)
    f.text('$X$', (cx2, 2.9), fs=11)
    f.ax.annotate('', xy=(cx2 - 1.3, 2.7), xytext=(cx1 + 1.3, 2.7), arrowprops=dict(arrowstyle='-|>', lw=0.8, color='k'))
    f.text('$f$', ((cx1 + cx2) / 2, 2.95), fs=11)
    pos1 = dict(zip(labs, ys))
    pos2 = dict(zip(labs, ys))
    for lab in labs:
        f.closed_point((cx1, pos1[lab]), r_pt=1.3)
        f.text(lab, (cx1, pos1[lab]), dx=-16, fs=10)
        f.closed_point((cx2, pos2[lab]), r_pt=1.3)
        f.text(lab, (cx2, pos2[lab]), dx=16, fs=10)
    mapping = {'1': '2', '2': '4', '3': '1', '4': '3', '5': '5'}
    for src, dst in mapping.items():
        p = (cx1 + 0.75, pos1[src])
        q = (cx2 - 0.75, pos2[dst])
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k'))
    return _save(f, 'us24m_q05')


def q12():
    f = PFig((-1.4, 5.3), (-1.4, 5.6), w_hwp=10500, name='us24m_q12')
    f.arrow_axes(-0.6, 5.0, -0.6, 5.0, origin=True)
    pts = [(0, 4), (1, 2), (2, 0), (3, 2), (4, 4)]  # (0,4) 추가: 해설 f(0)=4와 맞춤(원본 그림 누락분)
    for x, y in pts:
        f.closed_point((x, y))
        if y > 0 and x > 0:
            f.dashed((x, 0), (x, y))
        if x > 0 and y > 0:
            f.dashed((0, y), (x, y))
    for x in [1, 2, 3, 4]:
        f.text(str(x), (x, 0), dx=0, dy=-18, fs=9)
    for y in [2, 4]:
        f.text(str(y), (0, y), dx=-18, dy=0, fs=9)
    return _save(f, 'us24m_q12')


if __name__ == '__main__':
    print('q05', q05())
    print('q12', q12())
