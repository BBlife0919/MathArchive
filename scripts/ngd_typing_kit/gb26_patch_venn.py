# -*- coding: utf-8 -*-
"""광북1 기말 기출유사:자작.hwpx 의 17~22번 해설(끝노트)을 a~h 8영역 벤 다이어그램 해설로 교체.
- [정답] 첫 문단은 보존, 그 뒤 풀이 문단만 교체. 나머지 section0.xml 바이트 불변.
- 새 PNG 는 image1.bmp 바로 뒤에 삽입 + content.hpf 등록.
사용: python3 gb26_patch_venn.py <입력.hwpx> <출력.hwpx>
"""
import os, re, sys, zipfile
os.environ.setdefault('NGD_SKELETON', '/dev/null')
import build as B

T = lambda a, b: f'${a}$, ${b}$'
INTRO = '세 집합 $A$, $B$, $X$의 벤 다이어그램에서 8개 영역에 속하는 원소의 개수를 그림과 같이 $a$, $b$, $c$, $d$, $e$, $f$, $g$, $h$라 하자.'
COND_NA = '조건 (나) $A-X=B-X$에서 $A-X$는 영역 $a$, $b$이고 $B-X$는 영역 $b$, $c$이다. 두 집합이 같으려면 영역 $a$, $c$에는 원소가 없어야 하므로'
COND_DA = '조건 (다) $(X-A) cap (X-B)$는 $X$의 원소 중 $A$, $B$ 어디에도 속하지 않는 것, 즉 영역 $g$이다.'


def common(sizes, k, nX, extra_cond):
    """sizes: (a+d, b+e, c+f, g+h) 값 문자열 4개."""
    return sizes


SOL = {}
SOL[17] = [
    INTRO, '@fig:gb26_v_letters',
    '$A-B=LEFT{1,~2 RIGHT}$, $A cap B=LEFT{3,~4,~5 RIGHT}$, $B-A=LEFT{6,~7 RIGHT}$, $(A cup B)^{C}=LEFT{8,~9,~10 RIGHT}$이므로',
    '$a+d=2$, $b+e=3$, $c+f=2$, $g+h=3$',
    COND_NA, '$a=0$, $c=0$', '따라서 $d=2$, $f=2$',
    COND_DA + ' 이므로 $g GEQ 1$', '@fig:gb26_v17b',
    '조건 (가)에서 $n(X)=d+e+f+g=6$이므로 $e+g=2$',
    '$g GEQ 1$이므로 $(e,~g)=(1,~1)$ 또는 $(0,~2)$',
    '(ⅰ) $e=1$, $g=1$일 때 $b=2$, $h=2$이므로 $LEFT{3,~4,~5 RIGHT}$에서 $1$개, $LEFT{8,~9,~10 RIGHT}$에서 $1$개를 $X$의 원소로 택한다.',
    '${}_{3}{rm C}_{1} times {}_{3}{rm C}_{1}=9$',
    '(ⅱ) $e=0$, $g=2$일 때 $b=3$, $h=1$이므로 $LEFT{3,~4,~5 RIGHT}$에서는 택하지 않고 $LEFT{8,~9,~10 RIGHT}$에서 $2$개를 택한다.',
    '${}_{3}{rm C}_{0} times {}_{3}{rm C}_{2}=3$',
    '@fig:gb26_v17c',
    '$therefore~9+3=12$',
]
SOL[18] = [
    INTRO, '@fig:gb26_v_letters',
    '$A-B=LEFT{2,~3,~4 RIGHT}$, $A cap B=LEFT{1,~5,~6 RIGHT}$, $B-A=LEFT{7,~8 RIGHT}$, $(A cup B)^{C}=LEFT{9,~10 RIGHT}$이므로',
    '$a+d=3$, $b+e=3$, $c+f=2$, $g+h=2$',
    COND_NA, '$a=0$, $c=0$', '따라서 $d=3$, $f=2$',
    COND_DA + ' 이므로 $g GEQ 1$', '@fig:gb26_v18b',
    '조건 (가)에서 $n(X)=d+e+f+g=7$이므로 $e+g=2$',
    '$g GEQ 1$이므로 $(e,~g)=(1,~1)$ 또는 $(0,~2)$',
    '(ⅰ) $e=1$, $g=1$일 때 $b=2$, $h=1$이므로 $LEFT{1,~5,~6 RIGHT}$에서 $1$개, $LEFT{9,~10 RIGHT}$에서 $1$개를 택한다.',
    '${}_{3}{rm C}_{1} times {}_{2}{rm C}_{1}=6$',
    '(ⅱ) $e=0$, $g=2$일 때 $b=3$, $h=0$이므로 $LEFT{1,~5,~6 RIGHT}$에서는 택하지 않고 $LEFT{9,~10 RIGHT}$에서 $2$개를 택한다.',
    '${}_{3}{rm C}_{0} times {}_{2}{rm C}_{2}=1$',
    '@fig:gb26_v18c',
    '$therefore~6+1=7$',
]
SOL[19] = [
    INTRO, '@fig:gb26_v_letters',
    '$A-B=LEFT{1,~3 RIGHT}$, $A cap B=LEFT{5,~7,~9 RIGHT}$, $B-A=LEFT{11,~13 RIGHT}$, $(A cup B)^{C}=LEFT{15,~17,~19 RIGHT}$이므로',
    '$a+d=2$, $b+e=3$, $c+f=2$, $g+h=3$',
    COND_NA, '$a=0$, $c=0$', '따라서 $d=2$, $f=2$ 이고 $1$, $3$, $11$, $13$은 반드시 $X$의 원소이다.',
    COND_DA + ' 이므로 $g GEQ 1$', '@fig:gb26_v19b',
    '조건 (가)에서 $n(X)=d+e+f+g=6$이므로 $e+g=2$',
    '$g GEQ 1$이므로 $(e,~g)=(1,~1)$ 또는 $(0,~2)$',
    '$X$는 $1$, $3$, $11$, $13$(합 $28$)과 $LEFT{5,~7,~9 RIGHT}$에서 $e$개, $LEFT{15,~17,~19 RIGHT}$에서 $g$개를 더 가진다.',
    '(ⅰ) $(e,~g)=(1,~1)$ : 더하는 두 수의 합은 최소 $5+15=20$, 최대 $9+19=28$',
    '(ⅱ) $(e,~g)=(0,~2)$ : 더하는 두 수의 합은 최소 $15+17=32$, 최대 $17+19=36$',
    '합이 최소인 경우는 (ⅰ)에서 $X=LEFT{1,~3,~5,~11,~13,~15 RIGHT}$이므로 $m=28+20=48$',
    '합이 최대인 경우는 (ⅱ)에서 $X=LEFT{1,~3,~11,~13,~17,~19 RIGHT}$이므로 $M=28+36=64$',
    '@fig:gb26_v19c',
    '$therefore~M+m=64+48=112$',
]
SOL[20] = [
    INTRO, '@fig:gb26_v_letters',
    '$A-B=LEFT{1,~9 RIGHT}$, $A cap B=LEFT{3,~5,~7 RIGHT}$, $B-A=LEFT{2,~4,~6 RIGHT}$, $(A cup B)^{C}=LEFT{8,~10 RIGHT}$이므로',
    '$a+d=2$, $b+e=3$, $c+f=3$, $g+h=2$',
    COND_NA, '$a=0$, $c=0$', '따라서 $d=2$, $f=3$ 이고 $1$, $9$, $2$, $4$, $6$은 반드시 $X$의 원소이다.',
    '조건 (나) $(X-A) cap (X-B)=EMPTYSET$이므로 영역 $g$에도 원소가 없다.', '$g=0$', '@fig:gb26_v20b',
    '영역 $b$, $e$는 제한이 없으므로 $LEFT{3,~5,~7 RIGHT}$는 $X$에 넣어도 되고 넣지 않아도 된다.',
    '합이 최소인 경우는 $e=0$일 때이므로 $m=1+9+2+4+6=22$',
    '합이 최대인 경우는 $e=3$일 때이므로 $M=22+3+5+7=37$',
    '@fig:gb26_v20c',
    '$therefore~M+m=37+22=59$',
]
SOL[21] = [
    INTRO, '@fig:gb26_v_letters',
    '$A-B=LEFT{1,~2 RIGHT}$, $A cap B=LEFT{3,~5,~7,~9 RIGHT}$, $B-A=LEFT{4,~6,~8 RIGHT}$, $(A cup B)^{C}=LEFT{10 RIGHT}$이므로',
    '$a+d=2$, $b+e=4$, $c+f=3$, $g+h=1$',
    COND_NA, '$a=0$, $c=0$', '따라서 $d=2$, $f=3$ 이고 $1$, $2$, $4$, $6$, $8$은 반드시 $X$의 원소이다.',
    '조건 (다) $(X-A) cap (X-B)=EMPTYSET$이므로 영역 $g$에는 원소가 없다.', '$g=0$', '@fig:gb26_v21b',
    '조건 (가)에서 $n(X)=d+e+f+g=7$이므로 $2+e+3+0=7$에서 $e=2$',
    '즉 $X$는 $1$, $2$, $4$, $6$, $8$(합 $21$)과 $LEFT{3,~5,~7,~9 RIGHT}$ 중 $2$개를 원소로 가진다.',
    '합이 최소인 경우는 $3$, $5$를 택할 때이므로 $m=21+8=29$',
    '합이 최대인 경우는 $7$, $9$를 택할 때이므로 $M=21+16=37$',
    '@fig:gb26_v21c',
    '$therefore~M-m=37-29=8$',
]
P = "'"
SOL[22] = [
    "세 집합 $A$, $B$, $X$의 벤 다이어그램에서 8개 영역에 속하는 원소의 개수를 그림과 같이 $a'$, $b'$, $c'$, $d'$, $e'$, $f'$, $g'$, $h'$라 하자. (문제의 $a$, $b$와 구별하기 위해 프라임 기호를 붙였다.)",
    '@fig:gb26_v22a',
    "조건 (가) $A-X=B-X$에서 $A-X$는 영역 $a'$, $b'$이고 $B-X$는 영역 $b'$, $c'$이다. 두 집합이 같으려면 영역 $a'$, $c'$에는 원소가 없어야 하므로",
    "$a'=0$, $c'=0$",
    '즉 $A-B$와 $B-A$의 원소는 모두 $X$의 원소이다.',
    "조건 (나) $(X-A) cap (X-B)$는 영역 $g'$이므로 $g' GEQ 1$",
    "$A cap B$의 원소는 $b'+e'=p$개이고, 각각 $X$에 속해도 되고 속하지 않아도 되므로 경우의 수는 $2^{p}$",
    "$(A cup B)^{C}$의 원소는 $g'+h'=q$개이고, 이 중 $1$개 이상이 $X$에 속해야 하므로 경우의 수는 $2^{q}-1$",
    '$X$의 개수가 $12$이므로',
    '$2^{p} times (2^{q}-1)=12$',
    '$2^{p}$은 $12$의 약수이므로 $2^{p}=1,~2,~4$이고 이때 $2^{q}=13,~7,~4$',
    '이 중 $2$의 거듭제곱은 $4$뿐이므로',
    '$p=2$, $q=2$',
    '$p=2$이면 $A cap B=LEFT{1 RIGHT} cup (LEFT{a,~b RIGHT} cap LEFT{2,~3,~4,~5 RIGHT})$의 원소가 $2$개이므로 $a$, $b$ 중 정확히 하나가 $2$, $3$, $4$, $5$ 중 하나이다.',
    '$q=2$이면 $(A cup B)^{C}=LEFT{6,~7,~8 RIGHT}-LEFT{a,~b RIGHT}$의 원소가 $2$개이므로 $a$, $b$ 중 정확히 하나가 $6$, $7$, $8$ 중 하나이다.',
    '$1<a<b$이므로 $a$는 $2$, $3$, $4$, $5$ 중 하나, $b$는 $6$, $7$, $8$ 중 하나이다.',
    '예를 들어 $a=2$, $b=6$이면 $B=LEFT{1,~2,~6 RIGHT}$이고, $X=LEFT{3,~4,~5,~6,~7 RIGHT}$는 그림과 같이 조건을 만족시킨다.',
    '@fig:gb26_v22b',
    '$therefore~4 times 3=12$',
]

NEW_FIGS = ['gb26_v_letters', 'gb26_v22a', 'gb26_v17b', 'gb26_v18b', 'gb26_v19b', 'gb26_v20b', 'gb26_v21b',
            'gb26_v17c', 'gb26_v18c', 'gb26_v19c', 'gb26_v20c', 'gb26_v21c', 'gb26_v22b']


def sol_paras(lines, imgmap):
    paras = []
    vp = 1200 + 600
    for line in lines:
        if line.startswith('@fig:'):
            name = line[5:]
            pp, h = B.pic_para(name, imgmap[name])
            paras.append(pp)
            vp += h + 600
            continue
        its = B.parse_mix(line)
        for litems, h in B.flow_items(its, width=B.LINE_W):
            paras.append(f'<hp:p id="0" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
                         f'{B.runs_xml(litems)}{B.lineseg(vp, h)}</hp:p>')
            vp += B.pitch(h)
    return ''.join(paras)


def replace_endnote(sec, num, lines, imgmap):
    a = sec.index(f'<hp:endNote number="{num}"')
    end = sec.index('</hp:subList></hp:endNote>', a)
    first_end = sec.index('</hp:p>', a) + len('</hp:p>')
    assert first_end < end
    return sec[:first_end] + sol_paras(lines, imgmap) + sec[end:]


def main(src, dst):
    zin = zipfile.ZipFile(src)
    sec = zin.read('Contents/section0.xml').decode('utf8')
    B.IDS.eq = max(int(x) for x in re.findall(r'<hp:equation id="(\d+)"', sec))
    pics = [int(x) for x in re.findall(r'<hp:pic id="(\d+)"', sec)]
    B.IDS.pic = max(pics + [B.IDS.pic])
    B.IDS.z = max(int(x) for x in re.findall(r'zOrder="(\d+)"', sec))
    imgmap = {n: f'image{2 + i}' for i, n in enumerate(NEW_FIGS)}
    for num, lines in SOL.items():
        sec = replace_endnote(sec, num, lines, imgmap)
    hpf = zin.read('Contents/content.hpf').decode('utf8')
    anchor = '<opf:item id="image1" href="BinData/image1.bmp" media-type="image/bmp" isEmbeded="1"/>'
    assert anchor in hpf and 'image2"' not in hpf
    add = ''.join(f'<opf:item id="{imgmap[n]}" href="BinData/{imgmap[n]}.png" media-type="image/png" isEmbeded="1"/>' for n in NEW_FIGS)
    hpf = hpf.replace(anchor, anchor + add)
    zo = zipfile.ZipFile(dst, 'w')
    for info in zin.infolist():
        data = zin.read(info.filename)
        if info.filename == 'Contents/section0.xml':
            data = sec.encode('utf8')
        elif info.filename == 'Contents/content.hpf':
            data = hpf.encode('utf8')
        zi = zipfile.ZipInfo(info.filename, date_time=info.date_time)
        zi.compress_type = info.compress_type
        zi.external_attr = info.external_attr
        zo.writestr(zi, data)
        if info.filename == 'BinData/image1.bmp':
            for n in NEW_FIGS:
                zi2 = zipfile.ZipInfo(f'BinData/{imgmap[n]}.png', date_time=info.date_time)
                zi2.compress_type = zipfile.ZIP_STORED
                zi2.external_attr = info.external_attr
                zo.writestr(zi2, open(os.path.join(B.FIG, n + '.png'), 'rb').read())
    zo.close()


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
