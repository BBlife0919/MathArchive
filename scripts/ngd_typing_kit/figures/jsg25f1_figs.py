# -*- coding: utf-8 -*-
"""진성고 2025 1학기기말 공통수학1 Q2 그림(네 학교 A,B,C,D 연결망).
2026-12-04: 평가원 스타일(PFig)로 재작도. jsg25f1_content.py와 대조해 기하·라벨 전부 원본과 동일(수정 없음).
실행: python3 jsg25f1_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from matplotlib.patches import Circle
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def curve(f, p, q, bend, lw=1.0):
    """p-q를 잇는 2차 베지어 곡선(bend: 수직 방향 휨 정도, 0이면 직선)."""
    p = np.array(p, float)
    q = np.array(q, float)
    mid = (p + q) / 2
    d = q - p
    n = np.array([-d[1], d[0]])
    n = n / np.hypot(*n)
    ctrl = mid + n * bend
    t = np.linspace(0, 1, 60)
    pts = (1 - t)[:, None] ** 2 * p + 2 * (1 - t)[:, None] * t[:, None] * ctrl + t[:, None] ** 2 * q
    f.ax.plot(pts[:, 0], pts[:, 1], color='k', lw=lw, zorder=2)


def q02():
    f = PFig((-1.6, 1.6), (-1.6, 1.6), w_hwp=16000, name='jsg25f1_q02')
    R = 0.28
    A = (-1.1, 0.0)
    B = (0.0, 1.0)
    C = (0.0, -1.0)
    D = (1.1, 0.0)
    pts = {'A': A, 'B': B, 'C': C, 'D': D}

    # A-B: 2 lines
    curve(f, A, B, 0.07)
    curve(f, A, B, -0.07)
    # A-C: 1 line
    curve(f, A, C, 0.0)
    # B-C: 1 line
    curve(f, B, C, 0.0)
    # B-D: 3 lines
    curve(f, B, D, 0.10)
    curve(f, B, D, 0.0)
    curve(f, B, D, -0.10)
    # C-D: 2 lines
    curve(f, C, D, 0.07)
    curve(f, C, D, -0.07)

    for name, p in pts.items():
        f.ax.add_patch(Circle(p, R, facecolor='white', edgecolor='k', lw=1.1, zorder=3))
        f.text(name, p, fs=11, roman=True)
    return _save(f, 'jsg25f1_q02')


if __name__ == '__main__':
    print('q02', q02())
    print('done')
