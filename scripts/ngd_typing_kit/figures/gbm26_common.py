# -*- coding: utf-8 -*-
"""광명북고 미적분1 그림 공용 헬퍼 (PFig 기반). 2026-12-04: figlib -> pyeongga_style 전환(batch 9)."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyeongga_style import PFig, LW_LINE, LW_CURVE


def axes(f, x0, x1, y0, y1):
    f.arrow_axes(x0, x1, y0, y1, origin=False)


def curve(f, fn, a, b, n=400, lw=LW_CURVE):
    xs = np.linspace(a, b, n)
    f.ax.plot(xs, fn(xs), color='k', lw=lw, solid_capstyle='round', zorder=3)
