# 고른 시안(레벨 업 A, 나머지 C)을 art/fx 띠 그림으로 저장. 칸 크기와 기준점은 fx.json
import sys,json,numpy as np; S='/tmp/claude-0/s/578638611783/scratchpad/'; sys.path[:0]=[S,S+'fx']
from PIL import Image; import a as A, comp as K
O='/home/user/merc-idle/art/fx/'; J={}
def save(key,L):                                       # L: (그림, x, y), 기준점은 (CX, FY)
    B=[(im.getbbox(),x,y,im) for im,x,y in L]; B=[b for b in B if b[0]]
    x0=min(b[0][0]+b[1] for b in B); y0=min(b[0][1]+b[2] for b in B); x1=max(b[0][2]+b[1] for b in B); y1=max(b[0][3]+b[2] for b in B); w,h=int(x1-x0),int(y1-y0)
    o=Image.new('RGBA',(w*len(B),h))
    for i,(bb,x,y,im) in enumerate(B): o.paste(im.crop(bb),(i*w+int(bb[0]+x-x0),int(bb[1]+y-y0)))
    if key!='levelup':                                 # 흐린 빛의 자잘한 색을 줄여 내려받는 크기를 줄인다
        a=np.array(o).astype(int); a[...,3]=np.clip((a[...,3]+8)//17*17,0,255); a[a[...,3]<60]=0; a[...,:3]=np.clip((a[...,:3]+4)//9*9,0,255); a[a[...,3]==0]=0; o=Image.fromarray(a.astype(np.uint8)).quantize(96,method=Image.Quantize.FASTOCTREE,dither=0).convert('RGBA')
    o.save(O+key+'.png',optimize=True); J[key]=dict(w=w,h=h,n=len(B),ax=int(K.CX-x0),ay=int(K.FY-y0),ms=60); print(key,J[key])
for key,n,col in (('levelup','level',1),('boss_death','boom',3),('skill_red','fire',3),('skill_blue','ice',3),('skill_green','wind',3)): save(key,K.SET[n][2:][col])
json.dump(J,open(O+'fx.json','w'),indent=1)
