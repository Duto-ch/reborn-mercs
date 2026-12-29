"""총공격 2차 시안의 충격 이펙트를 skills/cand 에서 뽑아 한 장으로: python3 art/drafts/effects/총공격/fx.py"""
import json
from PIL import Image
P={'slam':('px-impacts/ground-slam',1.3),'boom':('px-explosions/big-explosion',1.5),'bolt':('px-lightning/thunderclap',1.2),'pop':('px-explosions/small-explosion',.7)}
c=json.load(open('skills/cand.json'));pg={};out={};L=[]
for n,(k,s) in P.items():
    m=c['fx'][k];im=pg.setdefault(m['pg'],Image.open(f"skills/cand/{m['pg']}.webp").convert('RGBA'));F=c['fr'][k];st=2 if m['ms']<40 else 1
    F=F[:int(s*1000/m['ms'])][::st];out[n]={'s':m['ms']*st/1000,'f':[]};L+=[(n,f,im.crop((f[1],f[2],f[1]+f[3],f[2]+f[4]))) for f in F]
W=2048;x=y=h=0;pos=[]
for n,f,i in L:
    if x+i.width>W:x=0;y+=h+1;h=0
    pos.append((x,y));out[n]['f'].append([x,y,i.width,i.height,f[5],f[6]]);x+=i.width+1;h=max(h,i.height)
A=Image.new('RGBA',(W,y+h))
for (x,y),(n,f,i) in zip(pos,L):A.paste(i,(x,y))
A.save('art/drafts/effects/총공격/fx.webp',lossless=True);json.dump(out,open('art/drafts/effects/총공격/fx.json','w'));print(A.size,{k:len(v['f']) for k,v in out.items()})
