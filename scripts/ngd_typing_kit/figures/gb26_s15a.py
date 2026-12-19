import os, json
import numpy as np
import matplotlib.pyplot as plt
from pyeongga_style import PFig, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def make():
    f = PFig((-2.0, 3.2), (-1.25, 1.95), w_hwp=10500, name='gb26_s15a')
    ax = f.ax
    plt.rcParams['hatch.linewidth'] = 0.5
    xl = np.linspace(-1, 0, 100); xr = np.linspace(0, 1, 100)
    ax.fill_between(xl, 0, xl ** 2, facecolor='none', hatch='/////', edgecolor='k', lw=0, zorder=1)
    ax.fill_between(xr, 0, xr ** 2, facecolor='none', hatch='\\\\\\\\\\', edgecolor='k', lw=0, zorder=1)
    ax.annotate('', xy=(2.0, 0), xytext=(-1.7, 0), arrowprops=dict(arrowstyle='-|>', lw=1.0, color='k'))
    ax.annotate('', xy=(0, 1.6), xytext=(0, -0.6), arrowprops=dict(arrowstyle='-|>', lw=1.0, color='k'))
    xs = np.linspace(-1, 1, 200)
    ax.plot(xs, xs ** 2, color='k', lw=LW_CURVE, zorder=3)
    f.line((-1, -0.4), (-1, 1.4))
    f.dashed((1, 0), (1, 1))
    f.text('$x$', (2.0, 0), 6, -3); f.text('$y$', (0, 1.6), 7, 3)
    f.text('O', (0, 0), -7, -8, roman=True)
    f.text('$-1$', (-1, 0), -3, -9, ha='right', va='top')
    f.text('$1$', (1, 0), 4, -9, va='top')
    f.text(r'$\frac{1}{3}$', (-0.5, 0), 0, -18, fs=9.5)
    f.text(r'$\frac{1}{3}$', (0.5, 0), 0, -18, fs=9.5)
    f.text('$y=x^{2}$', (1.05, 1.05), 4, 4, ha='left', fs=9.5)
    f.ngd_on((1.15, 0), (2.0, 0), 0.5)
    return _save(f, 'gb26_s15a')


if __name__ == '__main__':
    print(make())
