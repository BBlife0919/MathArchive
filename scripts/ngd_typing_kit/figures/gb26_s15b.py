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


K = 0.5          # 세로 압축(개략도): 눈금값은 실제 값, 좌표는 0.5배로 그림


def Y(y): return K * y


def make():
    f = PFig((0.5, 5.9), (Y(-4.3), Y(5.8)), w_hwp=14500, name='gb26_s15b')
    ax = f.ax
    plt.rcParams['hatch.linewidth'] = 0.5
    xs = np.linspace(2, 3, 200)
    c1 = 4 - (xs - 3) ** 2
    c2 = (xs - 2) ** 2 - 3
    ax.fill_between(xs, Y(c1), Y(4), facecolor='none', hatch='/////', edgecolor='k', lw=0, zorder=1)
    ax.fill_between(xs, Y(-3), Y(c2), facecolor='none', hatch='\\\\\\\\\\', edgecolor='k', lw=0, zorder=1)
    ax.annotate('', xy=(4.1, 0), xytext=(0.9, 0), arrowprops=dict(arrowstyle='-|>', lw=1.0, color='k'))
    ax.annotate('', xy=(1.0, Y(5.0)), xytext=(1.0, Y(-4.0)), arrowprops=dict(arrowstyle='-|>', lw=1.0, color='k'))
    ax.plot(xs, Y(c1), color='k', lw=LW_CURVE, zorder=3)
    ax.plot(xs, Y(c2), color='k', lw=LW_CURVE, zorder=3)
    f.line((2, Y(-3.4)), (2, Y(4.4)))
    f.line((3, Y(-3.4)), (3, Y(4.4)))
    f.dashed((2, Y(4)), (3, Y(4)))
    f.dashed((2, Y(-3)), (3, Y(-3)))
    f.text('$x$', (4.1, 0), 6, -3); f.text('$y$', (1.0, Y(5.0)), 7, 3)
    f.text('O', (1.0, 0), -7, -8, roman=True)
    f.text('$2$', (2, 0), -5, -9, va='top', ha='right')
    f.text('$3$', (3, 0), 5, -9, va='top', ha='left')
    f.text('$4$', (2, Y(4)), -6, 0, ha='right')
    f.text('$-3$', (2, Y(-3)), -6, 0, ha='right')
    f.text('$y=-(x-3)^{2}+4$', (3.0, Y(4.0)), 8, 0, ha='left', fs=9)
    f.text('$y=(x-2)^{2}-3$', (3.0, Y(-1.9)), 8, 0, ha='left', fs=9)
    f.text(r'$S_{1}$', (3.0, Y(3.15)), 8, 0, ha='left', fs=9.5)
    f.text(r'$S_{2}$', (3.0, Y(-3.0)), 8, 0, ha='left', fs=9.5)
    f.text(r'$S$', (2.5, Y(0.5)), 0, 0, fs=11)
    f.ngd_on((3, Y(-3.4)), (3, Y(4.4)), 0.64)
    return _save(f, 'gb26_s15b')


if __name__ == '__main__':
    print(make())
