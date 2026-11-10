"""적분 교재 HWPX 파싱 — parse_hwpx 를 그대로 쓰되, 이 교재에서 발견된 변환 결함을 import 시점에 패치한다.

패치 목록 (2026-11-10, 적분 교재 조판 중 발견 — 기존 DB 적재분에도 같은 결함이 있을 수 있음):
 1. 중괄호 없는 `A over B` 의 분자/분모 범위 (hwp_fix.fix_script) — 오조판 + KaTeX 오류
 2. 변환 후 남는 HWP 리터럴(NEARROW 등) 정리 (hwp_fix.fix_latex)
 3. hp:imgClip 으로 한 비트맵을 잘라 쓰는 그림 (자르기 정보가 없으면 선지 그림이 뒤바뀜)
 4. <hp:lineBreak/> 가 버려져 해설의 여러 줄이 한 줄로 붙던 문제
 6. 그림 캡션 텍스트 누락 (hp:caption)
 5. _postprocess_latex 가 허용 목록(_LATEX_KEEP) 밖 명령의 백슬래시를 지우던 문제 (nearrow/searrow/mp 추가)
"""
from __future__ import annotations

import inspect
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import parse_hwpx as P
from kp_integral.hwp_fix import fix_latex, fix_script

SIZES: dict = {}

# ---- 1,2. 수식 변환 ----
# _postprocess_latex 는 _LATEX_KEEP 밖의 `\\명령`은 백슬래시를 지워 버린다 — 새로 쓰는 기호를 허용 목록에 추가
P._LATEX_KEEP |= {"nearrow", "searrow", "mp", "lbrace", "rbrace"}
_orig = P.hwp_eq_to_latex
P.hwp_eq_to_latex = lambda script: fix_latex(_orig(fix_script(script)))


# ---- 3. 그림 자르기 + 표시 크기 ----
def _process_pic_clip(pic_elem, items):
    """hp:imgClip 이 원본 비트맵의 일부만 가리키면 `imageN@좌,상,우,하`(0~1 비율)로 참조를 남긴다."""
    img_el = pic_elem.find(".//" + P.NS_CORE + "img")
    if img_el is None:
        return
    ref = img_el.attrib.get("binaryItemIDRef", "")
    if not ref:
        return
    clip = pic_elem.find(P.NS_PAR + "imgClip")
    dim = pic_elem.find(P.NS_PAR + "imgDim")
    if clip is not None and dim is not None:
        l, r, t, b = (int(clip.attrib[k]) for k in ("left", "right", "top", "bottom"))
        dw, dh = int(dim.attrib["dimwidth"]), int(dim.attrib["dimheight"])
        if dw > 0 and dh > 0 and (abs(l) > 2 or abs(t) > 2 or abs(r - dw) > 2 or abs(b - dh) > 2):
            ref = f"{ref}@{max(l, 0) / dw:.4f},{max(t, 0) / dh:.4f},{min(r, dw) / dw:.4f},{min(b, dh) / dh:.4f}"
    cur = pic_elem.find(P.NS_PAR + "curSz")
    if cur is not None:  # HWP 단위 = 1/100 pt. 작성자가 지정한 표시 크기
        SIZES.setdefault(ref, (int(cur.attrib["width"]) / 100.0, int(cur.attrib["height"]) / 100.0))
    items.append(P.ContentItem("image", image_ref=ref))
    # 그림 캡션(hp:caption) — 그림 아래 표시되는 글자. 기존 파서는 읽지 않아 해설 앞머리 문장이 사라졌다.
    cap = pic_elem.find(P.NS_PAR + "caption")
    if cap is not None:
        items.append(P.ContentItem("text", text="\n"))
        for sl in cap.findall(P.NS_PAR + "subList"):
            for p in sl.findall(P.NS_PAR + "p"):
                for run in p.findall(P.NS_PAR + "run"):
                    P._process_run_no_endnote(run, items)
                items.append(P.ContentItem("text", text="\n"))


P._process_pic = _process_pic_clip


# ---- 4. 줄바꿈 ----
def _patch_linebreak():
    src = inspect.getsource(P._process_run_no_endnote)
    old = """                if sub.tag.split("}")[-1] == "tab":
                    parts.append("\\t")
"""
    new = """                _st = sub.tag.split("}")[-1]
                if _st == "tab":
                    parts.append("\\t")
                elif _st == "lineBreak":
                    parts.append("\\n")
"""
    assert old in src, "lineBreak 패치 위치를 찾지 못했습니다"
    exec(src.replace(old, new), P.__dict__)


_patch_linebreak()


def parse(hwpx: str, img_dir: str | None = None) -> dict:
    return P.parse_hwpx(hwpx, image_output_dir=img_dir)


if __name__ == "__main__":
    hwpx, out = sys.argv[1:3]
    r = parse(hwpx)
    Path(out).write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
    print(r["total_questions"], "questions")
