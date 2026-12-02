# -*- coding: utf-8 -*-
"""휘문중학교 2학년 2025 2학기 기말 수학 HWPX 조립기. 골격=양식지 기반(out/_skel_blank_ext.hwpx).
bs26m1_build.py 파생: (1) 내어쓰기 문단(보기 ㄱ. / 해설 참·거짓 §) (2) 세트문항(pre + 그림) (3) 조건틀 제목 줄·연속 문단
(4) 실제 hp:tbl 표(21번) (5) 제작자=[NGD] 고정(개정).
실행 순서: (1) cd figures && python3 hm25b_figs.py  (2) python3 hm25b_build.py
"""
import os, re, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import std_build as S
B = S.B
from hm25b_content import Q

S.Q = Q
B.Q = Q
B.COL_USABLE = 75000
B.MAX_PER = 2
B.IDS.z = 1000
B.SCHOOL_TITLE = '2025년 2학기 기말'
B.SCHOOL = '휘문중학교'
B.COURSE = '2학년'
B.UNITS = '도형의 닮음 ~ 확률'
B.PROD_DATE = '2026년 11월 30일'
B.FILENAME_STEM = '[02054][중][2025][2-2-b][서울강남구][휘문중][도형의닮음-확률][02054][그림14-6-14-6]'
B.DOC_TITLE = '2025년 2학기 기말 휘문중학교 2학년 도형의닮음~확률'
TAB = B.tab_xml([4000])

PR_H1 = '4'   # 내어쓰기 계속줄: ㄱ. / ① 폭
PR_H2 = '5'   # 내어쓰기 계속줄: (가) 폭
H1_W, H2_W = 1450, 1950

parse_mix = B.parse_mix
runs_xml = B.runs_xml

_orig_tw = B.tw


def tw(s):
    """한글 폭 보정(930->1000)."""
    w = 0
    for c in s:
        o = ord(c)
        if 0xAC00 <= o <= 0xD7A3 or 0x3130 <= o <= 0x318F:
            w += 1000
        else:
            w += _orig_tw(c)
    return w


B.tw = tw
LIM = 27300


def _plen(items):
    n = 0
    for k, v in items:
        if k in ('t', 'u'):
            n += len(v)
        elif k == 'eq':
            n += 8
        elif k == 'raw':
            n += 8 * max(1, v.count('<hp:tab'))
    return n


def natural_para(items, pr='0', prefix_run='', first_indent=0, width=None, hang=0, horz=None):
    """한 <hp:p>에 전체를 이어 쓰고, lineseg 는 추정 줄 수만큼. 줄바꿈은 한글이 자연스럽게."""
    if isinstance(items, str):
        items = parse_mix(items)
    width = width or B.LINE_W
    lines = B.flow_items(items, width=width - hang, first_indent=(first_indent if not hang else -hang + first_indent))
    flat = [it for li, _ in lines for it in li]
    runs = prefix_run + runs_xml(flat)
    segs, vp, tp = [], 0, (8 if prefix_run else 0)
    horz = horz or B.COL_W
    for li, h in lines:
        segs.append(f'<hp:lineseg textpos="{tp}" vertpos="{vp}" vertsize="{h}" textheight="{h}" baseline="{int(h * 0.85)}" '
                    f'spacing="600" horzpos="0" horzsize="{horz}" flags="393216"/>')
        vp += B.pitch(h)
        tp += _plen(li)
    if '<hp:endNote' in prefix_run:
        # 미주(문항번호)가 있는 문제 문단: 첫 줄 시작 위치가 8이거나 줄 정보가 여러 개면 한글에서 번호가 안 보인다.
        # 기존 완성본과 동일하게 줄 정보 1개·textpos=0 으로 쓴다(줄바꿈은 한글이 계산).
        hmax = max((h for _, h in lines), default=1125)
        segs = [f'<hp:lineseg textpos="0" vertpos="0" vertsize="{hmax}" textheight="{hmax}" baseline="{int(hmax * 0.85)}" '
                f'spacing="600" horzpos="0" horzsize="{horz}" flags="393216"/>']
    xml = (f'<hp:p id="2147483648" paraPrIDRef="{pr}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
           f'{runs}<hp:linesegarray>{"".join(segs)}</hp:linesegarray></hp:p>')
    return xml, vp


def _lastw(items, first_indent):
    lines = B.flow_items(items, width=B.LINE_W, first_indent=first_indent)
    w = sum(B.item_w([x]) for x in lines[-1][0])
    if len(lines) == 1:
        w += first_indent
    return w, len(lines)


def split_tail(s):
    m = re.search(r'\s*(\(단,.*\))?\s*(\[\$[\d.]+\$점\])\s*$', s)
    if not m:
        return s, '', ''
    return s[:m.start()], (m.group(1) or ''), m.group(2)


def endnote_xml2(q, num, imgmap=None):
    inst = B.IDS.instid()
    paras = []
    head = (f'<hp:run charPrIDRef="9"><hp:ctrl><hp:autoNum num="{num}" numType="ENDNOTE"><hp:autoNumFormat type="DIGIT" '
            f'userChar="" prefixChar="" suffixChar="." supscript="0"/></hp:autoNum></hp:ctrl></hp:run>'
            f'<hp:run charPrIDRef="1"><hp:t> [정답] </hp:t></hp:run><hp:run charPrIDRef="12"><hp:t>{q["ans"]}</hp:t></hp:run>')
    paras.append(f'<hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">{head}'
                 f'{B.lineseg(0, 1200)}</hp:p>')
    for line in q['sol']:
        if isinstance(line, dict):
            pp, ph = B.pic_para(line['fig'], imgmap[line['fig']])
            paras.append(pp)
            continue
        if line.startswith('§'):
            x, _ = natural_para(parse_mix(line[1:]), pr=PR_H1, hang=H1_W)
        else:
            x, _ = natural_para(parse_mix(line))
        paras.append(x.replace('id="2147483648"', 'id="0"', 1))
    xml = (f'<hp:ctrl><hp:endNote number="{num}" suffixChar="46" instId="{inst}"><hp:subList id="" textDirection="HORIZONTAL" '
           f'lineWrap="BREAK" vertAlign="TOP" linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" '
           f'hasTextRef="0" hasNumRef="0">{"".join(paras)}</hp:subList></hp:endNote></hp:ctrl>')
    return xml, []


B.endnote_xml = endnote_xml2


# ---- 박스 ----
def bogi_box_hang(items):
    xml = B.BOX_SRC
    xml = re.sub(r'<hp:tbl id="\d+" zOrder="\d+"', lambda m: f'<hp:tbl id="{B.IDS.picid()}" zOrder="{B.IDS.zo()}"', xml)
    xml = re.sub(r'<hp:equation id="\d+" zOrder="\d+"', lambda m: f'<hp:equation id="{B.IDS.eqid()}" zOrder="{B.IDS.zo()}"', xml)
    ms = '<hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="1"><hp:t>ㄱ. </hp:t>'
    a = xml.index(ms)
    m3 = xml.index('<hp:t>ㄷ. </hp:t>')
    b = xml.index('</hp:p>', m3) + len('</hp:p>')
    ps, th = [], 0
    for lab, s in zip(['ㄱ. ', 'ㄴ. ', 'ㄷ. ', 'ㄹ. '], items):
        x, h = natural_para([('t', lab)] + parse_mix(s), pr=PR_H1, hang=H1_W, width=26600, horz=27800)
        ps.append(x)
        th += h
    return xml[:a] + ''.join(ps) + xml[b:], th


def rect_box(paras, width=29437):
    """paras: [(xml, h)] — 조건틀(hp:rect) clone, 높이는 줄 피치 합 + 여백(보수적 추정)."""
    inner = sum(h for _, h in paras)
    ps = [x for x, _ in paras]
    height = max(inner + 1700 + 1418, 4000)
    rid, iid, zid = B.IDS.picid(), B.IDS.instid(), B.IDS.zo()
    head = B.JOGEON_HEAD.replace('id="1159475994"', f'id="{rid}"', 1)
    head = head.replace('zOrder="1" numberingType', f'zOrder="{zid}" numberingType', 1)
    head = head.replace('instid="85734171"', f'instid="{iid}"', 1)
    head = head.replace('<hp:orgSz width="28644" height="12587"/>', f'<hp:orgSz width="{width}" height="{height}"/>')
    head = head.replace('<hp:curSz width="29437" height="11450"/>', f'<hp:curSz width="{width}" height="{height}"/>')
    head = head.replace('<hc:scaMatrix e1="1.027685" e2="0" e3="0" e4="0" e5="0.909669" e6="0"/>',
                        '<hc:scaMatrix e1="1" e2="0" e3="0" e4="0" e5="1" e6="0"/>')
    tail = B.JOGEON_TAIL.replace(
        '<hc:pt1 x="28644" y="0"/><hc:pt2 x="28644" y="12587"/><hc:pt3 x="0" y="12587"/>',
        f'<hc:pt1 x="{width}" y="0"/><hc:pt2 x="{width}" y="{height}"/><hc:pt3 x="0" y="{height}"/>')
    tail = tail.replace('<hp:sz width="29437" widthRelTo="ABSOLUTE" height="6468" heightRelTo="ABSOLUTE" protect="0"/>',
                        f'<hp:sz width="{width}" widthRelTo="ABSOLUTE" height="{height}" heightRelTo="ABSOLUTE" protect="0"/>')
    box_xml = head + ''.join(ps) + tail
    p = (f'<hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
         f'<hp:run charPrIDRef="1">{box_xml}<hp:t/></hp:run>{B.lineseg(0, height)}</hp:p>')
    return p, height


def jogeon_hang(items, title=None, cont=None):
    W = 29437 - 3400 - 1500
    ps = []
    if title:
        ps.append(natural_para(parse_mix(title), pr='1', width=W, horz=29437 - 1700))
    for lab, s in zip(B.JOGEON_LABELS, items):
        ps.append(natural_para([('t', lab)] + parse_mix(s), pr=PR_H2, hang=H2_W, width=W, horz=29437 - 1700))
    if cont:
        ps.append(natural_para([('raw', B.tab_xml([H2_W]))] + parse_mix(cont), width=W, horz=29437 - 1700))
    return rect_box(ps)


# ---- 실제 표(hp:tbl): 셀 안은 가운데 정렬 문단 ----
def simple_table(rows, widths, row_h=2300):
    nrows, ncols = len(rows), len(widths)

    def tc(col, row, w, h, text):
        its = parse_mix(text) if text else []
        if its:
            runs = runs_xml(its)
            ph = max(1000, B.item_h(its))
        else:
            runs = '<hp:run charPrIDRef="1"/>'
            ph = 1000
        p = (f'<hp:p id="2147483648" paraPrIDRef="1" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
             f'{runs}{B.lineseg(0, ph, w - 1020)}</hp:p>')
        return (f'<hp:tc name="" header="0" hasMargin="0" protect="0" editable="0" dirty="0" borderFillIDRef="4">'
                f'<hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="CENTER" linkListIDRef="0" '
                f'linkListNextIDRef="0" textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0">{p}</hp:subList>'
                f'<hp:cellAddr colAddr="{col}" rowAddr="{row}"/><hp:cellSpan colSpan="1" rowSpan="1"/>'
                f'<hp:cellSz width="{w}" height="{h}"/><hp:cellMargin left="510" right="510" top="141" bottom="141"/></hp:tc>')
    trs = ''.join('<hp:tr>' + ''.join(tc(c, r, widths[c], row_h, rows[r][c]) for c in range(ncols)) + '</hp:tr>'
                  for r in range(nrows))
    W, H = sum(widths), row_h * nrows
    tbl = (f'<hp:tbl id="{B.IDS.picid()}" zOrder="{B.IDS.zo()}" numberingType="TABLE" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" '
           f'lock="0" dropcapstyle="None" pageBreak="CELL" repeatHeader="1" rowCnt="{nrows}" colCnt="{ncols}" cellSpacing="0" '
           f'borderFillIDRef="4" noAdjust="0">'
           f'<hp:sz width="{W}" widthRelTo="ABSOLUTE" height="{H}" heightRelTo="ABSOLUTE" protect="0"/>'
           f'<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" '
           f'horzRelTo="COLUMN" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/>'
           f'<hp:outMargin left="141" right="141" top="141" bottom="141"/><hp:inMargin left="510" right="510" top="141" bottom="141"/>{trs}</hp:tbl>')
    p = (f'<hp:p id="2147483648" paraPrIDRef="1" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
         f'<hp:run charPrIDRef="1">{tbl}<hp:t/></hp:run>{B.lineseg(0, H)}</hp:p>')
    return p, H + 300


# ---- 문단 보조 ----
def to_items(s):
    if s.startswith('>>'):
        return [('raw', TAB)] + parse_mix(s[2:])
    return parse_mix(s)


def add_paras(Bl, text, first_prefix=None):
    """문단 리스트를 자연 줄바꿈으로 쓰고, 마지막 문단의 (단서조항+배점)을 양식지 규칙대로 배치한다."""
    texts = text if isinstance(text, list) else [text]
    for i, t in enumerate(texts):
        last = (i == len(texts) - 1)
        fi = 1300 if (i == 0 and first_prefix) else 0
        pre = first_prefix if (i == 0 and first_prefix) else ''
        body, dan, sc = split_tail(t) if last else (t, '', '')
        right = None
        if sc:
            bit = to_items(body)
            lw, _ = _lastw(bit, fi)
            wd = B.item_w(parse_mix(dan)) if dan else 0
            ws = B.item_w(parse_mix(sc))
            if lw + 260 + wd + (260 if dan else 0) + ws <= LIM:
                body = body + ' ' + (dan + ' ' if dan else '') + sc
            elif dan and lw + 260 + wd <= LIM:
                body = body + ' ' + dan
                right = sc
            elif not dan:
                right = sc
            elif wd + 260 + ws <= 2 * LIM:
                right = dan + ' ' + sc
            else:
                body = body + ' ' + dan + ' ' + sc
        x, h = natural_para(to_items(body), prefix_run=pre, first_indent=fi)
        Bl.paras.append(x)
        Bl.h += h
        if right:
            x, h = natural_para(parse_mix(right), pr='2')
            Bl.paras.append(x)
            Bl.h += h


def blank(Bl):
    Bl.paras.append(B.blank())
    Bl.h += B.PITCH_BLANK


def labels(Bl, q):
    Bl.paras.append(B.para(runs_xml([('t', f'[중단원] {q["ch"]}')], '11')))
    Bl.paras.append(B.para(runs_xml([('t', f'[난이도] {q["lv"]}')], '11')))
    Bl.h += 2 * B.PITCH_BLANK


def mc_block(q, num, imgmap):
    Bl = B.Block()
    en, w = B.endnote_xml(q, num, imgmap)
    Bl.warns += [f'Q{q["id"]}: {x}' for x in w]
    pre_mode = bool(q.get('pre'))
    if pre_mode:   # 세트문항: [7~8 세트문항] → 공통 지문 → 그림 → 개별 문제
        for t in q['pre']:
            add_paras(Bl, t)
        blank(Bl)
        if q.get('fig'):
            pp, h = B.pic_para(q['fig'], imgmap[q['fig']])
            Bl.paras.append(pp)
            Bl.h += h + 600
            blank(Bl)
    add_paras(Bl, q['text'], f'<hp:run charPrIDRef="1">{en}</hp:run>')
    blank(Bl)
    if q.get('fig') and not pre_mode:
        pp, h = B.pic_para(q['fig'], imgmap[q['fig']])
        Bl.paras.append(pp)
        Bl.h += h + 600
        blank(Bl)
    if q.get('box'):
        bx, bh = bogi_box_hang(q['box_items'])
        Bl.paras.append(bx)
        Bl.h += bh + 1926 + 1100
        blank(Bl)
    if q.get('jogeon'):
        jx, jh = jogeon_hang(q['jogeon_items'], q.get('jogeon_title'), q.get('jogeon_cont'))
        Bl.paras.append(jx)
        Bl.h += jh + 600
        blank(Bl)
    if q.get('tbl_a'):
        tp, th = simple_table(q['tbl_a'], [6200, 5200, 5200, 5200])
        Bl.paras.append(tp)
        Bl.h += th
        blank(Bl)
    if q.get('text2'):
        add_paras(Bl, q['text2'])
        blank(Bl)
    if q.get('tbl_b'):
        tp, th = simple_table(q['tbl_b'], [6200, 5200, 5200, 5200])
        Bl.paras.append(tp)
        Bl.h += th
        blank(Bl)
    if q['layout'] == 'sent':   # 문장형 선지: ①~⑤ 각각 한 문단, 긴 줄은 내어쓰기로 정렬
        for i, c in enumerate(q['choices']):
            x, h = natural_para([('t', B.CIRC[i] + ' ')] + parse_mix(c), pr=PR_H1, hang=H1_W)
            Bl.paras.append(x)
            Bl.h += h
    else:
        cx, ch, w2 = B.choices_xml(q)
        Bl.warns += [f'Q{q["id"]}: {x}' for x in w2]
        Bl.paras += cx
        Bl.h += sum(B.pitch(x) for x in ch)
    labels(Bl, q)
    Bl.h += q.get('h_extra', 0)
    return Bl


S.build_block = mc_block

CREATOR_STD = '[NGD] 전국단위기출해설팀 (네이버카페 https://cafe.naver.com/ngdmath)'


def post_patch(path):
    """header: 문항번호 글꼴 교정 + paraPr 4,5(내어쓰기 계속줄) 연속 id 추가. section: 제작자 문구 유지."""
    z = zipfile.ZipFile(path)
    infos = z.infolist()
    data = {i.filename: z.read(i.filename) for i in infos}
    z.close()
    h = data['Contents/header.xml'].decode('utf-8')
    m = re.search(r'<hh:charPr id="9" .*?</hh:charPr>', h, re.S)
    new = m.group().replace('height="1400"', 'height="1200"', 1)
    new = new.replace('hangul="2" latin="2" hanja="2" japanese="2" other="2" symbol="2" user="2"/><hh:ratio',
                      'hangul="0" latin="0" hanja="0" japanese="0" other="0" symbol="0" user="0"/><hh:ratio', 1)
    new = new.replace('<hh:spacing hangul="-5" latin="-5" hanja="-5" japanese="-5" other="-5" symbol="-5" user="-5"/>',
                      '<hh:spacing hangul="0" latin="0" hanja="0" japanese="0" other="0" symbol="0" user="0"/>', 1)
    h = h.replace(m.group(), new, 1)
    pm = re.search(r'<hh:paraPr id="0" .*?</hh:paraPr>', h, re.S).group()
    assert '<hc:left value="0"' in pm
    ps = ''
    for pid, w in (('4', H1_W), ('5', H2_W)):
        ps += (pm.replace('id="0"', f'id="{pid}"', 1).replace('<hc:left value="0"', f'<hc:left value="{w}"')
               .replace('<hc:intent value="0"', f'<hc:intent value="-{w}"'))
    assert '<hh:paraProperties itemCnt="4">' in h
    h = h.replace('</hh:paraProperties>', ps + '</hh:paraProperties>', 1)
    h = h.replace('<hh:paraProperties itemCnt="4">', '<hh:paraProperties itemCnt="6">', 1)
    data['Contents/header.xml'] = h.encode('utf-8')
    sec = data['Contents/section0.xml'].decode('utf-8')
    assert CREATOR_STD in sec
    # 제작자는 [NGD] 전국단위기출해설팀 고정(2026-11-20 개정, 메모 feedback_ngd_header_standing_rules)
    data['Contents/section0.xml'] = sec.encode('utf-8')
    tmp = path + '.tmp_patch'
    with zipfile.ZipFile(tmp, 'w') as zo:
        for i in infos:
            comp = zipfile.ZIP_STORED if i.filename == 'mimetype' else zipfile.ZIP_DEFLATED
            zo.writestr(i.filename, data[i.filename], compress_type=comp)
    os.replace(tmp, path)


if __name__ == '__main__':
    p, warns, info = S.build()
    post_patch(p)
    print(p)
    for w in warns:
        print('WARN', w)
    for g in info:
        print(g)
