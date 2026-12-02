# -*- coding: utf-8 -*-
"""구성고등학교 1학년 2025 2학기 기말 공통수학2 HWPX 조립기. 골격=양식지 기반(out/_skel_blank_ext.hwpx).
bs26m1_build(선택형·조건틀·내어쓰기·{{}} 글자테두리 패치)를 그대로 가져다 쓰고,
(1) 서술형 블록([서술형 N] + 해설 그림/내어쓰기) (2) 보기틀 p·q 2열(탭) 만 추가한다."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import std_build as S
B = S.B
import bs26m1_build as BS            # 패치(parse_mix/runs_xml/tw/endnote_xml/…) 적용을 위해 import
from gs25b_content import Q

S.Q = Q
B.Q = Q
B.COL_USABLE = 77000
B.MAX_PER = 2
B.IDS.z = 1000
B.SCHOOL_TITLE = '2025년 2학기 기말'
B.SCHOOL = '구성고등학교'
B.COURSE = '공통수학2'
B.UNITS = '명제 ~ 무리식과 무리함수'
B.PROD_DATE = '2026년 11월 30일'
B.FILENAME_STEM = '[02054][고][2025][1-2-b][경기용인시][구성고][공수2][명제-무리함수][그림3-6-3-6]'
B.DOC_TITLE = '2025년 2학기 기말 구성고등학교 1학년 명제~무리함수'

QCOL = 12000        # 보기틀 q열 시작 위치(4000 격자)


# ---------------------------------------------------------------- 보기틀: "p: …" / "q: …" 2열(탭)
def bogi_box_cols(items):
    """BS.bogi_box_hang 과 동일하되 각 항목을 'p부분|||q부분' 으로 받아 탭으로 두 열에 정렬한다."""
    xml = B.BOX_SRC
    xml = re.sub(r'<hp:tbl id="\d+" zOrder="\d+"', lambda m: f'<hp:tbl id="{B.IDS.picid()}" zOrder="{B.IDS.zo()}"', xml)
    xml = re.sub(r'<hp:equation id="\d+" zOrder="\d+"', lambda m: f'<hp:equation id="{B.IDS.eqid()}" zOrder="{B.IDS.zo()}"', xml)
    ms = '<hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="1"><hp:t>ㄱ. </hp:t>'
    a = xml.index(ms)
    m3 = xml.index('<hp:t>ㄷ. </hp:t>')
    b = xml.index('</hp:p>', m3) + len('</hp:p>')
    ps, th = [], 0
    for lab, s in zip(['ㄱ. ', 'ㄴ. ', 'ㄷ. ', 'ㄹ. '], items):
        parts = s.split('|||')
        left = [('t', lab)] + BS.parse_mix(parts[0])
        if len(parts) > 1:
            x = B.item_w(left)
            tabs = BS.tabs_to(x, QCOL) if x < QCOL - 300 else [4000]
            its = left + [('raw', B.tab_xml(tabs))] + BS.parse_mix(parts[1])
        else:
            its = left
        x, h = BS.natural_para(its, pr=BS.PR_H1, hang=BS.H1_W, width=26600, horz=27800)
        ps.append(x)
        th += h
    return xml[:a] + ''.join(ps) + xml[b:], th


BS.bogi_box_hang = bogi_box_cols


# ---------------------------------------------------------------- 서술형
def endnote_essay(q, num, imgmap):
    inst = B.IDS.instid()
    paras = []
    items = BS.parse_mix(q['ans_lines'][0])
    h0 = max(1200, B.item_h(items))
    head = (f'<hp:run charPrIDRef="9"><hp:ctrl><hp:autoNum num="{num}" numType="ENDNOTE"><hp:autoNumFormat type="DIGIT" '
            f'userChar="" prefixChar="" suffixChar="." supscript="0"/></hp:autoNum></hp:ctrl></hp:run>'
            f'<hp:run charPrIDRef="1"><hp:t> [정답] </hp:t></hp:run>{B.runs_xml(items, "12")}')
    paras.append(f'<hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">{head}'
                 f'{B.lineseg(0, h0)}</hp:p>')
    for line in q['sol_all']:
        if isinstance(line, dict):
            pp, ph = B.pic_para(line['fig'], imgmap[line['fig']])
            paras.append(pp)
            continue
        if line.startswith('§'):
            x, _ = BS.natural_para(BS.parse_mix(line[1:]), pr=BS.PR_H1, hang=BS.H1_W)
        else:
            x, _ = BS.natural_para(BS.parse_mix(line))
        paras.append(x.replace('id="2147483648"', 'id="0"', 1))
    return (f'<hp:ctrl><hp:endNote number="{num}" suffixChar="46" instId="{inst}"><hp:subList id="" textDirection="HORIZONTAL" '
            f'lineWrap="BREAK" vertAlign="TOP" linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" '
            f'hasTextRef="0" hasNumRef="0">{"".join(paras)}</hp:subList></hp:endNote></hp:ctrl>')


def essay_block(q, num, imgmap):
    Bl = B.Block()
    Bl.paras.append(B.para(B.runs_xml([('t', f'[서술형 {q["no"]}]')])))
    Bl.h += B.PITCH_BLANK
    en = endnote_essay(q, num, imgmap)
    BS.add_paras(Bl, q['intro'], f'<hp:run charPrIDRef="1">{en}</hp:run>')
    BS.blank(Bl)
    BS.labels(Bl, q)
    return Bl


def my_block(q, num, imgmap):
    return essay_block(q, num, imgmap) if q['kind'] == 'essay' else BS.mc_block(q, num, imgmap)


S.build_block = my_block

def fix_maker(path):
    """제작자 줄을 '이영우'로 치환(스킬 2026-10-21 최종 규칙: 집단명이 아니라 실제 작업자 개인명)."""
    import zipfile
    z = zipfile.ZipFile(path)
    infos = z.infolist()
    data = {i.filename: z.read(i.filename) for i in infos}
    z.close()
    xml = data['Contents/section0.xml'].decode('utf-8')
    old = '(2) 제작자 : [NGD] 전국단위기출해설팀 (네이버카페 https://cafe.naver.com/ngdmath)'
    assert old in xml
    data['Contents/section0.xml'] = xml.encode('utf-8')   # 2026-11-20 개정: 제작자는 [NGD] 고정(치환 안 함)
    tmp = path + '.tmp_maker'
    with zipfile.ZipFile(tmp, 'w') as zo:
        for i in infos:
            comp = zipfile.ZIP_STORED if i.filename == 'mimetype' else zipfile.ZIP_DEFLATED
            zo.writestr(i.filename, data[i.filename], compress_type=comp)
    os.replace(tmp, path)


if __name__ == '__main__':
    p, warns, info = S.build()
    BS.post_patch(p)
    fix_maker(p)
    print(p)
    for w in warns:
        print('WARN', w)
    for g in info:
        print(g)
