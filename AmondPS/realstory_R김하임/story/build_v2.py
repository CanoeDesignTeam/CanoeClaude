# R김하임 리얼스토리 → 인스타 스토리 v2 (1080x1920) / 피치 다이어리 컨셉 (스프링링·집게·클립·폴라로이드·스크립트)
import sys
OUT=sys.argv[1] if len(sys.argv)>1 else 'story_v2.html'
INK='#4a3029'; CO='#E0644A'; CO2='#EC8A73'
NOISE=("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'>"
       "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/>"
       "<feColorMatrix values='0 0 0 0 .55  0 0 0 0 .35  0 0 0 0 .3  0 0 0 .09 0'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")

def img(src,l,t,w,name,r=0,z=1,extra=''):
    return f'<img class="abs" data-name="{name}" src="img/{src}" style="left:{l}px;top:{t}px;width:{w}px;transform:rotate({r}deg);z-index:{z};{extra}">'

def pola(src,tag,l,t,pw,ph,r,z,pos='50% 20%',b=22,bb=22):
    return (f'<div class="pol" data-name="{tag} 폴라로이드 프레임" style="left:{l}px;top:{t}px;width:{pw+b*2}px;height:{ph+b+bb}px;transform:rotate({r}deg);z-index:{z}"></div>'
            f'<div class="polimg" style="left:{l+b}px;top:{t+b}px;width:{pw}px;height:{ph}px;transform-origin:{pw/2+b- b}px {ph/2+ (b+bb)/2 - b}px;transform:rotate({r}deg);z-index:{z}">'
            f'<img data-name="{tag} 사진" src="img/{src}" style="object-position:{pos}"></div>')

html=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Pinyon+Script&family=Cormorant+Garamond:wght@600;700&display=block">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:Pretendard,sans-serif;word-break:keep-all;-webkit-font-smoothing:antialiased}}
.st{{position:relative;width:1080px;height:1920px;overflow:hidden;background:url("{NOISE}"),radial-gradient(120% 70% at 50% 18%,#FBDCD2 0%,#F7CDBF 55%,#F2BBAA 100%)}}
.abs{{position:absolute}}
.scr{{position:absolute;font-family:'Pinyon Script',cursive;color:{CO2};line-height:1;white-space:nowrap}}
.t1{{position:absolute;left:0;right:0;text-align:center;font:600 40px/1.3 Pretendard;color:{INK};letter-spacing:-.04em}}
.t2{{position:absolute;left:0;right:0;text-align:center;font:800 76px/1.15 Pretendard;color:{CO};letter-spacing:-.055em}}
.tagbar{{position:absolute;left:50%;transform:translateX(-50%);white-space:nowrap;background:{CO};color:#fff;font:700 38px/1 Pretendard;letter-spacing:-.04em;padding:18px 34px;border-radius:6px;box-shadow:0 8px 18px rgba(170,70,45,.18)}}
.pol{{position:absolute;background:#fff;box-shadow:0 22px 40px rgba(150,70,50,.25),0 3px 8px rgba(150,70,50,.12)}}
.polimg{{position:absolute;overflow:hidden}}
.polimg img{{width:100%;height:100%;object-fit:cover;display:block}}
.mini{{position:absolute;font:600 30px/1 'Cormorant Garamond',serif;letter-spacing:.32em;color:{CO2};white-space:nowrap}}
</style></head><body><div class="st">
{img('rings.png',-10,-46,1100,'스프링링',0,5)}
<div class="scr" data-name="Amond Real Story" style="left:0;right:0;text-align:center;top:128px;font-size:64px;color:{INK}">Amond Real Story</div>
<div class="t1" data-name="서브 카피" style="top:224px">두툼한 소시지 라인은 얇게, 짝눈은 균형 있게!</div>
<div class="t2" data-name="메인 카피" style="top:290px">상큼 발랄 이미지로 CHANGE<img src="img/jheart.png" style="width:78px;vertical-align:-6px;margin-left:8px"></div>
<div class="tagbar" data-name="해시태그 바" style="top:404px">#자연유착 재수술 &nbsp;#비절개눈매교정 &nbsp;#짝눈개선</div>
{img('peach.png',58,100,96,'복숭아 스티커',-14,6)}
<div class="scr" data-name="Before 스크립트" style="left:52px;top:520px;font-size:128px;transform:rotate(-6deg)">Before</div>
<svg class="abs" data-name="점선 화살표" viewBox="0 0 300 240" style="left:390px;top:524px;width:290px;z-index:1"><path d="M10 52 C 120 -10, 250 20, 270 190" fill="none" stroke="{CO2}" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round"/><path d="M248 172 L272 200 L288 166" fill="none" stroke="{CO2}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>
{pola('cl_before.jpg','Before',34,664,440,550,-5,2,'50% 22%')}
{img('clip.png',344,600,124,'클립',-4,7)}
{pola('cl_after.jpg','After',396,730,600,750,3.5,3,'50% 18%')}
{img('binder.png',852,664,154,'집게',14,8)}
{img('tape.png',-40,1236,190,'마스킹테이프',-40,4)}
<div class="scr" data-name="After 스크립트" style="right:84px;top:1548px;font-size:124px;color:{CO};transform:rotate(-5deg);z-index:6">After</div>
{img('jheart.png',96,1370,96,'젤리하트 1',-14,6)}
{img('jheart.png',236,1470,66,'젤리하트 2',12,6)}
<div class="mini" data-name="하단 영문" style="left:0;right:0;text-align:center;top:1846px;opacity:.75">AMOND NONHYEON · REAL STORY</div>
</div></body></html>'''
open(OUT,'w').write(html)
