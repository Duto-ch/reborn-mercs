"""천공 성소 몬스터 시안. GPT 원본(*_gpt.png, 지시문은 *.txt, 참고 그림은 ref.png)을 perfect-pixel(pip, MIT)로 게임 격자에 바로 맞춘다.
python3 art/drafts/monsters/sky1/make.py  → *.png(게임 크기), card_*.png(시안 페이지)"""
import sys,json,os
H=os.path.dirname(os.path.abspath(__file__))+'/';G=H+'../../../../';sys.path[:0]=[G+'tools']
import numpy as np,cv2
from PIL import Image
from scipy import ndimage as nd
from perfect_pixel import get_perfect_pixel
from sprites import kmeans,OUT
K={'ram':29,'griffin':31,'gargoyle':31}
def cut(o):  # 분홍 바탕을 떼고, 섞인 가장자리는 외곽선으로
    o=o.astype(int);mg=np.minimum(o[...,0],o[...,2])-o[...,1];M=mg<128;r=np.zeros(o.shape[:2]+(4,),'uint8');r[M,:3]=o[M];r[M,3]=255
    e=M&~nd.binary_erosion(M);r[e&(mg>25),:3]=OUT;ys,xs=np.where(M);return r[ys.min():ys.max()+1,xs.min():xs.max()+1]
def outline(r,colors=15):
    r=np.pad(r,((1,1),(1,1),(0,0)));M=r[...,3]>0;r[M,:3]=kmeans(r[M][:,:3],colors);s=nd.generate_binary_structure(2,1);e=M&~nd.binary_erosion(M,s);l=r[...,:3]@np.array([.3,.59,.11]);d=e&(l<95);r[d,:3]=OUT;ring=nd.binary_dilation(e&~d,s)&~M;r[ring]=[*OUT,255];ys,xs=np.where(r[...,3]>0);return r[ys.min():ys.max()+1,xs.min():xs.max()+1]
R={}
for k,h in K.items():
    a=np.array(Image.open(H+k+'_gpt.png').convert('RGBA'));ys,xs=np.where(a[...,3]>128);c=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
    al=c[...,3:]/255.;m=(c[...,:3]*al+np.array([255,0,255])*(1-al)).round().astype('uint8');w=round(c.shape[1]*h/c.shape[0])
    _,_,o=get_perfect_pixel(m,sample_method='majority',grid_size=(w,h),refine_intensity=.3,fix_square=False)
    R[k]=outline(cut(np.asarray(o).astype('uint8')))
    Image.fromarray(R[k]).save(H+k+'.png');print(k,R[k].shape[1],'x',R[k].shape[0])
art=G+'site/art/';J=json.load(open(art+'art.json'));P=[Image.open(art+f'a{i}.webp').convert('RGBA') for i in range(3)]
def g(k): p,x,y,w,h=J['fr'][k][:5];return P[p].crop((x,y,x+w,y+h))
bg=Image.open(G+'site/bg/sky.webp').convert('RGBA').crop((40,247,190,307));S=5
for n,k in (('now',None),('a','ram'),('b','griffin'),('c','gargoyle')):
    W=Image.new('RGBA',(750,600),(236,226,204,255));s=bg.copy();x=4
    for i in [g('m/eye'),*([Image.fromarray(R[k])] if k else []),g('m/golem'),g('m/armor' if k else 'm/bat')]: s.alpha_composite(i,(x,52-i.height));x+=i.width+2
    W.alpha_composite(s.resize((750,300),0),(0,300))
    if k: o=Image.open(H+k+'_gpt.png').convert('RGBA');o=o.crop(o.getbbox());o.thumbnail((330,270));W.alpha_composite(o,(20,285-o.height));m=Image.fromarray(R[k]);W.alpha_composite(m.resize((m.width*8,m.height*8),0),(395,285-m.height*8))
    else:
        x=20
        for q in ('eye','frost','armor','bat','golem'): i=g('m/'+q);W.alpha_composite(i.resize((i.width*4,i.height*4),0),(x,215-i.height*4));x+=i.width*4+5
    W.convert('RGB').save(H+f'card_{n}.png')
