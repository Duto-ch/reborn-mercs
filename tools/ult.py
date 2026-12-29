"""총공격 그림을 한 장으로: site/art/ult.webp, ult.json. 재료는 art/drafts/effects/총공격/의 fx(충격)와 sky_a(황금 달과 구름)"""
import json
from PIL import Image
D='art/drafts/effects/총공격/';m=json.load(open(D+'fx.json'));im=Image.open(D+'fx.webp').convert('RGBA');sky=Image.open(D+'sky_a.webp').convert('RGBA')
W=1024;x=0;y=sky.height+1;h=0;out={'sky':json.load(open(D+'sky.json'))['a']};L=[]
for n in('boom','pop'):
    out[n]={'s':round(m[n]['s'],4),'f':[]}
    for a,b,w,v,ox,oy in m[n]['f']:
        if x+w>W:x=0;y+=h+1;h=0
        L.append((im.crop((a,b,a+w,b+v)),x,y));out[n]['f'].append([x,y,w,v,ox,oy]);x+=w+1;h=max(h,v)
A=Image.new('RGBA',(W,y+h));A.paste(sky,(0,0))
for i,a,b in L:A.paste(i,(a,b))
A.save('site/art/ult.webp',lossless=True,method=6);json.dump(out,open('site/art/ult.json','w'),separators=(',',':'));print(A.size)
