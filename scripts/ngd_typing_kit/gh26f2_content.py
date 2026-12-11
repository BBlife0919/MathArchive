# -*- coding: utf-8 -*-
"""광휘고등학교 2학년 2026 1학기 기말 대수(삼각함수의활용~수열의귀납적정의) 20문항 내용."""

Q = []


def add(**kw):
    Q.append(kw)


add(id='q01', kind='mc', no=1, score=4.5, layout='3+2',
    text='첫째항이 $1$이고 공차가 $2$인 등차수열 ${a_{n}}$의 제$5$항은?',
    choices=['$3$', '$5$', '$7$', '$9$', '$11$'],
    ans='④',
    sol=['$a_{n}=1+(n-1) times2$ $=2n-1$', '$therefore~a_{5}=2 times5-1$', '$=9$'],
    ch='등차수열', lv='하')

add(id='q02', kind='mc', no=2, score=4.5, layout='3+2',
    text='$a_{1}=3$, $a_{n+1}=a_{n}-2n~(n=1,~2,~3,~ cdots)$과 같이 정의된 수열 $LEFT{a_{n} RIGHT}$에서 $a_{3}$의 값은?',
    choices=['$it-3$', '$it-2$', '$it-1$', '$0$', '$1$'],
    ans='①',
    sol=[
        '$a_{2}=a_{1}-2 times1$ $=3-2$ $=1$',
        '$a_{3}=a_{2}-2 times2$ $=1-4$',
        '$=it-3$',
    ],
    ch='수열의 귀납적 정의', lv='하')

add(id='q03', kind='mc', no=3, score=4.5, layout='2+2+1',
    text='$bar{rm AB}=4$, $angACB={pi} over {6}$인 삼각형 $rm ABC$의 외접원의 반지름의 길이는?',
    choices=['$2 sqrt{2}$', '$4$', '$4 sqrt{2}$', '$8$', '$8 sqrt{2}$'],
    ans='②',
    sol=[
        '사인법칙에 의해 ${bar{rm AB}} over {sin(angACB)}=2R$',
        '${4} over {sin{pi} over{6}}={4} over {{1} over{2}}$ $=8$ $=2R$',
        '$therefore~R$',
        '$=4$',
    ],
    ch='사인법칙', lv='하')

add(id='q04', kind='mc', no=4, score=4.5, layout='3+2',
    text='두 수열 $LEFT{a_{n} RIGHT},~LEFT{b_{n} RIGHT}$에 대하여 $sum_{k=1}^{10}a_{k}=10$이고 $sum_{k=1}^{10}b_{k}=2$일 때, $sum_{k=1}^{10}LEFT(a_{k}+2b_{k} RIGHT)$의 값은?',
    choices=['$10$', '$12$', '$14$', '$16$', '$18$'],
    ans='③',
    sol=[
        '$sum_{k=1}^{10}LEFT(a_{k}+2b_{k} RIGHT)=sum_{k=1}^{10}a_{k}+2sum_{k=1}^{10}b_{k}$ $=10+2 times2$',
        '$=14$',
    ],
    ch='수열의 합', lv='하')

add(id='q05', kind='mc', no=5, score=4.5, layout='3+2',
    text='등비수열 $LEFT{a_{n} RIGHT}$의 일반항이 $a_{n}=2 times3^{2n-3}$일 때, 첫째항 $a_{1}$과 공비 $r$에 대하여 $a_{1} times r$의 값은?',
    choices=['$2$', '$3$', '$4$', '$5$', '$6$'],
    ans='⑤',
    sol=[
        '$a_{1}=2 times3^{2 times1-3}$ $=2 times3^{it-1}$ $={2} over{3}$',
        '$a_{n}=2 times3^{it-3} times9^{n}$ 꼴이므로 공비 $r=9$',
        '$therefore~a_{1} times r={2} over{3} times9$',
        '$=6$',
    ],
    ch='등비수열', lv='하')

add(id='q06', kind='mc', no=6, score=4.5, layout='1x5',
    text='$bar{rm AB}=2$, $bar{rm BC}=4$, $bar{rm CA}=5$인 삼각형 $rm ABC$의 세 내각 중에서 크기가 가장 작은 내각의 크기를 $theta$라 할 때, $costheta$의 값은?',
    choices=['${33} over {40}$', '${17} over {20}$', '${7} over {8}$', '${9} over {10}$', '${37} over {40}$'],
    ans='⑤',
    sol=[
        '가장 작은 내각은 가장 짧은 변 $bar{rm AB}$에 대응하는 각 $rm C$이다.',
        '코사인법칙에 의해 $costheta={bar{rm BC}^{2}+bar{rm CA}^{2}-bar{rm AB}^{2}} over {2 times bar{rm BC} times bar{rm CA}}$ $={16+25-4} over {2 times4 times5}$',
        '$therefore~costheta$',
        '$={37} over {40}$',
    ],
    ch='코사인법칙', lv='하')

add(id='q07', kind='mc', no=7, score=4.7, layout='3+2',
    text='세 수 $2a,~a^{2}-2,~20$이 순서대로 등차수열을 이룰 때, 양수 $a$의 값은?',
    choices=['$1$', '$2$', '$3$', '$4$', '$5$'],
    ans='④',
    sol=[
        '$2LEFT(a^{2}-2 RIGHT)=2a+20$에서 $2a^{2}-4=2a+20$, $2a^{2}-2a-24=0$, $a^{2}-a-12=0$',
        '$(a-4)(a+3)=0$에서 $a=4$ 또는 $a=it-3$',
        '$a$는 양수이므로 $therefore~a$',
        '$=4$',
    ],
    ch='등차수열', lv='중')

add(id='q08', kind='mc', no=8, score=4.8, layout='1x5',
    text='$0<x<2 pi$에서 방정식 $tanLEFT(x+{pi} over {6} RIGHT)=1$의 모든 실근의 합은?',
    choices=['${5} over {6}pi$', '$pi$', '${7} over {6}pi$', '${4} over {3}pi$', '${3} over {2}pi$'],
    ans='③',
    sol=[
        '$tantheta=1$의 해는 $theta={pi} over{4}+k pi$ ($k$는 정수)이므로 $x+{pi} over{6}={pi} over{4}+k pi$',
        '$x={pi} over{4}-{pi} over{6}+k pi$ $={pi} over{12}+k pi$',
        '$0<x<2 pi$에서 $k=0$: $x={pi} over{12}$, $k=1$: $x={pi} over{12}+ pi$ $={13} over{12}pi$',
        '$therefore$ 모든 실근의 합은 ${pi} over{12}+{13} over{12}pi={14} over{12}pi$',
        '$={7} over {6}pi$',
    ],
    ch='삼각함수의 활용', lv='중')

add(id='q09', kind='mc', no=9, score=4.9, layout='1x5',
    text='이차방정식 $x^{2}+3x+1=0$의 두 근을 $alpha$와 $beta$라 할 때, $sum_{k=1}^{10}(k-2 alpha)(k-2 beta)$의 값은?',
    choices=['$755$', '$760$', '$765$', '$770$', '$775$'],
    ans='①',
    sol=[
        '근과 계수의 관계에 의해 $alpha+beta=it-3$, $alphabeta=1$',
        '$(k-2 alpha)(k-2 beta)=k^{2}-2(alpha+beta)k+4alphabeta$ $=k^{2}+6k+4$',
        '$sum_{k=1}^{10}LEFT(k^{2}+6k+4 RIGHT)=sum_{k=1}^{10}k^{2}+6sum_{k=1}^{10}k+4 times10$',
        '$={10 times11 times21} over {6}+6 times{10 times11} over {2}+40$ $=385+330+40$',
        '$=755$',
    ],
    ch='이차방정식과 수열의 합', lv='중')

add(id='q10', kind='mc', no=10, score=5.0, layout='1x5',
    text='수열 $LEFT{a_{n} RIGHT}$에 대하여 $sum_{k=1}^{13}LEFT(ka_{k}+2 RIGHT)=46$, $sum_{k=2}^{14}LEFT(ka_{k-1}-1 RIGHT)=116$일 때, $sum_{k=1}^{13}a_{k}$의 값은?',
    choices=['$109$', '$111$', '$113$', '$115$', '$117$'],
    ans='①',
    sol=[
        '$sum_{k=1}^{13}LEFT(ka_{k}+2 RIGHT)=sum_{k=1}^{13}ka_{k}+26$ $=46$에서 $sum_{k=1}^{13}ka_{k}=20$',
        '$j=k-1$로 치환하면 $sum_{k=2}^{14}LEFT(ka_{k-1}-1 RIGHT)=sum_{j=1}^{13}LEFT{(j+1)a_{j}-1 RIGHT}$ $=sum_{j=1}^{13}ja_{j}+sum_{j=1}^{13}a_{j}-13$ $=116$',
        '$20+sum_{j=1}^{13}a_{j}-13=116$에서 $sum_{j=1}^{13}a_{j}=116-20+13$',
        '$=109$',
    ],
    ch='수열의 합', lv='중')

add(id='q11', kind='mc', no=11, score=5.1, layout='3+2', jogeon=True,
    jogeon_items=[
        '$a_{3} times a_{5}=16$',
        '${a_{5}+a_{7}} over {a_{6}}={5} over {2}$',
    ],
    text='첫째항이 자연수인 등비수열 $LEFT{a_{n} RIGHT}$이 위 조건을 만족시킬 때 $a_{2}$의 값은?',
    choices=['$2$', '$4$', '$8$', '$16$', '$32$'],
    ans='④',
    sol=[
        '$a_{3} times a_{5}=LEFT(a_{4} RIGHT)^{2}$ $=16$에서 $a_{4}=pm4$',
        '공비를 $r$이라 하면 ${a_{5}+a_{7}} over {a_{6}}={a_{6}r^{it-1}+a_{6}r} over {a_{6}}$ $=r+{1} over {r}$ $={5} over {2}$에서 $2r^{2}-5r+2=0$, $(2r-1)(r-2)=0$',
        '$r=2$ 또는 $r={1} over {2}$',
        '$a_{1}=a_{4} over{r^{3}}$가 자연수가 되려면: $r=2$이면 $a_{1}=pm4/8$ $=pm0.5$ (자연수 아님, 모두 제외)',
        '$r={1} over{2}$이면 $a_{1}=a_{4} timesLEFT(2 RIGHT)^{3}$ $=8a_{4}$. $a_{4}=4$이면 $a_{1}=32$ (자연수, 성립), $a_{4}=it-4$이면 $a_{1}=it-32$ (자연수 아님)',
        '$therefore~r={1} over{2}$, $a_{1}=32$이므로 $a_{2}=a_{1}r$ $=32 times{1} over{2}$',
        '$=16$',
    ],
    ch='등비수열', lv='상')

add(id='q12', kind='mc', no=12, score=5.2, layout='3+2', emptybox={'paras': [
        '$a_{n+1}= cases{a_{n}-3~~(a_{n}$이 홀수인 경우$)#4a_{n}+2~~(a_{n}$이 짝수인 경우$)}$',
    ]},
    text='수열 $LEFT{a_{n} RIGHT}$이 모든 자연수 $n$에 대하여 위를 만족시킬 때, $a_{3}=42$가 되도록 하는 모든 $a_{1}$의 값의 합은?',
    choices=['$14$', '$15$', '$16$', '$17$', '$18$'],
    ans='②',
    sol=[
        '$a_{2}$가 홀수이면 $a_{3}=a_{2}-3$ $=42$에서 $a_{2}=45$ (홀수, 성립), $a_{2}$가 짝수이면 $a_{3}=4a_{2}+2$ $=42$에서 $a_{2}=10$ (짝수, 성립)',
        '$a_{2}=45$인 경우: $a_{1}$이 홀수면 $a_{1}-3=45$에서 $a_{1}=48$(짝수, 모순), $a_{1}$이 짝수면 $4a_{1}+2=45$에서 $a_{1}$이 정수가 아님(모순) — 해 없음',
        '$a_{2}=10$인 경우: $a_{1}$이 홀수면 $a_{1}-3=10$에서 $a_{1}=13$(홀수, 성립), $a_{1}$이 짝수면 $4a_{1}+2=10$에서 $a_{1}=2$(짝수, 성립)',
        '$therefore$ 모든 $a_{1}$은 $13,~2$이고 그 합은 $13+2$',
        '$=15$',
    ],
    ch='수열의 귀납적 정의', lv='상')

add(id='q13', kind='mc', no=13, score=5.3, layout='3+2',
    text='수열 $LEFT{a_{n} RIGHT}$의 첫째항부터 제$n$항까지의 합 $S_{n}$이 $S_{n}=2n^{2}-kn$이다. 모든 자연수 $n$에 대하여 $S_{n} GEQ S_{8}$을 만족할 때, 모든 정수 $k$의 값의 합은?',
    choices=['$158$', '$160$', '$162$', '$164$', '$166$'],
    ans='②',
    sol=[
        '$S_{n}=2n^{2}-kn$은 $n$에 대한 이차식으로 축이 $n={k} over{4}$인 아래로 볼록한 포물선이다.',
        '모든 자연수 $n$에서 $S_{8}$이 최솟값이 되려면 축이 $n=8$ 근처(구간 $[7.5,~8.5]$)에 있어야 한다.',
        '${k} over{4} GEQ 7.5$이고 ${k} over{4} LEQ 8.5$에서 $30 LEQ k LEQ 34$',
        '$k$는 정수이므로 $k=30,~31,~32,~33,~34$',
        '$therefore$ 모든 정수 $k$의 값의 합은 $30+31+32+33+34$',
        '$=160$',
    ],
    ch='수열의 합', lv='상')

add(id='q14', kind='mc', no=14, score=5.4, layout='1x5', fig='gh26f2_q14',
    text='그림과 같이 $bar{rm AB}=4$, $angB={pi} over {4}$인 $rm ABC$에서 선분 $rm BC$ 위에 점 $rm D$를 $bar{rm AD}=bar{rm CD}$ $=3$이 되도록 잡는다. 선분 $rm AC$의 길이는? (단, $angADB<{pi} over {2}$)',
    choices=['$2 sqrt{5}$', '$sqrt{22}$', '$2 sqrt{6}$', '$sqrt{26}$', '$2 sqrt{7}$'],
    ans='③',
    sol=[
        '삼각형 $rm ABD$에서 코사인법칙: $bar{rm AD}^{2}=bar{rm AB}^{2}+bar{rm BD}^{2}-2 times bar{rm AB} times bar{rm BD} times cosB$',
        '$9=16+bar{rm BD}^{2}-8bar{rm BD} times{ sqrt{2}} over{2}$에서 $bar{rm BD}^{2}-4 sqrt{2}bar{rm BD}+7=0$',
        '$bar{rm BD}={4 sqrt{2} pm sqrt{32-28}} over {2}$ $=2 sqrt{2}pm1$',
        '$cosLEFT(angADB RIGHT)={bar{rm AD}^{2}+bar{rm BD}^{2}-bar{rm AB}^{2}} over {2 times bar{rm AD} times bar{rm BD}}$ $={bar{rm BD}^{2}-7} over {6bar{rm BD}}$',
        '$angADB<{pi} over{2}$이려면 $cosLEFT(angADB RIGHT)>0$, 즉 $bar{rm BD}^{2}>7$이어야 하므로 $bar{rm BD}=2 sqrt{2}+1$ (다른 근은 $bar{rm BD}^{2}<7$로 부적합)',
        '$bar{rm BD}^{2}=9+4 sqrt{2}$이므로 $cosLEFT(angADB RIGHT)={2+4 sqrt{2}} over {6LEFT(2 sqrt{2}+1 RIGHT)}$ $={1} over {3}$',
        '$angADC=pi-angADB$이므로 $cosLEFT(angADC RIGHT)=it- {1} over{3}$',
        '삼각형 $rm ADC$에서 코사인법칙: $bar{rm AC}^{2}=bar{rm AD}^{2}+bar{rm DC}^{2}-2 times bar{rm AD} times bar{rm DC} times cosLEFT(angADC RIGHT)$ $=9+9-18 timesLEFT(it- {1} over{3} RIGHT)$ $=18+6$',
        '$bar{rm AC}^{2}=24$이므로 $therefore~bar{rm AC}$',
        '$=2 sqrt{6}$',
    ],
    ch='코사인법칙의 활용', lv='상')

add(id='q15', kind='mc', no=15, score=5.5, layout='1x5',
    text='첫째항이 $a$이고 공비가 $r$인 등비수열 $LEFT{a_{n} RIGHT}$과 첫째항이 $ar$이고 공비가 $r^{2}$인 등비수열 $LEFT{b_{n} RIGHT}$에 대하여 $a_{1}+a_{2}+a_{3}=13$, $b_{1}+b_{2}+b_{3}=273$이다. ${1} over{a_{1}}+{1} over{a_{2}}+{1} over{a_{3}}+{1} over{a_{4}}+{1} over{a_{5}}={q} over {p}$일 때, $p+q$의 값은? (단, $r>0$이고, $p$와 $q$는 서로소인 자연수이다.)',
    choices=['$198$', '$199$', '$200$', '$201$', '$202$'],
    ans='⑤',
    sol=[
        '$a_{1}+a_{2}+a_{3}=a(1+r+r^{2})$ $=13$',
        '$b_{n}=a_{n}r^{n}$이므로 $b_{1}+b_{2}+b_{3}=ar+ar^{3}+ar^{5}$ $=arLEFT(1+r^{2}+r^{4} RIGHT)$ $=273$',
        '$1+r^{2}+r^{4}=LEFT(1+r+r^{2} RIGHT)LEFT(1-r+r^{2} RIGHT)$이므로 $ar(1+r+r^{2})(1-r+r^{2})=13r(1-r+r^{2})$ $=273$',
        '$r(1-r+r^{2})=21$에서 $r^{3}-r^{2}+r-21=0$. $r=3$: $27-9+3-21=0$ (성립)',
        '$a(1+3+9)=13$에서 $a=1$. 따라서 $a_{1}=1$, $a_{2}=3$, $a_{3}=9$, $a_{4}=27$, $a_{5}=81$',
        '합 $=1+{1} over{3}+{1} over{9}+{1} over{27}+{1} over{81}$ $={81+27+9+3+1} over{81}$ $={121} over{81}$',
        '$121=11^{2}$, $81=3^{4}$으로 서로 소이므로 $p=81$, $q=121$',
        '$therefore~p+q=81+121$',
        '$=202$',
    ],
    ch='등비수열의 활용', lv='상')

add(id='q16', kind='mc', no=16, score=5.6, layout='1x5',
    text='자연수 $n$에 대하여 곡선 $y=2^{x}$가 직선 $x=n$과 만나는 점을 $A_{n}$이라 하고, 두 점 $A_{n},~A_{n+1}$을 지나는 직선이 $x$축과 만나는 점을 $P_{n}$이라 하자. $sum_{k=2}^{15}bar{rm OP_{k}}$의 값은? (단, $O$는 원점이다.)',
    choices=['$100$', '$105$', '$110$', '$115$', '$120$'],
    ans='②',
    sol=[
        '$A_{n}=LEFT(n,~2^{n} RIGHT)$, $A_{n+1}=LEFT(n+1,~2^{n+1} RIGHT)$이므로 직선의 기울기 $={2^{n+1}-2^{n}} over {1}$ $=2^{n}$',
        '직선: $y-2^{n}=2^{n}(x-n)$. $y=0$ 대입: $it-2^{n}=2^{n}(x-n)$에서 $x=n-1$',
        '$therefore~P_{n}=(n-1,~0)$이고 $n GEQ 1$에서 $bar{rm OP_{n}}=n-1$',
        '$sum_{k=2}^{15}bar{rm OP_{k}}=sum_{k=2}^{15}(k-1)$ $=sum_{j=1}^{14}j$ $={14 times15} over {2}$',
        '$=105$',
    ],
    ch='수열의 합과 도형', lv='상')

add(id='q17', kind='mc', no=17, score=5.7, layout='1x5',
    text='$0<t<1$인 상수 $t$에 대하여 $0 LEQ x LEQ {5} over {2}pi$일 때, 부등식 $sinx<t$를 만족시키는 모든 $x$의 값의 범위는 $0 LEQ x<alpha$ 또는 $beta<x<gamma$이다. $4(beta-alpha)=gamma-beta$일 때, $cosLEFT({n} over {10}pi RIGHT)>t$를 만족시키는 $30$이하의 자연수 $n$의 모든 값의 합은?',
    choices=['$57$', '$59$', '$61$', '$63$', '$65$'],
    ans='③',
    sol=[
        '$sinx=t$의 두 해를 $alpha$, $pi-alpha$ (단, $0<alpha<{pi} over {2}$)라 하면, 주기성에 의해 $beta=pi-alpha$, $gamma=2 pi+alpha$',
        {'fig': 'gh26f2_q17_sol'},
        '$beta-alpha=pi-2 alpha$, $gamma-beta=pi+2 alpha$이므로 $4(pi-2 alpha)=pi+2 alpha$에서 $3 pi=10 alpha$, $alpha={3 pi} over{10}$',
        '$t=sinalpha$ $=sin{3 pi} over{10}$ $=cosLEFT({pi} over{2}-{3 pi} over{10} RIGHT)$ $=cos{pi} over{5}$',
        '조건은 $cosLEFT({n} over{10}pi RIGHT)>cos{pi} over{5}=cosLEFT({2} over{10}pi RIGHT)$, 즉 ${n} over{10}pi$를 $360 DEG$로 환산한 각이 $pm36 DEG$보다 가까운 경우(단, 경계는 제외)',
        '$n=1, cdots,~30$에서 ${n} over{10}pi=18n DEG$이며, $360 DEG$로 나눈 나머지(또는 $0 DEG$에 가장 가까운 대표각)의 절댓값이 $36 DEG$ 미만인 경우를 찾으면 $n=1,~19,~20,~21$만 해당(그 외는 경계이거나 범위 밖)',
        '$therefore$ 모든 원소의 합은 $1+19+20+21$',
        '$=61$',
    ],
    ch='삼각함수의 그래프', lv='상')

add(id='q18', kind='mc', no=18, score=5.8, layout='1x5', fig='gh26f2_q18', jogeon=True,
    jogeon_items=[
        '$bar{rm DE}=2 sqrt{7}$',
        '$sinLEFT(angCDE RIGHT)={3} over {4}$, $sinLEFT(angCAE RIGHT)={ sqrt{15}} over {8}$',
    ],
    text='그림과 같이 선분 $rm AB$를 지름으로 하는 반원에 대하여 선분 $rm AB$의 중점을 $rm C$라 하자. 호 $rm AB$ 위의 두 점 $rm D,~E$가 위 조건을 만족시킨다. 선분 $rm AD$의 길이가 이차방정식 $2x^{2}-21x+a=0$의 한 근일 때 실수 $a$의 값은? (단, $bar{rm AD}<bar{rm AE}$)',
    choices=['$42$', '$43$', '$44$', '$45$', '$46$'],
    ans='①',
    sol=[
        '$rm C$는 원의 중심이므로 $bar{rm CD}=bar{rm CE}$ $=bar{rm CA}$ $=r$ (반지름)',
        '삼각형 $rm CDE$는 $bar{rm CD}=bar{rm CE}$인 이등변삼각형이므로 $angCDE=angCED$ $=varphi$ ($sinvarphi={3} over{4}$, $cosvarphi={ sqrt{7}} over{4}$)',
        '현 공식 $bar{rm DE}=2rsinLEFT({angDCE} over{2} RIGHT)$ $=2rcosvarphi$ (∵ $angDCE=pi-2varphi$)이므로 $2 sqrt{7}=2r times{ sqrt{7}} over{4}$에서 $r=4$',
        "삼각형 $rm CAE$도 $bar{rm CA}=bar{rm CE}$ $=r$인 이등변삼각형이므로 $angCAE=angCEA$ $=varphi`'`$ ($sinvarphi`'`={ sqrt{15}} over{8}$, $cosvarphi`'`={7} over{8}$)",
        "현 $bar{rm AE}=2rcosvarphi`'`$ $=2 times4 times{7} over{8}$ $=7$",
        "점 $rm D$가 호 위에서 $rm A$와 $rm E$ 사이에 있으므로 $angACE=angACD+angDCE$, 즉 $angACD=angACE-angDCE$ $=(pi-2varphi`'`)-(pi-2varphi)$ $=2(varphi-varphi`'`)$",
        "$bar{rm AD}=2rsinLEFT(varphi-varphi`'` RIGHT)$ $=8LEFT(sinvarphicosvarphi`'`-cosvarphisinvarphi`'` RIGHT)$ $=8LEFT({3} over{4} times{7} over{8}-{ sqrt{7}} over{4} times{ sqrt{15}} over{8} RIGHT)$ $={21- sqrt{105}} over {4}$",
        '$bar{rm AD}$가 $2x^{2}-21x+a=0$의 근이므로 $a=21 times bar{rm AD}-2 times bar{rm AD}^{2}$에 대입하면 $ sqrt{105}$ 항이 소거되어',
        '$therefore~a$',
        '$=42$',
    ],
    ch='원과 삼각비', lv='상')

add(id='q19', kind='sub', no=1, score=5.0,
    text='$a=4$, $b=6$인 삼각형 $rm ABC$의 외접원의 반지름의 길이를 $R$이라 하자. $R=2c$일 때, 삼각형 $rm ABC$의 넓이를 구하고 그 과정을 서술하시오. (단, $bar{rm BC}=a$, $bar{rm CA}=b$, $bar{rm AB}=c$)',
    ans_mix='$3$',
    sol=[
        '사인법칙에 의해 ${c} over {sinC}=2R$에서 $c=2RsinC$',
        '$R=2c$이므로 $c=2(2c)sinC$ $=4csinC$에서 $c NEQ 0$이므로 양변을 $c$로 나누면 $1=4sinC$, $therefore~sinC={1} over {4}$',
        '삼각형의 넓이 $={1} over {2}ab sinC$ $={1} over{2} times4 times6 times{1} over{4}$',
        '$=3$',
    ],
    ch='사인법칙과 삼각형의 넓이', lv='중')

add(id='q20', kind='sub', no=2, score=5.0,
    text='$sum_{k=1}^{30} {1} over {4k^{2}-1}$의 값을 구하고 그 과정을 서술하시오.',
    ans_mix='$30/61$',
    sol=[
        '$4k^{2}-1=(2k-1)(2k+1)$이므로 ${1} over {4k^{2}-1}={1} over {2}LEFT({1} over {2k-1}-{1} over {2k+1} RIGHT)$',
        '$sum_{k=1}^{30} {1} over {4k^{2}-1}={1} over {2}sum_{k=1}^{30}LEFT({1} over {2k-1}-{1} over {2k+1} RIGHT)$',
        '이 합은 중간 항들이 서로 상쇄되므로 $={1} over {2}LEFT({1} over {1}-{1} over {61} RIGHT)$ $={1} over {2} times{60} over {61}$',
        '$therefore$ 구하는 값은',
        '$=30/61$',
    ],
    ch='부분분수를 이용한 수열의 합', lv='중')
