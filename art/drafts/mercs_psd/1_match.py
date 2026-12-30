"""지금 용병 몸(site/art)과 방패 없는 원본 몸(RTD의 psd-import/data/bodies, psd-export)을 맞대어 다른 도트를 찾는다. 저장소 맨 위에서: sh tools/sources.sh, pip install psd-tools 뒤 1_match.py(약 25초) → build/cmp.pkl"""
import json,re,os,pickle
from PIL import Image;import numpy as np
from psd_tools import PSDImage
S='build/';DR='.sources/RTD/docs/drafts/';d=json.load(open('site/art/art.json'));fr=d['fr'];A=[Image.open(f'site/art/a{p}.webp').convert('RGBA') for p in range(3)]
old={}
for G in PSDImage.open(DR+'psd-export/characters_weapons.psd'):
    if G.is_group() and '몸' in G.name:
        for h in G:
            for l in h:
                m=re.search(r'\((\w+)\)',l.name)
                if m:old[m[1]]=l.topil().convert('RGBA')
def cv(im,x,y):
    C=Image.new('RGBA',(64,64));C.paste(im,(x,y));q=np.array(C);q[q[...,3]==0]=0;return q
res={}
for i,c in d['chars'].items():
    src=[('예전',old[i])];p=DR+f'psd-import/data/bodies/{i}.png'
    if os.path.exists(p):src.insert(0,('고친',Image.open(p).convert('RGBA')))
    seen=[];best=None
    for k in c['idle']:
        f=fr[f'c/{i}/{k}']
        if f in seen:continue
        seen.append(f);t=cv(A[f[0]].crop((f[1],f[2],f[1]+f[3],f[2]+f[4])),20,20)
        for nm,o in src:
            o=o.crop(o.getbbox())
            for fl in (0,1):
                oo=o.transpose(Image.FLIP_LEFT_RIGHT) if fl else o
                for dx in range(-7,8):
                    for dy in range(-7,8):
                        q=cv(oo,20+dx,20+dy);e=int((q!=t).any(-1).sum())
                        if best is None or e<best[0]:best=(e,nm,k,q,t)
    res[i]=best
pickle.dump(res,open(S+'cmp.pkl','wb'))
print(' '.join(f"{d['chars'][i]['n']}/{i}:{r[1]}{r[0]}@{r[2]}" for i,r in res.items()))
W=Image.new('RGBA',(10*90,7*32),(235,224,203,255))
for n,(i,r) in enumerate(res.items()):
    e,_,_,q,t=r;D=(q!=t).any(-1);v=np.zeros_like(t);v[D]=t[D];v[D&(t[...,3]==0)]=(255,0,255,255)
    for j,a in enumerate((t,q,v)):W.alpha_composite(Image.fromarray(a).crop((14,14,44,46)),(n%10*90+j*30,n//10*32))
W.resize((1800,448),0).save(S+'cmp.png')
