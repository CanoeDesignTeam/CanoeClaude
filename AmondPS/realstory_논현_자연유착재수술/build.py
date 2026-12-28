# 아몬드성형외과 논현점 REAL STORY — 자연유착 재수술 (영상 디자인 기반: 피치 크림 + 오렌지 + 3D 폴더 + 윈도우 창)
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'index.html'

OR = '#F3872A'      # 포인트 오렌지
OR2 = '#F7A25A'     # 밝은 오렌지
HL = '#EE9548'      # 헤드라인 오렌지
BG = '#FDF2E1'      # 피치 크림

LOGO_MARK = '''<svg viewBox="0 0 460 150" class="{cls}" style="{style}"><defs><mask id="m{id}"><rect width="460" height="150" fill="#fff"/><circle cx="62" cy="88" r="21" fill="#000"/><rect x="220" y="58" width="30" height="30" rx="3" transform="rotate(45 235 73)" fill="#000"/><rect x="370" y="56" width="100" height="40" fill="#000"/></mask></defs>
<g mask="url(#m{id})"><circle cx="62" cy="88" r="56" fill="{c1}"/><rect x="191" y="29" width="88" height="88" rx="14" transform="rotate(45 235 73)" fill="{c2}"/><rect x="326" y="12" width="132" height="128" rx="9" fill="{c1}"/></g></svg>'''
_lid = [0]
def logo(cls='', style='', c1=OR, c2='#E4741C'):
    _lid[0] += 1
    return LOGO_MARK.format(cls=cls, style=style, id=_lid[0], c1=c1, c2=c2)

def star3d(l, t, s, r=0, z=6):
    # 깎은 면 3D 별 (밝은 면/어두운 면 교차)
    import math
    cx = cy = 50; pts = []
    for i in range(10):
        ang = -math.pi/2 + i*math.pi/5; rad = 48 if i % 2 == 0 else 21
        pts.append((cx+rad*math.cos(ang), cy+rad*math.sin(ang)))
    faces = []
    for i in range(10):
        a, b = pts[i], pts[(i+1) % 10]
        fill = 'url(#sl)' if i % 2 == 0 else 'url(#sd)'
        faces.append(f'<polygon points="{cx},{cy} {a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f}" fill="{fill}"/>')
    return (f'<svg class="abs" viewBox="0 0 100 100" style="left:{l}px;top:{t}px;width:{s}px;height:{s}px;transform:rotate({r}deg);z-index:{z};filter:drop-shadow(0 8px 10px rgba(200,110,40,.35))">'
            '<defs><linearGradient id="sl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE3C4"/><stop offset="1" stop-color="#F5A35B"/></linearGradient>'
            '<linearGradient id="sd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F39A4C"/><stop offset="1" stop-color="#D8681C"/></linearGradient></defs>'
            + ''.join(faces) + '</svg>')

def spark(l, t, s, c='#fff', z=6, op=1):
    return (f'<svg class="abs" viewBox="0 0 40 40" style="left:{l}px;top:{t}px;width:{s}px;height:{s}px;z-index:{z};opacity:{op};filter:drop-shadow(0 2px 4px rgba(230,130,50,.35))">'
            f'<path d="M20 0 C21.5 13 27 18.5 40 20 C27 21.5 21.5 27 20 40 C18.5 27 13 21.5 0 20 C13 18.5 18.5 13 20 0Z" fill="{c}"/></svg>')

def folder(img, l, t, w, op=1, r=0, z=1, blur=0):
    f = f';filter:blur({blur}px)' if blur else ''
    return f'<img class="abs fd" src="img/{img}.png" style="left:{l}px;top:{t}px;width:{w}px;opacity:{op};transform:rotate({r}deg);z-index:{z}{f}">'

def win(img, l, t, w, h, pos='50% 40%', tab='', z=3, size='cover', r=0):
    tb = f'<span class="win__tab">{tab}</span>' if tab else ''
    return (f'<div class="win" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;z-index:{z};transform:rotate({r}deg)">'
            f'<div class="win__bar">{tb}<b class="win__x"></b></div>'
            f'<i style="background-image:url(img/{img}.jpg);background-position:{pos};background-size:{size}"></i></div>')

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
.c{{left:0;right:0;text-align:center}}
.gm{{font-family:'Gmarket',Pretendard,sans-serif}}
.fd{{pointer-events:none}}
/* 윈도우 창 */
.win{{position:absolute;background:#fff;border-radius:7px;overflow:hidden;box-shadow:0 10px 22px rgba(214,120,40,.22),0 0 0 1.5px rgba(255,255,255,.9)}}
.win__bar{{position:relative;height:26px;background:linear-gradient(#FBC089,{OR2} 45%,{OR})}}
.win__x{{position:absolute;right:7px;top:5px;width:17px;height:17px;border:1.5px solid rgba(255,255,255,.95);border-radius:3px;background:rgba(255,255,255,.18)}}
.win__x::before,.win__x::after{{content:"";position:absolute;left:3px;top:6.5px;width:8px;height:1.6px;background:#fff;transform:rotate(45deg)}}
.win__x::after{{transform:rotate(-45deg)}}
.win__tab{{position:absolute;left:50%;top:3px;transform:translateX(-50%);background:{OR};color:#fff;border:1.5px solid #fff;border-radius:999px;font:500 14px/1 'Gmarket';padding:4px 16px 3px;letter-spacing:.02em}}
.win i{{display:block;width:100%;height:calc(100% - 26px)}}
/* 체크리스트 / POINT 박스 */
.box{{position:absolute;background:#FFF8EE;border:3px solid #F8B072;border-radius:24px;box-shadow:7px 7px 0 {OR};padding:42px 30px 26px 34px}}
.box__tab{{position:absolute;left:28px;top:-22px;background:{OR};color:#fff;border-radius:999px;font:500 20px/1 'Gmarket';padding:11px 22px 9px;letter-spacing:-.01em}}
.box ul{{list-style:none}}
.box li{{position:relative;padding-left:40px;font:700 24px/1.75 'Gmarket';color:{HL};letter-spacing:-.045em;white-space:nowrap}}
.box li::before{{content:"";position:absolute;left:4px;top:12px;width:15px;height:8px;border-left:3px solid {OR2};border-bottom:3px solid {OR2};transform:rotate(-45deg);filter:drop-shadow(1px 2px 0 #fff)}}
.pillw{{position:absolute;background:#fff;border-radius:999px;font:700 25px/1 'Gmarket';padding:12px 26px 10px;color:#1d1d1d;letter-spacing:-.04em;box-shadow:0 4px 10px rgba(214,120,40,.12)}}
.ttl{{position:absolute;font:700 29px/1 'Gmarket';color:#141414;letter-spacing:-.045em}}
.obox{{display:inline-block;background:{OR};color:#fff;font:700 40px/1 'Gmarket';padding:12px 18px 8px;letter-spacing:-.05em;margin-bottom:8px;box-shadow:0 6px 14px rgba(214,110,30,.25)}}

/* HERO (앱 UI 표지) */
.hero{{height:1340px;background:
 radial-gradient(ellipse at 50% 38%,rgba(255,255,255,.75),transparent 60%),
 linear-gradient(rgba(255,255,255,.75) 2px,transparent 2px) 0 0/215px 215px,
 linear-gradient(90deg,rgba(255,255,255,.75) 2px,transparent 2px) 0 0/215px 215px,
 linear-gradient(180deg,#FFF4E6 0%,{BG} 50%,#FCE4C9 100%)}}
.app__icon{{left:44px;top:40px;width:108px;height:108px;border-radius:26px;background:linear-gradient(140deg,#F9A257,{OR} 60%,#E66F15);box-shadow:0 10px 20px rgba(214,110,30,.3);display:flex;align-items:center;justify-content:center}}
.app__name{{left:178px;top:50px;font:700 34px/1 'Gmarket';letter-spacing:.01em;color:#1a1a1a}}
.app__opt{{left:174px;top:98px;background:#fff;border-radius:999px;padding:11px 22px 9px;font:500 19px/1 'Gmarket';color:#7a6a5c;box-shadow:0 3px 10px rgba(214,120,40,.12)}}
.app__opt b{{color:{OR};font-weight:700}}
.app__x{{right:44px;top:52px;width:76px;height:76px;border-radius:50%;background:rgba(255,255,255,.85);box-shadow:0 3px 10px rgba(214,120,40,.15)}}
.app__x::before,.app__x::after{{content:"";position:absolute;left:24px;top:37px;width:28px;height:2.6px;background:#8b7b6d;transform:rotate(45deg)}}
.app__x::after{{transform:rotate(-45deg)}}
.srch{{left:44px;right:44px;top:186px;height:82px;border-radius:999px;background:rgba(84,60,44,.72);backdrop-filter:blur(6px);box-shadow:0 8px 18px rgba(120,70,30,.22);color:#fff;font:700 36px/82px 'Gmarket';letter-spacing:-.04em;text-align:center}}
.srch svg{{position:absolute;top:22px}}
.card{{position:absolute;border-radius:36px;overflow:hidden;background:linear-gradient(#FFE6CC,#FBD2A6);box-shadow:0 16px 30px rgba(200,110,40,.22)}}
.card i{{display:block;width:100%;height:100%;background-size:cover}}
.card.side{{opacity:.92}}
.fcard{{position:absolute;background:linear-gradient(160deg,#F9A65C,{OR});border-radius:6px 18px 18px 18px;padding:12px 12px 46px;box-shadow:0 12px 22px rgba(200,100,30,.3);z-index:6}}
.fcard::before{{content:"";position:absolute;left:0;top:-22px;width:42%;height:30px;background:#F9A65C;border-radius:14px 22px 0 0;clip-path:polygon(0 0,82% 0,100% 100%,0 100%)}}
.fcard i{{display:block;width:100%;height:100%;border-radius:8px;background-size:cover;border:3px solid #fff}}
.fcard b{{position:absolute;right:16px;bottom:11px;font:700 21px/1 'Gmarket';color:#fff;letter-spacing:-.04em}}
.note{{font-family:'Gmarket';font-weight:700;font-style:italic;color:#fff;font-size:22px;z-index:7;letter-spacing:-.01em;text-shadow:0 0 6px rgba(230,110,30,.9),0 2px 3px rgba(200,90,20,.6)}}
.tile{{position:absolute;top:1062px;width:166px;height:166px;border-radius:30px;overflow:hidden;box-shadow:0 10px 20px rgba(200,110,40,.2)}}
.tile i{{display:block;width:100%;height:100%;background-size:cover}}
.tile__lb{{position:absolute;top:1248px;width:166px;text-align:center;font:700 24px/1 'Gmarket';color:#2a2a2a;letter-spacing:-.04em}}
.dots{{left:90px;right:90px;top:1306px;height:4px;background:radial-gradient(circle,#E9B98C 1.6px,transparent 2px) 0 0/12px 4px}}

/* 재수술 전 */
.pre{{height:1180px}}
.pre__en{{left:44px;top:72px;font:500 22px/1 'Gmarket';color:{OR};letter-spacing:.06em}}
.pre__ko{{left:44px;top:104px;font:700 46px/1.1 'Gmarket';color:#141414;letter-spacing:-.05em}}
.flab{{position:absolute;width:240px;height:200px;background:url(img/folder_a.png) center/contain no-repeat;z-index:4}}
.flab span{{position:absolute;left:0;right:0;top:92px;text-align:center;font:700 33px/1 'Gmarket';color:#141414;letter-spacing:-.05em}}
.sol{{position:absolute;background:linear-gradient({OR2},{OR});color:#fff;border:3px solid #fff;border-radius:999px;text-align:center;padding:14px 40px 12px;box-shadow:0 8px 18px rgba(214,110,30,.3);z-index:6}}
.sol small{{display:block;font:500 19px/1 'Gmarket';opacity:.95;letter-spacing:.01em}}
.sol b{{display:block;margin-top:7px;font:700 34px/1 'Gmarket';letter-spacing:-.05em}}

/* 검색 장면 */
.find{{height:980px}}
.find__logo{{left:0;right:0;top:80px;margin:auto;width:150px;height:150px;border-radius:50%;background:#fff;box-shadow:0 8px 20px rgba(214,120,40,.12);display:flex;align-items:center;justify-content:center}}
.find__nm{{top:254px;font:700 32px/1 'Gmarket';color:#3a3a3a;letter-spacing:-.05em}}
.find__h{{top:350px;font:700 56px/1 'Gmarket';letter-spacing:-.06em;background:linear-gradient(#F6AE63,{HL});-webkit-background-clip:text;color:transparent}}
.find__bar{{left:70px;top:458px;width:610px;height:84px;border-radius:999px;background:#fff;box-shadow:0 6px 16px rgba(214,120,40,.12);font:500 22px/84px 'Gmarket';color:{HL};text-align:center;letter-spacing:-.05em}}
.find__btn{{left:700px;top:458px;width:84px;height:84px;border-radius:50%;background:#fff;box-shadow:0 6px 16px rgba(214,120,40,.12)}}
.find__card{{left:90px;top:620px;width:680px;height:190px;border-radius:22px;background:#fff;box-shadow:0 16px 34px rgba(200,110,40,.2);z-index:5}}
.find__card .t1{{position:absolute;left:250px;top:56px;font:700 30px/1 Pretendard;color:#222;letter-spacing:-.03em}}
.find__card .t2{{position:absolute;left:244px;top:104px;font:700 30px/1 Pretendard;color:#222;letter-spacing:-.03em}}
.cursor{{z-index:8}}

/* TIME LINE */
.tl{{padding:110px 0 0}}
.stg{{position:absolute;font:700 64px/1 'Gmarket';letter-spacing:-.03em;color:transparent;-webkit-text-stroke:2px #F6B777;z-index:1}}
.tl__head{{text-align:center;position:relative;z-index:3}}
.tl__sm{{font:500 26px/1 'Gmarket';color:#3a3a3a;letter-spacing:-.03em}}
.tl__en{{margin-top:12px;font:700 84px/1 'Gmarket';letter-spacing:-.03em;background:linear-gradient(#F7B36C,{OR});-webkit-background-clip:text;color:transparent}}
.tl__tag{{display:inline-block;margin-top:22px;background:{OR};color:#fff;font:700 30px/1 'Gmarket';padding:13px 26px 10px;letter-spacing:-.05em}}
.sg{{position:relative;height:900px;margin-top:70px}}

/* 전후 요약 */
.ba{{height:960px}}
.ba__mid{{left:340px;top:280px;width:180px;text-align:center;z-index:5}}
.ba__arr{{font:700 34px/1 'Gmarket';color:{OR};letter-spacing:-.12em}}
.ba__q{{margin-top:16px;font:700 31px/1.22 'Gmarket';letter-spacing:-.07em;background:linear-gradient(#F6AE63,{OR});-webkit-background-clip:text;color:transparent}}
.ba__cap{{position:absolute;top:752px;width:360px;text-align:center;font:700 22px/1.55 'Gmarket';color:{HL};letter-spacing:-.06em}}
.gal{{height:1080px;background:linear-gradient(180deg,#FCE2C6,#FAD4AE 60%,#FCE2C6)}}
.gwin{{position:absolute;left:44px;top:120px;width:772px;height:840px;background:#fff;border-radius:6px 26px 26px 26px;box-shadow:0 18px 36px rgba(190,100,30,.22);z-index:3}}
.gwin__tab{{position:absolute;left:-4px;top:-70px;width:780px;height:96px;background:linear-gradient(180deg,#FBCB97,#F6A964);border-radius:22px 28px 0 0;clip-path:polygon(0 0,44% 0,52% 40%,100% 40%,100% 100%,0 100%);z-index:-1}}
.gwin__t{{position:absolute;left:30px;top:-56px;font:700 44px/1 'Gmarket';color:#fff;letter-spacing:-.03em;-webkit-text-stroke:1.5px #F2A15E;text-shadow:0 2px 0 rgba(220,120,40,.4)}}
.gimg{{position:absolute;width:166px;height:216px;border-radius:8px;background-size:cover;background-position:50% 35%}}
.fin{{height:1160px}}
.fin__t{{left:56px;top:96px;font:700 38px/1.3 'Gmarket';color:{HL};letter-spacing:-.06em}}
.pola{{position:absolute;background:#fff;padding:14px 14px 66px;border-radius:6px;box-shadow:0 12px 26px rgba(200,110,40,.2)}}
.pola i{{display:block;width:100%;height:100%;background-size:cover;background-position:50% 35%}}
.pola s{{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);width:42px;height:38px;border:2px solid #E6CDB3;border-radius:7px}}
.pola s::before{{content:"";position:absolute;left:12px;top:9px;width:14px;height:14px;border:2px solid #E6CDB3;border-radius:50%}}
.lcard{{position:absolute;background:#FDEBD8;border-radius:10px;box-shadow:0 10px 22px rgba(200,110,40,.18);text-align:center;z-index:5}}
.disc{{padding:28px 40px 34px;background:#F7D3AE;color:#7a5536;font-size:16px;line-height:1.6;text-align:center}}
'''

# ---------------- HERO ----------------
srch_icon = '<svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" style="left:40px"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg>'
mic_icon = '<svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" style="right:40px"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/></svg>'
hero = f'''<section class="hero">
{folder('folder_c',-40,330,170,.55,-8,1,1.5)}{folder('folder_b',742,300,150,.55,10,1,1.5)}{folder('folder_a',700,930,190,.5,6,1,2)}{folder('folder_c',-20,960,150,.45,-6,1,2)}
<div class="abs app__icon">{logo('', 'width:80px', '#fff', '#fff')}</div>
<div class="abs app__name">AMOND NONHYEON</div>
<div class="abs app__opt">아몬드 논현 <b>REAL STORY</b> &nbsp;&gt;</div>
<div class="abs app__x"></div>
<div class="abs srch">{srch_icon}자연유착 재수술{mic_icon}</div>
<div class="card side" style="left:-170px;top:356px;width:300px;height:560px;z-index:2"><i style="background-image:url(img/mirror.jpg);background-position:50% 30%"></i></div>
<div class="card side" style="left:730px;top:356px;width:300px;height:560px;z-index:2"><i style="background-image:url(img/consult.jpg);background-position:62% 20%"></i></div>
<div class="card" style="left:170px;top:312px;width:520px;height:660px;z-index:3"><i style="background-image:url(img/polka.jpg);background-position:50% 22%"></i></div>
<div class="fcard" style="left:568px;top:372px;width:258px;height:176px;transform:rotate(3deg)"><i style="background-image:url(img/pre_eye.jpg);background-position:50% 50%"></i><b>재수술 전</b></div>
<div class="fcard" style="left:586px;top:640px;width:258px;height:176px;transform:rotate(-2deg)"><i style="background-image:url(img/m1_eye.jpg);background-position:50% 55%"></i><b>재수술 한달차</b></div>
<svg class="abs" viewBox="0 0 60 100" style="left:720px;top:566px;width:40px;height:70px;z-index:7"><path d="M10 4 C 44 30, 44 66, 22 94" fill="none" stroke="{OR}" stroke-width="3" stroke-dasharray="6 6" stroke-linecap="round"/></svg>
<div class="abs note" style="left:610px;top:600px;transform:rotate(-6deg)">GO!</div>
<div class="abs note" style="left:612px;top:830px;transform:rotate(-5deg)">Oh, it&#8217;s pretty!</div><div class="abs note" style="left:120px;top:990px;transform:rotate(-4deg);font-size:20px">NATURAL &amp; CLEAR!</div>
<div class="abs" style="left:40px;top:770px;z-index:6">
 <span class="obox">내 눈에 가장 어울리는</span><br><span class="obox">인생 쌍꺼풀 찾은</span><br><span class="obox">그날의 이야기</span></div>
{star3d(70,300,120,-12,7)}{spark(560,320,34)}{spark(130,480,26,'#FFE2C2')}{spark(820,1010,28)}{spark(26,1060,22,'#fff')}
<div class="tile" style="left:44px;background:linear-gradient(150deg,#F39B4C,#D9661A)"><div style="display:flex;width:100%;height:100%;align-items:center;justify-content:center">{logo('', 'width:118px', '#fff', '#FFE3C6')}</div></div>
<div class="tile" style="left:240px"><i style="background-image:url(img/d0_eye.jpg);background-position:30% 50%"></i></div>
<div class="tile" style="left:436px"><i style="background-image:url(img/w2_eye.jpg);background-position:30% 50%"></i></div>
<div class="tile" style="left:632px"><i style="background-image:url(img/m1_eye.jpg);background-position:30% 50%"></i></div>
<div class="tile__lb" style="left:44px">자연유착 재수술</div><div class="tile__lb" style="left:240px">재수술 당일</div><div class="tile__lb" style="left:436px">재수술 2주차</div><div class="tile__lb" style="left:632px">재수술 한달차</div>
<div class="abs dots"></div>
</section>'''

# ---------------- 재수술 전 ----------------
pre = f'''<section class="pre">
{folder('folder_b',-30,240,150,.6,-10)}{folder('folder_c',420,1120,170,.6,6)}{folder('folder_b',760,700,130,.55,8)}
<div class="abs pre__en">REAL BEFORE SELFIE</div>
<div class="abs pre__ko">아몬드 논현<br>자연유착 재수술</div>
<div class="flab" style="left:590px;top:40px"><span>재수술 전</span></div>
{win('pre_face',44,250,460,590,'50% 40%')}
{win('pre_eye',470,290,350,186,'50% 50%',z=4)}
<div class="sol" style="left:452px;top:540px"><small>Solution</small><b>&rarr; 자연유착 재수술</b></div>
{box('CHECK LIST',['눈 뜰때 불편함','수술 후 풀려버린 한쪽 쌍꺼풀','양쪽이 다른 어색하고 낮은 쌍꺼풀 라인'],96,920,660)}
{spark(800,230,30)}{spark(30,880,24)}
</section>'''

# ---------------- 검색 장면 ----------------
search_svg = f'<svg class="abs" viewBox="0 0 24 24" style="left:722px;top:480px;width:40px;height:40px" fill="none" stroke="{OR2}" stroke-width="1.8" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg>'
cursor = f'<svg class="abs cursor" viewBox="0 0 24 24" style="left:640px;top:760px;width:46px;height:46px;filter:drop-shadow(1px 2px 2px rgba(0,0,0,.25))"><path d="M4 2 L4 19 L8.5 14.8 L11.6 21.5 L14.4 20.2 L11.3 13.6 L17.5 13.6 Z" fill="#fff" stroke="#333" stroke-width="1.3" stroke-linejoin="round"/></svg>'
find = f'''<section class="find">
{folder('folder_a',40,60,230,.55,-4,1,1)}{folder('folder_b',620,40,170,.5,6,1,1)}{folder('folder_c',-30,820,200,.5,-6,1,1.5)}{folder('folder_a',650,800,240,.5,4,1,1.5)}
<div class="abs find__logo">{logo('', 'width:104px')}</div>
<div class="abs c find__nm">아몬드 논현</div>
<div class="abs c find__h">당신의 눈 고민을 입력하세요.</div>
<div class="abs find__bar">풀리지 않고 내 눈에 어울리는 쌍꺼풀을 찾고싶을땐??</div>
<div class="abs find__btn"></div>{search_svg}
<div class="abs find__card">{logo('abs', 'left:34px;top:62px;width:180px')}<div class="t1">아몬드 논현 플랜</div><div class="t2">&ldquo;자연유착 재수술&rdquo;</div></div>
{cursor}{spark(160,560,26)}{spark(760,640,30,'#FFE2C2')}
</section>'''

# ---------------- TIME LINE ----------------
EN = ['D-DAY','1 WEEK','2 WEEKS','1 MONTH']
stages = [
    ('재수술 당일', 'd0', ['실밥 제거 NO! 멍 NO!', '적은 부기로 당일부터 일상복귀 OK 👌']),
    ('재수술 1주차', 'w1', ['점점 자연스러워지는 쌍꺼풀!', '눈 뜰때는 편안하게, 눈매는 또렷하게 👀']),
    ('재수술 2주차', 'w2', ['짝눈은 GOOD BYE 👋', '대칭적으로 맞춰진 쌍꺼풀 라인!']),
    ('재수술 한달차', 'm1', ['풀림 걱정없이 선명해진 쌍꺼풀!', '내 눈에 찰떡인 인아웃라인으로 인생 눈매 완성 🧡']),
]
sg = []
for k, (lab, key, pts) in enumerate(stages):
    left = (k % 2 == 0)
    if left:
        body = (f'<span class="pillw" style="left:44px;top:0">{lab}</span>'
                f'<div class="ttl" style="left:476px;top:14px">자연유착 재수술</div>'
                + win(f'{key}_face', 44, 74, 390, 500, '50% 38%')
                + win(f'{key}_eye', 476, 74, 340, 200, '50% 50%')
                + folder('folder_c', 650, 430, 160, .9, 4, 2)
                + folder('folder_b', 520, 470, 110, .7, -8, 2))
    else:
        body = (f'<span class="pillw" style="right:44px;top:0">{lab}</span>'
                f'<div class="ttl" style="left:44px;top:14px">자연유착 재수술</div>'
                + win(f'{key}_face', 426, 74, 390, 500, '50% 38%')
                + win(f'{key}_eye', 44, 74, 340, 200, '50% 50%')
                + folder('folder_c', 50, 430, 160, .9, -4, 2)
                + folder('folder_b', 250, 470, 110, .7, 8, 2))
    body += (f'<div class="stg" style="left:476px;top:310px">{EN[k]}</div>' if left else f'<div class="stg" style="left:44px;top:310px">{EN[k]}</div>')
    body += box('POINT', pts, 66, 650, 728)
    body += folder('folder_b', 700 if left else 0, 780, 130, .9, 6, 5)
    sg.append(f'<div class="sg">{body}</div>')
tl = f'''<section class="tl">
{folder('folder_a',-40,40,200,.5,-6,1,1.5)}{folder('folder_b',700,60,170,.5,8,1,1.5)}
<div class="tl__head"><div class="tl__sm">아몬드 논현</div><div class="tl__en">TIME LINE</div><span class="tl__tag">자연유착 재수술</span></div>
{''.join(sg)}
</section>'''

# ---------------- 전후 요약 ----------------
ba = f'''<section class="ba">
{folder('folder_a',-30,80,190,.6,-6,1)}{folder('folder_c',770,560,150,.6,8,1)}{folder('folder_b',-40,860,150,.6,-6,1)}
{win('ba_before',40,110,300,620,'50% 30%','BEFORE')}
{win('ba_after',520,110,300,620,'50% 30%','AFTER')}
<div class="abs ba__mid"><div class="ba__arr">&#9654;&#9654;&#9654;&#9654;</div><div class="ba__q">아몬드 논현<br>눈재수술을<br>했을땐?</div></div>
<div class="ba__cap" style="left:10px">얇고 풀린 비대칭 쌍꺼풀로<br>흐리고 졸려보이는 이미지 😑</div>
<div class="ba__cap" style="left:490px">높고 선명한 인아웃 쌍꺼풀로<br>내 얼굴에 조화롭고 세련되게 🧡</div>
{spark(380,190,30)}{spark(450,700,24,'#FFE2C2')}
</section>'''

gimgs = ''
for i in range(8):
    col, row = i % 4, i // 4
    gimgs += f'<div class="gimg" style="left:{34+col*180}px;top:{50+row*236}px;background-image:url(img/gal{i+1}.jpg)"></div>'
gal = f'''<section class="gal">
<div class="gwin"><div class="gwin__tab"></div><div class="gwin__t">Amond After</div>{gimgs}
<div style="position:absolute;left:34px;top:552px;width:704px;height:250px;border-radius:14px;background:linear-gradient(135deg,#FFF3E6,#FFE3C6);display:flex;align-items:center;justify-content:center;flex-direction:column">
 {logo('', 'width:150px')}<div style="margin-top:14px;font:700 30px/1.3 Gmarket;color:{HL};letter-spacing:-.05em;text-align:center">높고 선명한 인아웃 쌍꺼풀<br><span style="color:#3a3a3a;font-size:24px;font-weight:500">자연유착 재수술 · 아몬드 논현</span></div></div>
</div>
{star3d(700,46,150,14,6)}{spark(40,960,34)}{spark(790,600,28)}{spark(20,980,24,'#fff')}
</section>'''

fin = f'''<section class="fin">
{folder('folder_b',700,40,150,.6,8,1)}{folder('folder_c',-30,990,170,.6,-6,1)}
<div class="abs fin__t">달라진, 예뻐진<br>나를 만나게 하는</div>
{win('col_center',300,190,420,330,'50% 40%')}
<div class="win" style="left:530px;top:560px;width:300px;height:170px;z-index:4;border:4px solid {OR2}"><i style="height:100%;background-image:url(img/col_eye.jpg);background-size:cover;background-position:50% 50%"></i></div>
{win('col_left',40,300,240,520,'50% 30%')}
<div class="pola" style="left:520px;top:770px;width:300px;height:340px;z-index:3"><i style="background-image:url(img/col_right.jpg)"></i><s></s></div>
<div class="lcard" style="left:296px;top:600px;width:210px;height:190px">{logo('', 'width:140px;margin-top:46px')}<div style="font:700 25px/1 Pretendard;color:#444;margin-top:12px;letter-spacing:-.03em">아몬드성형외과</div></div>
<svg class="abs" viewBox="0 0 24 24" style="left:470px;top:740px;width:40px;height:40px;z-index:8;filter:drop-shadow(1px 2px 2px rgba(0,0,0,.25))"><path d="M4 2 L4 19 L8.5 14.8 L11.6 21.5 L14.4 20.2 L11.3 13.6 L17.5 13.6 Z" fill="#fff" stroke="#333" stroke-width="1.3" stroke-linejoin="round"/></svg>
<div class="abs" style="left:60px;top:880px;width:420px;text-align:center;z-index:5">{logo('', 'width:230px')}<div style="font:600 46px/1 Pretendard;color:#4a4a4a;margin-top:18px;letter-spacing:-.04em">아몬드성형외과</div><div style="font:500 17px/1 Pretendard;color:#6a6a6a;margin-top:12px;letter-spacing:.06em">AMOND PLASTIC SURGERY</div></div>
{star3d(10,770,130,-18,7)}{star3d(760,520,70,20,6)}{spark(330,120,30)}{spark(820,300,24,'#FFE2C2')}
</section>
<div class="disc">※ 본 후기는 실제 환자분의 동의를 받아 게재하였으며,<br>개인에 따라 붓기·멍·비대칭 등 부작용이 발생할 수 있습니다.</div>'''

html = f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>아몬드 논현 REAL STORY - 자연유착 재수술</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>{CSS}</style></head><body>{hero}{pre}{find}{tl}{ba}{gal}{fin}</body></html>'''
open(OUT, 'w').write(html)
