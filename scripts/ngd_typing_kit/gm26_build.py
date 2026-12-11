# -*- coding: utf-8 -*-
"""광명고 2026 2학기 정기시험 1차(공통수학2) HWPX 조립기.
골격: 2025년 광명고 1-2-a 완성본(동일 학교·동일 단원범위) clone.
build.py의 저수준 헬퍼(수식/선지/끝노트/단배치)를 그대로 재사용하고,
Q12의 4항목(ㄱㄴㄷㄹ) 보기박스와 Q21 서술형(그림 중간 삽입+2단 정답)만 이 파일에서 커스텀 처리한다.
"""
import os, re, zipfile, datetime
from xml.sax.saxutils import escape

os.environ.setdefault('NGD_SKELETON',
    '/Users/youngwoolee/MathDB/raw/[02054][고][2025][1-2-a][경기광명시][광명고][공수2][평면좌표-도형의이동][02054][그림4-0-4-0].hwpx')

import build as B
from gm26_content import Q

B.Q = Q
B.SCHOOL_TITLE = '2026년 2학기 정기1차'
B.SCHOOL = '광명 고등학교'
B.COURSE = '공통수학2'
B.UNITS = '평면좌표 ~ 도형의 이동'
B.PROD_DATE = '2026년 09월 19일'
B.FILENAME_STEM = '[고][2026][1-2-a][경기광명시][광명고][공수2][평면좌표-도형의이동][그림7]'
B.MAX_PER = 2
B.DOC_TITLE = '2026년 2학기 정기시험1차 광명고등학교 1학년 평면좌표~도형의이동'


# ------------------------------------------------------------------ 4항목 보기박스(ㄱㄴㄷㄹ)
def bogi_box4(items):
    xml = B.BOX_SRC
    xml = re.sub(r'<hp:tbl id="\d+" zOrder="\d+"', lambda m: f'<hp:tbl id="{B.IDS.picid()}" zOrder="{B.IDS.zo()}"', xml)
    xml = re.sub(r'<hp:equation id="\d+" zOrder="\d+"', lambda m: f'<hp:equation id="{B.IDS.eqid()}" zOrder="{B.IDS.zo()}"', xml)
    marker_start = '<hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="1"><hp:t>ㄱ. </hp:t>'
    a = xml.index(marker_start)
    m3 = xml.index('<hp:t>ㄷ. </hp:t>')
    b = xml.index('</hp:p>', m3) + len('</hp:p>')
    labels = ['ㄱ. ', 'ㄴ. ', 'ㄷ. ', 'ㄹ. ']
    ps = []
    total_h = 0
    for lab, s in zip(labels, items):
        its = [('t', lab)] + B.parse_mix(s)
        for litems, h in B.flow_items(its, width=27800):
            ps.append(f'<hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
                      f'{B.runs_xml(litems)}{B.lineseg(0, h, 27800)}</hp:p>')
            total_h += B.pitch(h)
    xml = xml[:a] + ''.join(ps) + xml[b:]
    return xml, total_h


# ------------------------------------------------------------------ 문항 블록(커스텀)
def build_block(q, num, imgmap):
    if q['kind'] == 'essay21':
        return build_essay21(q, num, imgmap)
    if not q.get('box4'):
        return B.build_block(q, num, imgmap)
    # box4 전용 처리: B.build_block 로직 복제 + bogi_box4 사용
    Bl = B.Block()
    en, w = B.endnote_xml(q, num)
    Bl.warns = [f'Q{q["id"]}: {x}' for x in w]
    items = B.parse_mix(q['text'])
    prefix_run = f'<hp:run charPrIDRef="1">{en}</hp:run>'
    body_paras, body_h = B.flow_paras(items, width=B.LINE_W, first_indent=1300, prefix_run=prefix_run)
    Bl.paras += body_paras
    Bl.h += body_h
    Bl.paras.append(B.blank())
    Bl.h += B.PITCH_BLANK
    if q.get('fig'):
        pp, h = B.pic_para(q['fig'], imgmap[q['fig']])
        Bl.paras.append(pp)
        Bl.h += h + 600
        Bl.paras.append(B.blank())
        Bl.h += B.PITCH_BLANK
    bx, bh = bogi_box4(q['box_items'])
    Bl.paras.append(bx)
    Bl.h += bh + 1926 + 1100 + 600  # 4번째 줄만큼 여유 추가
    Bl.paras.append(B.blank())
    Bl.h += B.PITCH_BLANK
    cx, ch, w2 = B.choices_xml(q)
    Bl.warns += [f'Q{q["id"]}: {x}' for x in w2]
    Bl.paras += cx
    Bl.h += sum(B.pitch(x) for x in ch)
    Bl.paras.append(B.para(B.runs_xml([('t', f'[중단원] {q["ch"]}')], '2')))
    Bl.paras.append(B.para(B.runs_xml([('t', f'[난이도] {q["lv"]}')], '2')))
    Bl.h += 2 * B.PITCH_BLANK
    return Bl


# ------------------------------------------------------------------ 서술형 21번(그림이 (1)(2) 앞에 옴)
def endnote21_xml(q, num):
    inst = B.IDS.instid()
    paras = []
    vp = 0
    items = B.parse_mix(q['ans_mix'])
    ans_runs = B.runs_xml(items, '12')
    head = (f'<hp:run charPrIDRef="9"><hp:ctrl><hp:autoNum num="{num}" numType="ENDNOTE"><hp:autoNumFormat type="DIGIT" '
            f'userChar="" prefixChar="" suffixChar="." supscript="0"/></hp:autoNum></hp:ctrl></hp:run>'
            f'<hp:run charPrIDRef="1"><hp:t> [정답] </hp:t></hp:run>{ans_runs}')
    h0 = max(1200, B.item_h(items))
    paras.append(f'<hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">{head}'
                 f'{B.lineseg(vp, h0)}</hp:p>')
    vp += B.pitch(h0)
    for line in q['sol']:
        its = B.parse_mix(line)
        for litems, h in B.flow_items(its, width=B.LINE_W):
            paras.append(f'<hp:p id="0" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
                         f'{B.runs_xml(litems)}{B.lineseg(vp, h)}</hp:p>')
            vp += B.pitch(h)
    xml = (f'<hp:ctrl><hp:endNote number="{num}" suffixChar="46" instId="{inst}"><hp:subList id="" textDirection="HORIZONTAL" '
           f'lineWrap="BREAK" vertAlign="TOP" linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" '
           f'hasTextRef="0" hasNumRef="0">{"".join(paras)}</hp:subList></hp:endNote></hp:ctrl>')
    return xml


def build_essay21(q, num, imgmap):
    Bl = B.Block()
    Bl.paras.append(B.para(B.runs_xml([('t', f'[서술형 {q["no"]}]')])))
    Bl.h += B.PITCH_BLANK
    en = endnote21_xml(q, num)
    items = B.parse_mix(q['intro'])
    prefix_run = f'<hp:run charPrIDRef="1">{en}</hp:run>'
    body_paras, body_h = B.flow_paras(items, width=B.LINE_W, first_indent=1300, prefix_run=prefix_run)
    Bl.paras += body_paras
    Bl.h += body_h
    Bl.paras.append(B.blank())
    Bl.h += B.PITCH_BLANK
    if q.get('fig'):
        pp, h = B.pic_para(q['fig'], imgmap[q['fig']])
        Bl.paras.append(pp)
        Bl.h += h + 600
        Bl.paras.append(B.blank())
        Bl.h += B.PITCH_BLANK
    for key in ('sub1', 'sub2'):
        its = B.parse_mix(q[key])
        ps, h = B.flow_paras(its, width=B.LINE_W)
        Bl.paras += ps
        Bl.h += h
        Bl.paras.append(B.blank())
        Bl.h += B.PITCH_BLANK
    Bl.paras.append(B.para(B.runs_xml([('t', f'[중단원] {q["ch"]}')], '2')))
    Bl.paras.append(B.para(B.runs_xml([('t', f'[난이도] {q["lv"]}')], '2')))
    Bl.h += 2 * B.PITCH_BLANK
    return Bl


# ------------------------------------------------------------------ 패키징(build.py의 build() 재구성)
def build():
    zin = zipfile.ZipFile(B.SRC)
    sec = zin.read('Contents/section0.xml').decode('utf8')
    depth = 0
    end0 = None
    for m in re.finditer(r'<hp:p[ >]|</hp:p>', sec):
        if m.group().startswith('</'):
            depth -= 1
            if depth == 0:
                end0 = m.end()
                break
        else:
            depth += 1
    prefix = sec[:end0]
    for a, b in (('2025년 2학기 중간', B.SCHOOL_TITLE), ('광명 고등학교', B.SCHOOL), ('공통수학2', B.COURSE),
                 ('평면좌표 ~ 도형의 이동', B.UNITS), ('2026년 05월 29일', B.PROD_DATE)):
        assert a in prefix, a
        prefix = prefix.replace(a, b, 1)
    figs = [q['fig'] for q in Q if q.get('fig')]
    imgmap = {f: f'image{3 + i}' for i, f in enumerate(figs)}
    blocks = []
    warns = []
    for n, q in enumerate(Q, start=1):
        blk = build_block(q, n, imgmap)
        blocks.append(blk)
        warns += blk.warns
    body, info = B.layout(blocks)
    tail = B.blank(cb=1)
    section = prefix + ''.join(body) + tail + '</hs:sec>'
    hdr = zin.read('Contents/header.xml').decode('utf8')
    m = re.search(r'<hh:charPr id="1" .*?</hh:charPr>', hdr, re.S)
    new_cp = m.group().replace('id="1"', 'id="14"', 1).replace('<hh:underline type="NONE"', '<hh:underline type="BOTTOM"')
    hdr = hdr.replace('</hh:charProperties>', new_cp + '</hh:charProperties>', 1)
    hdr = hdr.replace('<hh:charProperties itemCnt="14">', '<hh:charProperties itemCnt="15">', 1)
    assert 'itemCnt="15"' in hdr
    hpf = zin.read('Contents/content.hpf').decode('utf8')
    hpf = re.sub(r'<opf:title xml:space="preserve">.*?</opf:title>', f'<opf:title xml:space="preserve">{escape(B.DOC_TITLE)}</opf:title>', hpf)
    hpf = re.sub(r'(name="ModifiedDate" content="text">)[^<]*', r'\g<1>' + datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'), hpf)
    items = ['<opf:item id="header" href="Contents/header.xml" media-type="application/xml"/>',
             '<opf:item id="image1" href="BinData/image1.bmp" media-type="image/bmp" isEmbeded="1"/>',
             '<opf:item id="masterpage0" href="Contents/masterpage0.xml" media-type="application/xml"/>',
             '<opf:item id="image2" href="BinData/image2.bmp" media-type="image/bmp" isEmbeded="1"/>']
    for f in figs:
        iid = imgmap[f]
        items.append(f'<opf:item id="{iid}" href="BinData/{iid}.png" media-type="image/png" isEmbeded="1"/>')
    items += ['<opf:item id="section0" href="Contents/section0.xml" media-type="application/xml"/>',
              '<opf:item id="settings" href="settings.xml" media-type="application/xml"/>']
    hpf = re.sub(r'<opf:manifest>.*?</opf:manifest>', '<opf:manifest>' + ''.join(items) + '</opf:manifest>', hpf, flags=re.S)
    prv = ' 「콘텐츠산업 진흥법 시행령」 제33조에 의한 표시 (1) 제작연월일 : ' + B.PROD_DATE + '\r\n\r\n' + \
          re.sub(r'\$', '', Q[0]['text']) + '\r\n'
    settings = zin.read('settings.xml').decode('utf8').replace('paraIDRef="241"', 'paraIDRef="0"')
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new('RGB', (192, 272), 'white')
    dr = ImageDraw.Draw(im)
    try:
        ft = ImageFont.truetype('/Users/youngwoolee/.fonts/HCRBatang.ttf', 14)
    except Exception:
        ft = ImageFont.load_default()
    for i, t in enumerate([B.SCHOOL_TITLE, B.SCHOOL, B.COURSE, B.UNITS]):
        dr.text((12, 20 + i * 22), t, fill='black', font=ft)
    import io
    buf = io.BytesIO()
    im.save(buf, 'PNG')
    prv_img = buf.getvalue()

    out_path = os.path.join(B.OUTDIR, B.FILENAME_STEM + '.hwpx')
    zo = zipfile.ZipFile(out_path, 'w')

    def put(name, data, stored=False):
        zi = zipfile.ZipInfo(name, date_time=(2026, 9, 28, 12, 0, 0))
        zi.compress_type = zipfile.ZIP_STORED if stored else zipfile.ZIP_DEFLATED
        zi.external_attr = 0o600 << 16
        zo.writestr(zi, data)
    put('mimetype', zin.read('mimetype'), True)
    put('version.xml', zin.read('version.xml'))
    put('Contents/header.xml', hdr.encode('utf8'))
    put('BinData/image1.bmp', zin.read('BinData/image1.bmp'))
    put('Contents/masterpage0.xml', zin.read('Contents/masterpage0.xml'))
    put('BinData/image2.bmp', zin.read('BinData/image2.bmp'))
    for f in figs:
        put(f'BinData/{imgmap[f]}.png', open(os.path.join(B.FIG, f + '.png'), 'rb').read(), True)
    put('Contents/section0.xml', section.encode('utf8'))
    put('Preview/PrvText.txt', prv.encode('utf8'))
    put('settings.xml', settings.encode('utf8'))
    put('Preview/PrvImage.png', prv_img, True)
    put('META-INF/container.rdf', zin.read('META-INF/container.rdf'))
    put('Contents/content.hpf', hpf.encode('utf8'))
    put('META-INF/container.xml', zin.read('META-INF/container.xml'))
    put('META-INF/manifest.xml', zin.read('META-INF/manifest.xml'))
    zo.close()
    return out_path, warns, info


if __name__ == '__main__':
    p, warns, info = build()
    print(p)
    for w in warns:
        print('WARN', w)
    for g in info:
        print(g)
