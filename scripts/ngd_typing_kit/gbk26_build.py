# -*- coding: utf-8 -*-
"""광명북고등학교 2학년 2026 2학기 기말 미적분Ⅰ HWPX 조립기. 골격=양식지 기반(out/_skel_blank_ext.hwpx).
bs26m1_build.py(방산고·실측 폭 보정·배점/단서 규칙 오검 반영본) 파생 + (1) 양식지 그림보기틀(칸마다 그림 1개)
(2) 서술형(조건틀+질문 text2) (3) 선지 열 정렬(4000 경계 보호). 선택형 21 + 서술형 2."""
import os, re, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import std_build as S
B = S.B
from gbk26_content import Q

S.Q = Q
B.Q = Q
B.COL_USABLE = 77000
B.MAX_PER = 2
B.IDS.z = 1000
B.SCHOOL_TITLE = '2026년 2학기 기말'
B.SCHOOL = '광명북고등학교'
B.COURSE = '미적분Ⅰ'
B.UNITS = '도함수의 활용 ~ 정적분의 활용'
B.PROD_DATE = '2026년 12월 4일'
B.FILENAME_STEM = '[02054][고][2026][2-2-b][경기광명시][광명북고][미적1][도함수의활용-정적분의활용][그림3-7-3-7]'
B.DOC_TITLE = '2026년 2학기 기말 광명북고등학교 2학년 미적분Ⅰ 도함수의활용~정적분의활용'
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
    for part in re.split(r'(\{\{[^{}]*\}\})', s):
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


# ---- 자연 줄바꿈 문단(한 문단에 이어 쓰고 한글이 줄을 넘긴다) ----
_orig_eqw = B.eqw


def tw(s):
    """한글 렌더 실측 보정(1.pdf 회귀: 한글 863, 단어 사이 530, 숫자 508, 기호 469 + 3% 여유)."""
    w = 0
    for c in s:
        o = ord(c)
        if 0xAC00 <= o <= 0xD7A3 or 0x3130 <= o <= 0x318F:
            w += 863
        elif c == ' ':
            w += 530
        elif c.isdigit():
            w += 508
        elif 0x2460 <= o <= 0x2473:
            w += 1000
        elif c.isascii() and c.isalpha():
            w += 560
        else:
            w += 469
    return int(w * 1.03)


def eqw(script):
    base = _orig_eqw(script)
    if re.fullmatch(r'[A-Za-z0-9\-\+\.]{1,3}', script):
        return base                  # 단순 수식은 실측과 일치
    return int(base * 0.88)          # 복잡 수식은 과대추정 경향


B.tw = tw
B.eqw = eqw
B.LINE_W = 30100
LIM = 29200          # 단서·배점을 같은 줄에 이어 쓸 수 있는지 판정하는 폭(여유 3%)


def flow_items2(items, width=None, first_indent=0):
    """build.flow_items 와 동일 로직, 단어 사이 공백 폭만 실측값(tw(' '))으로."""
    width = width or B.LINE_W
    sp = tw(' ')
    words, cur, cur_w = [], [], 0
    for k, v in items:
        if k in ('t', 'u'):
            for ch in re.split(r'( )', v):
                if ch == ' ':
                    words.append((cur, cur_w, True)); cur, cur_w = [], 0
                elif ch:
                    cur.append((k, ch)); cur_w += tw(ch.replace(MARK, ''))
        elif k == 'eq':
            cur.append((k, v)); cur_w += eqw(v) + 112
        elif k == 'raw':
            cur.append((k, v)); cur_w += 4000 if '<hp:tab' in v else 0
    words.append((cur, cur_w, False))
    lines, curline, curx, curh, line_no = [], [], 0, 1000, 0
    for w_items, w_w, has_space in words:
        if not w_items:
            continue
        limit = width - (first_indent if line_no == 0 else 0)
        if curx > 0 and curx + w_w > limit:
            lines.append((curline, curh)); curline, curx, curh = [], 0, 1000; line_no += 1
        curline = curline + w_items
        curx += w_w
        for k, v in w_items:
            if k == 'eq':
                curh = max(curh, B.eq_metrics(v)[1])
        if has_space:
            curline.append(('t', ' ')); curx += sp
    if curline:
        lines.append((curline, curh))
    return lines or [([], 1000)]


B.flow_items = flow_items2


def _plen(items):
    n = 0
    for k, v in items:
        if k in ('t', 'u'):
            n += len(v.replace(MARK, ''))
        elif k == 'eq':
            n += 8
        elif k == 'raw':
            n += 8 * max(1, v.count('<hp:tab'))
    return n


def natural_para(items, pr='0', prefix_run='', first_indent=0, width=None, hang=0, horz=None):
    """한 <hp:p> 에 전체를 이어 쓰고, lineseg 는 추정 줄 수만큼(textpos=문자수, 수식=8). 줄바꿈은 한글이 자연스럽게."""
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


def jogeon_hang(items):
    W = 29437 - 3400 - 1500
    ps = [natural_para([('t', lab)] + parse_mix(s), pr=PR_H2, hang=H2_W, width=W, horz=29437 - 1700)
          for lab, s in zip(B.JOGEON_LABELS, items)]
    return rect_box(ps)


def plain_flow_box(texts):
    W = 29437 - 3400 - 1500
    return rect_box([natural_para(parse_mix(t), width=W, horz=29437 - 1700) for t in texts])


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


def add_paras(Bl, text, first_prefix=None, mode=None):
    """문단 리스트를 자연 줄바꿈으로 쓰고, 마지막 문단의 (단서조항+배점)은 양식지 규칙대로 배치한다.
    규칙: 한 줄에 다 들어가면 이어서 / 단서는 들어가고 배점만 넘치면 배점만 우측정렬 /
          단서까지 넘치고 단서+배점이 2줄 이내면 엔터 후 우측정렬 / 2줄을 넘으면 엔터 없이 이어서."""
    texts = text if isinstance(text, list) else [text]
    for i, t in enumerate(texts):
        last = (i == len(texts) - 1)
        fi = 1300 if (i == 0 and first_prefix) else 0
        pre = first_prefix if (i == 0 and first_prefix) else ''
        body, dan, sc = split_tail(t) if last else (t, '', '')
        right = None
        if sc and mode == 'right':
            body = body + (' ' + dan if dan else ''); right = sc               # 실측: 배점만 다음 줄로 넘침
        elif sc and mode == 'enter':
            right = dan + ' ' + sc if dan else sc                              # 실측: 단서가 줄을 걸쳐 넘어감
        elif sc:
            bit = to_items(body)
            lw, _ = _lastw(bit, fi)
            wd = B.item_w(parse_mix(dan)) if dan else 0
            ws = B.item_w(parse_mix(sc))
            sp = tw(' ')
            tail_total = wd + sp + ws
            first_w = B.item_w(parse_mix(dan.split(' ')[0])) if dan else ws
            if lw + sp + wd + (sp if dan else 0) + ws <= LIM:
                body = body + ' ' + (dan + ' ' if dan else '') + sc            # 한 줄에 이어서
            elif not dan or lw + sp + wd <= LIM:
                if dan:
                    body = body + ' ' + dan
                right = sc                                                     # 배점만 넘침 -> 배점만 우측정렬
            elif LIM - lw < first_w + sp:                                      # 단서가 새 줄에서 시작
                if tail_total <= LIM:
                    body = body + ' ' + dan + ' ' + sc                         # 새 줄 한 줄이면 그대로 이어서
                elif tail_total <= 2 * LIM:
                    right = dan + ' ' + sc
                else:
                    body = body + ' ' + dan + ' ' + sc
            elif tail_total <= 2 * LIM:
                right = dan + ' ' + sc                                         # 단서가 줄을 걸쳐 넘어감 -> 엔터 후 우측정렬
            else:
                body = body + ' ' + dan + ' ' + sc                             # 2줄 초과면 엔터 없이 이어서
        x, h = natural_para(to_items(body), prefix_run=pre, first_indent=fi)
        Bl.paras.append(x); Bl.h += h
        if right:
            its = parse_mix(right)
            x, h = natural_para(its, pr='2')
            Bl.paras.append(x); Bl.h += h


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
    add_paras(Bl, q['text'], f'<hp:run charPrIDRef="1">{en}</hp:run>', q.get('tail'))
    blank(Bl)
    if q.get('figbox'):
        fx, fh = figbogi(q['figbox'], imgmap)
        Bl.paras.append(fx); Bl.h += fh + 1100
        blank(Bl)
    if q.get('fig'):
        pp, h = B.pic_para(q['fig'], imgmap[q['fig']])
        Bl.paras.append(pp); Bl.h += h + 600
        blank(Bl)
    if q.get('jorip') or q.get('tbl15'):
        tp, th = (jorip9() if q.get('jorip') else table15())
        Bl.paras.append(tp); Bl.h += th
        blank(Bl)
    if q.get('text2') and not q.get('box_first'):
        add_paras(Bl, q['text2'], None, q.get('tail'))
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
    if q.get('text2') and q.get('box_first'):
        add_paras(Bl, q['text2'], None, q.get('tail'))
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
        if q['layout'] == '1x5':          # 한 줄 폭을 넘는 문장형 선지는 한글이 자동으로 줄바꿈 -> 블록 높이에 반영
            for c in q['choices']:
                Bl.h += int((B.LABEL_W + B.item_w(parse_mix(c))) // B.LINE_W) * B.pitch(1000)
    labels(Bl, q)
    return Bl




# ---- 양식지 그림보기틀(7x7 표): ㄱㄴㄷ / ㄹㅁㅂ 칸마다 그림 1개 ----
import json
FIGBOX_RAW = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figbogi_box_manual.xml'), encoding='utf8').read()
FB_BF = {'11': '13', '12': '11', '13': '12', '14': '14', '15': '16', '16': '18', '17': '17', '19': '15'}  # 양식지 id -> 골격 id(정의 동일 확인)
FB_PP = {'1': '0', '2': '1', '4': '0', '12': '1'}
FB_CP = {'0': '0', '1': '1', '6': '13', '7': '13'}
FB_CELLS = [(1, 3), (2, 3), (5, 3), (1, 5), (2, 5), (5, 5)]          # 그림 칸 (col,row)
FB_LABEL = {(1, 2): 0, (2, 2): 1, (5, 2): 2, (1, 4): 3, (2, 4): 4, (5, 4): 5}
FB_KO = ['ㄱ', 'ㄴ', 'ㄷ', 'ㄹ', 'ㅁ', 'ㅂ']


def figbogi(spec, imgmap):
    """spec={'figs':[이름...]} 최대 6개. 칸 순서 ㄱ,ㄴ,ㄷ,ㄹ,ㅁ,ㅂ. 표 높이는 그림 높이로 직접 계산."""
    figs = spec['figs']
    infos = [json.load(open(os.path.join(B.FIG, f + '.json'))) for f in figs]
    t = FIGBOX_RAW
    t = re.sub(r'<hp:tbl id="\d+" zOrder="\d+"', lambda m: f'<hp:tbl id="{B.IDS.picid()}" zOrder="{B.IDS.zo()}"', t, 1)
    t = re.sub(r'<hp:equation id="\d+" zOrder="\d+"', lambda m: f'<hp:equation id="{B.IDS.eqid()}" zOrder="{B.IDS.zo()}"', t)
    h3 = max([i['h_hwp'] for i in infos[:3]] or [1000]) + 480
    h5 = (max([i['h_hwp'] for i in infos[3:]]) + 480) if len(infos) > 3 else 600
    R = {0: 963, 1: 963, 2: 1280, 3: h3, 4: 1103 if len(infos) > 3 else 400, 5: h5, 6: 580}
    total = sum(R.values())

    def fix(m):
        tc = m.group()
        col, row = map(int, re.search(r'cellAddr colAddr="(\d+)" rowAddr="(\d+)"', tc).groups())
        rs = int(re.search(r'rowSpan="(\d+)"', tc).group(1))
        tc = re.sub(r'borderFillIDRef="(\d+)"', lambda x: f'borderFillIDRef="{FB_BF[x.group(1)]}"', tc)
        tc = re.sub(r'paraPrIDRef="(\d+)"', lambda x: f'paraPrIDRef="{FB_PP[x.group(1)]}"', tc)
        tc = re.sub(r'charPrIDRef="(\d+)"', lambda x: f'charPrIDRef="{FB_CP[x.group(1)]}"', tc)
        hh = sum(R[r] for r in range(row, row + rs))
        tc = re.sub(r'(<hp:cellSz width="\d+" height=")\d+(")', lambda x: f'{x.group(1)}{hh}{x.group(2)}', tc)
        if (col, row) in FB_LABEL:
            k = FB_LABEL[(col, row)]
            lab = FB_KO[k] + '.' if (k < len(figs) or k < 3) else ''
            lab = lab if k < len(figs) else ''
            tc = re.sub(r'<hp:t>[ㄱ-ㅎ]\.</hp:t>', f'<hp:t>{lab}</hp:t>' if lab else '<hp:t/>', tc)
        if (col, row) in FB_CELLS:
            k = FB_CELLS.index((col, row))
            if k < len(figs):
                px, ph = B.pic_xml(figs[k], imgmap[figs[k]])
                tc = tc.replace('<hp:run charPrIDRef="1"/>', f'<hp:run charPrIDRef="1">{px}<hp:t/></hp:run>', 1)
                tc = re.sub(r'<hp:linesegarray>.*?</hp:linesegarray>', B.lineseg(0, ph, 9084), tc, 1, flags=re.S)
        return tc
    t = re.sub(r'<hp:tc .*?</hp:tc>', fix, t, flags=re.S)
    t = re.sub(r'(<hp:tbl [^>]*borderFillIDRef=")(\d+)(")', lambda x: f'{x.group(1)}{FB_BF[x.group(2)]}{x.group(3)}', t, 1)
    t = re.sub(r'(<hp:sz width="29524" widthRelTo="ABSOLUTE" height=")\d+(")', lambda x: f'{x.group(1)}{total}{x.group(2)}', t, 1)
    p = (f'<hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
         f'<hp:run charPrIDRef="1">{t}<hp:t/></hp:run>{B.lineseg(0, total)}</hp:p>')
    return p, total


# ---- 선지 열 정렬: 4000 배수 경계 보호(추정 폭 오차로 탭 개수가 한 칸 어긋나는 것 방지) ----
_orig_choices = B.choices_xml


def _guard(x):
    r = x % 4000
    if r > 3100:
        need = (4000 - r) + 900
    elif r < 900:
        need = 900 - r
    else:
        return x, 0
    sp = tw(' ')
    n = int(need // sp) + 1
    return x + n * sp, n


def choices_aligned(q):
    lay = q['layout']
    if lay not in ('3+2', '2+2+1'):
        return _orig_choices(q)
    rows = B.choice_rows(q)
    col2 = None
    if lay == '2+2+1':
        mx = max(B.LABEL_W + B.item_w(parse_mix(q['choices'][r[0]])) for r in rows if len(r) > 1)
        col2 = max(16000, ((int(mx + 2000) // 4000) + 1) * 4000)
    xmls, heights, warns = [], [], []
    for row in rows:
        items_all, pos, rh = [], 0, 1000
        for ci, idx in enumerate(row):
            it = parse_mix(q['choices'][idx])
            w = B.LABEL_W + B.item_w(it)
            items_all.append(('t', B.CIRC[idx] + ' '))
            items_all.extend(it)
            rh = max(rh, B.item_h(it))
            x = pos + w
            if ci < len(row) - 1:
                if lay == '3+2':
                    target = (int(pos) // 12000 + 1) * 12000
                    while x >= target - 300:
                        target += 12000
                else:
                    target = col2 if ci == 0 else col2 + 12000
                    while x >= target - 300:
                        target += 4000
                x, npad = _guard(x)
                if npad:
                    items_all.append(('t', ' ' * npad))
                first = B.next4000(x) - x
                tabs, p = [first], B.next4000(x)
                while p < target:
                    tabs.append(4000)
                    p += 4000
                items_all.append(('raw', B.tab_xml(tabs)))
                pos = target
            else:
                pos = x
        if pos > B.COL_W - 200:
            warns.append(f'선지 줄 폭 초과 {int(pos)} (layout {lay})')
        heights.append(rh)
        xmls.append(B.para(runs_xml(items_all), vertsize=1000))
    return xmls, heights, warns


B.choices_xml = choices_aligned


# ---- 서술형(논술형) ----
def _head_runs(num, ans_runs):
    return (f'<hp:run charPrIDRef="9"><hp:ctrl><hp:autoNum num="{num}" numType="ENDNOTE"><hp:autoNumFormat type="DIGIT" '
            f'userChar="" prefixChar="" suffixChar="." supscript="0"/></hp:autoNum></hp:ctrl></hp:run>'
            f'<hp:run charPrIDRef="1"><hp:t> [정답] </hp:t></hp:run>{ans_runs}')


def _wrap_endnote(num, paras):
    inst = B.IDS.instid()
    return (f'<hp:ctrl><hp:endNote number="{num}" suffixChar="46" instId="{inst}"><hp:subList id="" textDirection="HORIZONTAL" '
            f'lineWrap="BREAK" vertAlign="TOP" linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" '
            f'hasTextRef="0" hasNumRef="0">{"".join(paras)}</hp:subList></hp:endNote></hp:ctrl>')


def _sol_paras(lines, imgmap):
    paras = []
    for line in lines:
        if isinstance(line, dict):
            pp, ph = B.pic_para(line['fig'], imgmap[line['fig']])
            paras.append(pp)
            continue
        if line.startswith('§'):
            x, _ = natural_para(parse_mix(line[1:]), pr=PR_H1, hang=H1_W)
        else:
            x, _ = natural_para(parse_mix(line))
        paras.append(x.replace('id="2147483648"', 'id="0"', 1))
    return paras


def endnote_essay(q, num, imgmap):
    items = parse_mix(q['ans_lines'][0])
    ans_runs = runs_xml(items, '12')
    h0 = max(1200, B.item_h(items))
    paras = [f'<hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">{_head_runs(num, ans_runs)}'
             f'{B.lineseg(0, h0)}</hp:p>']
    paras += _sol_paras(q['sol'], imgmap)
    return _wrap_endnote(num, paras)


def essay_block(q, num, imgmap):
    Bl = B.Block()
    Bl.paras.append(B.para(runs_xml([('t', f'[서술형 {q["no"]}]')])))
    Bl.h += B.PITCH_BLANK
    en = endnote_essay(q, num, imgmap)
    add_paras(Bl, q['intro'], f'<hp:run charPrIDRef="1">{en}</hp:run>', q.get('tail'))
    blank(Bl)
    if q.get('box_items'):
        bx, bh = plain_flow_box(q['box_items'])
        Bl.paras.append(bx); Bl.h += bh + 600
        blank(Bl)
    if q.get('notice_items'):
        nx, nh = plain_flow_box(q['notice_items'])
        Bl.paras.append(nx); Bl.h += nh + 600
        blank(Bl)
    if q.get('jogeon_items'):
        jx, jh = jogeon_hang(q['jogeon_items'])
        Bl.paras.append(jx); Bl.h += jh + 600
        blank(Bl)
    if q.get('text2'):
        add_paras(Bl, q['text2'], None, q.get('tail'))
        blank(Bl)
    labels(Bl, q)
    return Bl


def my_block(q, num, imgmap):
    return essay_block(q, num, imgmap) if q['kind'] == 'essay' else mc_block(q, num, imgmap)


S.build_block = my_block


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
        ps += (pm.replace('id="0"', f'id="{pid}"', 1).replace('<hc:left value="0"', f'<hc:left value="{w}"')
               .replace('<hc:intent value="0"', f'<hc:intent value="-{w}"'))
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
