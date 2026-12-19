"""광북1 기출유사 104~109번 해설용 벤 다이어그램. 영역: a=A만 b=B만 c=C만 d=A∩B만 e=B∩C만 f=C∩A만 g=A∩B∩C h=밖
색각: 흑백+빗금(빈 영역). 109번은 두 집합(a=A만 b=A∩B c=B만 d=밖).
2026-12-17: 평가원 스타일(PFig)로 재작도."""
import os, json
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


PLACE = {'a': (-1.05, 0.72), 'b': (1.05, 0.72), 'c': (0.0, -1.12), 'd': (0.0, 0.80),
         'e': (0.66, -0.06), 'f': (-0.66, -0.06), 'g': (0.0, 0.04), 'h': (-1.58, -1.38)}
CA, CB, CC, R = (-0.55, 0.35), (0.55, 0.35), (0.0, -0.55), 1.0
XL, YL = (-2.05, 2.05), (-1.95, 1.85)


def _put(f, ox, p, items, fs, hatched):
    if hatched:
        f.ax.add_patch(Circle((p[0] + ox, p[1]), 0.19, fc='white', ec='none', zorder=5.5))
    step = 1.2
    if len(items) == 3:
        lines = [items[0] + ', ' + items[1], items[2]]
    else:
        lines = items
    n = len(lines)
    for i, t in enumerate(lines):
        dy = (n - 1) / 2.0 * fs * step - i * fs * step
        f.text(f'${t}$', (p[0] + ox, p[1]), 0, dy, fs=fs)


def draw3(f, ox, labels, hatch=(), fs=10, cap=None):
    import numpy as np
    ax = f.ax
    plt.rcParams['hatch.linewidth'] = 0.5
    gx, gy = np.meshgrid(np.linspace(XL[0], XL[1], 1500), np.linspace(YL[0], YL[1], 1400))
    iA = (gx - CA[0]) ** 2 + (gy - CA[1]) ** 2 <= R * R
    iB = (gx - CB[0]) ** 2 + (gy - CB[1]) ** 2 <= R * R
    iC = (gx - CC[0]) ** 2 + (gy - CC[1]) ** 2 <= R * R
    reg = {'a': iA & ~iB & ~iC, 'b': ~iA & iB & ~iC, 'c': ~iA & ~iB & iC, 'd': iA & iB & ~iC,
           'e': ~iA & iB & iC, 'f': iA & ~iB & iC, 'g': iA & iB & iC}
    for k in hatch:
        ax.contourf(gx + ox, gy, reg[k].astype(float), levels=[0.5, 1.5], colors='none', hatches=['//////'], zorder=1)
    ax.plot([XL[0] + ox, XL[1] + ox, XL[1] + ox, XL[0] + ox, XL[0] + ox], [YL[0], YL[0], YL[1], YL[1], YL[0]], color='k', lw=1.0, zorder=3)
    for c in (CA, CB, CC):
        ax.add_patch(Circle((c[0] + ox, c[1]), R, fill=False, ec='k', lw=1.2, zorder=3))
    f.text('$A$', (-1.42 + ox, 1.2), fs=fs + 1)
    f.text('$B$', (1.42 + ox, 1.2), fs=fs + 1)
    f.text('$C$', (1.12 + ox, -1.5), fs=fs + 1)
    f.text('$U$', (-1.82 + ox, 1.62), fs=fs + 1)
    for k, v in labels.items():
        items = v if isinstance(v, list) else [v]
        p = PLACE[k]
        _put(f, ox, p, items, fs, k in hatch)
    if cap:
        f.text(cap, (ox, 1.62), 0, 0, fs=fs + 1, roman=True)


def draw2(f, ox, labels, fs=10):
    ax = f.ax
    ca, cb = (-0.55, 0.1), (0.55, 0.1)
    ax.plot([-2.05 + ox, 2.05 + ox, 2.05 + ox, -2.05 + ox, -2.05 + ox], [-1.45, -1.45, 1.5, 1.5, -1.45], color='k', lw=1.0, zorder=3)
    for c in (ca, cb):
        ax.add_patch(Circle((c[0] + ox, c[1]), 1.0, fill=False, ec='k', lw=1.2, zorder=3))
    f.text('$A$', (-1.4 + ox, 0.95), fs=fs + 1)
    f.text('$B$', (1.4 + ox, 0.95), fs=fs + 1)
    f.text('$U$', (-1.82 + ox, 1.2), fs=fs + 1)
    for k, p in (('a', (-1.05, 0.1)), ('b', (0.0, 0.1)), ('c', (1.05, 0.1)), ('d', (-1.6, -1.05))):
        f.text(f'${labels[k]}$', (p[0] + ox, p[1]), fs=fs)


def one3(name, w, labels, **kw):
    f = PFig(XL, YL, w_hwp=w, name=name)
    draw3(f, 0, labels, **kw)
    return _save(f, name)


def two3(name, w, l1, l2, k1=None, k2=None, gap=4.3):
    f = PFig((XL[0], XL[1] + gap), YL, w_hwp=w, name=name)
    draw3(f, 0, l1, **(k1 or {}))
    draw3(f, gap, l2, **(k2 or {}))
    return _save(f, name)


def cnt(**kw):
    return {k: str(v) for k, v in kw.items()}


def make():
    o = []
    L = {k: k for k in 'abcdefgh'}
    o.append(one3('gb26_w_letters', 14500, L))
    # 104
    o.append(one3('gb26_w104b', 14500, dict(a='a', b='1', c='2', d='d', e='1', f='f', g='1', h='h')))
    o.append(two3('gb26_w104c', 29000, cnt(a=0, b=1, c=2, d=2, e=1, f=0, g=1, h=0), cnt(a=0, b=1, c=2, d=1, e=1, f=1, g=1, h=0),
                  dict(hatch=('a', 'f'), cap='(i)'), dict(hatch=('a',), cap='(ii)')))
    # 105
    o.append(one3('gb26_w105b', 14500, dict(a='a', b='b', c='c', d='2-x', e='2-x', f='2-x', g='x', h='1'), fs=9))
    o.append(two3('gb26_w105c', 29000, dict(a='a', b='b', c='c', d='1', e='1', f='1', g='1', h='1'),
                  cnt(a=0, b=0, c=0, d=2, e=2, f=2, g=0, h=1),
                  dict(cap='x=1'), dict(hatch=('a', 'b', 'c', 'g'), cap='x=0')))
    # 106
    o.append(two3('gb26_w106b', 29000, dict(a='a', b='0', c='c', d='d', e='1', f='f', g='1', h='h'),
                  dict(a='a', b='1', c='c', d='d', e='0', f='f', g='2', h='h'),
                  dict(hatch=('b',), cap='g=1'), dict(hatch=('e',), cap='g=2')))
    o.append(two3('gb26_w106c', 29000, cnt(a=0, b=0, c=0, d=2, e=1, f=2, g=1, h=0), cnt(a=0, b=0, c=2, d=0, e=1, f=0, g=1, h=2),
                  dict(hatch=('a', 'b', 'c'), cap='max'), dict(hatch=('a', 'b', 'd', 'f'), cap='min')))
    # 107
    o.append(one3('gb26_w107b', 14500, dict(a='a', b='0', c='2', d='d', e='0', f='f', g='2', h='h'), hatch=('b', 'e')))
    o.append(two3('gb26_w107c', 29000, cnt(a=0, b=0, c=2, d=0, e=0, f=0, g=2, h=2), cnt(a=0, b=0, c=2, d=2, e=0, f=0, g=2, h=0),
                  dict(hatch=('a', 'b', 'd', 'e', 'f'), cap='min'), dict(hatch=('a', 'b', 'e', 'f'), cap='max')))
    # 108
    o.append(one3('gb26_w108b', 14500, dict(a='a', b='b', c='c', d='3-x', e='3-x', f='3-x', g='x', h='1'), fs=9))
    o.append(two3('gb26_w108c', 29000, cnt(a=0, b=0, c=0, d=2, e=2, f=2, g=1, h=1), dict(a='a', b='b', c='c', d='0', e='0', f='0', g='3', h='1'),
                  dict(hatch=('a', 'b', 'c'), cap='x=1'), dict(hatch=('d', 'e', 'f'), cap='x=3')))
    # 109
    f = PFig((-2.05, 2.05), (-1.45, 1.5), w_hwp=14500, name='gb26_w109a')
    draw2(f, 0, dict(a='a', b='b', c='c', d='d')); o.append(_save(f, 'gb26_w109a'))
    f = PFig((-2.05, 2.05), (-1.45, 1.5), w_hwp=14500, name='gb26_w109b')
    draw2(f, 0, dict(a='3', b='3', c='2', d='1')); o.append(_save(f, 'gb26_w109b'))
    return o


if __name__ == '__main__':
    for x in make():
        print(x['name'], x['w_px'], x['h_px'])
