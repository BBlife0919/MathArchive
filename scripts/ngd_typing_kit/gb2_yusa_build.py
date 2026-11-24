# -*- coding: utf-8 -*-
import os, sys
os.environ.setdefault('GB_CONTENT', 'gb2_yusa_content')
os.environ.setdefault('STEM', '[고][2026][2-2-b][경기광명시][광명북고][수2][미분-적분][유사변형][그림0]')
os.environ.setdefault('DOC_TITLE', '광북2-2-b 유사')
os.environ.setdefault('PROD_DATE', '2026년 11월 24일')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gb26_yusa_build as G
G.labels = lambda Bl, q: None   # [중단원]/[난이도] 라벨 미출력
B = G.B
B.SCHOOL_TITLE = '2026년 2학기 기말'
B.COURSE = '수학Ⅱ'
B.UNITS = '미분 ~ 적분'
B.DOC_TITLE = os.environ['DOC_TITLE']
import re as _re, types
_p = types.SimpleNamespace(**{k: getattr(_re, k) for k in dir(_re) if not k.startswith('__')})
_orig = _re.sub
_p.sub = lambda pat, rep, st, *a, **k: _orig(pat, rep, ' '.join(st) if isinstance(st, list) else st, *a, **k)
G.S.re = _p
p, warns, info = G.S.build()
print(p, G.fix_creator(p), G.patch_header(p))
for w in warns: print('WARN', w)
