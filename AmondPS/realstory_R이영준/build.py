# R이영준 리얼스토리 — 블루 테마 (사용자 최신 시안 구조: 히어로 → Real Before Selfie → Time Line → 전후 요약)
import sys
OUT=sys.argv[1]
CSS='''
*{margin:0;padding:0;box-sizing:border-box}
body{width:860px;font-family:Pretendard,sans-serif;color:#1d2433;word-break:keep-all;-webkit-font-smoothing:antialiased}
:root{--pt:#1C3AA9;--dk:#142C86;--soft:#EAF1FB;--pill:#DCE7F8;--body:#424a5c}
section{position:relative}
.abs{position:absolute}
.c{left:0;right:0;text-align:center}
.scr{font-family:'Yellowtail',cursive;font-weight:400;line-height:1}
.bod{font-family:'Bodoni Moda',serif;font-weight:500;line-height:1;letter-spacing:-.01em}
.pol{position:absolute;background:#fff;padding:13px;box-shadow:0 12px 26px rgba(20,44,134,.18)}
.pol i{display:block;width:100%;height:100%;background-size:cover;background-position:50% 35%}
.zoom{position:absolute;background:#fff;padding:8px;box-shadow:0 16px 30px rgba(10,25,90,.35);z-index:4}
.zoom i{display:block;width:100%;height:100%;background-size:cover;background-position:center}
.st{position:absolute;z-index:5;filter:drop-shadow(0 8px 10px rgba(20,44,134,.22))}
.clip{position:absolute;z-index:5;filter:drop-shadow(2px 6px 5px rgba(20,30,70,.28))}
b.h{color:var(--pt);font-weight:800}

/* HERO — 에디토리얼 매거진 포스터형 */
.hero{height:1330px;background:linear-gradient(180deg,#0F1F96 0%,#13249E 55%,#1B2FA6 100%);overflow:hidden}
.hero__strip{left:0;top:0;width:224px;height:100%;background:#F2F3F7}
.hero__big{left:58px;top:0;height:1330px;writing-mode:vertical-rl;transform:rotate(180deg);font-family:'DM Serif Display',serif;font-size:236px;line-height:.82;color:#12239B;text-align:center;letter-spacing:-.01em}
.hero__small{left:16px;top:0;height:1330px;writing-mode:vertical-rl;transform:rotate(180deg);display:flex;justify-content:space-between;padding:70px 0 70px;font-family:'DM Serif Display',serif;font-size:30px;color:#12239B;line-height:1}
.hero__real{left:254px;top:42px;font-family:'DM Serif Display',serif;color:#fff;line-height:.86;font-size:104px;letter-spacing:-.02em;z-index:3}
.hero__real span{display:block;margin-left:44px;font-size:80px}
.hero__en{left:612px;top:52px;width:218px;font-family:Pretendard,sans-serif;font-size:14.5px;line-height:1.4;font-weight:600;color:#fff;text-shadow:3px 4px 6px rgba(0,0,30,.55);z-index:3}
.hero__cut{left:224px;top:40px;width:700px;z-index:2;filter:drop-shadow(-18px 20px 24px rgba(0,0,40,.55))}
.hero__eye{left:448px;top:452px;width:200px;height:200px;z-index:4;transform:rotate(14deg);border:3px solid #fff;box-shadow:-14px 22px 28px rgba(0,0,30,.6);background-size:cover;background-position:center}
.hero__sig{left:706px;top:772px;z-index:4;font-size:38px;color:#fff;transform:rotate(-8deg);text-shadow:2px 3px 5px rgba(0,0,30,.5)}
.hero__fade{left:224px;right:0;bottom:0;height:470px;z-index:3;background:linear-gradient(180deg,rgba(19,36,158,0) 0%,rgba(19,36,158,.8) 36%,#13249E 70%,#2D40B3 100%)}
.hero__txt{left:256px;top:982px;z-index:5;color:#fff}
.hero__l1{font-size:24px;font-weight:600;opacity:.92;letter-spacing:-.01em}
.hero__h{margin-top:12px;font-size:60px;font-weight:900;line-height:1.14;letter-spacing:-.04em}
.hero__tag{display:inline-block;margin-top:24px;background:#fff;color:#12239B;font-size:23px;font-weight:800;padding:9px 22px;letter-spacing:-.01em}
.hero__note{right:34px;top:1118px;width:200px;z-index:5;font-size:14px;line-height:1.45;font-weight:600;color:rgba(255,255,255,.9);text-shadow:2px 3px 5px rgba(0,0,30,.5)}


/* HERO v3 — 달력(캘린더) 매거진형 */
.cal{height:1090px;background:#F3F3F1;overflow:hidden}
.cal__band{left:0;top:0;width:860px;height:96px;background:linear-gradient(#17309E,#1C3AA9);box-shadow:0 4px 8px rgba(0,0,0,.18);z-index:1}
.cal__wire{left:0;top:0;width:860px;height:170px;z-index:7}
.cal__line{background:#1d1d1d;z-index:1}
.cal__en{font-family:'Inter',sans-serif;color:#111;z-index:1}
.cal__h{left:52px;top:176px;font-family:'Inter',sans-serif;font-weight:600;font-size:104px;letter-spacing:-.055em;line-height:1;color:#111;z-index:1}
.cal__yr{left:604px;top:184px;font-family:'Inter',sans-serif;font-weight:300;font-size:78px;letter-spacing:-.05em;line-height:1;color:#111;z-index:1}
.lab{position:absolute;z-index:8;background:#fff;color:#111;border:1.5px solid #3a3a3a;font-family:'Inter',Pretendard,sans-serif;font-weight:500;line-height:1;padding:5px 8px 6px;white-space:nowrap;box-shadow:1px 2px 3px rgba(0,0,0,.12);letter-spacing:-.02em}
.lab.ko{font-family:Pretendard,sans-serif;font-weight:700;letter-spacing:-.04em}
.cal__star{width:150px;height:150px;z-index:6}
.cal__photo{position:absolute;background:#fff;padding:7px;box-shadow:2px 6px 14px rgba(0,0,0,.25);z-index:5}
.cal__photo i{display:block;width:100%;height:100%;background-size:cover;background-position:center}
.cal__cut{left:372px;top:210px;width:540px;z-index:4;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 90px);mask-image:linear-gradient(90deg,transparent 0,#000 90px);filter:drop-shadow(-6px 10px 14px rgba(0,0,0,.22))}
.cal__copy{left:378px;top:430px;z-index:8;font-family:'Inter',sans-serif;font-weight:600;font-size:15px;line-height:1.05;color:#1C3AA9;text-align:center}


/* HERO v4 — 크럼플 페이퍼 프로필 포스터형 */
.pf{height:1330px;background:url(img/paper_crumple.jpg) center top/860px auto #F2F2F0;overflow:hidden;text-align:center}
.pf__icon{left:0;right:0;top:34px;margin:auto;width:130px;height:86px}
.pf__scr{top:122px;font-family:'Yellowtail',cursive;font-size:54px;line-height:1;color:#8FB0EE;-webkit-text-stroke:1.3px #1C3AA9;letter-spacing:.01em}
.pf__title{top:186px;font-family:'Abril Fatface',serif;font-size:112px;line-height:1;color:#1C3AA9;letter-spacing:.005em}
.pf__l1{top:326px;font-size:23px;font-weight:600;color:#3a3f4c;letter-spacing:-.02em}
.pf__h{top:360px;font-size:40px;font-weight:900;color:#1d2433;letter-spacing:-.045em}
.pf__h b{color:#1C3AA9}
.pill{position:absolute;height:40px;width:190px;border:1.6px solid #2a2a2a;border-radius:999px;background:rgba(255,255,255,.35);font-size:17px;font-weight:700;line-height:37px;color:#1d1d1d;letter-spacing:-.02em;text-align:center}
.pf__panel{left:52px;top:584px;width:756px;height:594px;border:2.5px solid #1b1b1b;border-radius:30px;background:#3A62C8}
.pf__clip{left:0;top:0;width:860px;height:1177px;overflow:hidden}
.pf__cut{left:170px;top:410px;width:520px;filter:drop-shadow(0 6px 14px rgba(10,20,70,.28))}

/* RBS */
.rbs{background:#fff;padding:150px 0 110px;text-align:center}
.rings{position:absolute;left:0;top:-64px;width:860px;z-index:6}
.rbs .scr{font-size:110px;color:#1d2433;margin-left:-120px}
.rbs .bod{font-size:80px;color:var(--pt);margin-top:-18px}
.rbs__q{display:inline-block;margin-top:40px;font-size:22px;line-height:1.7;color:var(--body);position:relative}
.rbs__q::before,.rbs__q::after{content:"";position:absolute;top:18px;width:34px;height:1.5px;background:#9fb0d6}
.rbs__q::before{left:-54px}.rbs__q::after{right:-54px}
.rbs__stage{position:relative;height:1030px;margin-top:50px}
.rbs__face{left:130px;top:0;width:600px;height:720px}
.rbs__eye{left:130px;top:760px;width:600px;height:240px}
.lb{position:absolute;z-index:4;background:var(--pill);color:#1d2433;font-size:18px;font-weight:700;padding:9px 20px;border-radius:999px;white-space:nowrap;box-shadow:0 4px 10px rgba(20,44,134,.12)}
.rbs__out{margin-top:30px;font-size:26px;line-height:1.55;color:var(--body)}
.rbs__out .x{display:block;font-family:'Bodoni Moda',serif;font-size:30px;color:var(--pt)}
.rbs__out strong{display:block;font-size:30px;font-weight:800;color:#1d2433}

/* TIME LINE */
.tl{padding:110px 0 80px;background:
 radial-gradient(closest-side,rgba(200,218,246,.55),transparent) 0 600px/700px 700px no-repeat,
 linear-gradient(#E3EBF7 1px,transparent 1px) 0 0/32px 32px,linear-gradient(90deg,#E3EBF7 1px,transparent 1px) 0 0/32px 32px,#F6F9FE}
.tl__head{text-align:center}
.tl__sel{display:inline-block;background:var(--pt);color:#fff;font-family:'Bodoni Moda',serif;font-style:italic;font-size:22px;letter-spacing:.06em;padding:6px 20px}
.tl__ko{margin-top:22px;font-size:50px;font-weight:900;letter-spacing:-.035em}
.tl__en{font-size:100px;color:var(--pt);margin-top:2px}
.tl__pill{display:inline-block;margin-top:26px;background:#fff;border-radius:999px;padding:14px 40px;font-size:25px;font-weight:800;box-shadow:0 8px 20px rgba(20,44,134,.12)}
.sg{position:relative;height:900px;margin-top:60px}
.sg__lb{position:absolute;top:0}
.sg.l .sg__lb{left:70px}.sg.r .sg__lb{right:70px;text-align:right}
.sg__en{font-size:56px;color:var(--pt)}
.sg__ko{margin-top:6px;font-size:20px;font-weight:800}
.sg__txt{position:absolute;top:650px;font-size:20px;line-height:1.85;color:var(--body)}
.sg.l .sg__txt{left:80px}.sg.r .sg__txt{right:80px;text-align:right}
.cap{position:absolute;z-index:5;font-family:'Bodoni Moda',serif;font-style:italic;font-size:18px;color:#fff;background:var(--pt);padding:4px 14px;letter-spacing:.04em}

/* CLOSING */
.cl{height:1290px;background:var(--pt);color:#fff;overflow:hidden;text-align:center;padding-top:100px}
.cl__hook{font-size:25px;font-weight:500;line-height:1.6;opacity:.95}
.cl__name{margin-top:14px;font-size:62px;font-weight:900;letter-spacing:-.035em}
.cl__pill{display:inline-block;margin-top:22px;background:#fff;color:var(--pt);border-radius:999px;padding:14px 56px;font-size:27px;font-weight:800}
.cl .bgword{left:-30px;top:420px;writing-mode:vertical-rl;transform:rotate(180deg);font-size:190px;color:transparent;-webkit-text-stroke:1.5px rgba(255,255,255,.22);letter-spacing:.02em}
.cl .scr{font-size:72px;color:#fff;position:absolute;z-index:6}
.disc{padding:26px 40px;background:var(--dk);color:rgba(255,255,255,.75);font-size:16px;line-height:1.6;text-align:center}
'''
heart='<img class="st" src="img/st_heart.png" style="{}">'
star='<img class="st" src="img/st_star.png" style="{}">'
def pol(img,l,t,w,h,r,pos='50% 35%',extra=''):
    size=''
    if '|' in pos: pos,sz=pos.split('|'); size=f';background-size:{sz}'
    return f'<div class="pol" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;transform:rotate({r}deg)"><i style="background-image:url(img/{img}.jpg);background-position:{pos}{size}"></i></div>{extra}'
def zoom(img,l,t,s,r):
    return f'<div class="zoom" style="left:{l}px;top:{t}px;width:{s}px;height:{s}px;transform:rotate({r}deg)"><i style="background-image:url(img/{img}.jpg)"></i></div>'

hero=f'''<section class="hero">
<div class="abs hero__strip"></div>
<div class="abs hero__small"><span>Amond</span><span>Real</span><span>Story</span><span>Nonhyeon</span></div>
<div class="abs hero__big">NATURAL</div>
<div class="abs hero__real">Real<span>&#8217;Story</span></div>
<p class="abs hero__en">A natural double eyelid line that balances uneven eyes — subtle enough for everyday life, clear enough to brighten a man&#8217;s first impression.</p>
<img class="abs hero__cut" src="img/hero_cut.png">
<div class="abs hero__eye" style="background-image:url(img/hero_eye_bw.jpg)"></div>
<div class="abs scr hero__sig">@amond</div>
<div class="abs hero__fade"></div>
<div class="abs hero__txt">
 <p class="hero__l1">티 나지 않게 자연스럽게, 짝눈은 균형 있게!</p>
 <h1 class="hero__h">남자 짝눈 ·<br>호감형 인상 완성!</h1>
 <span class="hero__tag">#자연유착 #눈매교정 #눈지방제거</span>
</div>
</section>'''

# ↓ v3 달력형 히어로 (위의 포스터형 hero를 덮어씀)
hero=f'''<section class="hero cal">
<div class="abs cal__band"></div>
<svg class="abs cal__wire" viewBox="0 0 860 170"><defs><linearGradient id="wire" x1="0" x2="1"><stop offset="0" stop-color="#6d6f75"/><stop offset=".35" stop-color="#fafafa"/><stop offset=".6" stop-color="#c9cbd0"/><stop offset="1" stop-color="#55575c"/></linearGradient><linearGradient id="hole" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0d0d"/><stop offset="1" stop-color="#3a3a3a"/></linearGradient></defs><rect x="7" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="13" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M13 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="25" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M25 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="65" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="71" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M71 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="83" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M83 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="123" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="129" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M129 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="141" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M141 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="181" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="187" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M187 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="199" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M199 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="239" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="245" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M245 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="257" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M257 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="297" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="303" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M303 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="315" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M315 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="355" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="361" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M361 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="373" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M373 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="413" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="419" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M419 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="431" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M431 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="471" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="477" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M477 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="489" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M489 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="529" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="535" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M535 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="547" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M547 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="587" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="593" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M593 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="605" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M605 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="645" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="651" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M651 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="663" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M663 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="703" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="709" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M709 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="721" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M721 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="761" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="767" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M767 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="779" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M779 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="819" y="118" width="34" height="30" rx="5" fill="url(#hole)"/><rect x="825" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M825 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/><rect x="837" y="40" width="10" height="104" rx="5" fill="none" stroke="url(#wire)" stroke-width="4"/><path d="M837 128 v12 a5 5 0 0 0 10 0 v-12" fill="none" stroke="#3b3b3b" stroke-width="4" opacity=".55"/></svg>
<div class="abs cal__h">Natural</div>
<span class="lab" style="left:40px;top:262px;font-size:22px">its</span>
<span class="lab" style="left:186px;top:154px;font-size:26px">amond&#8217;s</span>
<span class="lab" style="left:300px;top:240px;font-size:26px">line!</span>
<div class="abs cal__yr">D+(60)</div>
<span class="lab" style="left:640px;top:166px;font-size:22px">D-day</span>
<span class="lab" style="left:730px;top:252px;font-size:22px">nice guy</span>
<div class="abs cal__line" style="left:0;top:390px;width:860px;height:2px"></div>
<div class="abs cal__line" style="left:0;top:742px;width:860px;height:2px"></div>
<div class="abs cal__line" style="left:288px;top:318px;width:2px;height:800px"></div>
<div class="abs cal__line" style="left:584px;top:318px;width:2px;height:800px"></div>
<div class="abs cal__en" style="left:62px;top:335px;font-size:36px">before</div>
<div class="abs cal__en" style="left:316px;top:335px;font-size:36px">d-day</div>
<div class="abs cal__en" style="left:640px;top:335px;font-size:36px">2month</div>
<div class="abs cal__en" style="left:18px;top:418px;font-size:26px">07</div>
<div class="abs cal__en" style="left:18px;top:762px;font-size:26px">30</div>
<svg class="abs cal__star" style="left:250px;top:356px" viewBox="0 0 100 100"><polygon points="50,2 61.8,35.5 97.6,35.5 68.9,57.4 79.4,92 50,71 20.6,92 31.1,57.4 2.4,35.5 38.2,35.5" fill="#1C3AA9"/><text x="50" y="62" text-anchor="middle" font-family="Inter" font-weight="500" font-size="19" fill="#fff">60</text></svg>
<img class="abs cal__cut" src="img/hero_big.png">
<div class="abs cal__copy">&copy;<br>amond<br>real story</div>
<div class="cal__photo" style="left:46px;top:462px;width:250px;height:322px;transform:rotate(-2.5deg)"><i style="background-image:url(img/hc_before.jpg)"></i></div>
<div class="cal__photo" style="left:172px;top:662px;width:258px;height:322px;transform:rotate(3deg)"><i style="background-image:url(img/hc_after.jpg)"></i></div>
<span class="lab" style="left:240px;top:582px;font-size:40px">before</span>
<span class="lab" style="left:46px;top:818px;font-size:40px">after</span>
<span class="lab" style="left:150px;top:884px;font-size:26px">&#9829;</span>
<span class="lab ko" style="left:34px;top:968px;font-size:21px">티 나지 않게 자연스럽게, 짝눈은 균형 있게!</span>
<span class="lab" style="left:600px;top:744px;font-size:26px">&#9829;</span>
<span class="lab ko" style="left:648px;top:772px;font-size:38px">남자 짝눈</span>
<span class="lab ko" style="left:584px;top:834px;font-size:38px">호감형 인상</span>
<span class="lab ko" style="left:690px;top:896px;font-size:38px">완성!</span>
<span class="lab ko" style="left:520px;top:968px;font-size:21px">#자연유착 #눈매교정 #눈지방제거</span>
</section>'''

# ↓ v4 크럼플 페이퍼 프로필 포스터형 히어로 (위의 hero들을 덮어씀)
hero=f'''<section class="hero pf">
<svg class="abs pf__icon" viewBox="0 0 130 86" fill="none" stroke="#1C3AA9" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 50 C 38 18, 92 18, 116 50" fill="#fff"/><path d="M14 50 C 38 76, 92 76, 116 50" fill="#fff"/><path d="M20 40 C 44 10, 88 10, 112 38" stroke-width="2.4"/><circle cx="65" cy="50" r="17" fill="#1C3AA9"/><circle cx="71" cy="44" r="5" fill="#fff" stroke="none"/><path d="M30 30 l-8 -9 M48 22 l-4 -11 M65 19 v-12 M82 22 l4 -11 M100 30 l8 -9" stroke-width="2.6"/><path d="M8 66 q4 -4 8 0 M114 66 q4 -4 8 0" stroke="#8FB0EE" stroke-width="2.4"/></svg>
<div class="abs c pf__scr">Natural &amp; Balance</div>
<div class="abs c pf__title">REAL STORY</div>
<p class="abs c pf__l1">티 나지 않게 자연스럽게, 짝눈은 균형 있게!</p>
<h1 class="abs c pf__h">남자 짝눈 · <b>호감형 인상 완성!</b></h1>
<span class="pill" style="left:72px;top:452px">남자 짝눈</span><span class="pill" style="left:96px;top:502px">자연스러운 라인</span><span class="pill" style="right:72px;top:452px">호감형 인상</span><span class="pill" style="right:96px;top:502px">AMOND 논현</span><span class="pill" style="left:52px;top:1206px;width:176px">자연유착</span><span class="pill" style="left:245px;top:1206px;width:176px">눈매교정</span><span class="pill" style="left:438px;top:1206px;width:176px">눈지방제거</span><span class="pill" style="left:631px;top:1206px;width:176px">남자 눈성형</span>
<div class="abs pf__panel"></div>
<div class="abs pf__clip"><img class="abs pf__cut" src="img/hero_sticker.png"></div>
</section>'''

rbs=f'''<section class="rbs">
<img class="rings" src="img/rings_gray.png">
<div class="scr">Real</div><div class="bod">Before Selfie</div>
<p class="rbs__q">양쪽 눈 크기가 달라서 사진 찍을 때마다 신경 쓰였고<br>눈두덩이 두툼해서 졸리고 피곤해 보인다는 말을 자주 들었어요.<br>그렇다고 티 나는 쌍꺼풀은 부담스러웠어요.</p>
<div class="rbs__stage">
 {pol('rbs_face',130,0,600,720,0,'50% 38%')}
 <span class="lb" style="left:52px;top:300px">크기가 다른 짝눈</span>
 <span class="lb" style="right:40px;top:230px">두툼한 눈두덩</span>
 <span class="lb" style="right:58px;top:370px">졸려 보이는 눈매</span>
 {pol('rbs_eye',130,760,600,240,0,'50% 50%')}
</div>
<div class="rbs__out">아몬드 논현 남자 눈성형<span class="x">×</span><strong>자연유착 &amp; 눈매교정 &amp; 눈지방제거</strong></div>
</section>'''

stages=[
 ('l','Before','수술 전','pair',('b1','40% 35%'),('b2','50% 30%'),
  '양쪽 눈 크기가 달라서 <b class="h">짝눈이 늘 신경 쓰였어요.</b><br>눈두덩도 두툼해서 피곤해 보인다는 말을 자주 들었고요.<br>남자라 <b class="h">티 나는 쌍꺼풀은 부담스러웠는데,</b><br>상담 때 자연스러운 라인을 제안해 주셔서<br><b class="h">아몬드성형외과 논현점</b>으로 결정했어요!'),
 ('r','D-day','수술 당일','zoom',('d1','50% 32%'),('d_eye',None),
  '생각보다 수술이 금방 끝나서 놀랐어요!<br>아직 붓기는 있지만 <b class="h">눈 뜨는 게 한결 가벼워진 느낌</b>이에요.<br><b class="h">양쪽 눈 크기도 비슷해진 것 같아서</b> 기대돼요 😊'),
 ('l','7Day','수술 7일차','pair',('w1','50% 30%'),('w2','50% 35%'),
  '일주일 지나니까 붓기가 많이 빠졌어요.<br><b class="h">라인이 얇고 자연스러워서 회사에서도 티가 거의 안 나요.</b><br>일상생활도 무리 없이 하고 있어요 👍'),
 ('r','1Month','수술 한달차','pair',('m1','50% 30%'),('m2','50% 32%'),
  '한 달 지나니까 <b class="h">짝눈이었던 게 거의 느껴지지 않아요.</b><br>눈두덩이 가벼워져서 인상이 훨씬 또렷해졌고<br>주변에서 <b class="h">“요즘 인상 좋아 보인다”</b>는 말을 많이 들어요 😄'),
 ('l','2Month','수술 두달차','zoom',('mm1','42% 46%|175%'),('mm_eye',None),
  '두 달째, 이제 완전히 원래 제 눈 같아요!<br><b class="h">부담스럽지 않은 자연스러운 라인에 호감형 인상까지</b><br>남자 눈성형 고민하시는 분들께 추천드려요 😍'),
]
sg=[]
for k,(side,en,ko,kind,A,B,txt) in enumerate(stages):
    lb=f'<div class="sg__lb"><div class="sg__en bod">{en}</div><div class="sg__ko">{ko}</div></div>'
    if kind=='pair':
        body=pol(A[0],70,120,340,420,-3,A[1])+pol(B[0],450,180,340,420,3,B[1])
        if k%2==0: body+=f'<img class="clip" src="img/paperclip.png" style="left:330px;top:92px;width:70px;transform:rotate(18deg)">'
        else: body+=f'<img class="clip" src="img/binder.png" style="left:60px;top:84px;width:96px;transform:rotate(-10deg)">'
    else:
        if side=='r':
            body=pol(A[0],420,110,380,480,2.5,A[1])+zoom(B[0],250,330,220,-6)+'<span class="cap" style="left:268px;top:560px;transform:rotate(-6deg)">Eye Zoom</span>'
            body+='<img class="clip" src="img/binder.png" style="left:404px;top:72px;width:100px;transform:rotate(-12deg)">'
        else:
            body=pol(A[0],70,110,380,480,-2.5,A[1])+zoom(B[0],390,330,220,6)+'<span class="cap" style="left:430px;top:560px;transform:rotate(6deg)">Eye Zoom</span>'
            body+='<img class="clip" src="img/paperclip.png" style="left:370px;top:82px;width:70px;transform:rotate(18deg)">'
    dec = heart.format('right:90px;top:8px;width:78px;transform:rotate(10deg)') if side=='l' else star.format('left:90px;top:10px;width:70px;transform:rotate(-8deg)')
    sg.append(f'<div class="sg {side}">{dec}{lb}{body}<p class="sg__txt">{txt}</p></div>')
tl=f'''<section class="tl"><div class="tl__head"><span class="tl__sel">SELFIE</span>
<div class="tl__ko">아몬드 논현</div><div class="tl__en bod">Time Line</div>
<span class="tl__pill">자연유착 &amp; 눈매교정 &amp; 눈지방제거</span></div>
{"".join(sg)}</section>'''

cl=f'''<section class="cl">
<div class="abs bod bgword">BALANCE</div>
<p class="cl__hook">짝짝이 눈, 두툼하고 졸려 보이던 눈매까지<br>부담스럽지 않은 자연스러운 라인으로 호감형 인상 완성</p>
<div class="cl__name">아몬드성형외과 논현</div>
<span class="cl__pill">자연유착 · 눈매교정 · 눈지방제거</span>
{pol('cl_after',330,440,460,600,2,'50% 30%')}
<img class="clip" src="img/binder.png" style="left:700px;top:392px;width:110px;transform:rotate(14deg)">
<div class="scr" style="left:640px;top:960px">After</div>
<div class="scr" style="left:70px;top:700px">Before</div>
{pol('cl_before',50,800,290,360,-5,'50% 38%')}
<svg class="abs" viewBox="0 0 140 110" style="left:300px;top:640px;width:110px;z-index:6"><path d="M10 100 C 30 40, 80 14, 128 18" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/><path d="M114 8 L130 18 L116 31" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>
{heart.format('left:40px;top:560px;width:100px;transform:rotate(-12deg)')}
{star.format('left:730px;top:1110px;width:80px;transform:rotate(10deg)')}
</section>
<div class="disc">※ 본 후기는 실제 환자분의 동의를 받아 게재하였으며,<br>개인에 따라 붓기·멍·비대칭 등 부작용이 발생할 수 있습니다.</div>'''

html=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>아몬드 논현 REAL STORY - R이영준님</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Yellowtail&family=DM+Serif+Display&family=Inter:wght@300;500;600&family=Abril+Fatface&family=Bodoni+Moda:ital,wght@0,500;1,500&display=block">
<style>{CSS}</style></head><body>{hero}{rbs}{tl}{cl}</body></html>'''
open(OUT,'w').write(html)
