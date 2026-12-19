# -*- coding: utf-8 -*-
"""충현고 2024 2학기기말 그림: Q2(함수그래프 5종), Q5(f,g 사상), Q6(무리함수), Q9(토너먼트), Q10(지도).
2026-12-04: 평가원 스타일(PFig)로 재작도. 실행: python3 chh24_figs.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.patches as mpatches
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q02():
    f = PFig((-1.6, 26.6), (-2.0, 3.1), w_hwp=28000, name='chh24_q02')
    panels = [(0, '1'), (6, '2'), (12, '3'), (18, '4'), (24, '5')]
    for ox, num in panels:
        f.arrow_axes(ox - 1.1, ox + 1.5, -1.1, 1.6, xl="", yl="", origin=False)
        f.text("$y$", (ox, 1.6), dx=10, dy=4, fs=8)
        f.text("$x$", (ox + 1.5, 0), dx=3, dy=-6, fs=8, ha='left')
        f.text(num + '.', (ox - 1.2, 1.9), dx=0, dy=2, fs=9, ha='left')
        if num == '1':
            def fx1(x, ox=ox):
                return 0.5 * (x - ox) ** 3 - 0.3
            f.curve(fx1, ox - 1, ox + 1.3, lw=1.0)
        elif num == '2':
            def fx2(x, ox=ox):
                return -np.abs(x - ox) + 1.2
            f.curve(fx2, ox - 1.1, ox + 1.1, lw=1.0)
        elif num == '3':
            xs1 = np.linspace(ox - 1.1, ox - 0.3, 20)
            xs2 = np.linspace(ox - 0.3, ox + 0.3, 20)
            xs3 = np.linspace(ox + 0.3, ox + 1.1, 20)
            f.ax.plot(xs1, [-1] * len(xs1), color='k', lw=1.0, zorder=3)
            f.ax.plot(xs2, (xs2 - ox) / 0.3, color='k', lw=1.0, zorder=3)
            f.ax.plot(xs3, [1] * len(xs3), color='k', lw=1.0, zorder=3)
        elif num == '4':
            def fx4(x, ox=ox):
                return 1.2 * (x - ox) ** 2 - 0.9
            f.curve(fx4, ox - 1.1, ox + 1.1, lw=1.07)
        elif num == '5':
            f.ax.plot([ox - 1.1, ox + 1.1], [-0.8, -0.8], color='k', lw=1.3, zorder=3)
            f.right_angle((ox, -0.8), (ox - 1, -0.8), (ox, 0), size_pt=4.0)
    return _save(f, 'chh24_q02')


def _mapdiag(f, cx, labels, maps, show_X=True):
    ys = [1.2, 0.4, -0.4, -1.2]
    f.ax.add_patch(mpatches.Ellipse((cx, 0), 1.3, 3.2, fill=False, lw=1.1))
    if show_X:
        f.text("$X$", (cx, 1.9), fs=11)
    for lab, y in zip(labels, ys):
        f.ax.plot([cx], [y], 'o', ms=2.6, color='k', zorder=5)
        f.text(f"${lab}$", (cx, y), dx=-14, fs=9.5)
    return dict(zip(labels, ys))


def q05():
    f = PFig((-2.0, 9.0), (-2.4, 2.6), w_hwp=27000, name='chh24_q05')
    cols = [0, 4.0, 8.0]
    labs = ['1', '2', '3', '4']
    ypos = {}
    for cx in cols:
        ypos[cx] = _mapdiag(f, cx, labs, None)
    f.ax.annotate('', xy=(cols[1] - 0.9, 1.9), xytext=(cols[0] + 0.9, 1.9),
                  arrowprops=dict(arrowstyle='-|>', lw=0.8, color='gray'))
    f.text("$f$", ((cols[0] + cols[1]) / 2, 2.15), fs=11)
    f.ax.annotate('', xy=(cols[2] - 0.9, 1.9), xytext=(cols[1] + 0.9, 1.9),
                  arrowprops=dict(arrowstyle='-|>', lw=0.8, color='gray'))
    f.text("$g$", ((cols[1] + cols[2]) / 2, 2.15), fs=11)
    fmap = {'1': '2', '2': '4', '3': '1', '4': '3'}
    gmap = {'1': '2', '2': '1', '3': '4', '4': '3'}
    for src, dst in fmap.items():
        p = (cols[0] + 0.55, ypos[cols[0]][src])
        q = (cols[1] - 0.55, ypos[cols[1]][dst])
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k'))
    for src, dst in gmap.items():
        p = (cols[1] + 0.55, ypos[cols[1]][src])
        q = (cols[2] - 0.55, ypos[cols[2]][dst])
        f.ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=0.9, color='k'))
    return _save(f, 'chh24_q05')


def q06():
    f = PFig((-3.3, 5.0), (-4.0, 2.0), w_hwp=14000, name='chh24_q06')

    def fx(x):
        return np.sqrt(3 * (x + 2)) - 3
    f.curve(fx, -2, 4.5, lw=1.07)
    f.closed_point((-2, -3))
    f.arrow_axes(-3.0, 4.6, -3.6, 1.6, xl="$x$", yl="$y$", origin=False)
    f.dashed((-2, 0), (-2, -3))
    f.dashed((-2, -3), (0, -3))
    f.text("$-2$", (-2, 0), dx=0, dy=10, fs=9)
    f.text("$-3$", (0, -3), dx=14, dy=0, fs=9)
    return _save(f, 'chh24_q06')


def q09():
    f = PFig((-0.5, 13.5), (-1.3, 5.0), w_hwp=24000, name='chh24_q09')
    leaves_x = [1, 2, 4, 5, 7, 8, 10, 11]
    pair_x = [(1, 2), (4, 5), (7, 8), (10, 11)]
    y0, y1, y2, y3 = 0.0, 1.4, 2.8, 4.2
    boxw, boxh = 0.75, 0.75
    for x in leaves_x:
        f.ax.add_patch(mpatches.Rectangle((x - boxw / 2, y0), boxw, boxh, fill=False, lw=1.0))
    mids1 = []
    for (xa, xb) in pair_x:
        xm = (xa + xb) / 2
        f.line((xa, y0 + boxh), (xa, y1), lw=1.0)
        f.line((xb, y0 + boxh), (xb, y1), lw=1.0)
        f.line((xa, y1), (xb, y1), lw=1.0)
        f.line((xm, y1), (xm, y2), lw=1.0)
        mids1.append(xm)
    xa, xb = mids1[0], mids1[1]
    xm1 = (xa + xb) / 2
    f.line((xa, y2), (xb, y2), lw=1.0)
    f.line((xm1, y2), (xm1, y3), lw=1.0)
    xa, xb = mids1[2], mids1[3]
    xm2 = (xa + xb) / 2
    f.line((xa, y2), (xb, y2), lw=1.0)
    f.line((xm2, y2), (xm2, y3), lw=1.0)
    f.line((xm1, y3), (xm2, y3), lw=1.0)
    xtop = (xm1 + xm2) / 2
    f.line((xtop, y3), (xtop, y3 + 0.6), lw=1.0)
    gl_centers = [1.5, 4.5, 7.5, 10.5]
    gl_labels = ['<1경기>', '<2경기>', '<3경기>', '<4경기>']
    for c, lab in zip(gl_centers, gl_labels):
        f.text_kr(lab, (c, -0.5), fs=8.5)
    f.ax.add_patch(mpatches.Rectangle((leaves_x[0] - boxw / 2 - 0.08, y0 - 0.08), boxw + 0.16, boxh + 0.16,
                                       fill=False, lw=1.3))
    f.text("A", (leaves_x[0], y0 + boxh / 2), fs=10, roman=True)
    return _save(f, 'chh24_q09')


def q10():
    f = PFig((-0.9, 9.5), (-0.5, 9.0), w_hwp=16000, name='chh24_q10')

    def blob(cx, cy, rx, ry, label):
        f.ax.add_patch(mpatches.Ellipse((cx, cy), rx * 2, ry * 2, fill=False, lw=1.1))
        f.text_kr(label, (cx, cy), fs=9)

    blob(3.3, 7.3, 1.7, 1.2, '철산동')
    blob(1.3, 5.6, 1.9, 1.8, '광명동')
    blob(3.8, 4.7, 1.5, 1.3, '하안동')
    blob(1.6, 1.7, 2.0, 2.2, '학온동')
    blob(4.9, 2.1, 1.8, 2.3, '소하동')
    return _save(f, 'chh24_q10')


if __name__ == '__main__':
    print('q02', q02())
    print('q05', q05())
    print('q06', q06())
    print('q09', q09())
    print('q10', q10())
