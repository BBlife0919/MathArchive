# -*- coding: utf-8 -*-
"""광명북고 1학년 2026 2학기 기말대비 '노력냥이' 14문항 × 8변형 = 112문항 HWPX 조립기.
골격=양식지 기반(out/_skel_blank_ext.hwpx), 헬퍼=std_build/build. content=gb26_yusa_content.py (정규화본).
블록 순서: 본문 → <조건>박스(jogeon) → 후속문장(text2) → <보기>박스(box) → 선지. 서술형은 intro → 박스 → 소문항 순.
"""
import os, re, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import std_build as S
B = S.B
import importlib
Q = importlib.import_module(os.environ.get('GB_CONTENT', 'gb26_yusa_content')).Q

S.Q = Q
B.Q = Q
B.COL_USABLE = 77000
B.MAX_PER = 2
B.IDS.z = 1000
B.SCHOOL_TITLE = '2026년 2학기 기말'
B.SCHOOL = '광명북 고등학교'
B.COURSE = '공통수학2'
B.UNITS = '집합 ~ 함수'
B.PROD_DATE = os.environ.get('PROD_DATE', '2026년 11월 22일')
B.FILENAME_STEM = os.environ.get('STEM', '[고][2026][1-2-b][경기광명시][광명북고][공수2][집합-함수][유사변형][그림0]')
B.DOC_TITLE = os.environ.get('DOC_TITLE', '2026년 2학기 기말 광명북고등학교 1학년 집합~함수 유사변형')
TAB = B.tab_xml([4000])


def to_items(s):
    if s.startswith('>>'):
        return [('raw', TAB)] + B.parse_mix(s[2:])
    return B.parse_mix(s)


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


def boxes(Bl, q):
    """<조건>박스 → 후속문장 → <보기>박스 순."""
    if q.get('jogeon'):
        jx, jh = B.jogeon_box(q['jogeon_items'])
        Bl.paras.append(jx); Bl.h += jh + 600
        blank(Bl)
    if q.get('text2'):
        add_paras(Bl, q['text2'])
        blank(Bl)
    if q.get('box'):
        bx, bh = B.bogi_box(q['box_items'])
        Bl.paras.append(bx); Bl.h += bh + 1926 + 1100
        blank(Bl)
    if q.get('box_late'):
        bx, bh = B.bogi_box(q['box_late'])
        Bl.paras.append(bx); Bl.h += bh + 1926 + 1100
        blank(Bl)


def mc_block(q, num, imgmap):
    Bl = B.Block()
    if q.get('group_head'):   # 원본 번호별 그룹 제목(15pt 페이퍼로지, charPr 15)
        Bl.paras.append(B.para(B.runs_xml([('t', q['group_head'])], '15'), vertsize=1500))
        Bl.h += B.pitch(1500)
        Bl.paras.append(B.blank())
        Bl.h += B.PITCH_BLANK
    if q.get('label'):   # 문제 위 한 줄: 타지역=출처 / 자작=자작문항(변형방법)
        Bl.paras.append(B.para(B.runs_xml([('t', q['label'])])))
        Bl.h += B.PITCH_BLANK
    en, w = B.endnote_xml(q, num, imgmap)
    Bl.warns += [f'Q{q["id"]}: {x}' for x in w]
    add_paras(Bl, q['text'], f'<hp:run charPrIDRef="1">{en}</hp:run>')
    blank(Bl)
    boxes(Bl, q)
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
    boxes(Bl, q)
    for s in q['subs']:
        ps, h = B.flow_paras(B.parse_mix(s['label']), width=B.LINE_W)
        Bl.paras += ps; Bl.h += h
        blank(Bl)
    labels(Bl, q)
    return Bl


def my_block(q, num, imgmap):
    return essay_block(q, num, imgmap) if q['kind'] == 'essay' else mc_block(q, num, imgmap)


S.build_block = my_block


def fix_creator(path):
    z = zipfile.ZipFile(path)
    infos = z.infolist()
    data = {i.filename: z.read(i.filename) for i in infos}
    z.close()
    xml = data['Contents/section0.xml'].decode('utf-8')
    xml2 = xml.replace(B.CREATOR_NEW, '(2) 제작자 : 이영우').replace(B.CREATOR_OLD, '(2) 제작자 : 이영우')
    if xml2 == xml:
        return False
    data['Contents/section0.xml'] = xml2.encode('utf-8')
    tmp = path + '.tmp_creatorfix'
    with zipfile.ZipFile(tmp, 'w') as zo:
        for i in infos:
            comp = zipfile.ZIP_STORED if i.filename == 'mimetype' else zipfile.ZIP_DEFLATED
            zo.writestr(i.filename, data[i.filename], compress_type=comp)
    os.replace(tmp, path)
    return True


def patch_header(path):
    """15pt 페이퍼로지 굵은 글씨 charPr(id=15) 추가: 글꼴 id=3(Paperlogy)을 7개 fontface에 추가, 기존 id 바로 뒤에 연속 부여."""
    z = zipfile.ZipFile(path)
    infos = z.infolist()
    data = {i.filename: z.read(i.filename) for i in infos}
    z.close()
    h = data['Contents/header.xml'].decode('utf-8')
    if 'face="Paperlogy"' in h:
        return False
    h, n = re.subn(r'<hh:fontface lang="(\w+)" fontCnt="3">(.*?)</hh:fontface>',
                   lambda m: f'<hh:fontface lang="{m.group(1)}" fontCnt="4">{m.group(2)}<hh:font id="3" face="Paperlogy" type="TTF" isEmbedded="0"/></hh:fontface>', h, flags=re.S)
    assert n == 7, n
    m5 = re.search(r'<hh:charPr id="5" .*?</hh:charPr>', h, re.S).group(0)
    new = m5.replace('id="5" height="1700"', 'id="15" height="1500"')
    new = new.replace('<hh:fontRef hangul="0" latin="0" hanja="0" japanese="0" other="0" symbol="0" user="0"/>',
                      '<hh:fontRef hangul="3" latin="3" hanja="3" japanese="3" other="3" symbol="3" user="3"/>')
    assert 'id="15"' in new and 'hangul="3"' in new
    assert '<hh:charProperties itemCnt="15">' in h and 'charPr id="15"' not in h
    h = h.replace('<hh:charProperties itemCnt="15">', '<hh:charProperties itemCnt="16">', 1)
    last = h.rfind('</hh:charPr>', 0, h.find('</hh:charProperties>')) + len('</hh:charPr>')
    h = h[:last] + new + h[last:]
    data['Contents/header.xml'] = h.encode('utf-8')
    tmp = path + '.tmp_hdr'
    with zipfile.ZipFile(tmp, 'w') as zo:
        for i in infos:
            comp = zipfile.ZIP_STORED if i.filename == 'mimetype' else zipfile.ZIP_DEFLATED
            zo.writestr(i.filename, data[i.filename], compress_type=comp)
    os.replace(tmp, path)
    return True


if __name__ == '__main__':
    p, warns, info = S.build()
    print(p, '| creator_fixed:', fix_creator(p), '| header_patched:', patch_header(p))
    for w in warns:
        print('WARN', w)
    print(len(info), 'groups')
