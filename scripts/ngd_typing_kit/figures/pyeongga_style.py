# -*- coding: utf-8 -*-
"""평가원 기출 문제집(대수·미적 21~26년)의 그림 스타일 — 측정값 기반 matplotlib 헬퍼.

원본: ~/Downloads/00_모의고사모음/평가원기출/대수 21년~26년.pdf, 미적 21년~26년.pdf (그림은 323ppi 래스터, 문제 이미지 폭 930px)
측정 기준: 1px = 72/323 = 0.223pt (원본 인쇄 크기). 그림 하나의 폭은 대개 1.4~1.8in, 라벨은 본문보다 약간 큰 ~11.5pt.

핵심(자세한 근거·비교는 docs/FIGURE_STYLE_평가원.md)
 1. 선: 검정 단색. 축 0.71pt, 직선 0.85pt, 곡선 1.07pt(곡선이 가장 굵다). 점선 0.56pt.
 2. 화살촉: 속이 찬 작은 삼각형(길이 3.8pt, 폭 2.9pt), 축 끝에만. 곡선·직선 끝에는 화살촉 없음.
 3. 점에는 동그라미(●○)를 찍지 않는다. 교점 라벨만 곁에 둔다.
 4. 점 이름(A,B,P,Q,O,H)은 로만체, 변수·함수 이름(x,y,f(x),t,k, 영역 A·B·C)은 이탤릭 — Computer Modern 계열.
 5. 라벨은 선과 겹치지 않게 선 곁 7~12px(1.5~2.7pt) 띄운다. 교점 라벨은 점의 오른쪽 아래/왼쪽 위처럼 선이 없는 사분면에.
 6. 함수식 라벨 'y=f(x)'는 곡선 끝(위쪽) 바깥에 이탤릭으로, 붙여 쓴다(공백 없음).
 7. 축은 그래프보다 약간 길게(곡선은 축 화살촉 근처에서 잘라 그림 상자 밖으로 계속되는 느낌). x·y 라벨은 화살촉 바로 옆.
 8. 직각 표시는 작은 정사각형(한 변 ≈ 라벨 높이의 0.35), 0.55pt.
 9. 영역 칠: 한 그림에 한 색 옅은 톤(원본: 분홍·청·보라·초록). 이 프로젝트는 색각 규칙 때문에 무채색 회색만 쓴다.
10. 영역 라벨(A,B,C)은 영역 안쪽에 이탤릭, 좁으면 가는 곡선 화살표로 지시.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle

PX = 72.0 / 323.0            # 1px(원본) = 0.223pt
LW_AX = 3.2 * PX             # 0.71pt  축
LW_LINE = 3.8 * PX           # 0.85pt  직선·선분
LW_CURVE = 4.8 * PX          # 1.07pt  곡선(가장 굵다)
LW_DASH = 2.5 * PX           # 0.56pt
ARROW_L = 17 * PX            # 3.8pt
ARROW_W = 13 * PX            # 2.9pt
FS = 10.0                    # 라벨 기본(2026-12-03 보강: 11.5pt는 긴 식 라벨과 겹침 유발 → 10pt로, 긴 식은 호출부에서 fs=9~9.5 지정)
LABEL_GAP = 9 * PX           # 선과 라벨 사이 기본 간격(pt)

plt.rcParams["mathtext.fontset"] = "cm"
plt.rcParams["font.family"] = "serif"
plt.rcParams["axes.unicode_minus"] = False


class PFig:
    """데이터 좌표 그림. **반드시 최종 삽입 크기(HWPUNIT) 그대로 그린다**(figlib.Fig와 동일 원칙,
    2026-12-03 사고 이후 확정) — 캔버스를 크게 그려놓고 문서 삽입 시 축소하면 글자·화살촉 같은
    가는 디테일이 뭉개지거나 떨어져 보인다(실측: 한글 실제 렌더에서 확인된 회귀).
    w_hwp를 주면 그 폭(HWPUNIT, 1인치=7200)에 정확히 맞춰 unit_in을 역산한다 — 이 경로를 기본으로 쓸 것.
    unit_in을 직접 줄 때는 호출자가 그 그림이 '그 배율 그대로' 삽입된다는 걸 책임진다."""

    def __init__(self, xlim, ylim, unit_in=0.42, w_hwp=None, dpi=323, name="fig"):
        self.name = name
        self.xlim, self.ylim = xlim, ylim
        if w_hwp is not None:
            unit_in = (w_hwp / 7200.0) / (xlim[1] - xlim[0])
        self.unit = unit_in
        w = (xlim[1] - xlim[0]) * unit_in
        h = (ylim[1] - ylim[0]) * unit_in
        self.w_hwp = round(w * 7200)
        self.h_hwp = round(h * 7200)
        self.fig = plt.figure(figsize=(w, h), dpi=dpi)
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(*xlim); self.ax.set_ylim(*ylim); self.ax.axis("off")
        self.pt_per_unit = unit_in * 72.0

    # ---- 기본 요소
    def line(self, p, q, lw=LW_LINE, ls="-", z=2):
        self.ax.plot([p[0], q[0]], [p[1], q[1]], color="k", lw=lw, ls=ls, solid_capstyle="butt", zorder=z)

    def dashed(self, p, q):
        self.line(p, q, lw=LW_DASH, ls=(0, (3.2, 2.4)))

    def curve(self, fn, a, b, n=800, lw=LW_CURVE, z=2.5):
        xs = np.linspace(a, b, n)
        self.ax.plot(xs, [fn(x) for x in xs], color="k", lw=lw, solid_capstyle="butt", zorder=z)

    def arrow_axes(self, x0, x1, y0, y1, xl="$x$", yl="$y$", origin=True):
        """x축은 x0→x1, y축은 y0→y1. 끝에 속이 찬 작은 삼각형."""
        for (p, q) in (((x0, 0), (x1, 0)), ((0, y0), (0, y1))):
            self.ax.plot([p[0], q[0]], [p[1], q[1]], color="k", lw=LW_AX, solid_capstyle="butt", zorder=2)
            d = np.array(q, float) - np.array(p, float); d /= np.hypot(*d)
            n = np.array([-d[1], d[0]])
            L = ARROW_L / self.pt_per_unit; W = ARROW_W / self.pt_per_unit
            tip = np.array(q, float); base = tip - d * L
            back = tip - d * L * 0.78                      # 뒤가 살짝 오목한 촉
            self.ax.add_patch(Polygon([tip, base + n * W / 2, back, base - n * W / 2], closed=True,
                                      fc="k", ec="k", lw=0.2, zorder=3))
        gap = 6 * PX / PX                                      # 라벨 간격(px→pt는 offset_pt에서)
        self.text(xl, (x1, 0), dx=2, dy=7, ha="center")
        self.text(yl, (0, y1), dx=-8, dy=2, ha="center")
        if origin:
            self.text("O", (0, 0), dx=-7, dy=-9, ha="center", roman=True)

    def right_angle(self, v, p1, p2, size_pt=3.4):
        u1 = np.array(p1, float) - v; u1 /= np.hypot(*u1)
        u2 = np.array(p2, float) - v; u2 /= np.hypot(*u2)
        s = size_pt / self.pt_per_unit
        a, b, c = v + s * u1, v + s * (u1 + u2), v + s * u2
        self.ax.plot([a[0], b[0], c[0]], [a[1], b[1], c[1]], color="k", lw=LW_DASH, zorder=3)

    def fill(self, xs, ys_up, ys_lo, fc="#D9D9D9"):
        self.ax.fill_between(xs, ys_lo, ys_up, fc=fc, ec="none", zorder=0.6)

    # ---- 도형 기본 (작도보강 2026-12-15: figlib.Fig 포팅, 직선류=LW_LINE/곡선류=LW_CURVE 유지)
    def poly(self, pts, lw=LW_LINE, fc=None, z=1.5, close=True):
        """다각형(변은 직선이므로 LW_LINE). fc를 주면 옅은 회색조로 내부를 채운다(색각 규칙: 무채색만)."""
        pts = [tuple(p) for p in pts]
        if fc:
            self.ax.add_patch(Polygon(pts, closed=True, fill=True, fc=fc, ec="none", zorder=z - 0.5))
        xs = [p[0] for p in pts] + ([pts[0][0]] if close else [])
        ys = [p[1] for p in pts] + ([pts[0][1]] if close else [])
        self.ax.plot(xs, ys, color="k", lw=lw, solid_capstyle="butt", solid_joinstyle="round", zorder=z)

    def circle(self, c, r, lw=LW_CURVE, fc=None, z=2.5):
        """원(곡선이므로 LW_CURVE가 기본)."""
        if fc:
            self.ax.add_patch(Circle(c, r, fc=fc, ec="none", zorder=z - 0.5))
        self.ax.add_patch(Circle(c, r, fill=False, ec="k", lw=lw, zorder=z))

    def arc(self, c, r, a0, a1, lw=LW_CURVE, ls="-", z=2.5):
        """호(원의 일부, 곡선이므로 LW_CURVE가 기본)."""
        from matplotlib.patches import Arc
        self.ax.add_patch(Arc(c, 2 * r, 2 * r, theta1=a0, theta2=a1, lw=lw, ls=ls, ec="k", zorder=z))

    def fill_poly(self, pts, fc="#D9D9D9", z=0.5):
        """임의 다각형 영역 채우기(색각 규칙: 무채색 회색조만)."""
        self.ax.add_patch(Polygon([tuple(p) for p in pts], closed=True, fc=fc, ec="none", zorder=z))

    def wedge_fill(self, c, r, a0, a1, fc="#D9D9D9", z=0.5):
        """부채꼴 영역 채우기(색각 규칙: 무채색 회색조만)."""
        from matplotlib.patches import Wedge
        self.ax.add_patch(Wedge(c, r, a0, a1, fc=fc, ec="none", zorder=z))

    # ---- 라벨: 점 이름은 로만체, 변수·식은 이탤릭(mathtext)
    def text(self, s, p, dx=0, dy=0, ha="center", va="center", roman=False, fs=FS):
        if roman and not s.startswith("$"):
            s = r"$\mathrm{" + s + "}$"
        self.ax.annotate(s, xy=p, xytext=(dx, dy), textcoords="offset points", ha=ha, va=va,
                         fontsize=fs, zorder=6)

    def point(self, name, p, dx, dy):
        """교점·꼭짓점 이름. 점은 찍지 않는다(평가원 스타일 규칙)."""
        self.text(name, p, dx, dy, roman=True)

    def text_kr(self, s, p, dx=0, dy=0, ha="center", va="center", fs=FS):
        """한글 라벨(벽면, 단위 서술 등 수식이 아닌 한글). mathtext에는 한글 글리프가 없어 나눔고딕으로 직접 그린다."""
        from matplotlib.font_manager import FontProperties
        fp = FontProperties(family="Nanum Gothic")
        self.ax.annotate(s, xy=p, xytext=(dx, dy), textcoords="offset points", ha=ha, va=va,
                         fontsize=fs, fontproperties=fp, zorder=6)

    def open_point(self, p, r_pt=1.6):
        """구간 끝점이 포함되지 않음을 뜻하는 ○ (작도보강 C-9, 점 이름 규칙과는 별개)."""
        r = r_pt / self.pt_per_unit
        self.ax.add_patch(Circle(p, r, fc="white", ec="k", lw=LW_DASH, zorder=5))

    def closed_point(self, p, r_pt=1.6):
        """구간 끝점이 포함됨을 뜻하는 ● (작도보강 C-9)."""
        r = r_pt / self.pt_per_unit
        self.ax.add_patch(Circle(p, r, fc="k", ec="k", lw=0, zorder=5))

    # ---- 각도/치수/화살표 (작도보강 2026-12-03: figlib.Fig에서 포팅, 선 굵기는 평가원 스타일 유지)
    def text_size(self, text, fs=None, italic=False):
        """텍스트 실제 렌더 크기(pt): (폭, 높이)."""
        t = self.ax.text(0, 0, text, fontsize=fs or FS, fontstyle="italic" if italic else "normal")
        self.fig.canvas.draw()
        bb = t.get_window_extent(self.fig.canvas.get_renderer())
        t.remove()
        return bb.width * 72.0 / self.fig.dpi, bb.height * 72.0 / self.fig.dpi

    def angle(self, v, p1, p2, r, text=None, tr=None, lw=LW_DASH, double=False, dtext=(0, 0), fs=None, roman=False):
        """꼭짓점 v에서 반직선 v->p1, v->p2 사이 각에 호(반지름 r, 데이터 단위). p1에서 p2로 반시계 최소각.
        text가 있으면 각 크기에 맞춰 호가 안 눌리게 반지름을 조정하고, 호 바로 바깥에 글자를 놓는다(작도보강 B-5)."""
        a1 = np.degrees(np.arctan2(p1[1] - v[1], p1[0] - v[0]))
        a2 = np.degrees(np.arctan2(p2[1] - v[1], p2[0] - v[0]))
        d = (a2 - a1) % 360
        if d > 180:
            a1, a2 = a2, a1
            d = 360 - d
        from matplotlib.patches import Arc
        self.ax.add_patch(Arc(v, 2 * r, 2 * r, theta1=a1, theta2=a1 + d, lw=lw, ec="k", zorder=2))
        if double:
            self.ax.add_patch(Arc(v, 2 * r * 1.25, 2 * r * 1.25, theta1=a1, theta2=a1 + d, lw=lw, ec="k", zorder=2))
        if text is not None:
            mid = np.radians(a1 + d / 2)
            if tr is None:
                w, h = self.text_size(text, fs, not roman)
                half = abs(np.cos(mid)) * w / 2 + abs(np.sin(mid)) * h / 2
                tr = r + (half + 2.5) / self.pt_per_unit
            pos = (v[0] + tr * np.cos(mid), v[1] + tr * np.sin(mid))
            self.text(text, pos, dtext[0], dtext[1], fs=fs or FS, roman=roman)
        return a1, d

    def dimarc(self, p, q, bulge, text=None, fs=None, roman=False, lw=LW_DASH, pad=2.5, n=400):
        """길이 표시 점선 곡선(작도보강 B-6). bulge: p->q 왼쪽 법선으로 부푼 정도(데이터 단위).
        글자가 길수록 더 휘게(bulge를 pt로 지정하려면 dimarc_pt 사용). 점선 가운데가 끊기고 거기에 값이 들어간다."""
        p, q = np.array(p, float), np.array(q, float)
        u = q - p
        nrm = np.array([-u[1], u[0]]) / np.hypot(*u)
        ctrl = (p + q) / 2 + nrm * bulge * 2
        t = np.linspace(0, 1, n)[:, None]
        pts = (1 - t) ** 2 * p + 2 * (1 - t) * t * ctrl + t ** 2 * q
        seg = np.hypot(*np.diff(pts, axis=0).T)
        cum = np.concatenate([[0], np.cumsum(seg)])
        mid_s = cum[-1] / 2
        top = (p + q) / 2 + nrm * bulge
        if text:
            w, h = self.text_size(text, fs, not roman)
            tang = u / np.hypot(*u)
            half = (abs(tang[0]) * w / 2 + abs(tang[1]) * h / 2 + pad) / self.pt_per_unit
            keep = np.abs(cum - mid_s) >= half
        else:
            keep = np.ones(len(cum), bool)
        for part in (pts[keep & (cum < mid_s)], pts[keep & (cum >= mid_s)]):
            if len(part) > 1:
                self.ax.plot(part[:, 0], part[:, 1], ls=(0, (3.2, 2.4)), lw=lw, color="k", zorder=2,
                             dash_capstyle="butt")
        if text:
            self.text(text, top, fs=fs or FS, roman=roman)
        return top

    def dimarc_pt(self, p, q, side, text=None, pt=9.0, **kw):
        """dimarc의 bulge를 pt로 지정(side=+1/-1로 휘는 방향). pt>=8 권장(숫자-실선 겹침 방지)."""
        return self.dimarc(p, q, side * pt / self.pt_per_unit, text, **kw)

    def lab_arrow(self, text, target, label_xy, rad=0.25, roman=False, fs=None, lw=LW_DASH, shrink_b=1.0):
        """라벨을 대상 곁에 둘 수 없을 때(작도보강 B-3/4): 라벨은 label_xy에, 대상(target)까지 살짝 휜 곡선
        화살표로 잇는다. 화살표는 라벨 바로 옆에서 출발해 대상을 정확히 가리킨다. 둘 다 데이터 좌표."""
        s = text
        if roman and not s.startswith("$"):
            s = r"$\mathrm{" + s + "}$"
        self.ax.annotate(s, xy=target, xytext=label_xy, textcoords="data", ha="center", va="center",
                         fontsize=fs or FS, zorder=6,
                         arrowprops=dict(arrowstyle="-|>,head_length=0.3,head_width=0.15", lw=lw, color="k",
                                         connectionstyle=f"arc3,rad={rad}", shrinkA=4.0, shrinkB=shrink_b))

    def ticks(self, p, q, n=1, size=0.07, gap=0.05, lw=LW_DASH, frac=0.5):
        """선분 pq 위 같은-길이 표시(눈금 n개), 선분에 비스듬히(슬래시)."""
        p, q = np.array(p, float), np.array(q, float)
        m = p + frac * (q - p)
        u = (q - p) / np.hypot(*(q - p))
        nrm = np.array([-u[1], u[0]])
        for i in range(n):
            off = (i - (n - 1) / 2) * gap
            c = m + u * off
            a, b = c + nrm * size / 2, c - nrm * size / 2
            a2, b2 = a + u * size * 0.25, b - u * size * 0.25
            self.ax.plot([a2[0], b2[0]], [a2[1], b2[1]], color="k", lw=lw, zorder=3)

    def ngd_on(self, p, q, frac=0.5, fs=6):
        """NGD 마크(#CCCCCC): 직선 하나와 나란하게, 글자 중심을 그 선 위에 얹어 선과 겹치게 한다."""
        p, q = np.array(p, float), np.array(q, float)
        c = p + frac * (q - p)
        ang = np.degrees(np.arctan2(q[1] - p[1], q[0] - p[0]))
        while ang > 90:
            ang -= 180
        while ang <= -90:
            ang += 180
        th = np.radians(ang)
        up = np.array([-np.sin(th), np.cos(th)])
        cap = 0.68 * fs
        base = c - up * (cap / 2.0) / self.pt_per_unit
        self.ax.text(base[0], base[1], "NGD", color="#CCCCCC", fontsize=fs, rotation=ang, rotation_mode="anchor",
                     ha="center", va="baseline", fontweight="bold", zorder=4)

    def check_layout(self, pad_pt=0.6):
        """라벨 겹침·잘림 자동 점검(경고만 출력, 작도보강 G-20). 시각 검수를 대체하지 않는다 — 최종 확인은
        한글 실제 렌더에서 사용자가 직접(G-21: 확인한 것과 못한 것을 나눠 보고)."""
        self.fig.canvas.draw()
        r = self.fig.canvas.get_renderer()
        fb = self.fig.bbox
        texts = []
        for t in self.ax.texts:
            if not t.get_text().strip():
                continue
            col = matplotlib.colors.to_hex(t.get_color()).lower()
            if col not in ("#000000",):
                continue
            texts.append((t.get_text(), t.get_window_extent(r)))
        pts = []
        for ln in self.ax.lines:
            xy = ln.get_xydata()
            if len(xy) < 2:
                continue
            d = self.ax.transData.transform(xy)
            for a, b in zip(d[:-1], d[1:]):
                n = max(2, int(np.hypot(*(b - a)) / 2))
                pts.append(np.linspace(a, b, n))
        for pa in self.ax.patches:
            try:
                path = pa.get_path().transformed(pa.get_transform())
                v = path.interpolated(30).vertices if hasattr(path, "interpolated") else path.vertices
                if pa.get_fill() and pa.get_edgecolor()[3] == 0:
                    continue
                pts.append(v)
            except Exception:
                pass
        P_ = np.vstack(pts) if pts else np.zeros((0, 2))
        warns = []
        for i, (tx, bb) in enumerate(texts):
            if bb.x0 < fb.x0 - 1 or bb.y0 < fb.y0 - 1 or bb.x1 > fb.x1 + 1 or bb.y1 > fb.y1 + 1:
                warns.append(f"잘림: {tx}")
            inner = (bb.x0 + pad_pt, bb.y0 + pad_pt, bb.x1 - pad_pt, bb.y1 - pad_pt)
            if len(P_):
                hit = ((P_[:, 0] > inner[0]) & (P_[:, 0] < inner[2]) & (P_[:, 1] > inner[1]) & (P_[:, 1] < inner[3])).sum()
                if hit > 0:
                    warns.append(f"선과 겹침: {tx}")
            for tx2, bb2 in texts[i + 1:]:
                if bb.x0 < bb2.x1 - pad_pt and bb2.x0 < bb.x1 - pad_pt and bb.y0 < bb2.y1 - pad_pt and bb2.y0 < bb.y1 - pad_pt:
                    warns.append(f"글자끼리 겹침: {tx} / {tx2}")
        if warns:
            print(f"  ⚠ [{self.name}] " + " | ".join(warns))
        return warns

    def _ink_bbox_display(self, r):
        """실제로 그려진 선·점(패치 포함)·글자의 전체 bbox(디스플레이=픽셀 좌표).
        Axes.get_tightbbox()은 축이 꺼져 있어도 축 영역 전체를 bbox로 잡아서 못 쓴다
        (실측 확인, 2026-12-10) — 아티스트 단위로 직접 모은다."""
        from matplotlib.transforms import Bbox
        xs, ys = [], []
        for t in self.ax.texts:
            if not t.get_text().strip():
                continue
            bb = t.get_window_extent(r)
            xs += [bb.x0, bb.x1]
            ys += [bb.y0, bb.y1]
        for ln in self.ax.lines:
            xy = ln.get_xydata()
            if len(xy) < 1:
                continue
            d = self.ax.transData.transform(xy)
            xs += list(d[:, 0])
            ys += list(d[:, 1])
        for pa in self.ax.patches:
            try:
                # get_transform()은 이미 get_patch_transform()을 포함한다(Patch.get_transform =
                # patch_transform + axes.transData) — 따로 또 .transformed(get_patch_transform())을
                # 앞에 걸면 center/scale이 중복 적용돼 Circle/Arc류(센터+반지름 기반 패치, patch_transform이
                # non-identity)의 bbox가 엉뚱하게 부풀거나 밀린다(2026-12-15 확정, Polygon/Wedge처럼
                # patch_transform이 Identity인 경우만 우연히 안전했음). get_transform() 하나만 적용할 것.
                path = pa.get_path().transformed(pa.get_transform())
                v = path.interpolated(30).vertices if hasattr(path, "interpolated") else path.vertices
                xs += list(v[:, 0])
                ys += list(v[:, 1])
            except Exception:
                pass
        if not xs:
            return self.ax.get_window_extent(r)
        return Bbox.from_extents(min(xs), min(ys), max(xs), max(ys))

    def autofit(self, margin_pt=6.0):
        """캔버스를 실제로 그려진 부분(선·점·글자)의 딱 맞는 bbox + 여백만큼으로 다시 맞춘다
        (2026-12-10 확정: 그림은 항상 그려진 영역만 캔버스로 잡아야 함 — 빈 여백이 문서에서
        불필요하게 자리를 많이 차지하면 안 됨). unit_in(실제 삽입 배율)은 그대로 유지하고
        캔버스 크기만 줄어든다."""
        self.fig.canvas.draw()
        r = self.fig.canvas.get_renderer()
        bbox = self._ink_bbox_display(r)
        inv = self.ax.transData.inverted()
        x0, y0 = inv.transform((bbox.x0, bbox.y0))
        x1, y1 = inv.transform((bbox.x1, bbox.y1))
        mdata = margin_pt / self.pt_per_unit
        x0 -= mdata
        y0 -= mdata
        x1 += mdata
        y1 += mdata
        w = (x1 - x0) * self.unit
        h = (y1 - y0) * self.unit
        self.fig.set_size_inches(w, h)
        self.ax.set_xlim(x0, x1)
        self.ax.set_ylim(y0, y1)
        self.xlim, self.ylim = (x0, x1), (y0, y1)
        self.w_hwp = round(w * 7200)
        self.h_hwp = round(h * 7200)

    def save(self, path):
        self.autofit()
        self.check_layout()
        self.fig.savefig(path, dpi=323, facecolor="white")
        plt.close(self.fig)
        from PIL import Image
        im = Image.open(path)
        return dict(name=self.name, file=path, w_px=im.size[0], h_px=im.size[1],
                    w_hwp=self.w_hwp, h_hwp=self.h_hwp)
