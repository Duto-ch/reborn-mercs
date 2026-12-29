"""장비 60종과 재료·콘텐츠 그림 10종: art/figma/it_*.png -> site/ui/items.webp (가로 10칸, 32도트 칸). python3 tools/items.py"""
from PIL import Image
from scipy import ndimage
import numpy as np
from paths import G
A=G/'art/figma';C=32;R=['weapon','helmet','armor','boots','neck','ring','misc']
def cut(n):
    a=np.array(Image.open(A/f'it_{n}.png').convert('RGBA')).astype(np.float32);r,g,b=a[...,0],a[...,1],a[...,2]
    if a[...,3].min()>250: m=~((r-g>90)&(b-g>90)&(abs(r-b)<70)&(r>150))   # 자홍 바탕
    else: m=a[...,3]>200                                                    # 투명 바탕(후광은 버린다)
    m=ndimage.binary_opening(m,iterations=2);H,W=m.shape;o=[]
    lab,k=ndimage.label(ndimage.binary_dilation(m,iterations=9));bx=ndimage.find_objects(lab)
    for q in range(10):
        cx,cy=(q%5+.5)*W/5,(q//5+.5)*H/2;t=np.zeros_like(m)
        for i,s in enumerate(bx,1):
            y,x=(s[0].start+s[0].stop)/2,(s[1].start+s[1].stop)/2
            if abs(x-cx)<W/10 and abs(y-cy)<H/4: t|=(lab==i)&m
        ys,xs=np.where(t);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;p=max(y1-y0,x1-x0)/(C-1)
        h,w=max(1,round((y1-y0)/p)),max(1,round((x1-x0)/p));c=np.zeros((C,C,4),np.uint8);oy,ox=(C-h)//2,(C-w)//2
        for j in range(h):
            for i in range(w):
                Y,X=slice(y0+int(j*p),max(y0+int(j*p)+1,min(y1,y0+int((j+1)*p)))),slice(x0+int(i*p),min(x1,x0+int((i+1)*p)));v=t[Y,X]
                if v.size and v.mean()>.5:   # 칸 가운데 값에 가까운 실제 색
                    z=a[Y,X][v][:,:3];c[oy+j,ox+i]=(*z[((z-np.median(z,0))**2).sum(1).argmin()],255)
        o.append(c)
    return np.concatenate(o,1)
if __name__=='__main__':
    im=Image.fromarray(np.concatenate([cut(n) for n in R]));q=im
    q.save(G/'site/ui/items.webp',lossless=True,quality=100,method=6);print(q.size,(G/'site/ui/items.webp').stat().st_size)
