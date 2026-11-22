# -*- coding: utf-8 -*-
"""광북1 유사변형/타지역기출유사 HWPX의 문항번호 ↔ 원본·변형·출처·정답 색인(CSV) 생성. 사용: python3 gb26_index.py <출력폴더>"""
import csv, os, re, sys, runpy
HERE = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1] if len(sys.argv) > 1 else HERE
os.makedirs(out, exist_ok=True)
CIRC = '①②③④⑤'


def clean(s):
    return re.sub(r'\s+', ' ', re.sub(r'\$', '', s or ''))


def ans(q):
    if q['kind'] == 'mc':
        return q['ans']
    return ' / '.join(clean(x) for x in q.get('ans_lines', []))


for name, fn in (('유사변형', 'gb26_yusa_content.py'), ('타지역기출유사', 'gb26_region_content.py')):
    Q = runpy.run_path(os.path.join(HERE, fn))['Q']
    with open(os.path.join(out, f'색인_{name}.csv'), 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f)
        w.writerow(['문항번호', '원본(노력냥이) 번호', '구분/출처', '유형', '정답', '중단원', '난이도'])
        for i, q in enumerate(Q, 1):
            m = re.match(r'[or](\d+)_', q['id'])
            w.writerow([i, m.group(1), q['src'], '객관식' if q['kind'] == 'mc' else '서술형·단답', ans(q), q['ch'], q['lv']])
    print(name, len(Q))
