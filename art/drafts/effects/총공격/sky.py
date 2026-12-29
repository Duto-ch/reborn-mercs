"""PixelLab 원본(하늘/)에서 층을 뽑아 테마마다 한 장으로: 달, 구름 넷, 구름 띠. 칸 자리는 sky.json"""
import json
import numpy as np
from PIL import Image
from scipy import ndimage
D='/home/user/merc-idle/art/drafts/effects/총공격/';S=D+'하늘/'
B=np.array([0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5]).reshape(4,4)/16+1/32;J={}
def hard(im):
    a=np.array(im.convert('RGBA'));a[...,3]=np.where(a[...,3]>110,255,0);return Image.fromarray(a)
for v,(m,t) in dict(a=(2,(.74,.6,.74)),b=(1,(.74,.86,.92)),c=(3,(1,1,1))).items():
    P=[];im=hard(Image.open(S+f'달구름/moon_{v}{m}.png'));P.append(im.crop(im.getbbox()))
    c=hard(Image.open(S+f'달구름/cloud_{v}.png'));a=np.array(c);l,n=ndimage.label(ndimage.binary_dilation(a[...,3]>0,iterations=2))
    bs=sorted([s for s in ndimage.find_objects(l) if (s[0].stop-s[0].start)*(s[1].stop-s[1].start)>2500],key=lambda s:s[0].start);assert len(bs)==4,(v,len(bs))
    P+=[Image.fromarray(a[s]) for s in bs]
    b=Image.open(S+f'bank_{v}.png').convert('RGBA');y0=b.getbbox()[1];a=np.array(b.crop((0,y0,396,y0+92))).astype(float);a[...,:3]*=t;h,w=a.shape[:2]
    k=np.clip((h-1-np.arange(h)[:,None])/40,0,1);a[...,3]=np.where((a[...,3]>127)&(k>np.tile(B,(h//4+1,w//4+1))[:h,:w]),255,0);P.append(Image.fromarray(a.round().astype('uint8')))
    y=0;J[v]=[]
    for p in P:J[v].append([0,y,p.width,p.height]);y+=p.height+1
    o=Image.new('RGBA',(396,y))
    for p,q in zip(P,J[v]):o.paste(p,q[:2])
    o.save(D+f'sky_{v}.webp',lossless=True)
json.dump(J,open(D+'sky.json','w'));print(J)
