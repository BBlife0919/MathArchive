# -*- coding: utf-8 -*-
"""소하고등학교 1학년 2023 2학기 중간 수학(하) 20문항 내용 (17 MC + 서술형 3). 단원: 도형의 이동 ~ 함수의 뜻."""

Q = []


def add(**kw):
    Q.append(kw)


add(id='q01', kind='mc', no=1, score=4.2, layout='3+2',
    text='두 집합 $A=LEFT{x|x는~18의~약수 RIGHT}$, $B=LEFT{x|x는~6이하의~짝수 RIGHT}$에 대하여 $n(A cup B)$의 값은?',
    choices=['$5$', '$6$', '$7$', '$8$', '$9$'],
    ans='③',
    sol=[
        '$A=LEFT{1,2,3,6,9,18 RIGHT}$, $B=LEFT{2,4,6 RIGHT}$',
        '$A cup B=LEFT{1,2,3,4,6,9,18 RIGHT}$',
        '$therefore~n(A cup B)=7$',
    ],
    ch='집합', lv='하')

add(id='q02', kind='mc', no=2, score=4.2, layout='3+2',
    text='점 $(2,~{it-3})$을 원점에 대하여 대칭이동한 점의 좌표는?',
    choices=['$(it-2,3)$', '$(2,3)$', '$(it-2,{it-3})$', '$(it-3,2)$', '$(3,{it-2})$'],
    ans='①',
    sol=[
        '원점 대칭이동: $(2,{it-3}) to(it-2,3)$',
        '$therefore~(it-2,3)$',
    ],
    ch='도형의 방정식', lv='하')

add(id='q03', kind='mc', no=3, score=4.3, layout='3+2',
    text='두 조건 $p:x+1=0$, $q:x^{2}+3x+a=0$에 대하여 명제 $p`->`q$가 참이 되도록 하는 상수 $a$의 값은?',
    choices=['$it-4$', '$it-2$', '$0$', '$2$', '$4$'],
    ans='④',
    sol=[
        '$p$: $x=it-1$. $p`->`q$가 참이려면 $x=it-1$이 $q$를 만족해야 한다.',
        '$(it-1)^{2}+3(it-1)+a=0$에서 $1-3+a=0$, $a=2$',
        '$therefore~2$',
    ],
    ch='명제', lv='하')

add(id='q04', kind='mc', no=4, score=4.3, layout='3+2',
    text='집합 $X=LEFT{{it-1},1 RIGHT}$을 정의역, 집합 $Y$를 공역으로 하는 두 함수 $f(x)=ax+2$, $g(x)=x^{2}+b$에 대하여 $f=g$일 때, $ab$의 값은? (단, $a,~b$는 상수이다.)',
    choices=['$it-2$', '$it-1$', '$0$', '$1$', '$2$'],
    ans='③',
    sol=[
        '$f(it-1)=g(it-1)$: $it-a+2=1+b$에서 $it-a-b=it-1$, 즉 $a+b=1$',
        '$f(1)=g(1)$: $a+2=1+b$에서 $a-b=it-1$',
        '연립: $2a=0$에서 $a=0$, $b=1$',
        '$therefore~ab=0$',
    ],
    ch='함수', lv='하')

add(id='q05', kind='mc', no=5, score=4.4, layout='1x5', box=True,
    text='전체집합 $U$의 공집합이 아닌 두 부분집합 $A,~B$에 대하여 $A,~B$가 서로소일 때, <보기>에서 옳은 것만을 있는 대로 고른 것은?',
    box_items=['$A cap B= EMPTYSET$', '$A-B=A$', '$(A^{C} cup B) cap A= EMPTYSET$'],
    choices=['ㄱ', 'ㄴ', 'ㄱ, ㄴ', 'ㄴ, ㄷ', 'ㄱ, ㄴ, ㄷ'],
    ans='⑤',
    sol=[
        'ㄱ. 서로소의 정의 자체. 참',
        'ㄴ. $A-B=A cap B^{C}$. $A cap B= EMPTYSET$이므로 $A$는 이미 $B$와 겹치지 않아 $A cap B^{C}=A$. 참',
        'ㄷ. $(A^{C} cup B) cap A=(A^{C} cap A) cup(B cap A)$ $= EMPTYSET cup(A cap B)$ $= EMPTYSET cup EMPTYSET$ $= EMPTYSET$. 참',
        '$therefore$ ㄱ, ㄴ, ㄷ',
    ],
    ch='집합', lv='중')

add(id='q06', kind='mc', no=6, score=4.5, layout='1x5',
    text='직선 $ax+y+2=0$을 $x$축의 방향으로 $2$만큼, $y$축의 방향으로 $1$만큼 평행이동시킨 후 직선 $y=x$에 대하여 대칭이동 시켰더니 직선 $2x+by+8=0$과 일치하였다. 실수 $a,~b$에 대하여 $a+b$의 값은?',
    choices=['$it- {9} over {2}$', '$it- {3} over {2}$', '$1$', '${3} over {2}$', '${9} over {2}$'],
    ans='①',
    sol=[
        '평행이동: $a(x-2)+(y-1)+2=0$에서 $ax+y+(1-2a)=0$',
        '$y=x$ 대칭이동(좌표 교환): $ay+x+(1-2a)=0$, 즉 $x+ay+(1-2a)=0$',
        '$2x+by+8=0$과 일치: ${1} over {2}= {a} over {b}$ $= {1-2a} over {8}$',
        '${1} over {2}= {a} over {b}$에서 $b=2a$. ${1} over {2}= {1-2a} over {8}$에서 $8=2(1-2a)$, $4=1-2a$, $a=it- {3} over {2}$',
        '$b=2a$ $=it-3$',
        '$therefore~a+b=it- {3} over {2}+(it-3)$ $=it- {9} over {2}$',
    ],
    ch='도형의 방정식', lv='중')

add(id='q07', kind='mc', no=7, score=4.6, layout='1x5',
    text='전체집합 $U$에 대하여 세 조건 $p,q,r$의 진리집합을 각각 $P,Q,R$라고 하자. $P cap Q=P$, $Q-R=Q$를 만족할 때, 항상 참인 명제가 아닌 것은?',
    choices=['$p`->`q$', '$r`->`p$', '$p`->` simr$', '$q`->` simr$', '$ simq`->` simp$'],
    ans='②',
    sol=[
        '$P cap Q=P$에서 $P SUBSET Q$. $Q-R=Q$에서 $Q cap R^{C}=Q$, 즉 $Q SUBSET R^{C}$, 즉 $Q cap R= EMPTYSET$',
        '① $p`->`q$: $P SUBSET Q$. 참',
        '② $r`->`p$: $R SUBSET P$가 항상 성립해야 하는데, $Q cap R= EMPTYSET$이고 $P SUBSET Q$이므로 $P cap R SUBSET Q cap R= EMPTYSET$, 즉 $R$과 $P$는 서로소일 뿐 $R SUBSET P$는 보장 안 됨. 거짓(항상 참은 아님)',
        '③ $p`->` simr$: $P SUBSET R^{C}$, 즉 $P cap R= EMPTYSET$. 위에서 확인(참)',
        '④ $q`->` simr$: $Q SUBSET R^{C}$. 이미 주어진 조건 자체. 참',
        '⑤ $ simq`->` simp$: $p`->`q$의 대우. 참',
        '$therefore$ ②',
    ],
    ch='명제', lv='중')

add(id='q08', kind='mc', no=8, score=4.7, layout='3+2',
    text='명제 ‘어떤 실수 $x$에 대하여 $x^{2}-10x+2k-1 LEQ 0$이다.’가 거짓이 되도록 하는 정수 $k$의 최솟값은?',
    choices=['$11$', '$12$', '$13$', '$14$', '$15$'],
    ans='④',
    sol=[
        '거짓이려면 모든 실수 $x$에 대하여 $x^{2}-10x+2k-1>0$',
        '판별식$<0$: $100-4(2k-1)<0$에서 $100-8k+4<0$, $104<8k$, $k>13$',
        '정수 최솟값은 $14$',
        '$therefore~14$',
    ],
    ch='명제', lv='중')

add(id='q09', kind='mc', no=9, score=4.8, layout='1x5', emptybox={'paras': [
        '$p: LEFT|x-1 RIGHT|<4$,     $q:a LEQ x<a+2$',
    ]},
    text='두 조건',
    text2='에 대하여 명제 $p`->`q$의 역이 참이 되도록 하는 정수 $a$의 최댓값을 $M$, 최솟값을 $m$이라 할 때, $M+2m$의 값은?',
    choices=['$it-3$', '$it-2$', '$it-1$', '$0$', '$1$'],
    ans='③',
    sol=[
        '$p$: $it-4<x-1<4$에서 $it-3<x<5$',
        '역($q`->`p$)이 참: $[a,a+2) SUBSET(it-3,5)$',
        '하한: $a>it-3$. 상한: $a+2 LEQ 5$에서 $a LEQ 3$',
        '$it-3<a LEQ 3$인 정수 $a$: $it-2,{it-1},0,1,2,3$',
        '$M=3$, $m=it-2$',
        '$therefore~M+2m=3+2(it-2)$ $=it-1$',
    ],
    ch='명제', lv='중')

add(id='q10', kind='mc', no=10, score=4.9, layout='1x5', box=True,
    text='전체집합 $U=LEFT{x|x는~자연수 RIGHT}$의 두 부분집합 $A,~B=LEFT{x^{2}|x in A RIGHT}$가 다음 조건을 만족시킬 때, 집합 $A$의 모든 원소의 합은?',
    box_items=['$n(A)=4$', '집합 $A cap B$의 모든 원소의 합이 $21$이다.'],
    choices=['$23$', '$24$', '$25$', '$26$', '$27$'],
    ans='①',
    sol=[
        '$A cap B$는 $A$의 원소 중 $A$의 다른 원소의 제곱으로도 나타나는 것들이다.',
        '$A=LEFT{1,2,4,16 RIGHT}$로 시도: $B=LEFT{1,4,16,256 RIGHT}$. $A cap B=LEFT{1,4,16 RIGHT}$ (256은 $A$에 없음)',
        '합 $=1+4+16$ $=21$. 조건 만족!',
        '$A$의 모든 원소의 합 $=1+2+4+16$ $=23$',
        '$therefore~23$',
    ],
    ch='집합', lv='상')

add(id='q11', kind='mc', no=11, score=5.0, layout='3+2',
    text='$x>1$인 실수에 대하여 $4x-3+ {1} over {x-1}$의 최솟값을 $a$, 그때 $x$의 값을 $b$라고 할 때, $a-2b$의 값은?',
    choices=['$it-2$', '$it-1$', '$0$', '$1$', '$2$'],
    ans='⑤',
    sol=[
        '$4x-3+ {1} over {x-1}=4(x-1)+ {1} over {x-1}+1$',
        '산술기하평균: $4(x-1)+ {1} over {x-1} GEQ 2sqrt{4}=4$ (등호는 $4(x-1)= {1} over {x-1}$, 즉 $(x-1)^{2}= {1} over {4}$, $x-1= {1} over {2}$일 때)',
        '$a=4+1$ $=5$, $b= {3} over {2}$',
        '$therefore~a-2b=5-3$ $=2$',
    ],
    ch='절대부등식', lv='중')

add(id='q12', kind='mc', no=12, score=5.2, layout='3+2',
    text='두 집합 $X=LEFT{x|0 LEQ x LEQ 2 RIGHT}$, $Y=LEFT{y|0 LEQ y LEQ 20 RIGHT}$에 대하여 $X$에서 $Y$로의 함수 $f(x)=k(x+1)+3$이 일대일함수가 되기 위한 정수 $k$의 개수는?',
    choices=['$5$', '$6$', '$7$', '$19$', '$20$'],
    ans='②',
    sol=[
        '$f(0)=k+3$, $f(2)=3k+3$ (일대일함수이려면 $k NEQ 0$)',
        '$k>0$(증가): 치역 $[k+3,3k+3] SUBSET[0,20]$. $k+3 GEQ 0$은 자명, $3k+3 LEQ 20$에서 $k LEQ {17} over {3} approx5.67$. 정수 $k in LEFT{1,2,3,4,5 RIGHT}$',
        '$k<0$(감소): 치역 $[3k+3,k+3] SUBSET[0,20]$. $3k+3 GEQ 0$에서 $k GEQ it-1$. 정수 $k=it-1$',
        '$therefore~5+1=6$',
    ],
    ch='함수', lv='중')

add(id='q13', kind='mc', no=13, score=5.3, layout='1x5', emptybox={'paras': [
        '$(A cup B) cap(A-B^{C})^{C}=LEFT{1,2,4,7,8 RIGHT}$',
    ]},
    text='전체집합 $U=LEFT{x|x는~8이하의~자연수 RIGHT}$의 두 부분집합 $A=LEFT{2,3,5,7 RIGHT},~B$에 대하여',
    text2='가 성립한다. 등식 $A cap X=B cap X$를 만족시키는 집합 $U$의 부분집합 $X$의 개수는?',
    choices=['$4$', '$8$', '$16$', '$32$', '$64$'],
    ans='②',
    sol=[
        '$A-B^{C}=A cap B$이므로 $(A-B^{C})^{C}=(A cap B)^{C}$. $(A cup B) cap(A cap B)^{C}=(A cup B)-(A cap B)$ (대칭차, 이를 $D$라 하자)',
        '$D=LEFT{1,2,4,7,8 RIGHT}$가 주어짐',
        '$A=LEFT{2,3,5,7 RIGHT}$ 중 $2,7$이 $D$에 있으므로 $B$에 없고, $3,5$는 $D$에 없으므로 $B$에도 있음(둘 다 속함)',
        '$D$의 나머지 $LEFT{1,4,8 RIGHT}$는 $B$에만 있는 원소',
        '$B=LEFT{1,3,4,5,8 RIGHT}$',
        '$A cap X=B cap X$가 성립하려면 $X cap D= EMPTYSET$이어야 하므로 $X SUBSET U-LEFT{1,2,4,7,8 RIGHT}=LEFT{3,5,6 RIGHT}$',
        '$therefore~2^{3}=8$',
    ],
    ch='집합', lv='상')

add(id='q14', kind='mc', no=14, score=5.3, layout='1x5',
    text='두 조건 $p,~q$가 함수 $f(x)=x^{2}-x-6$와 $g(x)=x-k$에 대하여 $p:f(x) GEQ 0,~q:g(x) GEQ 0$이라 하자. $q$는 $ simp$이기 위한 필요조건일 때, 정수 $k$의 최댓값은?',
    choices=['$it-3$', '$it-2$', '$it-1$', '$2$', '$3$'],
    ans='②',
    sol=[
        '$f(x)=(x-3)(x+2)$. $p$: $x LEQ it-2$ 또는 $x GEQ 3$. $ simp$: $it-2<x<3$',
        '$q$: $x GEQ k$',
        '$q$가 $ simp$이기 위한 필요조건: $ simp`->`q$, 즉 $(it-2,3) SUBSET[k,infty)$',
        '$ simp$의 하한 $it-2$보다 $k$가 작거나 같아야: $k LEQ it-2$',
        '정수 최댓값은 $it-2$',
        '$therefore~it-2$',
    ],
    ch='명제', lv='상')

add(id='q15', kind='mc', no=15, score=5.4, layout='1x5',
    text='이차함수 $f(x)=x^{2}-7x+a$의 그래프를 원점에 대하여 대칭이동시킨 곡선을 $y=g(x)$라 하자. 기울기가 $1$인 직선 $l$이 $y=f(x)$의 그래프와 $y=g(x)$의 그래프에 동시에 접할 때, 상수 $a$의 값은?',
    choices=['$12$', '$13$', '$14$', '$15$', '$16$'],
    ans='⑤',
    sol=[
        '$g(x)=it-f(it-x)$ $=it-(x^{2}+7x+a)$ $=it-x^{2}-7x-a$',
        '$f$에서 기울기$1$인 접선: $f`(x)=2x-7$ $=1$에서 $x=4$. 접점 $f(4)=16-28+a$ $=a-12$. 접선: $y=(x-4)+a-12$ $=x+a-16$',
        '$g$에서 기울기$1$인 접선: $g`(x)=it-2x-7$ $=1$에서 $x=it-4$. 접점 $g(it-4)=it-16+28-a$ $=12-a$. 접선: $y=(x+4)+12-a$ $=x+16-a$',
        '두 접선이 같은 직선 $l$이려면 $y$절편이 같아야: $a-16=16-a$에서 $2a=32$, $a=16$',
        '$therefore~16$',
    ],
    ch='도형의 방정식', lv='상')

add(id='q16', kind='mc', no=16, score=5.4, layout='1x5',
    text='제$1$사분면 위의 점 A$(a,b)$를 $y=x$에 대하여 대칭이동시킨 점을 B라 하자. $x$축 위의 점 P, $y$축 위의 점 Q에 대하여 $bar{rmAP}+bar{rmPQ}+bar{rmBQ}$의 최솟값이 $10sqrt{2}$이고, 그 때의 $bar{rmPQ}=4sqrt{2}$이다. $ab$의 값은? (단, $a>b$이다.)',
    choices=['$14$', '$18$', '$21$', '$24$', '$28$'],
    ans='③',
    sol=[
        'B$=(b,a)$. A를 $x$축에 대칭: A$`=(a,{it-b})$. B를 $y$축에 대칭: B$`=(it-b,a)$',
        '최솟값 $=$A$`$B$`=sqrt{(a+b)^{2}+(a+b)^{2}}$ $=(a+b)sqrt{2}$ $=10sqrt{2}$에서 $a+b=10$',
        'A$`$B$`$을 잇는 직선의 기울기 $= {a-(it-b)} over {it-b-a}$ $=it-1$ (간단히: $(a+b)$꼴이라 대칭)',
        '직선: $y+b=it-1(x-a)$에서 $x+y=a-b$. P($x$축,$y=0$): $x=a-b$. Q($y$축,$x=0$): $y=a-b$',
        '$bar{rmPQ}$ $=sqrt{2} LEFT|a-b RIGHT|$ $=4sqrt{2}$에서 $ LEFT|a-b RIGHT|=4$. $a>b$이므로 $a-b=4$',
        '$a+b=10$, $a-b=4$에서 $a=7$, $b=3$',
        '$therefore~ab=21$',
    ],
    ch='도형의 방정식', lv='상')

add(id='q17', kind='mc', no=17, score=5.5, layout='1x5',
    text='어느 고등학교 학생 $150$명을 대상으로 댄스동아리와 수학동아리에 대한 신청을 받았다. 댄스동아리를 신청한 학생이 수학동아리를 신청한 학생보다 $20$명이 적었고, 댄스동아리와 수학동아리 중 적어도 하나를 신청한 학생이 두 동아리 중에서 어느 것도 신청하지 않은 학생보다 $70$명이 많았다. 수학동아리만을 신청한 학생 수의 최댓값과 최솟값의 합은? (단, 댄스동아리와 수학동아리를 동시에 신청할 수 있다.)',
    choices=['$45$', '$55$', '$60$', '$85$', '$90$'],
    ans='④',
    sol=[
        '적어도 하나 $=D cup M$, 어느 것도 아님 $=150-(D cup M)$. $D cup M=150-(D cup M)+70$에서 $2(D cup M)=220$, $D cup M=110$',
        '$D=M-20$. $D cup M=D+M-D cap M$ $=110$에서 $(M-20)+M-D cap M=110$, $D cap M=2M-130$',
        '수학만 $=M-D cap M$ $=M-(2M-130)$ $=130-M$',
        '제약: $D cap M GEQ 0$에서 $M GEQ 65$. $D cap M LEQ D=M-20$에서 $2M-130 LEQ M-20$, $M LEQ 110$',
        '$M in[65,110]$이므로 수학만 $=130-M in[20,65]$',
        '최댓값 $65+$최솟값 $20=85$',
        '$therefore~85$',
    ],
    ch='집합', lv='상')

add(id='q18', kind='sub', no=1, score=5.0, layout='1x5',
    text='두 집합 $A=LEFT{{it-1},a^{2} RIGHT}$, $B=LEFT{4,a-3,2a+5 RIGHT}$에 대하여 $A cap B=LEFT{4 RIGHT}$일 때, 실수 $a$의 값을 구하고 그 풀이과정을 서술하시오.',
    ans_eq='it-2',
    sol=[
        '$A cap B=LEFT{4 RIGHT}$이려면 $A$의 원소 중 $4$가 있어야 하므로 $a^{2}=4$, $a=2$ 또는 $a=it-2$',
        '$a=2$: $A=LEFT{{it-1},4 RIGHT}$, $B=LEFT{4,{it-1},9 RIGHT}$. $A cap B=LEFT{{it-1},4 RIGHT} NEQ LEFT{4 RIGHT}$. 부적합',
        '$a=it-2$: $A=LEFT{{it-1},4 RIGHT}$, $B=LEFT{4,{it-5},1 RIGHT}$. $A cap B=LEFT{4 RIGHT}$. 적합',
        '$therefore~a=it-2$',
    ],
    ch='집합', lv='중')

add(id='q19', kind='sub', no=2, score=6.0, layout='1x5',
    text='두 조건 $p,~q$에 대하여 명제 $p`->`q$의 대우를 각각 서술하고, 참 또는 거짓을 판별하시오. (단, $a,~b,~c$는 실수이다.) (1) $p:a=b$, $q:ac=bc$ (2) $p:a^{2}>b^{2},~q:a>b$ (3) $p:ab LEQ 0,~q:a LEQ 0$ 또는 $b LEQ 0$',
    ans_mix='(1) 참 (2) 거짓 (3) 참 (대우는 풀이 참조)',
    sol=[
        '(1) $p`->`q$: $a=b$이면 $ac=bc$ — 항상 참(등식의 양변에 같은 수를 곱함). 대우: ‘$ac NEQ bc$이면 $a NEQ b$이다.’이고 원명제가 참이므로 대우도 참',
        '(2) $p`->`q$: $a^{2}>b^{2}$이면 $a>b$ — 반례 $a=it-3$, $b=1$: $a^{2}=9>1$ $=b^{2}$이나 $a<b$. 거짓. 대우: ‘$a LEQ b$이면 $a^{2} LEQ b^{2}$이다.’도 원명제와 참거짓이 같으므로 거짓 (반례: $a=it-3$, $b=1$에서 $a LEQ b$이나 $a^{2}=9>1$ $=b^{2}$)',
        '(3) $p`->`q$: $ab LEQ 0$이면 $a LEQ 0$ 또는 $b LEQ 0$ — 둘 다 양수면 $ab>0$이 되어 모순이므로 참. 대우: ‘$a>0$이고 $b>0$이면 $ab>0$이다.’도 참 (양수끼리 곱은 항상 양수)',
    ],
    ch='명제', lv='중')

add(id='q20', kind='sub', no=3, score=7.0, layout='1x5',
    text='원 $C:(x-3)^{2}+(y-a)^{2}=25$ 위의 두 점 $ {rm P},~ {rm Q}$에 대하여 점 ${rm P}$를 $x$축에 대하여 대칭이동시킨 점을 ${rm P}`prime$이라 하자. $bar{rm PP}`prime$의 최솟값이 $2$일 때, 다음 물음에 답하시오. (단, $a$는 양의 실수이다.) (1) $a$의 값을 구하고, 풀이과정을 서술하시오. (2) 점 ${rm Q}$를 $x$축의 방향으로 $it-6$만큼, $y$축의 방향으로 $it-8$만큼 평행이동시킨 점을 ${rm Q}`prime$이라 하자. 점 ${rm Q}`prime$이 원 $C$위의 점일 때, 점 ${rm Q}`prime$의 좌표를 구하고 풀이과정을 서술하시오.',
    ans_mix='(1) $a=6$ (2) ${rm Q}`prime=(0,~2)$',
    sol=[
        '(1) ${rm P}=(x,y)$이면 ${rm P}`prime=(x,{it-y})$이므로 $bar{rm PP}`prime=2 LEFT|y RIGHT|$. 최솟값이 $2$(즉 $0$이 아님)이므로 원이 $x$축과 만나지 않는다. 즉 중심의 $y$좌표 $a GEQ 5$(반지름$5$)이고, 최소 $ LEFT|y RIGHT|=a-5$',
        '$2(a-5)=2$에서 $a=6$',
        '(2) 원 $C:(x-3)^{2}+(y-6)^{2}=25$. ${rm Q}=(x,y)$라 하면 ${rm Q},~ {rm Q}`prime=(x-6,y-8)$ 모두 원 위에 있다.',
        '$(x-3)^{2}+(y-6)^{2}=(x-9)^{2}+(y-14)^{2}$ (둘 다 $25$이므로)',
        '전개: $it-6x+9-12y+36=it-18x+81-28y+196$에서 $12x+16y=232$, $3x+4y=58$',
        '$x= {58-4y} over {3}$를 원래 원의 방정식에 대입하여 정리하면 $(y-10)^{2}=0$, $y=10$',
        '$x= {58-40} over {3}$ $=6$. ${rm Q}=(6,10)$',
        '${rm Q}`prime={rm Q}+(it-6,{it-8})$ $=(0,2)$',
        '$therefore~ {rm Q}`prime=(0,2)$',
    ],
    ch='도형의 방정식', lv='상')
