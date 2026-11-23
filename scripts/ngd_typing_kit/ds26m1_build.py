# -*- coding: utf-8 -*-
"""다사고등학교 1학년 2026 1학기 중간 공통수학1 HWPX 조립기. 골격=양식지 기반(out/_skel_blank_ext.hwpx)."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import std_build as S
B = S.B
from ds26m1_content import Q

S.Q = Q
B.Q = Q
B.COL_USABLE = 77000
B.MAX_PER = 2
B.IDS.z = 1000
B.SCHOOL_TITLE = '2026년 1학기 중간'
B.SCHOOL = '다사고등학교'
B.COURSE = '공통수학1'
B.UNITS = '다항식의 연산 ~ 이차함수'
B.PROD_DATE = '2026년 11월 23일'
B.FILENAME_STEM = '[02054][고][2026][1-1-a][대구][다사고][공수1][다항식의연산-이차함수][그림0-0-0-0]'
B.DOC_TITLE = '2026년 1학기 중간 다사고등학교 1학년 다항식의연산~이차함수'
TAB = B.tab_xml([4000])


def fix_maker_ngd(path):
    """제작자 줄을 양식지 원문(NGD 헤더)으로 복원 — 사용자 요청(2026-11-10)."""
    import zipfile, os
    z = zipfile.ZipFile(path)
    infos = z.infolist()
    data = {i.filename: z.read(i.filename) for i in infos}
    z.close()
    xml = data['Contents/section0.xml'].decode('utf-8')
    xml2 = xml.replace('(2) 제작자 : 이영우', '(2) 제작자 : by N.G.D 수학적 실험 (daum cafe)')
    if xml2 == xml:
        return False
    data['Contents/section0.xml'] = xml2.encode('utf-8')
    tmp = path + '.tmp_maker'
    with zipfile.ZipFile(tmp, 'w') as zo:
        for i in infos:
            comp = zipfile.ZIP_STORED if i.filename == 'mimetype' else zipfile.ZIP_DEFLATED
            zo.writestr(i.filename, data[i.filename], compress_type=comp)
    os.replace(tmp, path)
    return True


def fix_numfont(path):
    """양식지 골격에 남은 문항번호 글꼴((한)문화방송 14pt)을 나눔고딕 12pt로 교정(최근양식.pdf·오성고 완료본과 동일)."""
    import zipfile, os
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
    if new == m.group():
        return False
    data['Contents/header.xml'] = h.replace(m.group(), new, 1).encode('utf-8')
    tmp = path + '.tmp_numfont'
    with zipfile.ZipFile(tmp, 'w') as zo:
        for i in infos:
            comp = zipfile.ZIP_STORED if i.filename == 'mimetype' else zipfile.ZIP_DEFLATED
            zo.writestr(i.filename, data[i.filename], compress_type=comp)
    os.replace(tmp, path)
    return True


def to_items(s):
    if s.startswith('>>'):
        return [('raw', TAB)] + B.parse_mix(s[2:])
    return B.parse_mix(s)


def bogi_box_bullets(items, bullet='○ '):
    """B.bogi_box 와 동일하되 ㄱㄴㄷ 대신 ○ 나열(원본 그대로)."""
    xml = B.BOX_SRC
    xml = re.sub(r'<hp:tbl id="\d+" zOrder="\d+"', lambda m: f'<hp:tbl id="{B.IDS.picid()}" zOrder="{B.IDS.zo()}"', xml)
    xml = re.sub(r'<hp:equation id="\d+" zOrder="\d+"', lambda m: f'<hp:equation id="{B.IDS.eqid()}" zOrder="{B.IDS.zo()}"', xml)
    marker_start = '<hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="1"><hp:t>ㄱ. </hp:t>'
    a = xml.index(marker_start)
    m3 = xml.index('<hp:t>ㄷ. </hp:t>')
    b = xml.index('</hp:p>', m3) + len('</hp:p>')
    ps, total_h = [], 0
    for s in items:
        its = [('t', bullet)] + B.parse_mix(s)
        for litems, h in B.flow_items(its, width=27800):
            ps.append(f'<hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
                      f'{B.runs_xml(litems)}{B.lineseg(0, h, 27800)}</hp:p>')
            total_h += B.pitch(h)
    return xml[:a] + ''.join(ps) + xml[b:], total_h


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
    Bl.paras.append(B.para(B.runs_xml([('t', f'[중단원] {q["ch"]}')], '11')))
    Bl.paras.append(B.para(B.runs_xml([('t', f'[난이도] {q["lv"]}')], '11')))
    Bl.h += 2 * B.PITCH_BLANK


def mc_block(q, num, imgmap):
    Bl = B.Block()
    en, w = B.endnote_xml(q, num, imgmap)
    Bl.warns += [f'Q{q["id"]}: {x}' for x in w]
    add_paras(Bl, q['text'], f'<hp:run charPrIDRef="1">{en}</hp:run>')
    blank(Bl)
    if q.get('fig'):
        pp, h = B.pic_para(q['fig'], imgmap[q['fig']])
        Bl.paras.append(pp); Bl.h += h + 600
        blank(Bl)
    if q.get('pbox'):
        bx, bh = S.plain_box(q['pbox'])
        Bl.paras.append(bx); Bl.h += bh + 600
        blank(Bl)
    if q.get('bullets'):
        bx, bh = bogi_box_bullets(q['box_items'])
        Bl.paras.append(bx); Bl.h += bh + 1926 + 1100
        blank(Bl)
    if q.get('jogeon'):
        jx, jh = B.jogeon_box(q['jogeon_items'])
        Bl.paras.append(jx); Bl.h += jh + 600
        blank(Bl)
    if q.get('text2'):
        add_paras(Bl, q['text2'])
        blank(Bl)
    cx, ch, w2 = B.choices_xml(q)
    Bl.warns += [f'Q{q["id"]}: {x}' for x in w2]
    Bl.paras += cx
    Bl.h += sum(B.pitch(x) for x in ch)
    labels(Bl, q)
    return Bl


def essay_block(q, num, imgmap):
    Bl = B.Block()
    Bl.paras.append(B.para(B.runs_xml([('t', f'[서술형 {q["no"]}]')])))
    Bl.h += B.PITCH_BLANK
    en = S.endnote_short_xml(q, num)
    add_paras(Bl, q['intro'], f'<hp:run charPrIDRef="1">{en}</hp:run>')
    blank(Bl)
    if q.get('pbox'):
        bx, bh = S.plain_box(q['pbox'])
        Bl.paras.append(bx); Bl.h += bh + 600
        blank(Bl)
    if q.get('jogeon_items'):
        jx, jh = B.jogeon_box(q['jogeon_items'])
        Bl.paras.append(jx); Bl.h += jh + 600
        blank(Bl)
    if q.get('text2'):
        add_paras(Bl, q['text2'])
        blank(Bl)
    for s in q['subs']:
        ps, h = B.flow_paras(B.parse_mix(s['label']), width=B.LINE_W)
        Bl.paras += ps; Bl.h += h
        blank(Bl)
    labels(Bl, q)
    return Bl


def my_block(q, num, imgmap):
    return essay_block(q, num, imgmap) if q['kind'] == 'essay' else mc_block(q, num, imgmap)


S.build_block = my_block

if __name__ == '__main__':
    p, warns, info = S.build()
    print(p, '| numfont_fixed:', fix_numfont(p), '')
    for w in warns:
        print('WARN', w)
    for g in info:
        print(g)
