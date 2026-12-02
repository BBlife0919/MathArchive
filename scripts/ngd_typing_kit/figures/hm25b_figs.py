# -*- coding: utf-8 -*-
"""휘문중 2-2 기말(2025) 그림. 실행: python3 hm25b_figs.py [q03 q04 s03 ...]  (없으면 전부)
규칙(/타이핑): NGD 마크=직선과 나란히 겹치기, 길이=점선 '사이' 숫자, 각도 숫자=호 바로 바깥, 원본 인쇄 내용만, 검정 단색(회색 음영만).
q##=문제 그림, s##=해설 그림.
"""
import sys, os
from figlib import *
from matplotlib.patches import Ellipse, Polygon as MPoly, FancyBboxPatch, Rectangle
from matplotlib.font_manager import FontProperties

REG = {}
KFONT = '/System/Library/AssetsV2/com_apple_MobileAsset_Font8/7a0b5c0f3c1d41c4c52a33343496c9c65ad52c50.asset/AssetData/NanumGothic.ttc'
if not os.path.exists(KFONT):
    KFONT = '/Applications/Hancom Office HWP.app/Contents/Resources/Hnc/Shared/TTF/Install/Hancom Gothic Regular.ttf'
KFP = FontProperties(fname=KFONT)
FS_A = 7.5
GRAY = '#D9D9D9'


def reg(fn):
    REG[fn.__name__] = fn
    return fn


def nm(f, text, p, ref, d=9, **kw):
    """점 이름: ref에서 p로 향하는 방향 바깥쪽으로 d pt."""
    v = np.array(p, float) - np.array(ref, float)
    v = v / np.hypot(*v)
    f.lab(text, p, v[0] * d, v[1] * d, **kw)


def klab(f, text, p, fs=9.0, ha='center', va='center'):
    f.ax.text(p[0], p[1], text, fontproperties=KFP, fontsize=fs, ha=ha, va=va, zorder=6)


def ra(f, v, p1, p2, s):
    f.rightangle(v, p1, p2, s)


def lerp(p, q, t):
    return np.array(p, float) + t * (np.array(q, float) - np.array(p, float))


# ------------------------------------------------------------------ 3. 이등변삼각형
def _tri3(sol):
    B = P(0, 0); C = P(10, 0); A = P(5, 12)
    f = Fig('hm25b_s03' if sol else 'hm25b_q03', 9000, (-1.6, 11.6), (-4.0 if sol else -2.4, 14.4))
    f.poly([A, B, C])
    f.dimarc_pt(B, C, -1, '10', pt=(17 if sol else 9))
    nm(f, 'A', A, P(5, 6), 9); nm(f, 'B', B, P(5, 3), 9); nm(f, 'C', C, P(5, 3), 9)
    if sol:
        M = P(5, 0)
        f.seg(A, M, ls='-', lw=0.8)
        ra(f, M, B, A, 0.7)
        f.lab('M', M, 0, -8)
        f.lab('12', lerp(A, M, 0.5), 8, 0, fs=FS_A)
        f.lab('13', lerp(A, B, 0.5), -9, 3, fs=FS_A)
        f.lab('13', lerp(A, C, 0.5), 9, 3, fs=FS_A)
        f.lab('5', lerp(B, M, 0.5), 0, 6, fs=FS_A)
        f.lab('5', lerp(M, C, 0.5), 0, 6, fs=FS_A)
        f.ngd_on(B, A, 0.3)
    else:
        f.ngd_on(B, A, 0.5)
    return f.save()


@reg
def q03():
    return _tri3(False)


@reg
def s03():
    return _tri3(True)


# ------------------------------------------------------------------ 4. 평행선 사이의 선분
def _tri4(sol):
    B = P(0, 0); C = P(10, 0); A = P(13.75, 14.52)
    D = lerp(A, B, 0.4); E = lerp(A, C, 0.4)
    f = Fig('hm25b_s04' if sol else 'hm25b_q04', 12500, (-3.6, 17.4), (-3.4, 17.6))
    f.seg(B, A); f.seg(B, C); f.seg(C, A); f.seg(D, E)
    f.dimarc_pt(B, D, -1, '12', pt=9)
    f.dimarc_pt(E, A, -1, '6', pt=7)
    f.dimarc_pt(B, C, -1, '10', pt=9)
    f.dimarc_pt(D, E, -1, '4', pt=8)                 # DE=4 도 길이 점선(원본과 동일)
    f.dimarc_pt(D, A, 1, '$x$', pt=9)              # AD=x
    f.dimarc_pt(C, E, -1, '$y$', pt=9)               # CE=y
    nm(f, 'A', A, P(8, 7), 9); nm(f, 'B', B, P(5, 5), 9); nm(f, 'C', C, P(5, 4), 9)
    f.lab('D', D, -9, 2); f.lab('E', E, 9, -6)
    f.ngd_on(B, C, 0.5)
    return f.save()


@reg
def q04():
    return _tri4(False)


# ------------------------------------------------------------------ 5. 합동인 두 직각삼각형을 낀 사다리꼴
def _q5(sol):
    A = P(0, 7); D = P(3, 7); B = P(0, 0); C = P(4, 0); E = P(0, 3)
    f = Fig('hm25b_s05' if sol else 'hm25b_q05', 8200, (-1.5, 6.2), (-1.6, 8.8))
    f.poly([A, B, C, D])
    f.seg(E, D); f.seg(E, C)
    ra(f, A, B, D, 0.4); ra(f, B, A, C, 0.4)
    f.dimarc_pt(B, C, -1, '4', pt=9)
    nm(f, 'A', A, P(1.5, 4), 9); nm(f, 'D', D, P(1, 4), 9); nm(f, 'B', B, P(2, 2), 9)
    nm(f, 'C', C, P(1, 2), 9); f.lab('E', E, -9, 0)
    if sol:
        ra(f, E, D, C, 0.4)
        f.lab('4', lerp(A, E, 0.5), -8, 0, fs=FS_A + 1)
        f.lab('3', lerp(E, B, 0.5), -8, 0, fs=FS_A + 1)
        f.lab('3', lerp(A, D, 0.5), 0, 8, fs=FS_A + 1)
        f.lab('5', lerp(E, D, 0.5), -8, 6, fs=FS_A + 1)
        f.lab('5', lerp(E, C, 0.5), 5, 8, fs=FS_A + 1)
    f.ngd_on(D, C, 0.5)
    return f.save()


@reg
def q05():
    return _q5(False)


@reg
def s05():
    return _q5(True)


# ------------------------------------------------------------------ 7~8. 사다리꼴 ABCD
def _trap(sol):
    B = P(0, 0); C = P(12, 0); A = P(2, 6); D = P(10, 6)
    E = lerp(A, B, 0.4); F = lerp(D, C, 0.4); O = lerp(A, C, 0.4)
    G = P(30 / 7, 18 / 7); H = P(2 + 10 * 4 / 7, 18 / 7)
    f = Fig('hm25b_s07' if sol else 'hm25b_q07', 12000, (-1.6, 13.6), (-2.2, 7.9))
    f.poly([A, B, C, D])
    f.seg(A, C); f.seg(B, D); f.seg(E, F); f.seg(E, C); f.seg(G, H)
    f.dimarc_pt(A, D, 1, '8', pt=8)
    f.dimarc_pt(B, C, -1, '12', pt=8)
    nm(f, 'A', A, P(6, 3), 9); nm(f, 'D', D, P(6, 3), 9); nm(f, 'B', B, P(6, 3), 9); nm(f, 'C', C, P(6, 3), 9)
    f.lab('E', E, -9, 2); f.lab('F', F, 9, 2)
    f.lab('O', O, 2, 8)
    f.lab('G', G, -3, -9); f.lab('H', H, 6, -9)
    if sol:
        f.lab('2', lerp(A, O, 0.5), 2, 4.5, fs=FS_A + 1)
        f.lab('3', lerp(O, C, 0.5), 2, 4.5, fs=FS_A + 1)
    f.ngd_on(B, G, 0.6) if False else f.ngd_on(P(7.2, 0.0), P(11.4, 0.0), 0.5)
    return f.save()


@reg
def q07():
    return _trap(False)


@reg
def s07():
    return _trap(True)


# ------------------------------------------------------------------ 9. 무게중심
def _q9(sol):
    B = P(0, 0); C = P(12, 0); A = P(4.0, 8.0); M = P(6, 0)
    G = (A + B + C) / 3; G2 = (G + B + M) / 3
    f = Fig('hm25b_s09' if sol else 'hm25b_q09', 13500, (-1.6, 13.6), (-2.0, 9.6))
    f.fill_poly([G, G2, M], '#BFBFBF', z=0.6)
    f.poly([A, B, C])
    f.seg(A, M, lw=0.8); f.seg(B, G, lw=0.8); f.seg(G, M, lw=0.8); f.seg(G2, M, lw=0.6); f.seg(G2, G, lw=0.6)
    f.dot(G, 1.3); f.dot(G2, 1.3)
    nm(f, 'A', A, P(6, 3), 9); nm(f, 'B', B, P(6, 3), 9); nm(f, 'C', C, P(6, 3), 9)
    f.lab('M', M, 0, -9); f.lab('G', G, 8, 3); f.lab("G′", G2, -9, -4)
    f.ngd_on(P(7.0, 0.0), P(11.6, 0.0), 0.5)
    return f.save()


@reg
def q09():
    return _q9(False)


# ------------------------------------------------------------------ 10. 정오각형
@reg
def q10():
    R = 3.0
    pts = {n: circ(R, a) for n, a in zip('ABCDE', (90, 162, 234, 306, 18))}
    f = Fig('hm25b_q10', 8800, (-4.4, 4.6), (-3.8, 4.9))
    f.poly([pts[k] for k in 'ABCDE'], fill='#E3E3E3')
    A = pts['A']
    f.dot(A, 1.1)
    f.dimarc_pt(A, pts['B'], 1, '1', pt=8)
    f.ax.annotate('', xy=lerp(A, pts['B'], 0.55) + np.array([0.15, -0.1]), xytext=lerp(A, pts['B'], 0.25) + np.array([0.15, -0.1]),
                  arrowprops=dict(arrowstyle='-|>', lw=0.8, color='k', mutation_scale=7, shrinkA=0, shrinkB=0), zorder=6)
    f.lab('P', A, 13, 5)
    f.lab('A', A, 0, 10); nm(f, 'B', pts['B'], P(0, 0), 9); nm(f, 'C', pts['C'], P(0, 0), 9)
    nm(f, 'D', pts['D'], P(0, 0), 9); nm(f, 'E', pts['E'], P(0, 0), 9)
    f.ngd_on(pts['C'], pts['D'], 0.5)
    return f.save()


def circ(r, deg, c=(0, 0)):
    a = np.radians(deg)
    return P(c[0] + r * np.cos(a), c[1] + r * np.sin(a))


# ------------------------------------------------------------------ 11. 피타고라스 나무
@reg
def q11():
    B = P(0, 0); C = P(6, 0)
    AB, AC = 4.8, 3.6
    A = P(AB ** 2 / 6, AB * AC / 6)

    def square(p, q, side):
        """선분 pq 를 한 변으로 하는 정사각형의 나머지 두 꼭짓점(side=+1: pq 진행방향 왼쪽)."""
        d = q - p
        n = P(-d[1], d[0]) * side
        return [p, q, q + n, p + n]
    sqs = []
    # 밑 정사각형(삼각형 반대쪽=아래)
    sq_bc = square(B, C, -1)
    # AB, AC 위 정사각형(삼각형 바깥쪽)
    sq_ab = square(B, A, -1)   # B->A 의 오른쪽=바깥(삼각형은 오른쪽? 확인)
    sq_ac = square(A, C, -1)
    # 삼각형 중심이 정사각형 반대편인지 확인해서 방향 교정
    cen = (A + B + C) / 3

    def outward(p, q):
        for s in (+1, -1):
            sq = square(p, q, s)
            c = sum(sq) / 4
            if np.dot(c - (p + q) / 2, cen - (p + q) / 2) < 0:
                return sq
    sq_bc = outward(B, C); sq_ab = outward(B, A); sq_ac = outward(A, C)

    def tree(sq, depth):
        """정사각형 sq 의 바깥 변(sq[2]-sq[3])을 빗변으로 하는 직각삼각형 + 두 변 정사각형(depth단계)."""
        out = [sq]
        if depth == 0:
            return out, []
        p, q = sq[3], sq[2]      # 바깥 변 (p->q)
        L = np.hypot(*(q - p))
        # 빗변 pq 위에 3:4:5 직각삼각형(바깥쪽). 직각 꼭짓점 T
        u = (q - p) / L; n = P(-u[1], u[0])
        c0 = np.array(sq[0]) - np.array(sq[3])   # p에서 안쪽 방향
        outn = -np.sign(np.dot(n, np.array(sq[0]) - np.array(sq[3]))) * n
        t = 0.8 * L
        T = p + u * (0.64 * L) + outn * (0.48 * L)     # 직각꼭짓점(피타고라스 3-4-5)
        tris = [(p, q, T)]
        subs = []
        for a, b in ((p, T), (T, q)):
            s = outward_from(a, b, (p + q + T) / 3)
            subs.append(s)
        return out + subs, tris
    def outward_from(p, q, ref):
        for s in (+1, -1):
            sq = square(p, q, s)
            c = sum(sq) / 4
            if np.dot(c - (p + q) / 2, ref - (p + q) / 2) < 0:
                return sq
    squares = [sq_bc, sq_ab, sq_ac]
    tris = [(B, C, A)]
    for sq in (sq_ab, sq_ac):
        o, t = tree(sq, 1)
        squares += o[1:]
        tris += t
    allpts = np.array([p for s in squares for p in s])
    x0, y0 = allpts.min(0) - 0.7; x1, y1 = allpts.max(0) + 0.7
    f = Fig('hm25b_q11', 11500, (x0, x1), (y0 - 0.3, y1 + 0.5))
    for s in squares:
        f.poly(s, fill='#C8C8C8', z=1.4)
    for t in tris:
        f.poly(list(t), fill='white', z=1.6)
    # 직각 표시: A, 그리고 두 삼각형 직각꼭짓점
    f.rightangle(A, B, C, 0.28)
    for (p, q, T) in tris[1:]:
        f.rightangle(T, p, q, 0.28)
    f.dimarc_pt(B, C, -1, '6cm', pt=7, fs=8.5)
    nm(f, 'A', A, cen, 8); nm(f, 'B', B, P(3, 1), 8); nm(f, 'C', C, P(3, 1), 8)
    f.ngd_on(sq_bc[0], sq_bc[3], 0.5)
    return f.save()


# ------------------------------------------------------------------ 12. 원뿔의 단면
@reg
def q12():
    Rr = 4.0; H = 10.0
    O = P(0, H)
    f = Fig('hm25b_q12', 9200, (-5.9, 5.3), (-1.8, 11.5))
    ry = lambda r: 0.28 * r

    def ell(y, r, dashed_back=True, lw=1.0):
        # 앞(아래쪽 반) 실선, 뒤(위쪽 반) 점선
        t = np.linspace(np.pi, 2 * np.pi, 120)
        f.ax.plot(r * np.cos(t), y + ry(r) * np.sin(t), color='k', lw=lw, zorder=2)
        t = np.linspace(0, np.pi, 120)
        f.ax.plot(r * np.cos(t), y + ry(r) * np.sin(t), color='k', lw=0.7, ls=(0, (3.2, 2.6)), zorder=2)
    # 음영
    tt = np.linspace(np.pi, 2 * np.pi, 120)
    f.fill_poly([P(0, H), P(-Rr, 0)] + [P(Rr * np.cos(x), ry(Rr) * np.sin(x)) for x in tt] + [P(Rr, 0)], '#E6E6E6', z=0.4)
    f.seg(O, P(-Rr, 0)); f.seg(O, P(Rr, 0))
    ell(0, Rr)
    ell(5, 2, lw=1.0); ell(7.5, 1, lw=1.0)
    for pt, tx in ((P(-1, 7.5), 'Q'), (P(-2, 5), 'P'), (P(-4, 0), 'R')):
        pass
    f.lab('O', O, 0, 9)
    f.lab('Q', P(-1.0, 7.5), -9, 0); f.lab('P', P(-2.0, 5), -9, 0); f.lab('R', P(-4, 0), -9, -3)
    f.lab('$A$', P(0, 8.5), 0, 0, fs=FS_A + 1.5)
    f.lab('$B$', P(0, 6.2), 0, 0, fs=FS_A + 1.5)
    f.lab('$C$', P(0, 2.2), 0, 0, fs=FS_A + 1.5)
    f.ngd_on(P(-4.0, 0.0) + P(0.5, 0.2), P(4, 0), 0.5) if False else f.ngd_on(P(1.0, 7.0), P(2.2, 4.5), 0.5)
    return f.save()


# ------------------------------------------------------------------ 14. 평행사변형
def _q14(sol):
    A = P(0, 0); D = P(9, 0); B = P(-6, -8); C = P(3, -8)
    E = lerp(B, C, 0.5); Fp = lerp(C, D, 0.5)
    Pt = (A + B + C) / 3; Qt = (A + C + D) / 3; O = (A + C) / 2
    f = Fig('hm25b_s14' if sol else 'hm25b_q14', 12500, (-9.0, 11.0), (-10.2, 3.0))
    f.poly([A, B, C, D])
    f.seg(A, C); f.seg(B, D); f.seg(A, E); f.seg(A, Fp)
    f.dimarc_pt(A, D, 1, '9', pt=8)
    if sol:
        f.lab('10', lerp(B, A, 0.5), -9, 0, fs=FS_A + 1)
    else:
        f.dimarc_pt(B, A, 1, '10', pt=9)
    nm(f, 'A', A, P(2, -4), 9); nm(f, 'D', D, P(3, -4), 9); nm(f, 'B', B, P(2, -4), 9); nm(f, 'C', C, P(2, -4), 9)
    f.lab('E', E, 0, -9); nm(f, 'F', Fp, P(4, -5), 9)
    f.lab('P', Pt, -7, 5); f.lab('O', O, 2, 8); f.lab('Q', Qt, 0, 7)
    if sol:
        H1 = P(-6, 0)
        f.dashed(H1, A); f.dashed(B, H1)
        ra(f, H1, B, A, 0.6)
        f.lab('H', H1, -3, 9)
        f.lab('8', lerp(B, H1, 0.5), -8, 0, fs=FS_A + 1)
        f.lab('6', lerp(H1, A, 0.5), 0, 7, fs=FS_A + 1)
        f.lab('17', lerp(O, Qt, 0.5), 4, -7.5, fs=FS_A + 1)
    f.ngd_on(B, C, 0.78)
    return f.save()


@reg
def q14():
    return _q14(False)


@reg
def s14():
    return _q14(True)


# ------------------------------------------------------------------ 15. 원뿔 속 닮은 원뿔
@reg
def q15():
    R = 5.0; Hh = 12.0
    A = P(0, Hh); O = P(0, 0)
    f = Fig('hm25b_q15', 10500, (-6.6, 6.9), (-3.9, 14.0))
    ry = lambda r: 0.2 * r

    def ell(y, r, dashed_all=False):
        t1 = np.linspace(np.pi, 2 * np.pi, 120); t2 = np.linspace(0, np.pi, 120)
        if dashed_all:
            for t in (t1, t2):
                f.ax.plot(r * np.cos(t), y + ry(r) * np.sin(t), color='k', lw=0.7, ls=(0, (3.2, 2.6)), zorder=2)
        else:
            f.ax.plot(r * np.cos(t1), y + ry(r) * np.sin(t1), color='k', lw=1.0, zorder=2)
            f.ax.plot(r * np.cos(t2), y + ry(r) * np.sin(t2), color='k', lw=0.7, ls=(0, (3.2, 2.6)), zorder=2)
    f.seg(A, P(-R, 0)); f.seg(A, P(R, 0))
    ell(0, R)
    ell(0, R / 2, dashed_all=True)
    f.dashed(A, O)
    ap = P(0, Hh / 2)
    f.dashed(ap, P(-R / 2, 0)); f.dashed(ap, P(R / 2, 0))
    f.seg(O, P(R, 0))
    f.dot(O, 1.2)
    f.lab('A', A, 0, 9); f.lab('O', O, -10, -1); f.lab('C', P(R, 0), 10, 1)
    E = P(R / 2, 0)
    f.dot(E, 1.2)
    f.ax.annotate('', xy=(E[0] + 0.05, E[1] - 0.05), xytext=(E[0] + 1.3, E[1] - 1.5),
                  arrowprops=dict(arrowstyle='-|>', lw=0.7, color='k', mutation_scale=6, shrinkA=0, shrinkB=0), zorder=6)
    f.lab('E', P(E[0] + 1.3, E[1] - 1.5), 5, -7)
    f.ngd_on(P(-4.4, 1.6), P(-1.0, 9.6), 0.5)
    return f.save()


# ------------------------------------------------------------------ 16. 히포크라테스 초승달
@reg
def q16():
    A = P(0, 0); B = P(10, 0); D = P(0, 4); C = P(10, 4); Pp = P(2, 4); O = P(5, 0)
    f = Fig('hm25b_q16', 13500, (-3.5, 13.5), (-2.3, 8.8))

    def semi(c, r, a0):
        t = np.radians(np.linspace(a0, a0 + 180, 200))
        return [P(c[0] + r * np.cos(x), c[1] + r * np.sin(x)) for x in t]
    f.ax.add_patch(MPoly([tuple(p) for p in [A, B, C, D]], closed=True, fc=GRAY, ec='none', zorder=0.5))
    for c, r, a0 in ((P(0, 2), 2, 90), (P(10, 2), 2, -90), (P(1, 4), 1, 0), (P(6, 4), 4, 0)):
        pts = semi(c, r, a0)
        f.ax.add_patch(MPoly([tuple(p) for p in pts], closed=True, fc=GRAY, ec='none', zorder=0.5))
        f.ax.plot([p[0] for p in pts], [p[1] for p in pts], color='k', lw=1.0, zorder=2)
    # 반원 O (흰색)
    pts = semi(O, 5, 0)
    f.ax.add_patch(MPoly([tuple(p) for p in pts], closed=True, fc='white', ec='none', zorder=1.0))
    f.ax.plot([p[0] for p in pts], [p[1] for p in pts], color='k', lw=1.0, zorder=2.5)
    f.seg(A, B); f.seg(A, D, z=3); f.seg(B, C, z=3); f.seg(D, C, z=3)
    f.dot(Pp, 1.3)
    f.lab('D', D, -9, 4); f.lab('C', C, 9, 4); f.lab('A', A, -8, -8); f.lab('B', B, 8, -8)
    f.lab('O', O, 0, -9); f.lab('P', Pp, 0, -9)
    f.ngd_on(P(0.2, -0.0), P(4.6, 0.0), 0.5) if False else f.ngd_on(P(5.6, 0.0), P(9.7, 0.0), 0.5)
    return f.save()


# ------------------------------------------------------------------ 17. 이등변삼각형 속 정사각형
def _q17(sol):
    B = P(-5, 0); C = P(5, 0); A = P(0, 12)
    s = 1560 / 289.0
    u = P(5, 12) / 13; n = P(12, -5) / 13
    D = B + u * (5 * s / 12); G = D + u * s; E = D + n * s; Fp = G + n * s
    f = Fig('hm25b_s17' if sol else 'hm25b_q17', 9500, (-8.6 if sol else -6.4, 7.4), (-4.4 if sol else -2.3, 14.7))
    f.poly([A, B, C])
    f.poly([D, E, Fp, G])
    nm(f, 'A', A, P(0, 6), 9); nm(f, 'B', B, P(0, 3), 9); nm(f, 'C', C, P(0, 3), 9)
    f.lab('D', D, -9, -2); f.lab('E', E, 9, -9); f.lab('F', Fp, 9, 2); f.lab('G', G, -9, 3)
    if sol:
        M = P(0, 0)
        f.dashed(A, M)
        ra(f, M, B, A, 0.7)
        f.lab('M', M, 0, -9)
        f.lab('12', lerp(A, M, 0.62), 8, 0, fs=FS_A + 1)
        f.lab('5', lerp(B, M, 0.5), 0, -7, fs=FS_A + 1)
        f.lab('13', lerp(A, B, 0.22), -11, 4, fs=FS_A + 1)
        f.lab('$s$', lerp(D, G, 0.5), 8, 3, fs=FS_A + 1.5)
        f.lab('$s$', lerp(D, E, 0.5), -3, 8, fs=FS_A + 1.5)
        f.dimarc_pt(B, C, -1, '10', pt=20, fs=FS_A + 1)
    f.ngd_on(C, A, 0.2)
    return f.save()


@reg
def q17():
    return _q17(False)


@reg
def s17():
    return _q17(True)


# ------------------------------------------------------------------ 19. 직각삼각형 ABC
def _q19(sol):
    B = P(0, 0); C = P(30, 0); A = P(10.8, 14.4); D = P(10, 0); M = P(15, 0)
    E = lerp(B, A, 1 / 3); Fp = lerp(A, C, 1 / 3)
    H = P(13.6, 4.8)
    f = Fig('hm25b_s19' if sol else 'hm25b_q19', 14000, (-3.0, 33.0), (-7.4, 19.4))
    f.poly([A, B, C])
    f.seg(A, D); f.seg(A, M); f.seg(D, E); f.seg(D, Fp)
    ra(f, E, B, D, 0.9)
    ra(f, Fp, D, C, 0.9) if False else ra(f, Fp, A, D, 0.9)
    f.dimarc_pt(A, E, -1, '12', pt=11)
    f.dimarc_pt(E, B, -1, '6', pt=11)
    f.dimarc_pt(A, C, 1, '24', pt=19)
    f.dimarc_pt(B, M, -1, '15', pt=17)
    nm(f, 'A', A, P(10, 5), 9); nm(f, 'B', B, P(10, 5), 9); nm(f, 'C', C, P(10, 5), 9)
    f.lab('E', E, 9, 6); f.lab('F', Fp, 8, 6); f.lab('D', D, -2, -9); f.lab('M', M, 4, -9)
    f.lab('H', H, 8, -4)
    if sol:
        f.lab('8', lerp(A, Fp, 0.5), 3, -7, fs=FS_A + 1)
        f.lab('12', lerp(D, Fp, 0.8), 6, -3, fs=FS_A + 1)
        f.lab('8', lerp(D, E, 0.5), 3, 4.5, fs=FS_A + 1)
    f.ngd_on(P(18.0, 0.0), P(26.0, 0.0), 0.5)
    return f.save()


@reg
def q19():
    return _q19(False)


@reg
def s19():
    return _q19(True)


# ------------------------------------------------------------------ 20. 정사면체·숫자 카드 표
@reg
def q20():
    W, H = 28000, 15200
    f = Fig('hm25b_q20', W, (0, 28.0), (0, 15.2))
    ax = f.ax
    ax.add_patch(Rectangle((0.15, 0.15), 27.7, 14.9, fill=False, ec='#4D4D4D', lw=1.0, zorder=3))
    ax.add_patch(Rectangle((0.15, 13.2), 27.7, 1.85, fc='#E6E6E6', ec='#4D4D4D', lw=1.0, zorder=3))
    ax.plot([14, 14], [0.15, 15.05], color='#4D4D4D', lw=1.0, zorder=3)
    klab(f, '정사면체', (7.1, 14.15), fs=9.5); klab(f, '숫자 카드', (21.0, 14.15), fs=9.5)
    # 전개도(큰 정삼각형 안에 가운데 역삼각형)
    s = 8.4
    Bl = P(2.6, 3.2); Br = P(2.6 + s, 3.2); T = P(2.6 + s / 2, 3.2 + s * np.sqrt(3) / 2)
    mA = lerp(Bl, T, 0.5); mB = lerp(Br, T, 0.5); mC = lerp(Bl, Br, 0.5)
    ax.plot([Bl[0], Br[0], T[0], Bl[0]], [Bl[1], Br[1], T[1], Bl[1]], color='k', lw=1.0, zorder=3)
    for a, b in ((mA, mB), (mB, mC), (mC, mA)):
        ax.plot([a[0], b[0]], [a[1], b[1]], color='k', lw=0.7, ls=(0, (3.2, 2.6)), zorder=3)
    cen = (mA + mB + mC) / 3
    f.lab('2', (T + mA + mB) / 3, 0, -2, fs=14); f.lab('3', (Bl + mA + mC) / 3, 0, -3, fs=14)
    f.lab('5', (Br + mB + mC) / 3, 0, -3, fs=14); f.lab('4', cen, 0, 2, fs=14)
    klab(f, '[전개도]', (2.6 + s / 2, 1.25), fs=9.5)
    # 카드
    def card(x, y, num, black):
        w, h = 2.3, 3.0
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=0.3', fc='#262626' if black else 'white',
                                    ec='#4D4D4D', lw=1.0, zorder=3))
        ax.add_patch(FancyBboxPatch((x + 0.28, y + 0.28), w - 0.56, h - 0.56, boxstyle='round,pad=0,rounding_size=0.15', fill=False,
                                    ec='white' if black else '#4D4D4D', lw=0.6, ls=(0, (3, 2)), zorder=4))
        ax.text(x + w / 2, y + h / 2, str(num), color='white' if black else 'k', fontsize=14, ha='center', va='center', zorder=5)
    xs = [15.4 + i * 2.95 for i in range(4)]
    for i, n in enumerate((2, 3, 4, 5)):
        card(xs[i], 8.0, n, False)
        card(xs[i], 2.6, n, True)
    klab(f, '[앞면]', (21.0, 7.25), fs=9.5)
    klab(f, '[뒷면]', (21.0, 1.8), fs=9.5)
    f.ngd_on(Bl, Br, 0.22)
    return f.save()


if __name__ == '__main__':
    names = sys.argv[1:] or list(REG)
    for n in names:
        print(n, REG[n]())
