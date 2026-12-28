# 사용: node psd_layers.cjs <index.html 절대경로> <출력폴더>  →  python3 build_psd.py <출력폴더> <저장할.psd>  (pip install psd-tools)
import json,sys
from PIL import Image
from psd_tools import PSDImage
from psd_tools.api.layers import PixelLayer,Group
D=sys.argv[1];OUT=sys.argv[2]
m=json.load(open(D+'/manifest.json'))
REN={'abs pf__panel':'블루 박스','도형 abs pf__icon':'눈 아이콘','도형 abs':'화살표','이미지 hero_sticker.png':'인물 스티커 (어깨 생성 합성)',
     '이미지 st_heart.png':'젤리하트 스티커','이미지 st_star.png':'반짝이 스티커','이미지 paperclip.png':'클립','이미지 binder.png':'집게',
     '이미지 folder_a.png':'3D 폴더 A','이미지 folder_b.png':'3D 폴더 B','이미지 folder_c.png':'3D 폴더 C'}
psd=PSDImage.new('RGB',(m['width'],m['height']),color=(255,255,255))
groups={};order=[]
for L in m['layers']:
    groups.setdefault(L['group'],[]).append(L)
    if L['group'] not in order:order.append(L['group'])
def add(parent,L):
    im=Image.open(L['file']).convert('RGBA');bb=im.getbbox()
    if not bb:return
    im=im.crop(bb);name=REN.get(L['name'],L['name'])
    if L['bg']:name='배경'
    ly=PixelLayer.frompil(im,parent,name='L',top=L['top']+bb[1],left=L['left']+bb[0]);ly.name=name
for gname in order:
    g=Group.new(psd,name='G',open_folder=False);g.name=gname
    subs={};sorder=[]
    for L in groups[gname]:
        k=L.get('sub','')
        if k and k not in subs: sorder.append(k)
        subs.setdefault(k,[]).append(L)
    for L in subs.get('',[]):
        if L['bg']: add(g,L)
    for k in sorder:
        sg=Group.new(g,name='G',open_folder=False);sg.name=k
        for L in subs[k]: add(sg,L)
    for L in subs.get('',[]):
        if not L['bg']: add(g,L)
psd.save(OUT)
print('saved')
