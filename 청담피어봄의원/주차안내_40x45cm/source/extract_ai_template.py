# Illustrator .ai(PDF 호환) 파일에서 AIPrivateData 텍스트를 꺼낸다 (데이터 파싱만). 사용: python3 -I extract_ai_template.py IN.ai OUT.txt
import re, sys, zlib, zstandard
src, dst = sys.argv[1], sys.argv[2]
b = open(src, 'rb').read()
refs = sorted({(int(n), int(o)) for n, o in re.findall(rb'/AIPrivateData(\d+) (\d+) 0 R', b)})
offs = {int(m.group(1)): m.end() for m in re.finditer(rb'(?:^|[\r\n])(\d+) 0 obj', b)}
raw = b''
for _, o in refs:
    s0 = offs[o]; he = b.find(b'stream', s0); head = b[s0:he]; s = he + 6
    s += 2 if b[s:s+2] == b'\r\n' else (1 if b[s:s+1] in b'\r\n' else 0)
    m = re.search(rb'/Length (\d+)(\s+\d+\s+R)?', head)
    e = s + int(m.group(1)) if m and not m.group(2) else b.find(b'endstream', s)
    d = b[s:e]; raw += zlib.decompress(d) if b'/FlateDecode' in head else d
if raw.startswith(b'%AI24_ZStandard_Data'):
    raw = zstandard.ZstdDecompressor().decompressobj().decompress(raw[len(b'%AI24_ZStandard_Data'):])
elif raw.startswith(b'%AI12_CompressedData'):
    raw = zlib.decompress(raw[len(b'%AI12_CompressedData'):])
open(dst, 'wb').write(raw)
print(len(refs), 'streams ->', len(raw), 'bytes')
