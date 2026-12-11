# -*- coding: utf-8 -*-
"""광문고등학교 2학년 2025 1학기 기말 수학1(수열~삼각함수) 20문항 내용."""

Q = []


def add(**kw):
    Q.append(kw)


add(id='q01', kind='mc', no=1, score=4.0, layout='3+2',
    text='수열 $LEFT{a_{n} RIGHT}$이 $cases{a_{1}=2#a_{n+1}=a_{n}+2~~(n=1,~2,~3,~ cdots)}$과 같이 귀납적으로 정의될 때, $a_{4}$의 값은?',
    choices=['$6$', '$8$', '$10$', '$12$', '$14$'],
    ans='②',
    sol=[
        '$a_{1}=2$, $a_{2}=a_{1}+2$ $=4$, $a_{3}=a_{2}+2$ $=6$',
        '$therefore~a_{4}=a_{3}+2$ $=6+2$',
        '$=8$',
    ],
    ch='수열의 귀납적 정의', lv='하')

add(id='q02', kind='mc', no=2, score=4.0, layout='3+2',
    text='함수 $y=acosbx-2$의 최댓값이 $0$이고 주기가 ${pi} over {2}$일 때, 양수 $a,~b$에 대하여 $a-b$의 값은?',
    choices=['$it-2$', '$it-1$', '$0$', '$1$', '$2$'],
    ans='①',
    sol=[
        '$y=acosbx-2$의 최댓값은 $a-2$ (∵ $a>0$)이므로 $a-2=0$에서 $a=2$',
        '주기는 ${2 pi} over {b}$이므로 ${2 pi} over {b}={pi} over {2}$에서 $b=4$',
        '$therefore~a-b=2-4$',
        '$=it-2$',
    ],
    ch='삼각함수의 그래프', lv='하')

add(id='q03', kind='mc', no=3, score=4.1, layout='1x5',
    text='제$2$항이 $49$, 제$5$항이 $34$인 등차수열 $LEFT{a_{n} RIGHT}$에서 처음으로 음수가 되는 항은 몇 번째 항인가?',
    choices=['제$11$항', '제$12$항', '제$13$항', '제$14$항', '제$15$항'],
    ans='②',
    sol=[
        '공차를 $d$라 하면 $a_{5}-a_{2}=3d$ $=34-49$ $=it-15$에서 $d=it-5$',
        '$a_{1}=a_{2}-d$ $=49-(it-5)$ $=54$이므로 $a_{n}=54+(n-1)(it-5)$ $=59-5n$',
        '$59-5n<0$에서 $n>11.8$이므로',
        '$therefore$ 처음으로 음수가 되는 항은',
        '제$12$항',
    ],
    ch='등차수열', lv='중')

add(id='q04', kind='mc', no=4, score=4.1, layout='1x5',
    text='세 수 $6,~a,~b$는 이 순서대로 등차수열을 이루고, 세 수 $a,~6,~b$는 이 순서대로 등비수열을 이룰 때, 상수 $a,~b$에 대하여 $a+b$의 값은? (단, $a>b$)',
    choices=['$it-15$', '$it-11$', '$9$', '$12$', '$14$'],
    ans='①',
    sol=[
        '등차 조건: $a-6=b-a$에서 $b=2a-6$',
        '등비 조건: $6^{2}=ab$ $=36$',
        '$a(2a-6)=36$에서 $2a^{2}-6a-36=0$, $a^{2}-3a-18=0$, $(a-6)(a+3)=0$에서 $a=6$ 또는 $a=it-3$',
        '$a=6$이면 $b=2 times6-6$ $=6$으로 $a>b$를 만족하지 않으므로 제외',
        '$a=it-3$이면 $b=2 times(it-3)-6$ $=it-12$이고 $a>b$ ($it-3>it-12$) 만족',
        '$therefore~a+b=it-3+(it-12)$',
        '$=it-15$',
    ],
    ch='등차수열과 등비수열', lv='중')

add(id='q05', kind='mc', no=5, score=4.2, layout='2+2+1', fig='gmg25f_q05',
    text='그림과 같이 두 대각선의 길이가 $7,~8$이고, 두 대각선이 이루는 각의 크기가 $120 DEG$인 사각형 $rm ABCD$의 넓이는?',
    choices=['$14 sqrt{3}$', '$28$', '$28 sqrt{2}$', '$28 sqrt{3}$', '$56$'],
    ans='①',
    sol=[
        '사각형의 넓이 $={1} over{2} times d_{1} times d_{2} times sin theta$ (두 대각선 $d_{1},~d_{2}$와 끼인각 $theta$)',
        '$={1} over{2} times7 times8 times sin120 DEG$ $=28 times {sqrt{3}} over {2}$',
        '$therefore$ 사각형 $rm ABCD$의 넓이는',
        '$14 sqrt{3}$',
    ],
    ch='사각형의 넓이', lv='중')

add(id='q06', kind='mc', no=6, score=4.2, layout='3+2',
    text='모든 항이 양수인 등비수열 $LEFT{a_{n} RIGHT}$에서 ${a_{1}a_{2}} over {a_{3}}=6$, ${3a_{2}} over {a_{1}}+{a_{4}} over {a_{2}}=18$일 때, 제$3$항은?',
    choices=['$12$', '$48$', '$54$', '$96$', '$162$'],
    ans='⑤',
    sol=[
        '공비를 $r$이라 하면 ${a_{1}a_{2}} over {a_{3}}={a_{1}} over {r}$ $=6$에서 $a_{1}=6r$',
        '${3a_{2}} over {a_{1}}=3r$, ${a_{4}} over {a_{2}}=r^{2}$이므로 $3r+r^{2}=18$, $r^{2}+3r-18=0$, $(r+6)(r-3)=0$',
        '모든 항이 양수이므로 $r>0$, $therefore~r=3$',
        '$a_{1}=6 times3$ $=18$, $a_{2}=54$, $a_{3}=162$',
        '$therefore$ 제$3$항은',
        '$162$',
    ],
    ch='등비수열', lv='중')

add(id='q07', kind='mc', no=7, score=4.3, layout='2+2+1',
    text='각 $theta$가 제$4$사분면의 각이고 $sin theta=it- {1} over {2}$일 때, $costheta tan^{2}theta$의 값은?',
    choices=['$it- {sqrt{3}} over {3}$', '$it- {sqrt{3}} over {6}$', '${sqrt{3}} over {6}$', '${sqrt{3}} over {3}$', '${2 sqrt{3}} over {3}$'],
    ans='③',
    sol=[
        '제$4$사분면에서 $costheta>0$이므로 $costheta= sqrt{1-sin^{2}theta}$ $= sqrt{1- {1} over {4}}$ $={sqrt{3}} over{2}$',
        '$tantheta={sintheta} over{costheta}$ $={it- {1} over{2}} over {{sqrt{3}} over{2}}$ $=it- {1} over {sqrt{3}}$이므로 $tan^{2}theta={1} over{3}$',
        '$therefore~costheta tan^{2}theta={sqrt{3}} over{2} times {1} over{3}$',
        '$={sqrt{3}} over {6}$',
    ],
    ch='삼각함수의 성질', lv='중')

add(id='q08', kind='mc', no=8, score=4.3, layout='3+2',
    text='이차방정식 $x^{2}-5x-6=0$의 두 근을 $alpha,~beta$라 할 때, $sum_{k=1}^{11}(k-alpha)(k-beta)$의 값은?',
    choices=['$105$', '$110$', '$135$', '$168$', '$220$'],
    ans='②',
    sol=[
        '근과 계수의 관계에 의해 $alpha+beta=5$, $alphabeta=it-6$',
        '$(k-alpha)(k-beta)=k^{2}-(alpha+beta)k+alphabeta$ $=k^{2}-5k-6$',
        '$sum_{k=1}^{11}(k^{2}-5k-6)=sum_{k=1}^{11}k^{2}-5sum_{k=1}^{11}k-6 times11$',
        '$={11 times12 times23} over {6}-5 times {11 times12} over {2}-66$ $=506-330-66$',
        '$therefore~sum_{k=1}^{11}(k-alpha)(k-beta)$',
        '$=110$',
    ],
    ch='수열의 합', lv='중')

add(id='q09', kind='mc', no=9, score=4.4, layout='1x5',
    text='삼각함수의 성질을 이용하여 크기를 비교한 결과 그 값이 양수이면서 가장 작은 것은?',
    choices=['$sin38 DEG$', '$cos38 DEG$', '$cos55 DEG$', '$cos99 DEG$', '$sin222 DEG$'],
    ans='③',
    sol=[
        '$cos99 DEG=it-cos81 DEG<0$, $sin222 DEG=it-sin42 DEG<0$이므로 이 둘은 음수로 제외',
        '남은 세 값을 모두 $sin$으로 통일: $sin38 DEG$, $cos38 DEG=sin52 DEG$, $cos55 DEG=sin35 DEG$',
        '$0 DEG$~$90 DEG$ 사이에서 $sin$은 증가함수이므로 각이 작을수록 값이 작다: $35<38<52$',
        '$therefore$ 양수이면서 가장 작은 것은',
        '$cos55 DEG$',
    ],
    ch='삼각함수의 성질', lv='중')

add(id='q10', kind='mc', no=10, score=4.4, layout='3+2',
    text='$sum_{k=1}^{n}LEFT( sum_{i=1}^{k}2i RIGHT)=910$을 만족시키는 $n$의 값은?',
    choices=['$9$', '$10$', '$11$', '$12$', '$13$'],
    ans='⑤',
    sol=[
        '$sum_{i=1}^{k}2i=2 times {k(k+1)} over{2}$ $=k^{2}+k$',
        '$sum_{k=1}^{n}(k^{2}+k)={n(n+1)(2n+1)} over{6}+{n(n+1)} over{2}$ $={n(n+1)(n+2)} over{3}$',
        '${n(n+1)(n+2)} over{3}=910$에서 $n(n+1)(n+2)=2730$',
        '$13 times14 times15=2730$이므로',
        '$therefore~n$',
        '$=13$',
    ],
    ch='수열의 합', lv='중')

add(id='q11', kind='mc', no=11, score=4.5, layout='3+2',
    text='$4$와 $it-108$ 사이에 두 정수 $x,~y$를 넣어 $4$개의 수가 차례대로 등비수열을 이룰 때, $x+y$의 값은?',
    choices=['$it-24$', '$it-8$', '$8$', '$24$', '$32$'],
    ans='④',
    sol=[
        '공비를 $r$이라 하면 $4r^{3}=it-108$에서 $r^{3}=it-27$, $therefore~r=it-3$',
        '$x=4r$ $=4 times(it-3)$ $=it-12$',
        '$y=4r^{2}$ $=4 times9$ $=36$',
        '$therefore~x+y=it-12+36$',
        '$=24$',
    ],
    ch='등비수열', lv='중')

add(id='q12', kind='mc', no=12, score=4.6, layout='1x5',
    text='$cos^{2}{1} over {20}pi+cos^{2}{2} over {20}pi+cos^{2}{3} over {20}pi+ cdots+cos^{2}{8} over {20}pi+cos^{2}{9} over {20}pi$의 값은?',
    choices=['${7} over {2}$', '$4$', '${9} over {2}$', '$5$', '${11} over {2}$'],
    ans='③',
    sol=[
        '$cos^{2}LEFT({(10-k)} over {20}pi RIGHT)=cos^{2}LEFT({pi} over {2}-{k} over {20}pi RIGHT)$ $=sin^{2}{k} over {20}pi$이므로 $cos^{2}{k} over{20}pi+cos^{2}{(10-k)} over {20}pi=1$',
        '$k=1,~2,~3,~4$와 $10-k=9,~8,~7,~6$을 짝지으면 네 쌍의 합이 각각 $1$씩, 총 $4$',
        '가운데 항 $cos^{2}{5} over {20}pi=cos^{2}{pi} over {4}$ $=LEFT({sqrt{2}} over{2} RIGHT)^{2}$ $={1} over {2}$',
        '$therefore$ 전체 합 $=4+ {1} over {2}$',
        '$={9} over {2}$',
    ],
    ch='삼각함수의 성질', lv='상')

add(id='q13', kind='mc', no=13, score=4.7, layout='1x5',
    text='삼각형 $rm ABC$에서 $9sinA=6sinB$ $=4sinC$가 성립할 때, $cosB$의 값은?',
    choices=['${19} over {24}$', '${29} over {36}$', '${59} over {72}$', '${5} over {6}$', '${61} over {72}$'],
    ans='⑤',
    sol=[
        '사인법칙에 의해 변의 길이는 대응하는 각의 $sin$값에 비례하므로 $a:b:c=sinA:sinB:sinC$',
        '$9sinA=6sinB$ $=4sinC$ $=k$라 하면 $sinA={k} over{9}$, $sinB={k} over{6}$, $sinC={k} over{4}$이므로 $a:b:c={1} over{9}:{1} over{6}:{1} over{4}$ $=4:6:9$',
        '$a=4t$, $b=6t$, $c=9t$ ($t>0$)라 하면',
        '$cosB={a^{2}+c^{2}-b^{2}} over {2ac}$ $={16t^{2}+81t^{2}-36t^{2}} over {2 times4t times9t}$ $={61t^{2}} over {72t^{2}}$',
        '$therefore~cosB$',
        '$={61} over {72}$',
    ],
    ch='코사인법칙', lv='상')

add(id='q14', kind='mc', no=14, score=4.7, layout='3+2',
    text='자연수 $n$에 대하여 이차함수 $y=x^{2}-(n+1)x-n^{2}$의 그래프와 직선 $y=x-n$의 그래프가 서로 다른 두 점에서 만난다. 이때, 두 교점의 $x$좌표를 각각 $a_{n},~b_{n}$이라 할 때, $sum_{n=2}^{20}{20} over {a_{n}b_{n}}$의 값은?',
    choices=['$it-16$', '$it-17$', '$it-18$', '$it-19$', '$it-20$'],
    ans='④',
    sol=[
        '$x^{2}-(n+1)x-n^{2}=x-n$에서 $x^{2}-(n+2)x+(n-n^{2})=0$',
        '근과 계수의 관계에 의해 $a_{n}+b_{n}=n+2$, $a_{n}b_{n}=n-n^{2}$ $=it-n(n-1)$',
        '${20} over {a_{n}b_{n}}={20} over {it-n(n-1)}$ $=it-20 timesLEFT({1} over{n-1}-{1} over {n} RIGHT)$',
        '$sum_{n=2}^{20}LEFT({1} over {n-1}-{1} over {n} RIGHT)={1} over{1}-{1} over {20}$ $={19} over {20}$ (telescoping)',
        '$therefore~sum_{n=2}^{20}{20} over {a_{n}b_{n}}=it-20 times{19} over{20}$',
        '$=it-19$',
    ],
    ch='수열의 합', lv='상')

add(id='q15', kind='mc', no=15, score=4.8, layout='1x5', fig='gmg25f_q15',
    text='그림과 같이 원 $O$ 위의 네 점 $rm A,~B,~C,~D$에 대하여 $hat{rm AB}:hat{rm BC}:hat{rm CD}:hat{rm DA}=4:9:8:3$이고 삼각형 $rm OCD$의 외접원의 반지름의 길이가 $root{4} of{48}$일 때, 사각형 $rm ABCD$의 넓이는?',
    choices=['$4+ sqrt{6}$', '$6+2 sqrt{3}$', '$3+3 sqrt{6}$', '$6+2 sqrt{6}$', '$4+4 sqrt{3}$'],
    ans='④',
    sol=[
        '호의 비가 $4:9:8:3$이고 합이 $360 DEG$이므로 중심각은 각각 $60 DEG,~135 DEG,~120 DEG,~45 DEG$ (호 $rm AB,~BC,~CD,~DA$ 순서)',
        '원 $O$의 반지름을 $R$이라 하면 삼각형 $rm OCD$에서 $bar{rm OC}=bar{rm OD}$ $=R$, 끼인각 $hp:ang COD=120 DEG$',
        "외접원 반지름 공식 $R`'`={bar{rm CD}} over {2 sin(angCOD)}$에서 현 $bar{rm CD}=2Rsin60 DEG$이므로 $R`'`={2Rsin60 DEG} over {2sin120 DEG}$ $=R$ ($therefore~sin60 DEG=sin120 DEG$)",
        "즉 삼각형 $rm OCD$의 외접원 반지름 $R`'`$은 원 $O$의 반지름 $R$과 같으므로 $R=root{4} of{48}$, $R^{4}=48$, $R^{2}= sqrt{48}$ $=4 sqrt{3}$",
        '사각형 $rm ABCD$의 넓이는 네 삼각형 $rm OAB,~OBC,~OCD,~ODA$의 넓이의 합',
        '$={1} over{2}R^{2}LEFT(sin60 DEG+sin135 DEG+sin120 DEG+sin45 DEG RIGHT)$ $={1} over {2}R^{2}LEFT({sqrt{3}} over{2}+{sqrt{2}} over{2}+{sqrt{3}} over{2}+{sqrt{2}} over{2} RIGHT)$ $={1} over{2}R^{2}( sqrt{3}+ sqrt{2})$',
        '$={1} over{2} times4 sqrt{3} times( sqrt{3}+ sqrt{2})$ $=2 sqrt{3}( sqrt{3}+ sqrt{2})$ $=6+2 sqrt{6}$',
        '$therefore$ 사각형 $rm ABCD$의 넓이는',
        '$6+2 sqrt{6}$',
    ],
    ch='원주각과 삼각함수', lv='상')

add(id='q16', kind='mc', no=16, score=4.8, layout='3+2', emptybox={'paras': [
        '$a_{n}= cases{n^{2}+(it-1)^{n+1}~~(n$은 홀수이다.$)#n^{3}~~~~~~~~~~~~~~~(n$은 짝수이다.$)}$',
    ]},
    text='수열 $LEFT{a_{n} RIGHT}$이 모든 자연수 $n$에 대하여 위와 같이 정의되어 있다. 이를 만족시킬 때, $f(n)=sum_{k=1}^{2n+1}a_{k}$인 함수 $f(n)$에 대하여 $f(5)$의 값은?',
    choices=['$2092$', '$2086$', '$1970$', '$1965$', '$1886$'],
    ans='①',
    sol=[
        '$f(5)=sum_{k=1}^{11}a_{k}$ ($2 times5+1=11$)',
        '$k$가 홀수($1,~3,~5,~7,~9,~11$, $6$개)이면 $n+1$이 짝수이므로 $(it-1)^{n+1}=1$, 즉 $a_{k}=k^{2}+1$',
        '이 $6$개 항의 합 $=(1^{2}+3^{2}+5^{2}+7^{2}+9^{2}+11^{2})+6$ $=(1+9+25+49+81+121)+6$ $=286+6$ $=292$',
        '$k$가 짝수($2,~4,~6,~8,~10$, $5$개)이면 $a_{k}=k^{3}$',
        '이 $5$개 항의 합 $=2^{3}+4^{3}+6^{3}+8^{3}+10^{3}$ $=8+64+216+512+1000$ $=1800$',
        '$therefore~f(5)=292+1800$',
        '$=2092$',
    ],
    ch='수열의 귀납적 정의', lv='상')

add(id='q17', kind='mc', no=17, score=4.9, layout='1x5', emptybox={'paras': [
        '$f(x)= cases{LEFT | tanLEFT({pi} over {10}x RIGHT) RIGHT |~~~~~~(0 LEQ x<10)#{it-LEFT | tanLEFT({pi} over {10}x RIGHT) RIGHT |}~~~(10 LEQ x<20)}$',
    ]},
    text='함수 $f(x)$가 위와 같을 때, $LEFT{f(x) RIGHT}^{2}<3$을 만족시키는 모든 정수 $x$의 개수는? (단, $0 LEQ x<20$)',
    choices=['$13$', '$14$', '$15$', '$16$', '$17$'],
    ans='②',
    sol=[
        {'fig': 'gmg25f_q17_sol'},
        '$LEFT{f(x) RIGHT}^{2}=tan^{2}LEFT({pi} over {10}x RIGHT)$이므로 조건은 $LEFT | tanLEFT({pi} over{10}x RIGHT) RIGHT |< sqrt{3}$ (단, $tan$이 정의되는 곳만)',
        '정수 $x$에 대하여 각도는 $18x DEG$이고, 이 값을 $180 DEG$로 나눈 나머지를 $(it-90 DEG,~90 DEG]$ 범위로 보면 $x=0,~1, cdots,~9$에 대한 나머지가 $0 DEG,~18 DEG, cdots,~162 DEG$를 $180 DEG$ 기준으로 접어 넣은 값과 같고, $x=10, cdots,~19$는 같은 나머지 패턴이 반복된다',
        '$x=0,~1,~2,~3$: 나머지 $0 DEG,~18 DEG,~36 DEG,~54 DEG$로 모두 $LEFT | cdot RIGHT |<60 DEG$ 만족',
        '$x=4$: $72 DEG>60 DEG$ 불만족, $x=5$: $90 DEG$ 정의되지 않음(불만족), $x=6$: 나머지가 $it-72 DEG$(절댓값 $72 DEG$)로 불만족',
        '$x=7,~8,~9$: 나머지가 ${it-54} DEG,~{it-36} DEG,~{it-18} DEG$로 절댓값이 모두 $60 DEG$ 미만 — 만족',
        '$0 LEQ x<10$에서 만족하는 $x$: $0,~1,~2,~3,~7,~8,~9$로 $7$개',
        '$18 times10 DEG=180 DEG equiv0 DEG$이므로 $x=10, cdots,~19$에서도 같은 패턴이 반복되어 $7$개',
        '$therefore$ 모든 정수 $x$의 개수는 $7+7$',
        '$=14$',
    ],
    ch='삼각함수의 그래프', lv='상')

# ---------------------------------------------------------------- 논술형
add(id='q18', kind='sub', no=1, score=7.9,
    emptybox={'paras': [
        '$a_{1}=2$, $a_{2}=4$',
        '$a_{n+2} times a_{n}-LEFT(a_{n+1} RIGHT)^{2}=0~~(n=1,~2,~3, cdots)$',
    ]},
    text='수열 $LEFT{a_{n} RIGHT}$이 위와 같이 귀납적으로 정의되어 있다. (단, $a_{n}>0$)',
    text2=['(1) $a_{3},~a_{4},~a_{5}$를 구하는 과정과 답을 논술하시오.',
           '(2) $a_{n},~a_{n+1},~a_{n+2}$의 관계식을 근거로 주어진 수열이 등차수열인지 등비수열인지 판별하는 과정 및 수열의 일반항을 구하는 과정과 답을 논술하시오.'],
    ans_mix='(1) $a_{3}=8$, $a_{4}=16$, $a_{5}=32$ (2) 등비수열, $a_{n}=2^{n}$',
    sol=[
        '(1) $n=1$: $a_{3}a_{1}=(a_{2})^{2}$에서 $2a_{3}=16$, $therefore~a_{3}=8$',
        '$n=2$: $a_{4}a_{2}=(a_{3})^{2}$에서 $4a_{4}=64$, $therefore~a_{4}=16$',
        '$n=3$: $a_{5}a_{3}=(a_{4})^{2}$에서 $8a_{5}=256$, $therefore~a_{5}=32$',
        '(2) 주어진 관계식을 변형하면 $LEFT(a_{n+1} RIGHT)^{2}=a_{n}a_{n+2}$',
        '$a_{n}>0$이므로 양변을 $a_{n}a_{n+1}$로 나누면 ${a_{n+1}} over {a_{n}}={a_{n+2}} over {a_{n+1}}$',
        '즉 이웃한 두 항의 비가 일정하므로 $LEFT{a_{n} RIGHT}$은 등비수열이다.',
        '공비는 ${a_{2}} over {a_{1}}={4} over {2}$ $=2$이고 첫째항은 $a_{1}=2$이므로',
        '$therefore~a_{n}=2 times2^{n-1}$',
        '$=2^{n}$',
    ],
    ch='수열의 귀납적 정의', lv='상')

add(id='q19', kind='sub', no=2, score=8.0,
    text='모든 항이 양수인 등비수열 $LEFT{a_{n} RIGHT}$에서 $a_{5}+a_{6}=4$, $a_{7}+a_{8}+a_{9}+a_{10}=80$일 때, $a_{11}+a_{12}$의 값을 구하는 과정과 답을 논술하시오.',
    ans_mix='$256$',
    sol=[
        '공비를 $r$이라 하면 $a_{7}+a_{8}=(a_{5}+a_{6})r^{2}$, $a_{9}+a_{10}=(a_{5}+a_{6})r^{4}$',
        '$a_{7}+a_{8}+a_{9}+a_{10}=(a_{5}+a_{6})(r^{2}+r^{4})$ $=4(r^{2}+r^{4})$ $=80$에서 $r^{4}+r^{2}-20=0$',
        '$u=r^{2}$ ($u GEQ 0$)라 하면 $u^{2}+u-20=0$, $(u+5)(u-4)=0$에서 $u=4$ ($u=it-5$는 조건에 맞지 않아 제외)',
        '$r^{2}=4$이고 모든 항이 양수이므로 $r>0$, $therefore~r=2$',
        '$a_{11}+a_{12}=(a_{5}+a_{6})r^{6}$ $=4 times2^{6}$ $=4 times64$',
        '$=256$',
    ],
    ch='등비수열', lv='상')

add(id='q20', kind='sub', no=3, score=8.0,
    text='그림과 같이 지면의 한 지점 $rm H$로부터 수직으로 $2 sqrt{2}`rm km$ 상공에 떠 있는 헬리콥터의 한 지점 $rm C$에서 도서관의 한 지점 $rm A$와 병원의 한 지점 $rm B$를 내려본 각의 크기가 각각 $36 DEG,~45 DEG$이었다. 두 지점 $rm A,~B$ 사이의 거리는 몇 $rm km$인지 사인법칙을 이용하여 기약분수의 값으로 구하는 과정과 답을 논술하시오. (단, $l$// $bar{rm AH}$이고, $sin9 DEG=0.16$, $sin36 DEG=0.6$으로 계산한다.)',
    ans_mix='$16/15$`rm km`',
    sol=[
        '$l$// $bar{rm AH}$이므로 $rm angle HCA=90 DEG-36 DEG$ $=54 DEG$, $rm angle HCB=90 DEG-45 DEG$ $=45 DEG$',
        '직각삼각형 $rm CHB$에서 $rm angle HCB=45 DEG$이고 직각이 $rm H$에 있으므로 $rm angle CBH=45 DEG$인 직각이등변삼각형',
        '$bar{rm CH}=2 sqrt{2}$이므로 빗변 $bar{rm CB}=2 sqrt{2} times sqrt{2}$ $=4$',
        '직각삼각형 $rm CHA$에서 $rm angle HCA=54 DEG$이므로 $rm angle CAH=180 DEG-90 DEG-54 DEG$ $=36 DEG$',
        '$rm A,~B,~H$가 한 직선 위에 있으므로 $rm angle CAB=angle CAH$ $=36 DEG$',
        '또한 $rm angle CBH=45 DEG$이고 $rm A,~B,~H$가 일직선이므로 $rm angle CBA=180 DEG-45 DEG$ $=135 DEG$',
        '삼각형 $rm ABC$에서 $rm angle ACB=180 DEG-36 DEG-135 DEG$ $=9 DEG$',
        '사인법칙에 의해 ${bar{rm AB}} over {sin(angACB)}={bar{rm CB}} over {sin(angCAB)}$',
        '$bar{rm AB}=bar{CB} times {sin9 DEG} over {sin36 DEG}$ $=4 times {0.16} over {0.6}$ $={0.64} over {0.6}$',
        '$therefore~bar{rm AB}$',
        '$=16/15$`rm km`',
    ],
    ch='사인법칙의 활용', lv='상')
