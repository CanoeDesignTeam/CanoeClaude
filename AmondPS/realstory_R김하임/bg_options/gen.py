import sys
V=sys.argv[1]
TXT1='예전에 쌍꺼풀 수술을 했는데<br><b>라인이 두툼하게 자리 잡으면서 소시지 눈</b>이 됐어요.<br>양쪽 높이도 달라서 짝눈이 더 도드라져 보였고요 😢<br>재수술이라 고민이 많았는데,<br><b>상담 때 원인부터 꼼꼼하게 설명해 주셔서</b><br><b>아몬드성형외과 논현점</b>으로 결정했어요!'
TXT2='재수술이라 걱정을 많이 했는데 생각보다 금방 끝났어요!<br>아직 붓기는 있지만 <b>라인이 얇아진 게 확실히 느껴져요.</b><br><b>양쪽 높이도 맞춰진 것 같아서</b> 붓기 빠질 날만 기다리는 중이에요 😆'
css='''
*{margin:0;padding:0;box-sizing:border-box}
body{width:860px;font-family:Pretendard,sans-serif;word-break:keep-all;-webkit-font-smoothing:antialiased}
.sec{position:relative;width:860px;height:1940px;overflow:hidden;background:#FCEAE6}
.abs{position:absolute}
.lbl{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:64px;color:#E8826A;line-height:1}
.sub{font-size:21px;font-weight:700;color:#3b2a26;margin-top:6px}
.pol{position:absolute;background:#fff;padding:12px;box-shadow:0 10px 22px rgba(150,80,60,.16);z-index:2}
.pol i{display:block;width:100%;height:100%;background-size:cover;background-position:50% 35%}
.txt{position:absolute;font-size:20px;line-height:1.85;color:#5a413b;z-index:2}
.txt b{color:#E0694E;font-weight:700}
.st{position:absolute;z-index:3;filter:drop-shadow(0 6px 8px rgba(150,80,60,.18))}
'''
# --- 변형별 배경/데코
deco=''
if V=='A':   # 다이어리 속지: 줄노트 + 여백선 + 펀칭 + 날짜 스탬프
    css+='''.sec{background:#FFF4F0 repeating-linear-gradient(transparent 0 43px,#F6D3CA 43px 44px)}
.margin{left:84px;top:0;bottom:0;width:6px;border-left:1.5px solid #F2A291;border-right:1.5px solid #F2A291;opacity:.7}
.hole{left:26px;width:26px;height:26px;border-radius:50%;background:#F3D2C9;box-shadow:inset 0 3px 4px rgba(150,80,60,.25)}
.stamp{width:132px;height:132px;border-radius:50%;border:3px solid #E8826A;color:#E8826A;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:'Cormorant Garamond',serif;font-weight:700;letter-spacing:.08em;opacity:.85;transform:rotate(-12deg)}
.stamp::before{content:"";position:absolute;inset:6px;border-radius:50%;border:1.5px dashed #E8826A}
.stamp b{font-size:34px;line-height:1}.stamp small{font-size:14px;margin-top:4px}
.date{font-family:'Caveat',cursive;font-size:30px;color:#C9806E}'''
    deco+='<div class="abs margin"></div>'+''.join(f'<div class="abs hole" style="top:{y}px"></div>' for y in range(120,1900,240))
    deco+='<div class="abs stamp" style="left:300px;top:22px"><b>REAL</b><small>BEFORE</small></div>'
    deco+='<div class="abs stamp" style="left:420px;top:1000px;transform:rotate(10deg)"><b>D-DAY</b><small>SURGERY</small></div>'
elif V=='B': # 모눈 + 수채 블롭 + 손그림 낙서
    css+='''.sec{background:
 radial-gradient(closest-side,rgba(248,180,160,.55),transparent) 20px 120px/520px 520px no-repeat,
 radial-gradient(closest-side,rgba(255,206,180,.6),transparent) 380px 260px/520px 480px no-repeat,
 radial-gradient(closest-side,rgba(248,180,160,.5),transparent) 330px 1060px/560px 520px no-repeat,
 radial-gradient(closest-side,rgba(255,206,180,.55),transparent) 0px 1200px/500px 480px no-repeat,
 linear-gradient(#F6D9D1 1px,transparent 1px) 0 0/32px 32px,
 linear-gradient(90deg,#F6D9D1 1px,transparent 1px) 0 0/32px 32px,#FFF5F1}
.dd{position:absolute;z-index:3;fill:none;stroke:#E8826A;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}'''
    spark='<path d="M20 2 C21 13 27 19 38 20 C27 21 21 27 20 38 C19 27 13 21 2 20 C13 19 19 13 20 2Z"/>'
    heart='<path d="M20 34 C6 24 2 16 6 10 C10 4 17 6 20 12 C23 6 30 4 34 10 C38 16 34 24 20 34Z"/>'
    deco+=f'<svg class="dd" viewBox="0 0 40 40" style="left:380px;top:70px;width:46px">{spark}</svg>'
    deco+=f'<svg class="dd" viewBox="0 0 40 40" style="left:430px;top:40px;width:26px">{spark}</svg>'
    deco+=f'<svg class="dd" viewBox="0 0 40 40" style="left:770px;top:690px;width:44px">{heart}</svg>'
    deco+='<svg class="dd" viewBox="0 0 200 60" style="left:60px;top:605px;width:200px"><path d="M4 40 C40 10 80 55 120 30 S180 20 196 34"/><path d="M182 22 L196 34 L178 42"/></svg>'
    deco+=f'<svg class="dd" viewBox="0 0 40 40" style="left:90px;top:1060px;width:40px">{spark}</svg>'
    deco+=f'<svg class="dd" viewBox="0 0 40 40" style="left:60px;top:1700px;width:42px">{heart}</svg>'
    deco+='<svg class="dd" viewBox="0 0 220 110" style="left:598px;top:976px;width:220px;stroke-dasharray:6 8"><ellipse cx="110" cy="55" rx="104" ry="48" transform="rotate(-4 110 55)"/></svg>'
elif V=='C': # 스티커 데코 + 도트 + 대형 워터마크
    css+='''.sec{background:radial-gradient(#F7D2C8 2.2px,transparent 2.6px) 0 0/34px 34px,#FFF2EE}
.wm{font-family:'Pinyon Script',cursive;font-size:330px;color:rgba(240,150,125,.16);line-height:1;white-space:nowrap}
.chk{position:absolute;z-index:4;width:150px;height:40px;background:repeating-conic-gradient(rgba(240,140,115,.55) 0 25%,rgba(255,255,255,.75) 0 50%) 0 0/20px 20px;box-shadow:0 1px 3px rgba(150,80,60,.18)}'''
    deco+='<div class="abs wm" style="left:330px;top:500px">Before</div><div class="abs wm" style="left:-40px;top:1500px">D-day</div>'
    deco+='<img class="st" src="img/st_ribbon.png" style="left:56px;top:148px;width:140px;transform:rotate(-14deg)">'
    deco+='<img class="st" src="img/st_peach.png" style="left:720px;top:150px;width:110px;transform:rotate(12deg)">'
    deco+='<img class="st" src="img/st_heart.png" style="left:700px;top:640px;width:90px;transform:rotate(-10deg)">'
    deco+='<span class="chk" style="left:560px;top:1082px;transform:rotate(5deg)"></span>'
    deco+='<img class="st" src="img/st_heart.png" style="left:40px;top:1060px;width:80px;transform:rotate(14deg)">'
    deco+='<img class="st" src="img/st_peach.png" style="left:52px;top:1740px;width:90px;transform:rotate(-12deg)">'
body=f'''
<div class="abs" style="left:110px;top:40px"><div class="lbl">Before</div><div class="sub">수술 전</div></div>
<div class="pol" style="left:110px;top:150px;width:320px;height:390px;transform:rotate(-3deg)"><i style="background-image:url(img/b1.jpg)"></i></div>
<div class="pol" style="left:470px;top:225px;width:320px;height:390px;transform:rotate(3deg)"><i style="background-image:url(img/b2.jpg)"></i></div>
{'' if V=='C' else '<img class="st" src="img/paperclip.png" style="left:380px;top:130px;width:90px;transform:rotate(-70deg)">'}
<p class="txt" style="left:130px;top:680px">{TXT1}</p>
<div class="abs" style="right:70px;top:1000px;text-align:right"><div class="lbl">D-day</div><div class="sub">수술 당일</div></div>
<div class="pol" style="left:110px;top:1110px;width:320px;height:390px;transform:rotate(-3deg)"><i style="background-image:url(img/d1.jpg)"></i></div>
<div class="pol" style="left:470px;top:1095px;width:320px;height:390px;transform:rotate(2deg)"><i style="background-image:url(img/d2.jpg)"></i></div>
{'' if V=='C' else '<img class="st" src="img/binder.png" style="left:120px;top:1060px;width:100px;transform:rotate(-10deg)">'}
<p class="txt" style="right:70px;top:1570px;text-align:right">{TXT2}</p>'''
html=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Pinyon+Script&family=Caveat:wght@500&family=Cormorant+Garamond:wght@500;700&display=block">
<style>{css}</style></head><body><section class="sec">{deco}{body}</section></body></html>'''
open(f'opt_{V}.html','w').write(html)
