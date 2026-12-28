# R김하임 리얼스토리 → 인스타 스토리 (1080x1920) / 피치 테마 / 하단 버튼 영역 여유
import sys
OUT=sys.argv[1] if len(sys.argv)>1 else 'story.html'
INK='#3b2a26'; CO='#D9664B'; CO2='#E8826A'; PK='#FCE7DF'; SQ='#F3B19C'

def heart(l,t,s,c,op=1,r=0):
    return (f'<svg class="abs" data-name="하트" viewBox="0 0 100 90" style="left:{l}px;top:{t}px;width:{s}px;opacity:{op};transform:rotate({r}deg)">'
            f'<path d="M50 88 C20 66 2 48 2 27 C2 12 14 2 28 2 C38 2 46 8 50 16 C54 8 62 2 72 2 C86 2 98 12 98 27 C98 48 80 66 50 88Z" fill="{c}"/></svg>')

def pola(img,l,t,w,h,inner,label,lcls,z,iw2=125,cx=50,ty=0):
    il,it,iw,ih=inner; tag='Before' if lcls=='b' else 'After'
    return (f'<div class="pola" data-name="{tag} 폴라로이드 프레임" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;z-index:{z}"></div>'
            f'<div class="sqw" style="left:{l+il}px;top:{t+it}px;width:{iw}px;height:{ih}px;z-index:{z}">'
            f'<div class="sq" data-name="{tag} 사진 배경"></div>'
            f'<img src="img/{img}_cut.png" data-name="{tag} 인물 누끼" style="width:{iw2}%;height:auto;left:{cx}%;top:{ty}px"></div>'
            f'<div class="lb {lcls}" data-name="{tag} 텍스트" style="z-index:{z};{'left' if lcls=='b' else 'left'}:{l+32 if lcls=='b' else l}px;{'' if lcls=='b' else f'width:{w-32}px;text-align:right;'}top:{t+h-(102 if lcls=='b' else 100)}px">{label}</div>')

html=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600;1,700&display=block">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:Pretendard,sans-serif;word-break:keep-all;-webkit-font-smoothing:antialiased}}
.st{{position:relative;width:1080px;height:1920px;overflow:hidden;background:linear-gradient(180deg,#FFF7F2 0%,#FDE6DC 30%,#F8C3AE 62%,#F2A58B 100%)}}
.abs{{position:absolute}}
.mq{{position:absolute;left:38px;white-space:nowrap;font:600 60px/1 'Cormorant Garamond',serif;letter-spacing:.42em}}
.ttl{{position:absolute;left:0;right:0;top:178px;text-align:center;font:800 66px/1.28 Pretendard;color:{CO};letter-spacing:-.045em}}
.pola{{position:absolute;background:#fff;box-shadow:0 18px 40px rgba(160,80,55,.22),0 2px 6px rgba(160,80,55,.12)}}
.sqw{{position:absolute;overflow:hidden}}.sq{{position:absolute;inset:0;background:{SQ}}}
.sqw img{{position:absolute;left:50%;top:0;height:100%;transform:translateX(-50%)}}
.lb{{position:absolute;font:700 76px/1 'Cormorant Garamond',serif;letter-spacing:.02em}}
.lb.b{{color:{INK}}}
.lb.a{{color:{CO};font-style:italic}}
.side{{position:absolute;left:606px;top:600px;text-align:center;width:460px;font:800 50px/1.36 Pretendard;color:{INK};letter-spacing:-.05em}}
.side b{{color:{CO}}}
.pill{{position:absolute;right:{1080-382}px;height:90px;padding:0 42px;border-radius:999px;background:#fff;display:flex;align-items:center;font:700 42px/1 Pretendard;color:{INK};letter-spacing:-.04em;box-shadow:0 8px 18px rgba(160,80,55,.12)}}
.stk{{position:absolute;filter:drop-shadow(0 6px 10px rgba(160,80,55,.2))}}
</style></head><body><div class="st">
<div class="mq" data-name="상단 영문 띠" style="top:46px;color:#F6CFC1">AMOND NONHYEON #REAL STORY</div>
<div class="mq" data-name="하단 영문 띠" style="top:1830px;color:rgba(255,255,255,.42)">AMOND NONHYEON #REAL STORY</div>
{heart(860,390,84,'#F9D2C3')}{heart(700,470,70,'#FBDCD0',1,-8)}{heart(812,800,40,'#FFFFFF',.75)}{heart(70,1135,34,'#FFFFFF',.95)}
{heart(96,1560,104,'#FBD5C6',.95,-6)}{heart(480,1690,56,'#FFE3D8',.9)}{heart(910,1660,108,'#FBD5C6',.9,8)}
<div class="ttl" data-name="타이틀">두툼한 소시지 라인은 얇게,<br>짝눈은 균형 있게!</div>
{pola('cl_before',66,388,526,620,(30,30,466,474),'Before','b',2,104,50,0)}
<div class="side" data-name="서브 문구">상큼 발랄<br>이미지로 <b>CHANGE</b> ♡</div>
{pola('cl_after',392,860,616,730,(28,28,560,566),'After','a',3,108,50,0)}
<div class="pill" style="top:1188px" data-name="해시태그 자연유착 재수술">자연유착 재수술</div>
<div class="pill" style="top:1306px" data-name="해시태그 비절개눈매교정">비절개눈매교정</div>
<div class="pill" style="top:1424px" data-name="해시태그 짝눈개선">짝눈개선</div>
<img class="stk" data-name="복숭아 스티커 1" src="img/st_peach.png" style="left:930px;top:770px;width:96px;transform:rotate(12deg);z-index:4">
<img class="stk" data-name="복숭아 스티커 2" src="img/st_peach.png" style="left:40px;top:330px;width:78px;transform:rotate(-14deg)">
</div></body></html>'''
open(OUT,'w').write(html)
