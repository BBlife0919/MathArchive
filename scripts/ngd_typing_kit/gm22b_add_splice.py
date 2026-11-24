# -*- coding: utf-8 -*-
"""기존 HWPX 뒤에 조각(22·27·28번 유사 24문항)의 본문 문단을 이어붙이고, [중단원]/[난이도] 라벨 문단을 전부 삭제한다.
사용: python3 gm22b_add_splice.py <기존.hwpx> <조각.hwpx> <출력.hwpx>
다른 부분(zip 내 나머지 파일)은 바이트 동일하게 유지하고 section0.xml 만 바꾼다."""
import sys, re, zipfile


def top_paras(sec):
    """section 직속 hp:p 의 (start,end) 목록."""
    out, depth, st = [], 0, None
    for m in re.finditer(r'<hp:p[ >]|</hp:p>', sec):
        if m.group().startswith('</'):
            depth -= 1
            if depth == 0:
                out.append((st, m.end()))
        else:
            if depth == 0:
                st = m.start()
            depth += 1
    return out


def strip_labels(sec):
    n = 0
    spans = top_paras(sec)
    pat = re.compile(r'^<hp:p [^>]*><hp:run charPrIDRef="\d+"><hp:t>\[(중단원|난이도)\][^<]*</hp:t></hp:run>')
    keep, last = [], 0
    for a, b in spans:
        p = sec[a:b]
        if pat.match(p) and p.count('<hp:t>') == 1:
            keep.append(sec[last:a]); last = b; n += 1
    keep.append(sec[last:])
    return ''.join(keep), n


def main(old, piece, out):
    zo_ = zipfile.ZipFile(old)
    infos = zo_.infolist()
    data = {i.filename: zo_.read(i.filename) for i in infos}
    old_sec = data['Contents/section0.xml'].decode('utf8')
    new_sec = zipfile.ZipFile(piece).read('Contents/section0.xml').decode('utf8')
    ns = top_paras(new_sec)
    add = new_sec[ns[1][0]:ns[-1][1]]            # 헤더 문단(0번) 제외, 블록들 + 말미 columnBreak 문단 포함
    assert old_sec.rstrip().endswith('</hs:sec>')
    body = old_sec[:old_sec.rindex('</hs:sec>')] + add + '</hs:sec>'
    body, n = strip_labels(body)
    data['Contents/section0.xml'] = body.encode('utf8')
    with zipfile.ZipFile(out, 'w') as zw:
        for i in infos:
            zw.writestr(i, data[i.filename], compress_type=i.compress_type)
    print('labels removed:', n, '| added top-level paras:', len(ns) - 1)


if __name__ == '__main__':
    main(*sys.argv[1:4])
