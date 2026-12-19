"""광북1 기말 기출유사 17~22번 해설용 벤 다이어그램(A, B, X 세 집합, 8개 영역 a~h).
색각 규칙: 남색(#1F3A8A)만 강조, 빗금/굵기 병행. 실행: python3 gb26_venn_figs.py
영역: a=A만(X밖) b=A∩B(X밖) c=B만(X밖) d=A∩X(B밖) e=A∩B∩X f=B∩X(A밖) g=X만 h=어디에도 없음
2026-12-17: 평가원 스타일(PFig)로 재작도.
"""
import os, json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from pyeongga_style import PFig

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png')


def _save(f, name):
    info = f.save(os.path.join(OUT, f'{name}.png'))
    with open(os.path.join(OUT, f'{name}.json'), 'w', encoding='utf-8') as fp:
        json.dump(info, fp, ensure_ascii=False)
    return info


NAVY = '#1F3A8A'
TINT = '#E4E9F6'
PLACE = {'a': (-1.05, 0.72), 'b': (0.0, 0.80), 'c': (1.05, 0.72), 'd': (-0.66, -0.06),
         'e': (0.0, 0.04), 'f': (0.66, -0.06), 'g': (0.0, -1.12), 'h': (-1.58, -1.38)}
CA, CB, CX, R = (-0.55, 0.35), (0.55, 0.35), (0.0, -0.55), 1.0
XL, YL = (-2.05, 2.05), (-1.95, 1.85)


def draw(f, ox, labels, hatch=(), fs=10, names=('A', 'B', 'X'), cap=None, emph=()):
    """ox: x방향 이동량. labels: {영역: 문자열 또는 문자열 리스트(줄별)}"""
    ax = f.ax
    plt.rcParams['hatch.linewidth'] = 0.5
    gx, gy = np.meshgrid(np.linspace(XL[0], XL[1], 1500), np.linspace(YL[0], YL[1], 1400))
    inA = (gx - CA[0]) ** 2 + (gy - CA[1]) ** 2 <= R * R
    inB = (gx - CB[0]) ** 2 + (gy - CB[1]) ** 2 <= R * R
    inX = (gx - CX[0]) ** 2 + (gy - CX[1]) ** 2 <= R * R
    reg = {'a': inA & ~inB & ~inX, 'b': inA & inB & ~inX, 'c': ~inA & inB & ~inX, 'd': inA & ~inB & inX,
           'e': inA & inB & inX, 'f': ~inA & inB & inX, 'g': ~inA & ~inB & inX}
    gxo = gx + ox
    ax.contourf(gxo, gy, inX.astype(float), levels=[0.5, 1.5], colors=[TINT], zorder=0.5)
    for k in hatch:
        ax.contourf(gxo, gy, reg[k].astype(float), levels=[0.5, 1.5], colors='none', hatches=['//////'], zorder=1)
    # U 상자
    ax.plot([XL[0] + ox, XL[1] + ox, XL[1] + ox, XL[0] + ox, XL[0] + ox], [YL[0], YL[0], YL[1], YL[1], YL[0]],
            color='k', lw=1.0, zorder=3)
    for c, col, lw in ((CA, 'k', 1.0), (CB, 'k', 1.0), (CX, NAVY, 1.8)):
        ax.add_patch(Circle((c[0] + ox, c[1]), R, fill=False, ec=col, lw=lw, zorder=3))
    f.text(f'${names[0]}$', (-1.42 + ox, 1.2), fs=fs + 1)
    f.text(f'${names[1]}$', (1.42 + ox, 1.2), fs=fs + 1)
    ax.annotate(f'${names[2]}$', xy=(1.12 + ox, -1.5), ha='center', va='center', fontsize=fs + 1, color=NAVY, zorder=6)
    f.text('$U$', (-1.82 + ox, 1.62), fs=fs + 1)
    for k, v in labels.items():
        p = PLACE[k]
        items = v if isinstance(v, list) else [v]
        if k in hatch:
            ax.add_patch(Circle((p[0] + ox, p[1]), 0.19, fc='white', ec='none', zorder=5.5))
        fl = fs
        step = 1.2
        if k == 'h' and len(items) <= 3:
            lines = [', '.join(items)]
        elif k == 'b' and len(items) == 2:
            lines = [', '.join(items)]
        elif len(items) == 3 and k in 'df':
            lines = items
            fl = fs - 1
            step = 1.0
            p = (p[0], p[1] - 0.14)
        elif len(items) == 3:
            lines = [items[0] + ', ' + items[1], items[2]]
            fl = fs - 1
        else:
            lines = items
        n = len(lines)
        for i, t in enumerate(lines):
            dy = (n - 1) / 2.0 * fs * step - i * fs * step
            if t == '∅':
                f.text(r'$\varnothing$', (p[0] + ox, p[1]), 0, dy, fs=fs + 1)
            elif k in emph:
                ax.annotate(f'${t}$', xy=(p[0] + ox, p[1]), xytext=(0, dy), textcoords='offset points',
                           ha='center', va='center', fontsize=fl, color=NAVY, zorder=6)
            else:
                f.text(f'${t}$', (p[0] + ox, p[1]), 0, dy, fs=fl)
    if cap:
        f.text(cap, (ox, 1.62), 0, 0, fs=fs + 1, roman=True)


def single(name, w, labels, **kw):
    f = PFig(XL, YL, w_hwp=w, name=name)
    draw(f, 0, labels, **kw)
    return _save(f, name)


def double(name, w, lab1, lab2, kw1=None, kw2=None, gap=4.3):
    f = PFig((XL[0], XL[1] + gap), YL, w_hwp=w, name=name)
    draw(f, 0, lab1, **(kw1 or {}))
    draw(f, gap, lab2, **(kw2 or {}))
    return _save(f, name)


def make():
    out = []
    L = {k: k for k in 'abcdefgh'}
    out.append(single('gb26_v_letters', 14500, L))
    Lp = {k: k + "'" for k in 'abcdefgh'}
    out.append(single('gb26_v22a', 14500, Lp))
    # 17: A-B=2, B-A=2 / 18: 3, 2 -> 조건 반영(a=c=0, g>=1)
    for nm, d, f_ in (('gb26_v17b', '2', '2'), ('gb26_v18b', '3', '2')):
        out.append(single(nm, 14500, {'a': '0', 'b': 'b', 'c': '0', 'd': d, 'e': 'e', 'f': f_, 'g': 'g', 'h': 'h'},
                          hatch=('a', 'c'), emph=('g',)))
    out.append(single('gb26_v19b', 14500, {'a': '0', 'b': 'b', 'c': '0', 'd': '2', 'e': 'e', 'f': '2', 'g': 'g', 'h': 'h'},
                      hatch=('a', 'c'), emph=('g',)))
    for nm, d, f_ in (('gb26_v20b', '2', '3'), ('gb26_v21b', '2', '3')):
        out.append(single(nm, 14500, {'a': '0', 'b': 'b', 'c': '0', 'd': d, 'e': 'e', 'f': f_, 'g': '0', 'h': 'h'},
                          hatch=('a', 'c', 'g')))
    # 17: 두 경우 (e,g)=(1,1),(0,2)
    def cnt(**kw):
        return {k: str(v) for k, v in kw.items()}
    out.append(double('gb26_v17c', 29000,
                      cnt(a=0, b=2, c=0, d=2, e=1, f=2, g=1, h=2), cnt(a=0, b=3, c=0, d=2, e=0, f=2, g=2, h=1),
                      dict(hatch=('a', 'c'), cap='(i)'), dict(hatch=('a', 'c'), cap='(ii)')))
    out.append(double('gb26_v18c', 29000,
                      cnt(a=0, b=2, c=0, d=3, e=1, f=2, g=1, h=1), cnt(a=0, b=3, c=0, d=3, e=0, f=2, g=2, h=0),
                      dict(hatch=('a', 'c'), cap='(i)'), dict(hatch=('a', 'c'), cap='(ii)')))
    # 19: 최소/최대 원소 배치
    out.append(double('gb26_v19c', 29000,
                      {'a': '∅', 'b': ['7', '9'], 'c': '∅', 'd': ['1', '3'], 'e': '5', 'f': ['11', '13'], 'g': '15', 'h': ['17', '19']},
                      {'a': '∅', 'b': ['5', '7', '9'], 'c': '∅', 'd': ['1', '3'], 'e': '∅', 'f': ['11', '13'], 'g': ['17', '19'], 'h': '15'},
                      dict(hatch=('a', 'c'), cap='min'), dict(hatch=('a', 'c'), cap='max'), ))
    # 20: g=0, e 는 3,5,7 중 자유
    out.append(double('gb26_v20c', 29000,
                      {'a': '∅', 'b': ['3', '5', '7'], 'c': '∅', 'd': ['1', '9'], 'e': '∅', 'f': ['2', '4', '6'], 'g': '∅', 'h': ['8', '10']},
                      {'a': '∅', 'b': '∅', 'c': '∅', 'd': ['1', '9'], 'e': ['3', '5', '7'], 'f': ['2', '4', '6'], 'g': '∅', 'h': ['8', '10']},
                      dict(hatch=('a', 'c', 'g'), cap='min'), dict(hatch=('a', 'c', 'g'), cap='max')))
    # 21: n(X)=7, e=2
    out.append(double('gb26_v21c', 29000,
                      {'a': '∅', 'b': ['7', '9'], 'c': '∅', 'd': ['1', '2'], 'e': ['3', '5'], 'f': ['4', '6', '8'], 'g': '∅', 'h': '10'},
                      {'a': '∅', 'b': ['3', '5'], 'c': '∅', 'd': ['1', '2'], 'e': ['7', '9'], 'f': ['4', '6', '8'], 'g': '∅', 'h': '10'},
                      dict(hatch=('a', 'c', 'g'), cap='min'), dict(hatch=('a', 'c', 'g'), cap='max')))
    # 22: 예시 a=2, b=6 -> A={1,2,3,4,5}, B={1,2,6}
    out.append(single('gb26_v22b', 14500,
                      {'a': '∅', 'b': ['1', '2'], 'c': '∅', 'd': ['3', '4', '5'], 'f': '6', 'g': '7', 'h': '8'},
                      hatch=('a', 'c'), names=('A', 'B', 'X')))
    return out


if __name__ == '__main__':
    for o in make():
        print(o['name'], o['w_px'], o['h_px'], o['h_hwp'])
