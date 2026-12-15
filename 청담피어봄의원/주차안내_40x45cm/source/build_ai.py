"""청담피어봄 주차안내 → 레이어가 살아 있는 Illustrator(.ai) 파일

  python3 -I build_ai.py LAYOUT.json TEMPLATE_TEXT FONT_DIR OUT.ai TITLE(ASCII)

LAYOUT.json   measure.js 가 뽑은 요소 위치 (CSS px, 96dpi)
TEMPLATE_TEXT Illustrator 30.6 이 저장한 빈 문서의 내부 텍스트 (AIPrivateData 를 푼 것, CMYK 문서)
FONT_DIR      Pretendard-{Medium,SemiBold,Bold,ExtraBold}.otf 가 있는 폴더

Illustrator 의 내부 텍스트 형식(%!PS-Adobe 로 시작하는 아트 트리)으로 쓴다: 레이어는 %AI5_BeginLayer … LB,
그룹은 u … U, 컴파운드 패스는 *u … *U, 색은 CMYK 글로벌 스와치(Xk). 글자는 Pretendard 아웃라인(깬 글자)이고,
한 줄이 한 그룹, 한 글자가 한 컴파운드 패스다. 좌표는 pt, 아트보드 왼쪽 아래가 0,0 (y 위로).
"""
import json, re, sys, uuid
from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen

PT = 0.75                      # CSS px → pt
WEIGHTS = {500: 'Medium', 600: 'SemiBold', 700: 'Bold', 800: 'ExtraBold'}
# CMYK 은 Artifex SWOP 프로파일로 sRGB 에서 변환 (상대 색도)
SWATCH = {(118, 33, 40): ('PIEOBOM Burgundy', (0.31, 1, 0.96, 0.47)),
          (226, 203, 200): ('PIEOBOM Rose Line', (0.10, 0.20, 0.16, 0)),
          (58, 36, 38): ('PIEOBOM Ink', (0.56, 0.76, 0.67, 0.81))}
WHITE = (255, 255, 255)
LAYER_RGB = [(79, 128, 255), (255, 79, 79), (79, 200, 79), (255, 153, 79), (150, 0, 150), (0, 150, 150),
             (153, 153, 255), (255, 79, 255), (128, 128, 128), (200, 160, 0), (255, 0, 0), (0, 150, 0)]


def num(v):
    t = f'{v:.4f}'.rstrip('0').rstrip('.')
    return '0' if t in ('', '-0') else t


def ps_layer(s):
    s = str(s)
    if s.isascii():
        return s.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)')
    return ''.join(f'\\{v:03o}' for v in b'\xfe\xff' + s.encode('utf-16-be'))


def named(name):
    if not name:
        return ['%_/ArtDictionary :', '%_;', '%_']
    uidn = re.sub(r'[^A-Za-z0-9_.\-]', '_', name)
    return ['%_/ArtDictionary :', f'%_/XMLUID : ({uidn}) ; (AI10_ArtUID) ,', '%_;', '%_']


def rgb(css):
    return tuple(int(float(v)) for v in re.findall(r'[\d.]+', css)[:3])


class Doc:
    def __init__(self, W, H):
        self.W, self.H = W, H
        self.used = {}                                    # 쓰인 글로벌 스와치
        self.layers = []
        self._names = {}

    def name(self, n):
        if not n:
            return None
        self._names[n] = self._names.get(n, 0) + 1
        return n if self._names[n] == 1 else f'{n}-{self._names[n]}'

    def fill(self, color, opacity=1.0):
        """칠: 브랜드 색은 글로벌 스와치(100%), 흰색은 일반 CMYK"""
        if color in SWATCH:
            n, c = SWATCH[color]
            self.used[n] = c
            line = f'{" ".join(num(v) for v in c)} ({n}) 0 0 Xk'
        elif color == WHITE:
            line = '0 0 0 0 k'
        else:
            raise ValueError(f'unmapped colour {color}')
        return ['0 O', line, '0 R', '0 0 0 1 K', f'0 {num(opacity)} 0 0 0 Xy', '0 J 0 j 1 w 10 M []0 d', '0 XR']

    def fill_stroke(self, color, width, join=1):
        """같은 색으로 칠 + 획 (화살표의 둥근 모서리)"""
        n, c = SWATCH[color] if color in SWATCH else (None, None)
        if n:
            self.used[n] = c
            f = f'{" ".join(num(v) for v in c)} ({n}) 0 0 Xk'
            s = f'{" ".join(num(v) for v in c)} ({n}) 0 0 XK'
        else:
            f, s = '0 0 0 0 k', '0 0 0 0 K'
        return ['0 O', f, '0 R', s, '0 1 0 0 0 Xy', f'0 J {join} j {num(width)} w 4 M []0 d', '0 XR']

    # y: CSS px(위가 0) → pt(아래가 0)
    def X(self, x):
        return x * PT

    def Y(self, y):
        return self.H - y * PT


def contour_ops(segs):
    """segs: [('m',(x,y)), ('l',(x,y)), ('c',(x1,y1,x2,y2,x3,y3))] 닫힌 윤곽 → (앵커 수, 줄들)"""
    start = segs[0][1]
    out = [f'{num(start[0])} {num(start[1])} m']
    n = 1
    last = start
    for op, p in segs[1:]:
        if op == 'l':
            out.append(f'{num(p[0])} {num(p[1])} L'); last = p[:2]
        else:
            out.append(' '.join(num(v) for v in p) + ' C'); last = p[4:6]
        n += 1
    if abs(last[0] - start[0]) > 1e-4 or abs(last[1] - start[1]) > 1e-4:
        out.append(f'{num(start[0])} {num(start[1])} L')
    else:
        n -= 1                                           # 마지막 앵커가 시작점과 같다
    return n, out


def path_obj(paint, contours, op='f', name=None):
    """윤곽 하나면 일반 패스, 여럿이면 컴파운드 패스"""
    if len(contours) == 1:
        n, ops = contour_ops(contours[0])
        return [f'{n} As'] + paint + ops + [op] + named(name)
    out = ['0 Ae', '*u']
    for i, c in enumerate(contours):
        n, ops = contour_ops(c)
        out += [f'{n} As'] + (paint if i == 0 else []) + ops + [op]
    return out + ['*U'] + named(name)


def rounded_rect(x0, y0, x1, y1, r):
    """pt 좌표 둥근 사각형 (y 위로), 시계 반대 방향"""
    if r <= 0:
        return [('m', (x0, y0)), ('l', (x1, y0)), ('l', (x1, y1)), ('l', (x0, y1))]
    k = 0.5522847498 * r
    return [('m', (x0 + r, y0)), ('l', (x1 - r, y0)), ('c', (x1 - r + k, y0, x1, y0 + r - k, x1, y0 + r)),
            ('l', (x1, y1 - r)), ('c', (x1, y1 - r + k, x1 - r + k, y1, x1 - r, y1)),
            ('l', (x0 + r, y1)), ('c', (x0 + r - k, y1, x0, y1 - r + k, x0, y1 - r)),
            ('l', (x0, y0 + r)), ('c', (x0, y0 + r - k, x0 + r - k, y0, x0 + r, y0))]


class Fonts:
    def __init__(self, folder):
        self.folder = Path(folder)
        self.cache = {}

    def get(self, weight):
        if weight not in self.cache:
            p = self.folder / f'Pretendard-{WEIGHTS[weight]}.otf'
            blob = hb.Blob.from_file_path(str(p))
            face = hb.Face(blob)
            tt = TTFont(str(p))
            self.cache[weight] = (hb.Font(face), tt, tt.getGlyphSet(), face.upem)
        return self.cache[weight]


def text_glyphs(doc, fonts, t):
    """한 줄 글자 → [(contours)] , 오른쪽 끝 x(px) — Chrome 처럼 글자마다 뒤에 자간, 공백에 어간"""
    font, tt, gs, upem = fonts.get(t['weight'])
    buf = hb.Buffer()
    buf.add_str(t['text'])
    buf.guess_segment_properties()
    hb.shape(font, buf, {'kern': True, 'liga': False, 'clig': False})
    order = tt.getGlyphOrder()
    s = t['fontSize'] / upem                              # px per unit
    x = t['left']
    base = t['baseline']
    glyphs = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        gname = order[info.codepoint]
        ch = t['text'][info.cluster]
        pen = RecordingPen()
        gs[gname].draw(pen)
        contours, cur = [], None
        ox, oy = x + pos.x_offset * s, base - pos.y_offset * s
        P = lambda px, py: (doc.X(ox + px * s), doc.Y(oy - py * s))
        for op, args in pen.value:
            if op == 'moveTo':
                cur = [('m', P(*args[0]))]
            elif op == 'lineTo':
                cur.append(('l', P(*args[0])))
            elif op == 'curveTo':
                a, b, c = (P(*q) for q in args)
                cur.append(('c', (*a, *b, *c)))
            elif op == 'qCurveTo':
                raise ValueError('quadratic outline not expected in CFF font')
            elif op in ('closePath', 'endPath'):
                if cur and len(cur) > 1:
                    contours.append(cur)
                cur = None
        if contours:
            glyphs.append((ch, contours))
        x += pos.x_advance * s + t['letterSpacing'] + (t['wordSpacing'] if ch == ' ' else 0)
    return glyphs, x


class Layer:
    def __init__(self, doc, name, locked=False):
        self.doc, self.name, self.locked = doc, name, locked
        self.out, self.kids = [], []
        doc.layer_count = getattr(doc, 'layer_count', 0) + 1
        self.uid = f'Layer_{doc.layer_count}'
        self.rgb = LAYER_RGB[(doc.layer_count - 1) % len(LAYER_RGB)]

    def sub(self, name, locked=False):
        L = Layer(self.doc, name, locked)
        self.kids.append(L)
        return L

    def lines(self):
        lk = self.locked
        uidn = self.uid
        r, g, b = self.rgb
        return (['%AI5_BeginLayer', f'1 1 {int(not lk)} 1 0 0 1 -1 {r} {g} {b} 0 50 0 Lb', f'({ps_layer(self.name)}) Ln', '0 AE',
                 '%_/ArtDictionary :', f'%_/XMLUID : ({uidn}) ; (AI10_ArtUID) ,', '%_;', '%_']
                + (['1 A'] if lk else ['0 A']) + ['0 Xw'] + (['0 A'] if lk else []) + self.out
                + [l for k in self.kids for l in k.lines()] + ['LB', '%AI5_EndLayer--'])


def build(layout, template, fontdir, out_path, title):
    d = json.loads(Path(layout).read_text())
    W, H = d['width'] * PT, d['height'] * PT
    doc = Doc(W, H)
    fonts = Fonts(fontdir)
    report = []

    def text_layer(parent, t, lname, gname):
        L = parent.sub(lname)
        glyphs, right = text_glyphs(doc, fonts, t)
        report.append((t['text'], round(right - t['right'], 2)))
        paint = doc.fill(rgb(t['color']))
        L.out += ['0 Ae', 'u']
        for ch, contours in glyphs:
            L.out += path_obj(paint, contours)
        L.out += ['U'] + named(doc.name(gname))
        return L

    T = {(t['role'], t['index']): t for t in d['texts']}
    is_b = rgb(d['background']) != WHITE

    # 아래 → 위 순서 (파일에 먼저 쓴 레이어가 아래)
    bg = Layer(doc, '배경', locked=True)
    bg.out += path_obj(doc.fill(rgb(d['background'])), [rounded_rect(0, 0, W, H, 0)], name=doc.name('Background'))

    head = Layer(doc, '병원명')
    text_layer(head, T[('en', 0)], 'PIEOBOM CLINIC', 'PIEOBOM_CLINIC')
    text_layer(head, T[('name', 0)], '피어봄의원', 'Clinic_Name')
    text_layer(head, T[('branch', 0)], '청담점', 'Branch')

    ttl = Layer(doc, '주차 안내')
    for r in d['rules']:
        if r['role'] == 'top_rule':
            L = ttl.sub('상단 구분선')
            col = rgb(r['color'])
            op = float(re.findall(r'[\d.]+', r['color'])[3]) if r['color'].startswith('rgba') else 1.0
            L.out += path_obj(doc.fill(col, op), [rounded_rect(doc.X(r['x']), doc.Y(r['y'] + r['h']),
                                                                 doc.X(r['x'] + r['w']), doc.Y(r['y']), 0)], name=doc.name('Top_Rule'))
    for bx in d['boxes']:
        if bx['role'] == 'title_box':
            L = ttl.sub('주차 안내 박스')
            L.out += path_obj(doc.fill(rgb(bx['color'])), [rounded_rect(doc.X(bx['x']), doc.Y(bx['y'] + bx['h']),
                              doc.X(bx['x'] + bx['w']), doc.Y(bx['y']), bx['radius'] * PT)], name=doc.name('Title_Box'))
    text_layer(ttl, T[('title', 0)], '주차 안내 텍스트', 'Parking_Title')

    cost = Layer(doc, '비용')
    for bx in d['boxes']:
        if bx['role'] == 'cost_card':
            L = cost.sub('비용 카드')
            L.out += path_obj(doc.fill(WHITE), [rounded_rect(doc.X(bx['x']), doc.Y(bx['y'] + bx['h']),
                              doc.X(bx['x'] + bx['w']), doc.Y(bx['y']), bx['radius'] * PT)], name=doc.name('Cost_Card'))
    for r in d['rules']:
        if r['role'] == 'divider':
            L = cost.sub('구분선')
            L.out += path_obj(doc.fill(rgb(r['color'])), [rounded_rect(doc.X(r['x']), doc.Y(r['y'] + r['h']),
                              doc.X(r['x'] + r['w']), doc.Y(r['y']), 0)], name=doc.name('Divider'))
    text_layer(cost, T[('label', 0)], '주차 비용', 'Label_Parking_Fee')
    text_layer(cost, T[('value', 0)], '무료', 'Value_Free')
    text_layer(cost, T[('label', 1)], '발렛 비용', 'Label_Valet_Fee')
    text_layer(cost, T[('value', 1)], '5,000원', 'Value_5000')

    arrow = Layer(doc, '화살표')
    a = d['arrow']
    vb = [float(v) for v in a['viewBox'].split()]
    sc = a['w'] / vb[2]                                   # viewBox 단위 → px (가로세로 비율 같음)
    nums = [float(v) for v in re.findall(r'-?[\d.]+', a['d'])]
    # M1.5 17.5 H289 V2 L330 23 L289 44 V28.5 H1.5 Z
    x0, y0, hx, ty, tipx, tipy, by, ry, = nums[0], nums[1], nums[2], nums[3], nums[4], nums[5], nums[7], nums[8]
    pts = [(x0, y0), (hx, y0), (hx, ty), (tipx, tipy), (hx, by), (hx, ry), (x0, ry)]
    P = lambda u, v: (doc.X(a['x'] + u * sc), doc.Y(a['y'] + v * sc))
    pts = [P(*p) for p in pts][::-1]                      # y 뒤집힘 → 방향 맞춤
    arrow.out += path_obj(doc.fill_stroke(rgb(a['fill']) if a['fill'].startswith('rgb') else
                                          tuple(int(a['fill'][i:i + 2], 16) for i in (1, 3, 5)), a['strokeWidth'] * sc * PT),
                          [[('m', pts[0])] + [('l', p) for p in pts[1:]]], op='b', name=doc.name('Arrow'))

    layers = [bg, head, ttl, cost, arrow]

    # ---- 템플릿에 끼워 넣기
    t = [l.decode('latin-1') for l in re.split(rb'\r\n|\r|\n', Path(template).read_bytes())]
    a0 = next(i for i, l in enumerate(t) if l.startswith('%AI5_BeginLayer'))
    b0 = max(i for i, l in enumerate(t) if l.startswith('%AI5_EndLayer'))
    t[a0:b0 + 1] = [l for L in layers for l in L.lines()]
    # 아트보드 (템플릿의 눈금자 원점 기준)
    ro = next(l for l in t if l.endswith('/RulerOrigin ,') and not l.startswith('%_'))
    rx, ry = (float(v) for v in ro.split()[:2])
    e = next(i for i, l in enumerate(t) if l.endswith('(ArtboardArray) ,'))
    s = max(i for i in range(e) if t[i] == '%_/Array :')
    aid = uuid.uuid5(uuid.NAMESPACE_URL, f'pieobom|{title}')
    t[s + 1:e] = ['%_/Dictionary :', '%_0 /Int (DisplayMark) ,', f'%_{num(rx)} {num(ry - H)} /RealPoint', '%_ (RulerOrigin) ,',
                  f'%_{num(W)} 0 /RealPointRelToROrigin', '%_ (PositionPoint2) ,',
                  f'%_0 {num(H)} /RealPointRelToROrigin', '%_ (PositionPoint1) ,',
                  f'%_({aid}) /String (ArtboardUUID) ,', '%_1 /Real (PAR) ,', '%_(400x450mm) /UnicodeString (Name) ,',
                  '%_0 /Bool (IsArtboardDefaultName) ,', '%_0 /Bool (IsArtboardSelected) ,', '%_/FillStyle : 0 1 0 0 0 Xy',
                  '%_0 J 0 j 1 w 10 M []0 d', '%_0 XR', '%_0 0 Xd', '%_/Def ; ', '%_ (EachArtboardColor) ,',
                  '%_0 /Bool (IsArtboardLocked) ,', '%_; ,']
    # 스와치
    pal = next(i for i, l in enumerate(t) if l == '%AI5_BeginPalette')
    pb = next(i for i in range(pal, len(t)) if t[i] == 'PB')
    t[pb:pb] = [x for n, c in doc.used.items() for x in (f'{" ".join(num(v) for v in c)} ({n}) 0 0 Xk', f'({n})', 'Pc')]
    dpc = next(i for i, l in enumerate(t) if l.startswith('%%DocumentProcessColors:'))
    t[dpc] = '%%DocumentProcessColors: Cyan Magenta Yellow Black'
    t[dpc + 1:dpc + 1] = [('%%CMYKProcessColor: ' if i == 0 else '%%+ ') + f'{" ".join(num(v) for v in c)} ({n})'
                          for i, (n, c) in enumerate(doc.used.items())]
    head_map = {'%%Title:': f'%%Title: ({title})', '%AI5_NumLayers:': f'%AI5_NumLayers: {len(layers)}',
                '%AI3_Cropmarks:': f'%AI3_Cropmarks: 0 0 {num(W)} {num(H)}',
                '%%BoundingBox:': f'%%BoundingBox: 0 0 {int(W + 0.999)} {int(H + 0.999)}',
                '%%HiResBoundingBox:': f'%%HiResBoundingBox: 0 0 {num(W)} {num(H)}',
                '%AI3_ColorUsage:': '%AI3_ColorUsage: Color', '%%For:': '%%For: (CanoeDesignTeam) ()',
                '%%CreationDate:': '%%CreationDate: ' + __import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M'),
                '%AI5_OpenViewLayers:': '%AI5_OpenViewLayers: ' + ''.join('3' if L.locked else '7' for L in reversed(layers))}
    end = next(i for i, l in enumerate(t) if l == '%%EndComments')
    for i in range(end):
        for k, v in head_map.items():
            if t[i].startswith(k):
                t[i] = v
    Path(out_path).write_bytes(('\r'.join(t) + '\r').encode('latin-1'))
    return report


if __name__ == '__main__':
    lay, tpl, fdir, out, title = sys.argv[1:6]
    rep = build(lay, tpl, fdir, out, title)
    for txt, delta in rep:
        print(f'{txt}: 오른쪽 끝 차이 {delta}px')
