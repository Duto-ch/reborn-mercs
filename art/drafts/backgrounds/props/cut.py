"""소품 시안 원화를 낱개 도트로 자른다. python3 art/drafts/backgrounds/props/cut.py  → 옆 폴더 abyss_a, abyss_b, castle_a, castle_b (a=GPT, b=제미나이)"""
from PIL import Image
from pathlib import Path
from scipy import ndimage as nd
import numpy as np
D=Path(__file__).parent
N=dict(abyss=[('column',58),('arch',64),('crystal',46),('wall',26),('s_crystal',24),('s_stones',13),('s_crack',20),('obelisk',54)],
       castle=[('candle',50),('brazier',38),('gargoyle',56),('fence',38),('rack',34),('s_skulls',20),('s_stones',15),('column',50)])
for t,L in N.items():
    for k,n in (('a','gpt'),('b','gemini')):
        a=np.array(Image.open(D/f'{t}_{n}.png').convert('RGBA')).astype(float)
        if a[2,2,3]>0:                                   # 초록 바탕을 지우고 가장자리에 밴 초록을 뺀다
            g=a[...,1]-np.maximum(a[...,0],a[...,2]);a[...,3]=np.clip((110-g)/60,0,1)*255;a[...,1]=np.minimum(a[...,1],np.maximum(a[...,0],a[...,2]))
        m=a[...,3]>128;lb,c=nd.label(nd.binary_dilation(m,iterations=9));B=[(int(m[s][lb[s]==i+1].sum()),s) for i,s in enumerate(nd.find_objects(lb))]
        B=[s for _,s in sorted(B,key=lambda z:-z[0])[:8]];B.sort(key=lambda s:(s[0].stop>a.shape[0]*.6,s[1].start));assert len(B)==8
        o=D/f'{t}_{k}';o.mkdir(exist_ok=True)
        for (nm,h),s in zip(L,B):
            q=a[s];on=q[...,3]>128;y=np.where(on.any(1))[0];x=np.where(on.any(0))[0];q=q[y[0]:y[-1]+1,x[0]:x[-1]+1]
            w=round(q.shape[1]*h/q.shape[0]);al=q[...,3:]/255
            f=lambda z:np.array([np.array(Image.fromarray(z[...,i].astype(np.float32)).resize((w,h),Image.BOX)) for i in range(z.shape[2])]).transpose(1,2,0)
            p=f(q[...,:3]*al)/np.maximum(f(al),.01);v=f(al)[...,0]>.45
            e=v&~nd.binary_erosion(v)&(p[...,0]-p[...,2]<110);p[e]=p[e]*.35+np.array([0x1c,0x14,0x26])*.65   # 외곽선 한 도트
            im=Image.fromarray(p.clip(0,255).astype(np.uint8)).quantize(24,dither=0).convert('RGB');im.putalpha(Image.fromarray((v*255).astype(np.uint8)));im.save(o/f'{nm}.png')
