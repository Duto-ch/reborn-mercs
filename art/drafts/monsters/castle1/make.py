"""마왕의 성 몬스터 시안. 원본 셋(K의 파일)을 perfect-pixel(pip, MIT)로 게임 격자에 바로 맞춘다.
python3 art/drafts/monsters/castle1/make.py  → 1차/*.png(자동으로 줄인 것), card_*.png(시안 페이지. 게임 크기 그림은 clean.py가 다시 찍은 것)"""
import sys,json,os
H=os.path.dirname(os.path.abspath(__file__))+'/';G=H+'../../../../';sys.path[:0]=[G+'tools']
import numpy as np,cv2
from PIL import Image
from scipy import ndimage as nd
from perfect_pixel import get_perfect_pixel
from sprites import kmeans,OUT
K={'mimic':(30,'mimic_gpt.png'),'guard':(33,'guard_제미나이.png'),'mare':(33,'mare_피그마.png')}
def load(f):  # 바탕을 투명하게: 이미 투명하면 그대로, 아니면 네 귀퉁이 색과 이어진 곳만
    a=np.array(Image.open(H+f).convert('RGBA'))
    if a[3,3,3]<10: return a
    d=np.abs(a[...,:3].astype(int)-a[3,3,:3].astype(int)).sum(-1)<90;l,_=nd.label(d);a[np.isin(l,np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]])[1:]),3]=0
    if a[3,3,1]<90: a[d,3]=0
    return a
def cut(o):  # 분홍 바탕을 떼고, 섞인 가장자리는 외곽선으로(미믹의 혀는 붉은 쪽이라 남는다)
    o=o.astype(int);mg=np.minimum(o[...,0],o[...,2])-o[...,1];M=mg<128;r=np.zeros(o.shape[:2]+(4,),'uint8');r[M,:3]=o[M];r[M,3]=255
    e=M&~nd.binary_erosion(M);r[e&(mg>25),:3]=OUT;ys,xs=np.where(M);return r[ys.min():ys.max()+1,xs.min():xs.max()+1]
X=nd.generate_binary_structure(2,1);lum=lambda a:a[...,:3]@np.array([.3,.59,.11])
def small(r,h,colors=15):  # 원본 격자(약 60칸)의 외곽선을 벗기고 줄인 뒤 1도트로 새로 두른다. 바로 줄이면 선이 끊긴다
    M=r[...,3]>0;C=r[...,:3].copy();C[M]=kmeans(C[M],colors);D=M&(lum(C)<38);I=M.copy()
    for _ in range(2): I&=~(D&nd.binary_dilation(~I,X))
    ys,xs=np.where(I);I,C,D=(q[ys.min():ys.max()+1,xs.min():xs.max()+1] for q in (I,C,D));H0,W0=I.shape;h-=2;w=round(W0*h/H0);n=8
    yy=((np.arange(h*n)+.5)*H0/h/n).astype(int);xx=((np.arange(w*n)+.5)*W0/w/n).astype(int);big=lambda q:q[yy][:,xx]
    I,C,D=big(I),big(C),big(D);o=np.zeros((h+2,w+2,4),'uint8')
    for y in range(h):
        for x in range(w):
            c=np.s_[y*n:y*n+n,x*n:x*n+n];i,d=I[c],D[c]
            if i.mean()<.45: continue
            f=i&~d
            if (i&d).sum()>.6*i.sum() or not f.any(): o[y+1,x+1]=[*OUT,255];continue
            u,t=np.unique(C[c][f],axis=0,return_counts=True);o[y+1,x+1]=[*u[(t*(1+(lum(u)>170)*.5)).argmax()],255]  # 이빨, 눈 같은 밝은 점은 조금 더 살린다
    l,m=nd.label(o[...,3]>0,np.ones((3,3)));z=nd.sum(o[...,3]>0,l,range(1,m+1));o[np.isin(l,[q+1 for q in range(m) if z[q]<6])]=0
    M=o[...,3]>0;o[nd.binary_dilation(M,X)&~M]=[*OUT,255];assert not ((o[...,3]>0)&~nd.binary_erosion(o[...,3]>0,X)&(lum(o)>60)).any();return o
R={}
for k,(h,f) in K.items():
    a=load(f);ys,xs=np.where(a[...,3]>128);c=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
    al=c[...,3:]/255.;m=(c[...,:3]*al+np.array([255,0,255])*(1-al)).round().astype('uint8');
    _,_,o=get_perfect_pixel(m,sample_method='majority',refine_intensity=.3,fix_square=False);print(k,'원본 격자',np.asarray(o).shape[:2])
    R[k]=small(cut(np.asarray(o).astype('uint8')),h)
    Image.fromarray(R[k]).save(H+'1차/'+k+'.png');R[k]=np.array(Image.open(H+k+'.png'));print(k,R[k].shape[1],'x',R[k].shape[0])
art=G+'site/art/';J=json.load(open(art+'art.json'));P=[Image.open(art+f'a{i}.webp').convert('RGBA') for i in range(3)]
def g(k): p,x,y,w,h=J['fr'][k][:5];return P[p].crop((x,y,x+w,y+h))
bg=Image.open(G+'site/bg/volcano.webp').convert('RGBA').crop((40,247,190,307));S=5
for n,k in (('now',None),('a','mimic'),('b','guard'),('c','mare')):
    W=Image.new('RGBA',(750,600),(236,226,204,255));s=bg.copy();x=4
    for i in [g('m/imp'),*([Image.fromarray(R[k])] if k else []),g('m/void'),g('m/armor' if k else 'm/skeleton')]: s.alpha_composite(i,(x,52-i.height));x+=i.width+2
    W.alpha_composite(s.resize((750,300),0),(0,300))
    if k: o=Image.fromarray(load(K[k][1]));o=o.crop(o.getbbox());o.thumbnail((330,270));W.alpha_composite(o,(20,285-o.height));m=Image.fromarray(R[k]);W.alpha_composite(m.resize((m.width*8,m.height*8),0),(395,285-m.height*8))
    else:
        x=20
        for q in ('armor','imp','void','skeleton'): i=g('m/'+q);W.alpha_composite(i.resize((i.width*4,i.height*4),0),(x,215-i.height*4));x+=i.width*4+5
    W.convert('RGB').save(H+f'card_{n}.png')
