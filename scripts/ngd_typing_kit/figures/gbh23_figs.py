# -*- coding: utf-8 -*-
"""광휘고 2023 2학기 기말 수학2 그림 3종 (Q6, Q7, Q14). 실행: python3 gbh23_figs.py
2026-12-03: 평가원 스타일(PFig)로 재작도. 좌표·도형은 원본과 동일 유지(명백한 오류 없음)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def q06():
    f = PFig((-0.6, 9.0), (-2.0, 2.9), w_hwp=15000, name="gbh23_q06")
    f.arrow_axes(-0.5, 8.3, -1.8, 2.6, xl="", yl="")
    f.text("$t$", (8.3, 0), dx=3, dy=7, ha="center")
    f.text("$v(t)$", (0, 2.6), dx=-4, dy=0, ha="right")
    pts = [(0, 1), (2, -1), (5, 2), (6, 2), (8, -1)]
    for p, q in zip(pts, pts[1:]):
        f.line(p, q)
    f.dashed((0, 2), (6, 2))
    f.dashed((2, -1), (8, -1))
    f.dashed((5, 0), (5, 2))
    f.dashed((6, 0), (6, 2))
    f.text("$2$", (0, 2), dx=-8, dy=0, ha="right")
    f.text("$1$", (0, 1), dx=-8, dy=0, ha="right")
    f.text("$-1$", (0, -1), dx=-8, dy=-4, ha="right")
    for xv in (1, 2, 3, 5, 6, 7, 8):
        f.text(f"${xv}$", (xv, 0), dx=0, dy=-10, ha="center")
    return _save(f, "gbh23_q06")


def q07():
    f = PFig((-3.0, 3.0), (-5.8, 2.0), w_hwp=11000, name="gbh23_q07")
    f.arrow_axes(-2.6, 2.6, -5.3, 1.65, xl="$x$", yl="$y$", origin=False)

    def fx(x):
        return x ** 2 - 5

    f.curve(fx, -2.4, 2.4)
    f.text("$y=x^{2}-5$", (-1.55, 1.2), ha="center", fs=9)
    f.text("$-5$", (0, -5), dx=-13, dy=0, ha="right")

    x0 = 1.55
    y0 = fx(x0)
    f.line((-x0, 0), (x0, 0))
    f.line((x0, 0), (x0, y0))
    f.line((x0, y0), (-x0, y0))
    f.line((-x0, y0), (-x0, 0))
    f.text("O", (0, 0), dx=-7, dy=6, ha="right", va="bottom", roman=True)
    return _save(f, "gbh23_q07")


def q14():
    f = PFig((-2.5, 3.3), (-1.8, 1.8), w_hwp=14000, name="gbh23_q14")
    f.arrow_axes(-2.3, 2.9, -1.5, 1.5, xl="$x$", yl="$y$", origin=False)
    f.line((-2.2, 1), (-1, 1))
    f.line((1, 1), (2.8, 1))

    def fx(x):
        return -x ** 2

    f.curve(fx, -1, 1)
    for p in [(-1, 1), (1, 1), (-1, -1), (1, -1)]:
        f.open_point(p)
    f.dashed((-1, 1), (-1, -1))
    f.dashed((1, 1), (1, -1))
    f.dashed((-1, 1), (0, 1))
    f.dashed((1, 1), (0, 1))
    f.dashed((-1, -1), (0, -1))
    f.dashed((1, -1), (0, -1))
    f.text("$1$", (0, 1), dx=-8, dy=2, ha="right")
    f.text("$-1$", (-1, 0), dx=-4, dy=-10, ha="right")
    f.text("$1$", (1, 0), dx=4, dy=-10, ha="left")
    f.text("$-1$", (0, -1), dx=-9, dy=0, ha="right")
    f.text("O", (0, 0), dx=-7, dy=6, ha="right", va="bottom", roman=True)
    f.text("$y=f'(x)$", (1.4, 1.25), ha="left", fs=9)
    return _save(f, "gbh23_q14")


if __name__ == '__main__':
    print('q06', q06())
    print('q07', q07())
    print('q14', q14())
    print('done')
