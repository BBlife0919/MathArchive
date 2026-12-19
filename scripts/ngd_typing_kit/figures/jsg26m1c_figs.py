# -*- coding: utf-8 -*-
"""진성고 2026 1학기중간 공통수학1 Q22 그림: 담장+정사각형/직사각형 구역 끈 배치도.
2026-12-04: 평가원 스타일(PFig)로 재작도. jsg26m1c_content.py와 대조해 기하·라벨 전부 원본과 동일
(한글 라벨 폰트만 AppleGothic -> Nanum Gothic 통일, 색각 규칙 문제 없음, 수정 없음).
실행: python3 jsg26m1c_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q22():
    f = PFig((-0.6, 10.5), (-0.6, 5.0), w_hwp=16000, name='jsg26m1c_q22')
    # 담장(위쪽, 회색 굵은 선)
    f.ax.plot([0, 8], [4, 4], color='#999999', lw=6, solid_capstyle='butt', zorder=1)
    f.text_kr('담장', (8.3, 4.3), ha='left', va='center', fs=8)

    # 끈: 좌/중/우 세로선 + 바닥 가로선
    f.line((0, 0), (0, 4), lw=LW_LINE)
    f.line((3, 0), (3, 4), lw=LW_LINE)
    f.line((8, 0), (8, 4), lw=LW_LINE)
    f.line((0, 0), (8, 0), lw=LW_LINE)

    f.text_kr('정사각형', (1.5, 2), fs=7.5)
    f.text_kr('직사각형', (5.5, 2), fs=7.5)
    return _save(f, 'jsg26m1c_q22')


if __name__ == '__main__':
    print('q22', q22())
    print('done')
