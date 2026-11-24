# -*- coding: utf-8 -*-
"""광명 2-2-b 유사변형(다운그레이드) 뒤에 이을 22·27·28번 유사 24문항의 '이어붙임용 조각' 조립기.
이 파일은 단독 HWPX(헤더 포함)를 만들고, splice 스크립트(gm22b_add_splice.py)가 본문 문단만 기존 파일 뒤에 붙인다.
문항번호 33~56, ID 대역은 기존 파일과 겹치지 않게 이동."""
import os, sys, re as _re, types
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gm22b_build as G          # 기존 빌더(스타일 재사용) — import 시 기존 Q를 쓰지만 아래에서 교체
from gm22b_add_content import Q as NQ
S, B = G.S, G.B
S.Q = NQ
B.Q = NQ
G.labels = lambda Bl, q: None    # [중단원]/[난이도] 라벨 미출력
B.FILENAME_STEM = '_add_piece_22_27_28'
B.OUTDIR = os.environ.get('ADD_OUT', '/tmp/add_piece')
os.makedirs(B.OUTDIR, exist_ok=True)
B.IDS.eq = 1300000000
B.IDS.pic = 1500000000
B.IDS.inst = 90100
B.IDS.z = 3000
OFFSET = 32
_orig_block = S.build_block
S.build_block = lambda q, num, imgmap: G.my_block(q, num + OFFSET, imgmap)
_p = types.SimpleNamespace(**{k: getattr(_re, k) for k in dir(_re) if not k.startswith('__')})
_o = _re.sub
_p.sub = lambda pat, rep, st, *a, **k: _o(pat, rep, ' '.join(st) if isinstance(st, list) else st, *a, **k)
S.re = _p
if __name__ == '__main__':
    p, warns, info = S.build()
    print(p)
    for w in warns:
        print('WARN', w)
    for g in info:
        print(g)
