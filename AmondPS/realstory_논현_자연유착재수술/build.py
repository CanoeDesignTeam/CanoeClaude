# 아몬드성형외과 논현점 REAL STORY — 자연유착 재수술
# 구성: HERO(타이틀+키워드+후사진+로고) → REAL BEFORE SELFIE → TIME LINE → 전후 요약
# 디자인: 영상 기반 (피치 크림 #FDF2E1 + 오렌지 #F3872A, 지마켓산스, 오렌지 바 윈도우 창, 3D 폴더)
import sys, math
OUT = sys.argv[1] if len(sys.argv) > 1 else 'index.html'

OR, OR2, HL, BG, INK = '#F3872A', '#F7A25A', '#EE9548', '#FDF2E1', '#4A3F38'

# 이미지 원본 비율 (가로/세로) — 창 크기를 이 비율에 맞춰 사진이 잘리지 않게
AR = {'hero_after': 424/560, 'pre_face': 683/600, 'pre_eye': 574/258,
      'face': 567/738, 'eye': 864/317, 'ba': 508/737}

# ---------- 로고 (영상 로고 실측: 원·마름모·ㄷ 동일 높이) ----------
def logo_mark(w, uid):
    # viewBox 244x82 : 원(0~80) / 마름모(86~166) / ㄷ(172~244)
    return (f'<svg data-name="로고 심볼" viewBox="0 0 244 82" width="{w}" height="{w*82/244:.1f}" style="display:block;margin:0 auto">'
            f'<defs><mask id="lm{uid}"><rect width="244" height="82" fill="#fff"/>'
            f'<rect x="197" y="29" width="60" height="24" rx="3" fill="#000"/></mask></defs>'
            f'<circle cx="40" cy="41" r="28" fill="none" stroke="#F3862B" stroke-width="24"/>'
            f'<g transform="rotate(45 126 41)"><path fill="#F3862B" fill-rule="evenodd" d="'
            f'M103 10 h46 a8 8 0 0 1 8 8 v46 a8 8 0 0 1 -8 8 h-46 a8 8 0 0 1 -8 -8 v-46 a8 8 0 0 1 8 -8 Z '
            f'M116.5 31.5 h19 v19 h-19 Z"/></g>'
            f'<rect x="172" y="6" width="72" height="70" rx="7" fill="#F3862B" mask="url(#lm{uid})"/></svg>')

_u = [0]
def logo(w=150, text=True, ko=26, en=11, col='#504A48'):
    _u[0] += 1
    t = (f'<div style="margin-top:{w*0.09:.0f}px;font:600 {ko}px/1 Pretendard;color:{col};letter-spacing:-.02em">아몬드성형외과</div>'
         f'<div style="margin-top:{ko*0.32:.0f}px;font:500 {en}px/1 Pretendard;color:{col};letter-spacing:.08em">AMOND PLASTIC SURGERY</div>') if text else ''
    return f'<div style="text-align:center">{logo_mark(w, _u[0])}{t}</div>'

# ---------- 꾸밈 요소 ----------
def star3d(l, t, s, r=0, z=6):
    cx = cy = 50; pts = []
    for i in range(10):
        a = -math.pi/2 + i*math.pi/5; rad = 48 if i % 2 == 0 else 21
        pts.append((cx+rad*math.cos(a), cy+rad*math.sin(a)))
    f = ''.join(f'<polygon points="{cx},{cy} {pts[i][0]:.1f},{pts[i][1]:.1f} {pts[(i+1)%10][0]:.1f},{pts[(i+1)%10][1]:.1f}" fill="url(#{"sl" if i%2==0 else "sd"})"/>' for i in range(10))
    return (f'<svg class="abs" data-name="3D 별" viewBox="0 0 100 100" style="left:{l}px;top:{t}px;width:{s}px;height:{s}px;transform:rotate({r}deg);z-index:{z};filter:drop-shadow(0 8px 10px rgba(200,110,40,.35))">'
            '<defs><linearGradient id="sl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE3C4"/><stop offset="1" stop-color="#F5A35B"/></linearGradient>'
            '<linearGradient id="sd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F39A4C"/><stop offset="1" stop-color="#D8681C"/></linearGradient></defs>' + f + '</svg>')

def spark(l, t, s, c='#fff', z=6):
    return (f'<svg class="abs" data-name="반짝이" viewBox="0 0 40 40" style="left:{l}px;top:{t}px;width:{s}px;height:{s}px;z-index:{z};filter:drop-shadow(0 2px 4px rgba(230,130,50,.4))">'
            f'<path d="M20 0 C21.5 13 27 18.5 40 20 C27 21.5 21.5 27 20 40 C18.5 27 13 21.5 0 20 C13 18.5 18.5 13 20 0Z" fill="{c}"/></svg>')

def folder(img, l, t, w, op=1, r=0, z=1, blur=0):
    f = f';filter:blur({blur}px)' if blur else ''
    return f'<img class="abs" src="img/{img}.png" style="left:{l}px;top:{t}px;width:{w}px;opacity:{op};transform:rotate({r}deg);z-index:{z}{f}">'

BAR = 26
def win(img, l, t, w, ar, tab='', z=3, extra='', bar=BAR):
    h = round(w/ar) + bar
    big = bar > BAR
    tb = f'<span class="win__tab{" win__tab--lg" if big else ""}">{tab}</span>' if tab else ''
    return (f'<div class="win{" win--lg" if big else ""}" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;z-index:{z};{extra}">'
            f'<div class="win__bar" style="height:{bar}px">{tb}<b class="win__x"></b></div><i style="height:calc(100% - {bar}px);background-image:url(img/{img}.jpg)"></i></div>'), h

def box(kind, items, l, t, w, z=4):
    lis = ''.join(f'<li>{x}</li>' for x in items)
    return f'<div class="box" style="left:{l}px;top:{t}px;width:{w}px;z-index:{z}"><span class="box__tab">{kind}</span><ul>{lis}</ul></div>'

CSS = f'''
@font-face{{font-family:'Gmarket';font-weight:700;src:url(https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_2001@1.1/GmarketSansBold.woff) format('woff')}}
@font-face{{font-family:'Gmarket';font-weight:500;src:url(https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_2001@1.1/GmarketSansMedium.woff) format('woff')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:860px;font-family:Pretendard,sans-serif;color:#222;word-break:keep-all;-webkit-font-smoothing:antialiased;background:{BG}}}
section{{position:relative;overflow:hidden;background:
 linear-gradient(rgba(255,255,255,.75) 2px,transparent 2px) 0 0/215px 215px,
 linear-gradient(90deg,rgba(255,255,255,.75) 2px,transparent 2px) 0 0/215px 215px,{BG}}}
.abs{{position:absolute}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.win{{position:absolute;background:#fff;border-radius:7px;overflow:hidden;box-shadow:0 12px 24px rgba(214,120,40,.22),0 0 0 1.5px rgba(255,255,255,.9)}}
.win__bar{{position:relative;height:{BAR}px;background:linear-gradient(#FBC089,{OR2} 45%,{OR})}}
.win__x{{position:absolute;right:7px;top:5px;width:17px;height:17px;border:1.5px solid rgba(255,255,255,.95);border-radius:3px;background:rgba(255,255,255,.18)}}
.win__x::before,.win__x::after{{content:"";position:absolute;left:3px;top:6.5px;width:8px;height:1.6px;background:#fff;transform:rotate(45deg)}}
.win__x::after{{transform:rotate(-45deg)}}
.win__tab{{position:absolute;left:50%;top:3px;transform:translateX(-50%);background:{OR};color:#fff;border:1.5px solid #fff;border-radius:999px;font:500 14px/1 'Gmarket';padding:4px 16px 3px;letter-spacing:.02em;white-space:nowrap}}
.win i{{display:block;width:100%;background-size:100% 100%}}
.win__tab--lg{{top:50%;transform:translate(-50%,-44%);background:none;border:0;padding:0;font:700 30px/1 'Gmarket';letter-spacing:.06em;text-shadow:0 1px 3px rgba(190,90,20,.45)}}
.win--lg .win__x{{top:9px;right:10px;width:22px;height:22px}}
.win--lg .win__x::before,.win--lg .win__x::after{{left:4px;top:8.5px;width:11px;height:2px}}
.box{{position:absolute;background:#FFF8EE;border:3px solid #F8B072;border-radius:24px;box-shadow:7px 7px 0 {OR};padding:42px 30px 26px 34px}}
.box__tab{{position:absolute;left:28px;top:-24px;background:{OR};color:#fff;border-radius:999px;font:500 24px/1 'Gmarket';padding:11px 22px 9px}}
.box ul{{list-style:none}}
.box li{{position:relative;padding-left:40px;font:700 27px/1.72 'Gmarket';color:{HL};letter-spacing:-.045em;white-space:nowrap}}
.box li::before{{content:"";position:absolute;left:4px;top:12px;width:15px;height:8px;border-left:3px solid {OR2};border-bottom:3px solid {OR2};transform:rotate(-45deg)}}
.grad{{background:linear-gradient(#F7B36C,{OR});-webkit-background-clip:text;color:transparent}}

/* HERO */
.hero{{height:1400px;background:
 radial-gradient(ellipse at 50% 62%,rgba(255,255,255,.8),transparent 55%),
 linear-gradient(rgba(255,255,255,.75) 2px,transparent 2px) 0 0/215px 215px,
 linear-gradient(90deg,rgba(255,255,255,.75) 2px,transparent 2px) 0 0/215px 215px,
 linear-gradient(180deg,#FFF6EA,{BG} 45%,#FCE6CC)}}
.h__sub{{top:226px;font:500 33px/1 'Gmarket';color:{INK};letter-spacing:-.05em}}
.h__sub b{{color:{OR};font-weight:700}}
.h__t{{top:276px;font:700 68px/1.28 'Gmarket';color:#1c1714;letter-spacing:-.065em}}
.h__t em{{font-style:normal;display:inline-block;background:{OR};color:#fff;padding:6px 14px 0;line-height:1.08;box-shadow:0 6px 14px rgba(214,110,30,.25);margin-right:4px}}
.tags{{top:470px;display:flex;justify-content:center;gap:10px}}
.tags span{{background:#fff;border:2px solid #F8B072;border-radius:999px;padding:12px 20px 9px;font:700 26px/1 'Gmarket';color:{HL};letter-spacing:-.04em}}
.kw{{position:absolute;z-index:6;display:flex;align-items:center;gap:8px;background:#fff;border-radius:999px;padding:13px 22px 11px 14px;font:700 27px/1 'Gmarket';color:#2a211c;letter-spacing:-.05em;box-shadow:0 8px 18px rgba(214,120,40,.2);white-space:nowrap}}
.kw i{{width:24px;height:24px;border-radius:50%;background:{OR};flex:none;position:relative}}
.kw i::after{{content:"";position:absolute;left:7px;top:6px;width:9px;height:5px;border-left:2.5px solid #fff;border-bottom:2.5px solid #fff;transform:rotate(-45deg)}}
.h__foot{{top:1346px;font:700 21px/1 'Gmarket';color:{OR};letter-spacing:.28em}}

/* REAL BEFORE SELFIE */
.pre{{height:1720px}}
.sec__en{{font:700 72px/1 'Gmarket';letter-spacing:-.03em}}
.sec__ko{{font:500 31px/1 'Gmarket';color:{INK};letter-spacing:-.04em}}
.flab{{display:inline-block;background:{OR};color:#fff;font:700 28px/1 'Gmarket';padding:13px 24px 10px;letter-spacing:-.05em;border-radius:4px}}
.lock{{font:700 54px/1.4 'Gmarket';color:#fff;letter-spacing:-.05em}}
.lock small{{display:block;font:500 40px/1 'Gmarket';color:#fff;margin-bottom:8px}}
.lock .x{{display:block;font:500 46px/1 'Gmarket';color:#FFE2C2;margin:12px 0 8px}}
.lock b{{color:#fff}}
.pre{{background:{OR} !important}}
.pre .box{{border-color:#fff;box-shadow:8px 8px 0 #D9671A}}

/* TIME LINE */
.tl{{padding:110px 0 30px}}
.tl__head{{text-align:center;position:relative;z-index:3}}
.tl__tag{{display:inline-block;margin-top:26px;background:{OR};color:#fff;font:700 42px/1 'Gmarket';padding:16px 32px 12px;letter-spacing:-.05em}}
.sg{{position:relative;margin-top:70px}}
.pillw{{position:absolute;background:#fff;border-radius:999px;font:700 30px/1 'Gmarket';padding:12px 26px 10px;color:#1d1d1d;letter-spacing:-.04em;box-shadow:0 4px 10px rgba(214,120,40,.12)}}
.ttl{{position:absolute;font:700 33px/1 'Gmarket';color:#141414;letter-spacing:-.045em}}
.stg{{position:absolute;font:700 60px/1 'Gmarket';letter-spacing:-.03em;color:transparent;-webkit-text-stroke:2px #F6B777;z-index:1}}

.selfie{{position:absolute;left:620px;top:-58px;transform:rotate(8deg);background:#fff;border:2.5px solid {OR};color:{OR};border-radius:999px;font:700 26px/1 'Gmarket';padding:11px 22px 8px;letter-spacing:.02em;box-shadow:4px 4px 0 #F8B072;z-index:5}}
/* 전후 요약 */
.ba{{height:1420px}}
.ba__arr{{top:50px;font:700 40px/1 'Gmarket';color:{OR};letter-spacing:-.12em}}
.ba__q{{top:116px;font:500 39px/1.48 'Gmarket';color:{INK};letter-spacing:-.05em}}
.ba__q b{{color:{OR};font-weight:700}}
.ba__nm{{top:268px;font:700 86px/1 'Gmarket';letter-spacing:-.06em}}
.ba__pill{{top:384px}}
.ba__pill span{{display:inline-block;background:linear-gradient({OR2},{OR});color:#fff;border-radius:18px;padding:22px 50px 17px;font:700 46px/1 'Gmarket';letter-spacing:-.05em;box-shadow:0 8px 18px rgba(214,110,30,.28)}}
.cap{{position:absolute;z-index:7;font:700 21px/1.5 'Gmarket';letter-spacing:-.06em;text-align:center}}
.disc{{padding:28px 40px 34px;background:#F7D3AE;color:#7a5536;font-size:19px;line-height:1.6;text-align:center}}
'''

# ================= HERO =================
hw = 470; HT = 520
hwin, hh = win('hero_after_c', 195, HT, hw, AR['hero_after'], 'AFTER', z=4, bar=50)   # 470 x 612+26
eye_y = HT + 50 + round((330-20)*hw/424)
hero = f"""<section class="hero" style="height:{HT+hh+130}px">
{folder('folder_a',-60,HT+30,210,.55,-8,1,1.5)}{folder('folder_c',720,HT-10,170,.55,10,1,1.5)}
{folder('folder_b',700,HT+hh-90,190,.5,6,1,2)}{folder('folder_c',-30,HT+hh-60,160,.45,-6,1,2)}
<div class="abs" style="left:0;right:0;top:56px">{logo(180, False)}</div>
<div class="c h__sub" style="top:150px">풀림 걱정 없이, <b>내 눈에 찰떡</b>으로!</div>
<div class="c h__t" style="top:204px">내 눈에 가장 어울리는<br><em>인생 쌍꺼풀</em> 찾은 그날</div>
<div class="c tags" style="top:428px"><span>#자연유착재수술</span><span>#풀린쌍꺼풀</span><span>#짝눈개선</span></div>
{hwin}
<div class="kw" style="left:22px;top:{HT+120}px"><i></i>선명한 인아웃 라인</div>
<div class="kw" style="right:22px;top:{HT+210}px"><i></i>짝눈 GOOD BYE</div>
<div class="kw" style="left:40px;top:{HT+560}px"><i></i>풀림 걱정 NO</div>
{star3d(600,HT-40,120,14,7)}{spark(150,HT,34)}{spark(720,HT+200,28,'#FFE2C2')}{spark(100,HT+430,24)}{spark(710,HT+hh-40,26)}
<div class="c h__foot" style="top:{HT+hh+58}px">AMOND NONHYEON · REAL STORY</div>
</section>"""

# ================= REAL BEFORE SELFIE =================
W = 620; X0 = (860-W)//2; PT = 350
pf, pfh = win('pre_face_c', X0, PT, W, AR['pre_face'], '재수술 전', z=3, bar=50)
ey = PT + pfh + 34
pe, peh = win('pre_eye', X0, ey, W, AR['pre_eye'], z=3)
by = ey + peh + 76
pre = f"""<section class="pre" style="height:{by+560}px">
<div class="c" style="top:90px"><div class="sec__en" style="font-size:80px;line-height:1.02;color:#fff">REAL<br>BEFORE SELFIE</div><div class="sec__ko" style="margin-top:22px;color:#fff">아몬드 논현 자연유착 재수술</div></div>
{pf}{pe}
{box('CHECK LIST',['눈 뜰때 불편함','수술 후 풀려버린 한쪽 쌍꺼풀','양쪽이 다른 어색하고 낮은 쌍꺼풀 라인'],100,by,660)}
<div class="c lock" style="top:{by+300}px"><small>아몬드 논현 눈성형</small><span class="x">X</span><b>자연유착 재수술</b></div>
{spark(790,240,30)}{spark(56,by-40,24)}{star3d(X0+W-50,ey-60,80,18,6)}{spark(30,700,28)}{spark(800,1100,22)}
</section>"""

# ================= TIME LINE =================
EN = ['D-DAY', '1 WEEK', '2 WEEKS', '1 MONTH']
stages = [
    ('재수술 당일', 'd0', ['실밥 제거 NO! 멍 NO!', '적은 부기로 당일부터 일상복귀 OK 👌']),
    ('재수술 1주차', 'w1', ['점점 자연스러워지는 쌍꺼풀!', '눈 뜰때는 편안하게, 눈매는 또렷하게 👀']),
    ('재수술 2주차', 'w2', ['짝눈은 GOOD BYE 👋', '대칭적으로 맞춰진 쌍꺼풀 라인!']),
    ('재수술 한달차', 'm1', ['풀림 걱정없이 선명해진 쌍꺼풀!', '내 눈에 찰떡인 인아웃라인으로 인생 눈매 완성 🧡']),
]
sgs = []
for k, (lab, key, pts) in enumerate(stages):
    L = (k % 2 == 0)                      # True: 얼굴 왼쪽 / False: 얼굴 오른쪽
    fx, ex = (44, 460) if L else (426, 44)
    fwin, fh = win(f'{key}_face', fx, 74, 390, AR['face'])
    ewin, eh = win(f'{key}_eye', ex, 74, 356, AR['eye'])
    py = 74 + fh + 64
    pill = f'<span class="pillw" style="left:44px;top:0">{lab}</span>' if L else f'<span class="pillw" style="right:44px;top:0">{lab}</span>'
    ttl = f'<div class="ttl" style="left:{ex+2}px;top:14px">자연유착 재수술</div>'
    fa, fb = (640, 500) if L else (230, 60)
    body = (pill + ttl + fwin + ewin
            + f'<div class="stg" style="left:{ex+2}px;top:{74+eh+40}px">{EN[k]}</div>'
            + folder('folder_c', fa, 74+eh+130, 160, .9, 4 if L else -4, 2) + folder('folder_b', fb, 74+eh+180, 110, .7, -8 if L else 8, 2)
            + spark(ex+320 if L else ex+300, 74+eh+110, 26)
            + box('POINT', pts, 66, py, 728)
            + folder('folder_b', 700 if L else 20, py+130, 130, .9, 6 if L else -6, 5))
    sgs.append(f'<div class="sg" style="height:{py+210}px">{body}</div>')
tl = f"""<section class="tl">
{folder('folder_a',-40,40,200,.5,-6,1,1.5)}{folder('folder_b',700,60,170,.5,8,1,1.5)}
<div class="tl__head"><div class="selfie">#SELFIE</div><div class="sec__en grad" style="font-size:104px">아몬드 논현</div><div class="sec__en grad" style="margin-top:8px;font-size:104px">TIME LINE</div><span class="tl__tag">자연유착 재수술</span></div>
{''.join(sgs)}
</section>"""

# ================= 전후 요약 =================
BB = 50; AT = 540
aw = 500
aft, ah = win('ba_after', 316, AT, aw, AR['ba'], 'AFTER', z=4, bar=BB)
bw = 280
bh0 = round(bw/AR['ba']) + BB
bt = AT + ah - bh0 - 50
bef, bh = win('ba_before', 36, bt, bw, AR['ba'], 'BEFORE', z=5, bar=BB)
arrow = (f'<svg class="abs" data-name="화살표" viewBox="0 0 160 150" style="left:110px;top:{bt-200}px;width:180px;height:170px;z-index:6">'
         f'<path d="M14 140 C 18 80, 60 36, 140 22" fill="none" stroke="{OR}" stroke-width="7" stroke-linecap="round"/>'
         f'<path d="M112 6 L146 21 L118 46" fill="none" stroke="{OR}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
ba = f"""<section class="ba" style="height:{AT+ah+100}px">
{folder('folder_a',-50,500,170,.55,-6,1)}{folder('folder_c',740,AT+ah-120,150,.6,8,1)}{folder('folder_b',720,40,150,.5,8,1,1)}
<div class="c ba__arr">&#9654;&#9654;&#9654;&#9654;</div>
<div class="c ba__q">얇고 풀린 비대칭 쌍꺼풀은<br><b>높고 선명한 인아웃 라인</b>으로 예쁨 지수 UP 🧡</div>
<div class="c ba__nm grad">아몬드성형외과 논현</div>
<div class="c ba__pill"><span>자연유착 재수술</span></div>
{aft}{bef}{arrow}
{star3d(744,AT-60,110,16,7)}{spark(60,AT-20,34)}{spark(800,AT+400,26)}
</section>
<div class="disc">※ 본 후기는 실제 환자분의 동의를 받아 게재하였으며,<br>개인에 따라 붓기·멍·비대칭 등 부작용이 발생할 수 있습니다.</div>"""

html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>아몬드 논현 REAL STORY - 자연유착 재수술</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>{CSS}</style></head><body>{hero}{pre}{tl}{ba}</body></html>"""
open(OUT, 'w').write(html)
