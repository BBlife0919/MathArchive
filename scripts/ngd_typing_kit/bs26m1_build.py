# -*- coding: utf-8 -*-
"""방산고등학교 1학년 2026 1학기 중간 공통수학1 HWPX 조립기. 골격=양식지 기반(out/_skel_blank_ext.hwpx).
ds26m1_build.py 파생 + (1) 글자 테두리 박스 {{..}} (2) 내어쓰기 문단(보기·조건·해설 참/거짓) (3) 12번 선지표(탭) (4) 우측 단서줄."""
import os, re, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import std_build as S
B = S.B
from bs26m1_content import Q

S.Q = Q
B.Q = Q
B.COL_USABLE = 77000
B.MAX_PER = 2
B.IDS.z = 1000
B.SCHOOL_TITLE = '2026년 1학기 중간'
B.SCHOOL = '방산고등학교'
B.COURSE = '공통수학1'
B.UNITS = '다항식의 연산 ~ 조합'
B.PROD_DATE = '2026년 11월 30일'
B.FILENAME_STEM = '[02054][고][2026][1-1-a][서울송파구][방산고][공수1][다항식의연산-조합][미래엔][그림2-0-2-0]'
B.DOC_TITLE = '2026년 1학기 중간 방산고등학교 1학년 다항식의연산~조합'
TAB = B.tab_xml([4000])

PR_H1 = '4'   # 내어쓰기 계속줄: ㄱ. / ① 폭
PR_H2 = '5'   # 내어쓰기 계속줄: (가) 폭
H1_W, H2_W = 1450, 1950
BOXCP = '15'  # 글자 테두리 charPr

# ---- {{..}} 글자 테두리 마크업: parse_mix / runs_xml 패치 ----
_orig_parse = B.parse_mix
_orig_runs = B.runs_xml
MARK = '​'


def parse_mix(s):
    if isinstance(s, list):
        return s
    out = []
    for part in re.split(r'(\{\{.*?\}\})', s):
        if part.startswith('{{') and part.endswith('}}'):
            out.append(('u', MARK + part[2:-2]))
        elif part:
            out += _orig_parse(part)
    return out


def runs_xml(items, cp='1'):
    out, buf = [], []

    def flush():
        if buf:
            out.append(_orig_runs(list(buf), cp))
            buf.clear()
    for k, v in items:
        if k == 'u' and v.startswith(MARK):
            flush()
            out.append(f'<hp:run charPrIDRef="{BOXCP}">{B.t_xml(" " + v[1:] + " ")}</hp:run>')
        else:
            buf.append((k, v))
    flush()
    return ''.join(out)


B.parse_mix = parse_mix
B.runs_xml = runs_xml


# ---- 내어쓰기 문단 ----
def hang_paras(items, width, pr_cont, indent, label=None):
    """첫 줄 pr 0, 계속 줄 pr_cont(왼쪽 여백=indent)."""
    if isinstance(items, str):
        items = parse_mix(items)
    if label:
        items = [('t', label)] + items
    lines = B.flow_items(items, width=width - indent)
    ps, tot = [], 0
    for i, (li, h) in enumerate(lines):
        ps.append(B.para(runs_xml(li), pr=('0' if i == 0 else pr_cont), vertsize=h))
        tot += B.pitch(h)
    return ps, tot


def endnote_xml2(q, num, imgmap=None):
    inst = B.IDS.instid()
    paras = []
    vp = 0
    head = (f'<hp:run charPrIDRef="9"><hp:ctrl><hp:autoNum num="{num}" numType="ENDNOTE"><hp:autoNumFormat type="DIGIT" '
            f'userChar="" prefixChar="" suffixChar="." supscript="0"/></hp:autoNum></hp:ctrl></hp:run>'
            f'<hp:run charPrIDRef="1"><hp:t> [정답] </hp:t></hp:run><hp:run charPrIDRef="12"><hp:t>{q["ans"]}</hp:t></hp:run>')
    paras.append(f'<hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">{head}'
                 f'{B.lineseg(vp, 1200)}</hp:p>')
    vp += B.pitch(1200)
    for line in q['sol']:
        if isinstance(line, dict):
            pp, ph = B.pic_para(line['fig'], imgmap[line['fig']])
            paras.append(pp)
            vp += B.pitch(ph)
            continue
        if line.startswith('§'):
            items = parse_mix(line[1:])
            lines = B.flow_items(items, width=B.LINE_W - H1_W)
            for i, (li, h) in enumerate(lines):
                paras.append(f'<hp:p id="0" paraPrIDRef="{"0" if i == 0 else PR_H1}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
                             f'{runs_xml(li)}{B.lineseg(vp, h)}</hp:p>')
                vp += B.pitch(h)
            continue
        for li, h in B.flow_items(parse_mix(line), width=B.LINE_W):
            paras.append(f'<hp:p id="0" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
                         f'{runs_xml(li)}{B.lineseg(vp, h)}</hp:p>')
            vp += B.pitch(h)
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
        its = [('t', lab)] + parse_mix(s)
        lines = B.flow_items(its, width=27800 - H1_W)
        for i, (li, h) in enumerate(lines):
            ps.append(f'<hp:p id="2147483648" paraPrIDRef="{"0" if i == 0 else PR_H1}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
                      f'{runs_xml(li)}{B.lineseg(0, h, 27800)}</hp:p>')
            th += B.pitch(h)
    return xml[:a] + ''.join(ps) + xml[b:], th


def rect_box(plines, width=29437):
    """plines: [(litems, h, pr)] — 조건틀(hp:rect) clone, 높이는 줄 피치 합 + 여백."""
    inner = sum(B.pitch(h) for _, h, _ in plines)
    ps = [B.para(runs_xml(li), pr=pr, vertsize=h, horz=width - 1700) for li, h, pr in plines]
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


def jogeon_hang(items):
    W = 29437 - 3400
    pl = []
    for lab, s in zip(B.JOGEON_LABELS, items):
        its = [('t', lab)] + parse_mix(s)
        for i, (li, h) in enumerate(B.flow_items(its, width=W - H2_W)):
            pl.append((li, h, '0' if i == 0 else PR_H2))
    return rect_box(pl)


def plain_flow_box(texts):
    W = 29437 - 3400
    pl = []
    for t in texts:
        for li, h in B.flow_items(parse_mix(t), width=W):
            pl.append((li, h, '0'))
    return rect_box(pl)


# ---- 조립제법틀(양식지 clone) / 표 ----
JORIP_RAW = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jorip_2stage6_manual.xml'), encoding='utf8').read()
BF_MAP = {'18': '3', '4': '4', '54': '19', '55': '20', '56': '21', '57': '22', '58': '23'}   # 양식지 id -> 골격 id
THIN_CP = '16'


def jorip_table(cells):
    """양식지 조립제법틀(2단계·6열, 7행) clone. cells={(row,col): 수식스크립트}. 골격 id로 remap."""
    t = JORIP_RAW
    t = re.sub(r'<hp:tbl id="\d+" zOrder="\d+"', lambda m: f'<hp:tbl id="{B.IDS.picid()}" zOrder="{B.IDS.zo()}"', t, 1)

    def fix(m):
        tc = m.group()
        col, row = map(int, re.search(r'cellAddr colAddr="(\d+)" rowAddr="(\d+)"', tc).groups())
        tc = re.sub(r'borderFillIDRef="(\d+)"', lambda x: f'borderFillIDRef="{BF_MAP[x.group(1)]}"', tc)
        tc = tc.replace('paraPrIDRef="2"', 'paraPrIDRef="1"').replace('charPrIDRef="23"', f'charPrIDRef="{THIN_CP}"')
        if (row, col) in cells:
            tc = tc.replace('<hp:run charPrIDRef="1"/>', f'<hp:run charPrIDRef="1">{B.eq_xml(cells[(row, col)])}</hp:run>', 1)
        return tc
    t = re.sub(r'<hp:tc .*?</hp:tc>', fix, t, flags=re.S)
    h = 8589
    p = (f'<hp:p id="2147483648" paraPrIDRef="1" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
         f'<hp:run charPrIDRef="1">{t}<hp:t/></hp:run>{B.lineseg(0, h)}</hp:p>')
    return p, h + 300


def jorip9():
    cells = {(0, 0): '3', (0, 1): '1', (0, 2): 'a', (0, 3): 'b', (0, 4): 'c', (0, 5): 'd',
             (3, 0): '3', (3, 1): '1', (3, 5): '1',
             (6, 1): '1', (6, 2): '2', (6, 3): '-3', (6, 4): '-8'}
    for c in (2, 3, 4, 5):
        cells[(1, c)] = '□'
    for c in (2, 3, 4):
        cells[(3, c)] = '□'
        cells[(4, c)] = '□'
    return jorip_table(cells)


def table15():
    """테마별 놀이 기구 표(4열 x 2행, 실제 hp:tbl). 셀 구조는 양식지 조립제법틀 tc를 따른다."""
    widths = [6000, 7600, 7600, 7600]
    head = ['테마', '마법의 나라', '환상의 나라', '모험의 나라']
    body = [['놀이', '기구'], ['우주 관람차', '날아라 비행기'], ['회전목마', '범퍼카', '후룸라이드'], ['바이킹', '롤러코스터', '자이로드롬']]
    rows_h = [1900, 5400]

    def tc(col, row, w, h, lines):
        ps = ''.join(f'<hp:p id="2147483648" paraPrIDRef="1" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
                     f'<hp:run charPrIDRef="1"><hp:t>{ln}</hp:t></hp:run>{B.lineseg(0, 1000, w - 1020)}</hp:p>' for ln in lines)
        return (f'<hp:tc name="" header="0" hasMargin="0" protect="0" editable="0" dirty="0" borderFillIDRef="4">'
                f'<hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="CENTER" linkListIDRef="0" '
                f'linkListNextIDRef="0" textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0">{ps}</hp:subList>'
                f'<hp:cellAddr colAddr="{col}" rowAddr="{row}"/><hp:cellSpan colSpan="1" rowSpan="1"/>'
                f'<hp:cellSz width="{w}" height="{h}"/><hp:cellMargin left="510" right="510" top="141" bottom="141"/></hp:tc>')
    trs = ('<hp:tr>' + ''.join(tc(c, 0, widths[c], rows_h[0], [head[c]]) for c in range(4)) + '</hp:tr>'
           '<hp:tr>' + ''.join(tc(c, 1, widths[c], rows_h[1], body[c]) for c in range(4)) + '</hp:tr>')
    W, H = sum(widths), sum(rows_h)
    tbl = (f'<hp:tbl id="{B.IDS.picid()}" zOrder="{B.IDS.zo()}" numberingType="TABLE" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" '
           f'lock="0" dropcapstyle="None" pageBreak="CELL" repeatHeader="1" rowCnt="2" colCnt="4" cellSpacing="0" borderFillIDRef="4" noAdjust="0">'
           f'<hp:sz width="{W}" widthRelTo="ABSOLUTE" height="{H}" heightRelTo="ABSOLUTE" protect="0"/>'
           f'<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" '
           f'horzRelTo="COLUMN" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/>'
           f'<hp:outMargin left="141" right="141" top="141" bottom="141"/><hp:inMargin left="510" right="510" top="141" bottom="141"/>{trs}</hp:tbl>')
    p = (f'<hp:p id="2147483648" paraPrIDRef="1" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
         f'<hp:run charPrIDRef="1">{tbl}<hp:t/></hp:run>{B.lineseg(0, H)}</hp:p>')
    return p, H + 300


# ---- 12번 선지표 ----
def tabs_to(x, target):
    first = B.next4000(x) - x
    tabs, p = [first], B.next4000(x)
    while p < target:
        tabs.append(4000)
        p += 4000
    return tabs


def table_choices(rows):
    ps, hs = [], []
    COL2, COL3 = 16000, 24000

    def line(cells, label):
        items, x = [], 0
        if label:
            items.append(('t', label))
            x = B.LABEL_W
        else:
            pass
        tgt = 4000
        t = tabs_to(x, tgt) if x else [4000]
        items.append(('raw', B.tab_xml(t)))
        x = tgt
        h = 1000
        for ci, c in enumerate(cells):
            it = parse_mix(c)
            items += it
            x += B.item_w(it)
            h = max(h, B.item_h(it))
            if ci < 2:
                tgt = (COL2, COL3)[ci]
                items.append(('raw', B.tab_xml(tabs_to(x, tgt))))
                x = tgt
        return B.para(runs_xml(items), vertsize=1000), h
    p, h = line(['(가)', '(나)', '(다)'], None)
    ps.append(p); hs.append(h)
    for i, r in enumerate(rows):
        p, h = line(list(r), B.CIRC[i] + ' ')
        ps.append(p); hs.append(h)
    return ps, hs


# ---- 문단 보조 ----
def to_items(s):
    if s.startswith('>>'):
        return [('raw', TAB)] + parse_mix(s[2:])
    return parse_mix(s)


def add_paras(Bl, text, first_prefix=None):
    texts = text if isinstance(text, list) else [text]
    for i, t in enumerate(texts):
        items = to_items(t)
        if i == 0 and first_prefix:
            ps, h = B.flow_paras(items, width=B.LINE_W, first_indent=1300, prefix_run=first_prefix)
        else:
            ps, h = B.flow_paras(items, width=B.LINE_W)
        Bl.paras += ps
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
    add_paras(Bl, q['text'], f'<hp:run charPrIDRef="1">{en}</hp:run>')
    if q.get('text_right'):
        its = parse_mix(q['text_right'])
        Bl.paras.append(B.para(runs_xml(its), pr='2', vertsize=B.item_h(its)))
        Bl.h += B.PITCH_BLANK
    blank(Bl)
    if q.get('fig'):
        pp, h = B.pic_para(q['fig'], imgmap[q['fig']])
        Bl.paras.append(pp); Bl.h += h + 600
        blank(Bl)
    if q.get('jorip') or q.get('tbl15'):
        tp, th = (jorip9() if q.get('jorip') else table15())
        Bl.paras.append(tp); Bl.h += th
        blank(Bl)
    if q.get('text2'):
        add_paras(Bl, q['text2'])
        blank(Bl)
    if q.get('pbox'):
        bx, bh = plain_flow_box(q['pbox'])
        Bl.paras.append(bx); Bl.h += bh + 600
        blank(Bl)
    if q.get('box'):
        bx, bh = bogi_box_hang(q['box_items'])
        Bl.paras.append(bx); Bl.h += bh + 1926 + 1100
        blank(Bl)
    if q.get('jogeon'):
        jx, jh = jogeon_hang(q['jogeon_items'])
        Bl.paras.append(jx); Bl.h += jh + 600
        blank(Bl)
    if q['layout'] == 'table12':
        ps, hs = table_choices(q['table'])
        Bl.paras += ps
        Bl.h += sum(B.pitch(x) for x in hs)
    else:
        cx, ch, w2 = B.choices_xml(q)
        Bl.warns += [f'Q{q["id"]}: {x}' for x in w2]
        Bl.paras += cx
        Bl.h += sum(B.pitch(x) for x in ch)
    labels(Bl, q)
    return Bl


S.build_block = mc_block


def post_patch(path):
    """header: charPr 15(글자 테두리) + paraPr 4,5(내어쓰기 계속줄) 연속 id 추가, numfont 교정."""
    z = zipfile.ZipFile(path)
    infos = z.infolist()
    data = {i.filename: z.read(i.filename) for i in infos}
    z.close()
    h = data['Contents/header.xml'].decode('utf-8')
    # 문항번호 글꼴 교정(ds26m1 동일)
    m = re.search(r'<hh:charPr id="9" .*?</hh:charPr>', h, re.S)
    new = m.group().replace('height="1400"', 'height="1200"', 1)
    new = new.replace('hangul="2" latin="2" hanja="2" japanese="2" other="2" symbol="2" user="2"/><hh:ratio',
                      'hangul="0" latin="0" hanja="0" japanese="0" other="0" symbol="0" user="0"/><hh:ratio', 1)
    new = new.replace('<hh:spacing hangul="-5" latin="-5" hanja="-5" japanese="-5" other="-5" symbol="-5" user="-5"/>',
                      '<hh:spacing hangul="0" latin="0" hanja="0" japanese="0" other="0" symbol="0" user="0"/>', 1)
    h = h.replace(m.group(), new, 1)
    # charPr 15
    cm = re.search(r'<hh:charPr id="1" .*?</hh:charPr>', h, re.S).group()
    c15 = cm.replace('id="1"', 'id="15"', 1).replace('borderFillIDRef="3"', 'borderFillIDRef="4"', 1)
    assert '<hh:charProperties itemCnt="15">' in h
    h = h.replace('</hh:charProperties>', c15 + '</hh:charProperties>', 1)
    h = h.replace('<hh:charProperties itemCnt="15">', '<hh:charProperties itemCnt="16">', 1)
    # paraPr 4, 5
    pm = re.search(r'<hh:paraPr id="0" .*?</hh:paraPr>', h, re.S).group()
    assert '<hc:left value="0"' in pm
    ps = ''
    for pid, w in (('4', H1_W), ('5', H2_W)):
        ps += pm.replace('id="0"', f'id="{pid}"', 1).replace('<hc:left value="0"', f'<hc:left value="{w}"', 1)
    assert '<hh:paraProperties itemCnt="4">' in h
    h = h.replace('</hh:paraProperties>', ps + '</hh:paraProperties>', 1)
    h = h.replace('<hh:paraProperties itemCnt="4">', '<hh:paraProperties itemCnt="6">', 1)
    # 조립제법틀용 borderFill 19~23 (양식지 54~58), 얇은 줄 charPr 16
    bfx = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jorip_borderfills_manual.xml'), encoding='utf8').read()
    for old, new in (('54', '19'), ('55', '20'), ('56', '21'), ('57', '22'), ('58', '23')):
        bfx = bfx.replace(f'<hh:borderFill id="{old}"', f'<hh:borderFill id="{new}"', 1)
    assert '<hh:borderFills itemCnt="18">' in h
    h = h.replace('</hh:borderFills>', bfx.replace('\n', '') + '</hh:borderFills>', 1)
    h = h.replace('<hh:borderFills itemCnt="18">', '<hh:borderFills itemCnt="23">', 1)
    c16 = cm.replace('id="1"', 'id="16"', 1).replace('height="1000"', 'height="100"', 1)
    h = h.replace('</hh:charProperties>', c16 + '</hh:charProperties>', 1)
    h = h.replace('<hh:charProperties itemCnt="16">', '<hh:charProperties itemCnt="17">', 1)
    data['Contents/header.xml'] = h.encode('utf-8')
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
