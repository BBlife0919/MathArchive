import os, json
from pyeongga_style import PFig, LW_CURVE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


def g(x):
    return (x - 1) * (x - 3) if x <= 3 else -(x - 3) * (x - 5)


def make(name='gb26_s3a', marks=False):
    import numpy as np
    f = PFig((-2.4, 7.9), (-2.7, 3.1), w_hwp=13500, name=name)
    ax = f.ax
    ax.annotate('', xy=(7.2, 0), xytext=(-0.5, 0), arrowprops=dict(arrowstyle='-|>', lw=1.0, color='k'))
    ax.annotate('', xy=(0, 2.6), xytext=(0, -2.3), arrowprops=dict(arrowstyle='-|>', lw=1.0, color='k'))
    xs = np.linspace(0.25, 5.75, 600)
    ys = np.array([g(x) for x in xs])
    ax.plot(xs, ys, color='k', lw=LW_CURVE, zorder=3)
    f.text('$x$', (7.2, 0), 6, -3); f.text('$y$', (0, 2.6), 7, 3)
    f.text('O', (0, 0), -7, 8, roman=True)
    f.text(r'$\alpha$', (1, 0), 6, 8, ha='left', va='bottom')
    f.text(r'$\beta$', (3, 0), -5, 8, ha='right', va='bottom')
    f.text(r'$2\beta-\alpha$', (5, 0), 12, -8, ha='left', va='top')
    if not marks:
        f.dashed((2, 0), (2, -1))
        f.text(r'$\frac{\alpha+\beta}{2}$', (2, -1), 0, -9, va='top', fs=9)
        f.dashed((0, -1), (2, -1))
        f.text(r'$g\left(-\frac{p}{2}\right)$', (0, -1), -6, 0, ha='right', fs=9)
        f.ngd_on((5.7, 0), (6.9, 0), 0.5)
    else:
        u, s, t = 1.5, 2.5, 4.5
        for xv, nm, dx, dy in ((u, 'P', -9, -7), (s, 'Q', 9, -7), (t, 'R', 9, 5)):
            f.dashed((xv, 0), (xv, g(xv)))
            f.text(nm, (xv, g(xv)), dx, dy, fs=10, roman=True)
        f.dashed((u, g(u)), (s, g(s)))
        f.dashed((u, g(u)), (t, g(t)))
        f.ngd_on((5.7, 0), (6.9, 0), 0.5)
    return _save(f, name)


if __name__ == '__main__':
    print(make())
