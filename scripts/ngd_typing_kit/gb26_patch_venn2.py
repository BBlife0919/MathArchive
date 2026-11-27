# -*- coding: utf-8 -*-
"""광북 기말 기출유사:자작.hwpx 의 104~109번 해설(끝노트)을 a~h 영역 벤 다이어그램 해설로 교체.
[정답] 첫 문단 보존, 그 뒤 풀이 문단만 교체. 새 PNG는 image1.bmp 바로 뒤에 삽입 + content.hpf 등록.
사용: python3 gb26_patch_venn2.py <입력.hwpx> <출력.hwpx>"""
import os, re, sys, zipfile
os.environ.setdefault('NGD_SKELETON', '/dev/null')
import build as B
from gb26_patch_venn import sol_paras, replace_endnote

I3 = '세 집합 $A$, $B$, $C$의 벤 다이어그램에서 8개 영역에 속하는 원소의 개수를 그림과 같이 $a$, $b$, $c$, $d$, $e$, $f$, $g$, $h$라 하자.'
F3 = ['$n(A)=a+d+f+g$, $n(B)=b+d+e+g$, $n(C)=c+e+f+g$',
      '$n(U)=a+b+c+d+e+f+g+h$']

SOL = {}
SOL[104] = [I3, '@fig:gb26_w_letters'] + F3 + [
    '$n(A cap B cap C)=1$에서 $g=1$',
    '$n(B cap C)=2$에서 $e+g=2$이므로 $e=1$',
    '$n(B-A)=2$에서 $b+e=2$이므로 $b=1$',
    '$n(C-A)=3$에서 $c+e=3$이므로 $c=2$',
    '@fig:gb26_w104b',
    '$n(U)=7$이므로 $a+d+f+h=7-(1+1+1+2)=2$',
    '$n(A)=a+d+f+1$, $n(B)=d+3$, $n(C)=f+4$',
    '$a$나 $h$의 원소를 $d$나 $f$로 옮기면 곱이 작아지지 않으므로 $a=0$, $h=0$, $d+f=2$인 경우만 따지면 된다.',
    '(ⅰ) $d=2$, $f=0$이면 $3 times 5 times 4=60$',
    '(ⅱ) $d=1$, $f=1$이면 $3 times 4 times 5=60$',
    '(ⅲ) $d=0$, $f=2$이면 $3 times 3 times 6=54$',
    '@fig:gb26_w104c',
    '$therefore~60$',
]
SOL[105] = [I3, '@fig:gb26_w_letters'] + F3 + [
    '$n(A cap B)=2$에서 $d+g=2$, $n(B cap C)=2$에서 $e+g=2$, $n(C cap A)=2$에서 $f+g=2$',
    '$n(A cap B cap C)=g=x$라 하면 $d=e=f=2-x$',
    '$n(U)=7$, $n(A cup B cup C)=6$이므로 $h=1$',
    '$a+b+c+d+e+f+g=6$에서 $a+b+c+3(2-x)+x=6$이므로 $a+b+c=2x$',
    '@fig:gb26_w105b',
    '각 원소는 속하는 집합의 개수만큼 세어지므로',
    '$n(A)+n(B)+n(C)=(a+b+c)+2(d+e+f)+3g$',
    '$=2x+6(2-x)+3x=12-x$',
    'ㄱ. $x=1$이면 $n(A)+n(B)+n(C)=11$이므로 $12$는 거짓이다. (거짓)',
    'ㄴ. $x GEQ 0$이므로 $n(A)+n(B)+n(C) LEQ 12$이다. $x=0$이면 $a=b=c=0$, $d=e=f=2$, $h=1$로 조건을 만족시키므로 최댓값은 $12$이다. (참)',
    'ㄷ. $x=0$이면 $a=b=c=0$이므로 $n(A)=a+d+f+g=0+2+2+0=4$ (참)',
    '@fig:gb26_w105c',
    '따라서 옳은 것은 ㄴ, ㄷ이다.',
]
SOL[106] = [I3, '@fig:gb26_w_letters'] + F3 + [
    '$n(B cap C)=2$에서 $e+g=2$',
    '$n(B-A)=1$에서 $b+e=1$',
    '$n(C-B)=2$에서 $c+f=2$',
    '$e+g=2$, $b+e=1$에서 $e=2-g$, $b=g-1$이고 $b GEQ 0$, $e GEQ 0$이므로 $g=1$ 또는 $g=2$이다.',
    '@fig:gb26_w106b',
    'ㄱ. $n(C)=c+e+f+g=(e+g)+(c+f)=2+2=4$ (참)',
    'ㄴ. $g=2$, 즉 $n(A cap B cap C)=2$이면 $b=1$, $e=0$이므로 $n(B)=b+d+e+g=d+3 GEQ 3$ (참)',
    'ㄷ. $n(C)=4$이므로 $n(A)$, $n(B)$의 범위를 구한다.',
    '$a+b+c+d+e+f+g+h=6$이고 $b+e=1$, $c+f=2$이므로 $a+d+h=3-g$',
    '$n(A)=a+d+f+g$, $n(B)=b+d+e+g=1+d+g$',
    '$a+d LEQ 3-g$, $f LEQ 2$이므로 $n(A) LEQ (3-g)+2+g=5$',
    '$d LEQ 3-g$이므로 $n(B) LEQ 1+(3-g)+g=4$',
    '$n(A) GEQ g GEQ 1$, $n(B) GEQ 1+g GEQ 2$',
    '$n(A)=5$, $n(B)=4$는 $g=1$, $a=0$, $d=2$, $f=2$, $h=0$일 때 가능하므로 최댓값은 $5 times 4 times 4=80$',
    '$n(A)=1$, $n(B)=2$는 $g=1$, $a=d=f=0$, $c=2$, $h=2$일 때 가능하므로 최솟값은 $1 times 2 times 4=8$',
    '@fig:gb26_w106c',
    '따라서 최댓값과 최솟값의 합은 $80+8=88$이다. (참)',
    '따라서 옳은 것은 ㄱ, ㄴ, ㄷ이다.',
]
SOL[107] = [I3, '@fig:gb26_w_letters'] + F3 + [
    '$n(B-A)=0$에서 $b+e=0$이므로 $b=0$, $e=0$',
    '$n(B cap C)=2$에서 $e+g=2$이므로 $g=2$',
    '$n(C-A)=2$에서 $c+e=2$이므로 $c=2$',
    '@fig:gb26_w107b',
    'ㄱ. $n(A cap B cap C)=g=2$ (참)',
    'ㄴ. $n(C)=c+e+f+g=2+0+f+2=4+f GEQ 4$ (참)',
    'ㄷ. $n(U)=6$이므로 $a+d+f+h=6-(2+2)=2$',
    '$n(A)=a+d+f+2$, $n(B)=d+2$, $n(C)=f+4$',
    '$n(A) GEQ 2$, $n(B) GEQ 2$, $n(C) GEQ 4$이므로 곱은 $16$ 이상이고, $a=d=f=0$, $h=2$일 때 $2 times 2 times 4=16$이다.',
    '$a$나 $h$의 원소를 $d$나 $f$로 옮기면 곱이 작아지지 않으므로 최댓값은 $d+f=2$인 경우이다.',
    '$d=2$, $f=0$이면 $4 times 4 times 4=64$, $d=1$, $f=1$이면 $4 times 3 times 5=60$, $d=0$, $f=2$이면 $4 times 2 times 6=48$',
    '@fig:gb26_w107c',
    '따라서 최댓값은 $64$, 최솟값은 $16$이므로 합은 $80$이다. 따라서 $84$는 거짓이다. (거짓)',
    '따라서 옳은 것은 ㄱ, ㄴ이다.',
]
SOL[108] = [I3, '@fig:gb26_w_letters'] + F3 + [
    '$n(A cap B)=3$에서 $d+g=3$, $n(B cap C)=3$에서 $e+g=3$, $n(C cap A)=3$에서 $f+g=3$',
    '$n(A cap B cap C)=g=x$라 하면 $d=e=f=3-x$',
    '$n(U)=8$, $n(A cup B cup C)=7$이므로 $h=1$',
    '$a+b+c+d+e+f+g=7$에서 $a+b+c+3(3-x)+x=7$이므로 $a+b+c=2x-2$',
    '$a+b+c GEQ 0$에서 $x GEQ 1$, $d GEQ 0$에서 $x LEQ 3$이므로 $1 LEQ x LEQ 3$',
    '@fig:gb26_w108b',
    '각 원소는 속하는 집합의 개수만큼 세어지므로',
    '$n(A)+n(B)+n(C)=(a+b+c)+2(d+e+f)+3g$',
    '$=(2x-2)+6(3-x)+3x=16-x$',
    '$x=1$일 때 $a=b=c=0$, $d=e=f=2$, $h=1$로 조건을 만족시키므로 최댓값은 $15$',
    '$x=3$일 때 $d=e=f=0$, $a+b+c=4$, $h=1$로 조건을 만족시키므로 최솟값은 $13$',
    '@fig:gb26_w108c',
    '$therefore~15+13=28$',
]
SOL[109] = [
    '두 집합 $A$, $B$의 벤 다이어그램에서 4개 영역에 속하는 원소의 개수를 그림과 같이 $a$, $b$, $c$, $d$라 하자.',
    '@fig:gb26_w109a',
    '$n(A)=a+b=6$, $n(B)=b+c=5$, $n(A cup B)=a+b+c=8$',
    '$a+b+c=8$에서 $c=2$이므로 $b=3$, $a=3$',
    '$n(U)=9$이므로 $d=9-8=1$',
    '@fig:gb26_w109b',
    'ㄱ. $n(A cap B)=b=3$ (참)',
    'ㄴ. $A^{C} cup B^{C}=(A cap B)^{C}$이므로 $n(A^{C} cup B^{C})=a+c+d=3+2+1=6$이다. 따라서 $7$은 거짓이다. (거짓)',
    'ㄷ. $n(A^{C} cap B)=c=2$ (참)',
    '따라서 옳은 것은 ㄱ, ㄷ이다.',
]

NEW_FIGS = ['gb26_w_letters', 'gb26_w104b', 'gb26_w104c', 'gb26_w105b', 'gb26_w105c', 'gb26_w106b', 'gb26_w106c',
            'gb26_w107b', 'gb26_w107c', 'gb26_w108b', 'gb26_w108c', 'gb26_w109a', 'gb26_w109b']


def main(src, dst):
    zin = zipfile.ZipFile(src)
    sec = zin.read('Contents/section0.xml').decode('utf8')
    B.IDS.eq = max(int(x) for x in re.findall(r'<hp:equation id="(\d+)"', sec))
    B.IDS.pic = max([int(x) for x in re.findall(r'<hp:pic id="(\d+)"', sec)] + [B.IDS.pic])
    B.IDS.z = max(int(x) for x in re.findall(r'zOrder="(\d+)"', sec))
    imgmap = {n: f'image{2 + i}' for i, n in enumerate(NEW_FIGS)}
    for num, lines in SOL.items():
        sec = replace_endnote(sec, num, lines, imgmap)
    hpf = zin.read('Contents/content.hpf').decode('utf8')
    anchor = '<opf:item id="image1" href="BinData/image1.bmp" media-type="image/bmp" isEmbeded="1"/>'
    assert anchor in hpf and 'image2"' not in hpf
    hpf = hpf.replace(anchor, anchor + ''.join(
        f'<opf:item id="{imgmap[n]}" href="BinData/{imgmap[n]}.png" media-type="image/png" isEmbeded="1"/>' for n in NEW_FIGS))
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
