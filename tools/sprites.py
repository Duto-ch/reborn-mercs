"""AI 원화 -> 캐릭터와 같은 도트 격자의 스프라이트. python3 tools/sprites.py"""
from PIL import Image
import numpy as np, cv2, json
from scipy import ndimage as nd
from paths import G,BUILD
A=G/'art/figma'; O=BUILD/'mon'; O.mkdir(parents=True,exist_ok=True)
OUT=np.array([0x2b,0x1d,0x2f])
def cells(f,cols,rows):
    im=np.array(Image.open(A/f).convert('RGBA'));H,W=im.shape[:2]
    lab,n=nd.label(im[...,3]>60)
    objs=nd.find_objects(lab);sizes=nd.sum(im[...,3]>60,lab,range(1,n+1))
    r=[None]*(cols*rows)
    masks=[np.zeros((H,W),bool) for _ in r]
    for i,(o,s) in enumerate(zip(objs,sizes)):
        if s<25: continue
        cy,cx=nd.center_of_mass(lab[o]==i+1);cy+=o[0].start;cx+=o[1].start
        k=min(rows-1,int(cy*rows/H))*cols+min(cols-1,int(cx*cols/W));masks[k]|=lab==i+1
    for k,m in enumerate(masks):
        ys,xs=np.where(m);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        c=im[y0:y1,x0:x1].copy();c[~m[y0:y1,x0:x1]]=0;r[k]=c
    return r
def kmeans(px,k):
    lab=cv2.cvtColor(px.reshape(-1,1,3).astype(np.uint8),cv2.COLOR_RGB2LAB).reshape(-1,3).astype(np.float32)
    cv2.setRNGSeed(3)
    _,l,c=cv2.kmeans(lab,k,None,(3,40,.5),3,cv2.KMEANS_PP_CENTERS)
    return cv2.cvtColor(np.clip(c,0,255).astype(np.uint8).reshape(-1,1,3),cv2.COLOR_LAB2RGB).reshape(-1,3)[l.ravel()]
def shrink(c,h,colors=14,sat=1.12):
    H,W=c.shape[:2];w=max(1,round(W*h/H))
    f=c.astype(np.float32)/255;a=f[...,3:];pm=np.concatenate([f[...,:3]**2.2*a,a],2)
    # 살짝 선명하게 한 뒤 면적 평균 축소
    s=cv2.resize(pm,(w,h),interpolation=cv2.INTER_AREA)
    al=s[...,3];rgb=(s[...,:3]/np.maximum(al[...,None],1e-4))**(1/2.2)
    bl=cv2.GaussianBlur(rgb,(0,0),1.0);rgb=np.clip(rgb+(rgb-bl)*.55,0,1)
    m=al>.5
    g=rgb.mean(2,keepdims=True);rgb=np.clip(g+(rgb-g)*sat,0,1)
    out=np.zeros((h+2,w+2,4),np.uint8);M=np.pad(m,1);R=np.pad((rgb*255).astype(np.uint8),((1,1),(1,1),(0,0)))
    q=kmeans(R[M],colors);out[M,:3]=q;out[M,3]=255
    # 바깥 외곽선 1도트로 통일 (안쪽 밝은 픽셀이 가장자리에 닿으면 바깥에 외곽선을 덧댐)
    edge=M&~nd.binary_erosion(M,nd.generate_binary_structure(2,1))
    lum=out[...,:3].astype(float)@[.3,.59,.11]
    dark=edge&(lum<95);out[dark,:3]=OUT
    bright=edge&~dark;ring=nd.binary_dilation(bright,nd.generate_binary_structure(2,1))&~M
    out[ring,:3]=OUT;out[ring,3]=255
    ys,xs=np.where(out[...,3]>0);return out[ys.min():ys.max()+1,xs.min():xs.max()+1]
N=['slime','bat','mushroom','goblin','boar','mandrake','scorpion','cactus','mummy','beetle','skeleton','wolf','imp','golem','flame','frost','yeti','penguin','ghost','crow','spider','eye','armor','void']
HT=[25,24,27,28,25,30,28,31,28,20,31,26,28,34,31,29,33,29,27,29,22,26,34,25]
if __name__=='__main__':
    for n,c,h in zip(N,cells('mon1.png',6,4),HT): Image.fromarray(shrink(c,h,15)).save(O/f'{n}.png')
    for n,c,h in zip(['b_slime','b_scorpion','b_lava','b_dragon','b_lich','b_demon'],cells('boss1.png',3,2),[66,70,74,72,76,76]): Image.fromarray(shrink(c,h,24)).save(O/f'{n}.png')
    for n,c,h in zip(['b_abyss','b_treant','goblin_gold','chest','chest_open'],cells('boss2.png',3,2)[1:],[76,78,30,24,32]): Image.fromarray(shrink(c,h,24)).save(O/f'{n}.png')
    Image.open(A/'b_lion.png').save(O/'b_lion.png') # 천사 보스 자리를 대신한 구름사자
    Image.open(A/'b_succubus.png').save(O/'b_succubus.png') # 사용자가 고쳐 준 PSD. 움직임까지 art/drafts/monsters/succubus/받은것/compose.py
    Image.open(A/'goblin.png').save(O/'goblin.png') # 치비 고블린(2027-01-01). 만든 방법은 art/drafts/monsters/chibi/
    Image.open(A/'b_bull.png').save(O/'b_bull.png') # 사용자가 준 2장 보스. art/drafts/monsters/bull/
    Image.open(A/'wraith.png').save(O/'wraith.png') # 묘지의 귀신. art/drafts/monsters/ghostlady/
    for n in ('skeleton','clockwork'): Image.open(A/f'{n}.png').save(O/f'{n}.png') # 사용자가 준 해골 병사와 태엽 기사. art/drafts/monsters/ch10/
    Image.open(A/'hound.png').save(O/'hound.png') # GPT + Perfect Pixel. 만든 방법은 art/drafts/monsters/sky1/
    Image.open(A/'b_dragon_clean.png').save(O/'b_dragon.png') # 브레스를 지운 빙룡. 걷고 때리는 그림도 이 그림에서 나왔다
