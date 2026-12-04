# -*- coding: utf-8 -*-
"""광북 기말 기출유사:자작.hwpx 의 73·123·136번 문항(라벨~⑤선지, 해설 끝노트 포함)을 통째로 교체.
- 73  ← 광명북고 실전동형 4회 18번 (원문 그대로)
- 123 ← 실전동형 4회 13번 구조 + 53번 (가) + 60번 (다) 조건 결합 (신작)
- 136 ← 실전동형 4회 15번 (원문 그대로)
나머지 section0.xml 은 바이트 그대로 유지(한글에서 손본 줄넘김·배열 보존).
한글 재저장본 기준 보정: 글자모양 id 9→4(번호), 12→7(정답원문자) / 박스 textWrap=TOP_AND_BOTTOM.
사용: python3 gb26_patch_replace_q.py <입력.hwpx> <출력.hwpx>
"""
import os, re, sys, zipfile
os.environ.setdefault('NGD_SKELETON', '/dev/null')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gb26_yusa_build as G

B = G.B

NEW = {
    73: dict(
        id='gb4_18', kind='mc', ch='함수', lv='중', score=4.0, layout='1x5',
        label='[출처] 광명북고 2026 2학기 실전동형 4회 18번',
        text='실수 전체의 집합에서 정의된 함수 $f(x)$가 역함수를 갖는다. 모든 실수 $x$에 대하여 '
             '$f(x)=f^{it-1}(x)$, $f(x^{2}+2)=it-x^{2}+4$일 때, $f({it-3})$의 값은? [$4.0$점]',
        choices=['$7$', '$9$', '$11$', '$13$', '$15$'],
        ans='②',
        sol=[
            '$f(x)=f^{it-1}(x)$이므로 모든 실수 $x$에 대하여 $f(f(x))=x$이다.',
            '$f(x^{2}+2)=it-x^{2}+4$에서 $x^{2}=7$이면 $x^{2}+2=9$이므로',
            '$f(9)=it-7+4$',
            '$=it-3$',
            '$f(f(9))=9$이므로 $f({it-3})=9$',
            '$therefore~9$',
        ],
    ),
    123: dict(
        id='gb4_13m', kind='mc', ch='집합과 명제', lv='중', score=4.0, layout='1x5',
        label='자작문항(실전동형 4회 13번 변형)',
        text='다음 조건을 만족시키는 집합 $A$의 개수는? [$4.0$점]',
        jogeon=True,
        jogeon_items=[
            '$LEFT{0 RIGHT} SUBSET A SUBSET LEFT{x|x$는 정수$RIGHT}$',
            '$a^{2}-3a NOTIN A$이면 $a NOTIN A$이다.',
            '$1 LEQ n(A) LEQ 3$',
        ],
        choices=['$3$', '$4$', '$5$', '$6$', '$7$'],
        ans='③',
        sol=[
            '$g(a)=a^{2}-3a$라 하면 조건 (나)의 대우는 ‘$a IN A$이면 $g(a) IN A$’이다.',
            '조건 (가)에서 $0 IN A$이고 $g(0)=0$이다.',
            '$0$이 아닌 정수 $a$가 $A$의 원소일 때 $g(a) IN A$이고, $n(A) LEQ 3$이므로 $0$, $a$, $g(a)$, $g(g(a))$가 서로 다른 네 수가 되면 안 된다.',
            '(ⅰ) $a GEQ 5$이면 $g(a)=a(a-3) GEQ 2a>a$이므로 $0<a<g(a)<g(g(a))$이다. 즉 원소가 $4$개 이상이므로 모순이다.',
            '(ⅱ) $a LEQ it-2$이면 $g(a)=a^{2}-3a GEQ 10$이므로 $g(a)$가 $A$의 원소이고 (ⅰ)에 의해 모순이다.',
            '(ⅲ) $a=1$ 또는 $a=2$이면 $g(a)=it-2$이므로 $it-2 IN A$이고 (ⅱ)에 의해 모순이다.',
            '(ⅳ) 따라서 $0$이 아닌 $A$의 원소는 $it-1$, $3$, $4$ 중에서만 나올 수 있고',
            '$g({it-1})=4$, $g(3)=0$, $g(4)=4$',
            '이므로 $it-1 IN A$이면 $4 IN A$이어야 하고, $3$과 $4$는 $A$에 속해도 조건 (나)를 만족시킨다.',
            '$A=LEFT{0 RIGHT} CUP S$ ($S SUBSET LEFT{ {it-1},~3,~4 RIGHT}$)라 하면 $n(A) LEQ 3$에서 $n(S) LEQ 2$이다.',
            '$n(S)=0$이면 $A=LEFT{0 RIGHT}$',
            '$n(S)=1$이면 $A=LEFT{0,~3 RIGHT}$ 또는 $A=LEFT{0,~4 RIGHT}$ ($S=LEFT{ {it-1} RIGHT}$이면 $4 NOTIN A$이므로 제외)',
            '$n(S)=2$이면 $A=LEFT{0,~3,~4 RIGHT}$ 또는 $A=LEFT{ {it-1},~0,~4 RIGHT}$ ($S=LEFT{ {it-1},~3 RIGHT}$이면 $4 NOTIN A$이므로 제외)',
            '따라서 구하는 집합 $A$는 $LEFT{0 RIGHT}$, $LEFT{0,~3 RIGHT}$, $LEFT{0,~4 RIGHT}$, $LEFT{0,~3,~4 RIGHT}$, $LEFT{ {it-1},~0,~4 RIGHT}$의 $5$개이다.',
            '$therefore$ 집합 $A$의 개수는 $5$',
        ],
    ),
    136: dict(
        id='gb4_15', kind='mc', ch='함수', lv='상', score=4.0, layout='1x5',
        label='자작문항(실전동형 4회 15번)',
        text='집합 $X=LEFT{1,~2,~3,~4,~5,~6 RIGHT}$에 대하여 함수 $f:X`->`X$가 다음 조건을 만족시킨다.',
        jogeon=True, nolabel=True,
        jogeon_items=[
            '집합 $X$의 임의의 두 원소 $a$, $b$에 대하여 $f(a) GEQ b$이면 $f(a) GEQ f(b)$이다.',
        ],
        text2='$f(1)=4$일 때, $f(2)+f(6)$의 최솟값은? [$4.0$점]',
        choices=['$6$', '$7$', '$8$', '$9$', '$10$'],
        ans='③',
        sol=[
            '모든 $a$에 대하여 $f(a) GEQ 1$이므로 $b=1$을 조건에 대입하면 $f(a) GEQ f(1)=4$이다.',
            '또 $f(1)=4$이므로 $a=1$을 조건에 대입하면 $b=1,~2,~3,~4$에 대하여 $4 GEQ f(b)$, 즉 $f(b) LEQ 4$이다.',
            '따라서 $f(2)=4$이다.',
            '$f(6) GEQ 4$이므로',
            '$f(2)+f(6) GEQ 4+4=8$',
            '$f(x)=4$ ($x=1,~2,~3,~4,~5,~6$)이면 $f(a)=4 GEQ b$일 때 $f(b)=4$이므로 $f(a) GEQ f(b)$가 성립하여 조건을 만족시키고, 이때 $f(2)+f(6)=8$이다.',
            '따라서 구하는 최솟값은 $8$이다.',
            '$therefore~8$',
        ],
    ),
}


def top_paras(sec):
    """section 직계 <hp:p> 문단 (start,end) 목록 (subList·rect 안의 중첩 문단은 제외)."""
    out = []; depth = 0; start = None
    for m in re.finditer(r'<hp:p[ >]|</hp:p>', sec):
        if m.group(0).startswith('</'):
            depth -= 1
            if depth == 0:
                out.append((start, m.end()))
        else:
            if depth == 0:
                start = m.start()
            depth += 1
    return out


def ptext(s):
    return ''.join(re.findall(r'<hp:t>([^<]*)</hp:t>', s))


def old_block_range(sec, num):
    """라벨 문단 ~ ⑤ 선지 문단의 (start,end)."""
    tp = top_paras(sec)
    a = sec.index(f'<hp:endNote number="{num}"')
    i = next(k for k, (s, e) in enumerate(tp) if s <= a < e)
    j = i
    while not ptext(sec[tp[j][0]:tp[j][1]]).strip().startswith('⑤'):
        j += 1
        assert j - i < 40, num
    return tp[i - 1][0], tp[j][1]


def new_block(q, num):
    Bl = B.Block()
    Bl.paras.append(B.para(B.runs_xml([('t', q['label'])])))
    Bl.h += B.PITCH_BLANK
    en, w = B.endnote_xml(q, num, {})
    assert not w, w
    G.add_paras(Bl, q['text'], f'<hp:run charPrIDRef="1">{en}</hp:run>')
    G.blank(Bl)
    saved = list(B.JOGEON_LABELS)
    if q.get('nolabel'):   # 원문에 (가) 라벨이 없는 단일 조건 박스
        B.JOGEON_LABELS[:] = [''] * len(saved)
    G.boxes(Bl, q)
    B.JOGEON_LABELS[:] = saved
    cx, ch, w2 = B.choices_xml(q)
    assert not w2, w2
    Bl.paras += cx
    x = ''.join(Bl.paras)
    # 한글 재저장본 header 기준 글자모양 id 보정 (번호 9→4, 정답 원문자 12→7)
    assert x.count('charPrIDRef="9"') == 1 and x.count('charPrIDRef="12"') == 1
    x = x.replace('charPrIDRef="9"', 'charPrIDRef="4"').replace('charPrIDRef="12"', 'charPrIDRef="7"')
    # 박스: 기존 문항과 동일하게 글자처럼 취급 안 하는 TOP_AND_BOTTOM
    x = x.replace('<hp:rect id=', '<hp:rect id=').replace('textWrap="IN_FRONT_OF_TEXT"', 'textWrap="TOP_AND_BOTTOM"')
    return x


def main(src, dst):
    zin = zipfile.ZipFile(src)
    sec = zin.read('Contents/section0.xml').decode('utf8')
    B.IDS.eq = max(int(x) for x in re.findall(r'<hp:equation id="(\d+)"', sec))
    B.IDS.pic = max(int(x) for x in re.findall(r'<hp:pic id="(\d+)"', sec))
    B.IDS.z = max(int(x) for x in re.findall(r'zOrder="(\d+)"', sec))
    for num in sorted(NEW, reverse=True):
        s, e = old_block_range(sec, num)
        sec = sec[:s] + new_block(NEW[num], num) + sec[e:]
    zo = zipfile.ZipFile(dst, 'w')
    for info in zin.infolist():
        data = zin.read(info.filename)
        if info.filename == 'Contents/section0.xml':
            data = sec.encode('utf8')
        zi = zipfile.ZipInfo(info.filename, date_time=info.date_time)
        zi.compress_type = info.compress_type
        zi.external_attr = info.external_attr
        zo.writestr(zi, data)
    zo.close()
    print('OK', dst)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
