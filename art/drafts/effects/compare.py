import sys,json,numpy as np; from pathlib import Path
S='/tmp/claude-0/s/578638611783/scratchpad/'; sys.path[:0]=[S,S+'fx']
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import binary_erosion
from fxsheet import get,P
import a as A
Z=3; PW,PH=112,100; X0,Y0=48,16; CX,FY=56,88
FT=ImageFont.truetype('/tmp/claude-0/s/578638611783/scratchpad/fx/f.ttf',26)
FL=ImageFont.truetype(S+'fx/fl.ttf',34); fnt=lambda t:FT if t=='지금' else FL
def bg(n): 
    im=Image.open(S+f'fx/bg_{n}.png').convert('RGB'); im=im.resize((188,185),0) if im.size!=(752,740) else im.resize((188,185),0); return im.crop((X0,Y0,X0+PW,Y0+PH)).convert('RGBA')
def put(b,im,x,y): 
    o=Image.new('RGBA',b.size); o.paste(im,(int(x),int(y))); return Image.alpha_composite(b,o)
HX=0
def now(keys,dy=0):                      # 지금 게임에 있는 그림
    fr=json.load(open('/home/user/merc-idle/site/art/art.json'))['fr']; L=[]
    for i in range(16):
        k=f'f/{keys}/{i}'
        if k not in fr: break
        p,x,y,w,h,l,t=get(k); L.append((P[p].crop((x,y,x+w,y+h)),CX+l,FY+t+dy))
    return L
def a(n): return [(im,CX-A.CX,FY-A.G) for im in A.ALL[n]()]
def b(n):
    F=[]
    for k in range(9):
        q=np.array(Image.open(S+f'fx/b/{n}_{k}.png').convert('RGBA')); q[q[...,3]<128]=0; q[...,3][q[...,3]>0]=255; F.append(q)
    g={'boom':80,'level':91,'fire':82,'ice':83,'wind':87}[n]
    if n!='level':
        for q in F: q[g:]=0
    else:
        for q in F:
            c=q[...,:3].astype(int); m=(c.max(-1)<80)&(c.max(-1)-c.min(-1)<14)&(q[...,3]>0); q[m]=0
            s=(np.abs(c-[28,10,3]).sum(-1)<30)&(q[...,3]>0); 
        F[8][:]=0
    def sil(q,s):
        im=Image.fromarray(q); bb=im.getbbox(); im=im.crop(bb); w,h=max(1,int(im.width*s)),max(1,int(im.height*s)); im=im.resize((w,h),0); o=Image.new('RGBA',(96,96)); o.paste(im,((bb[0]+bb[2]-w)//2,bb[3]-h)); r=np.array(o); r[r[...,3]>0]=(255,255,255,255); return r
    if n=='wind':
        e=[]; q=F[6]
        for i in (1,2):
            m=binary_erosion(q[...,3]>0,iterations=1); z=q.copy(); z[~m]=0; q=z; y=np.arange(96)%(4-i)==0; q[y]=0; e.append(q)
        seq=[sil(F[0],.35),sil(F[0],.8),F[0],F[1],F[2],F[3],F[0],F[1],F[2],F[3],F[4],F[5],F[6]]+e
    else: seq=[sil(F[0],.4),sil(F[0],.85),F[0],F[0],F[1],F[1],F[2],F[2],F[3],F[3],F[4],F[4],F[5],F[5],F[6],F[7],F[8]]
    if n=='ice': seq=[sil(F[0],.4),sil(F[0],.85)]+[F[0]]*5+[F[1],F[2],F[3],F[4],F[5],F[6],F[7]]
    return [(Image.fromarray(q),CX-48,FY-g+1) for q in seq]
def c(k,pick,dx=0,fade=None):
    n=k.split('/')[1]; R=S+f'fx/pixelfx/records/{k}/{n}'; m=json.load(open(R+'.json')); im=Image.open(R+'.png').convert('RGBA'); px,py=m['meta']['pixelfx']['pivot']; fr=m['frames']; L=[]
    for i,f in enumerate(pick):
        q=fr[f%len(fr)]['frame']; z=im.crop((q['x'],q['y'],q['x']+q['w'],q['y']+q['h']))
        if fade: z.putalpha(z.getchannel('A').point(lambda v:int(v*fade[i])))
        L.append((z,CX-px+dx,FY-py+3))
    return L
R=lambda a,b,s:[int(a+i*s) for i in range(int((b-a)/s))]
SET={
 'level':('레벨 업','hero',now('levelup'),a('level'),b('level'),c('ui/level-up',R(6,78,3.3))),
 'boom':('폭발','mon',now('boss_death',-22),a('boom'),b('boom'),c('explosions/small-explosion',[0,1,2,3,4,6,8,10,12,15,18,21,25,29,33,38,44,50,58,66,76,88]+[104])),
 'fire':('불 스킬','mon',now('skill_red'),a('fire'),b('fire'),c('fire/flame-pillar',R(14,92,4))),
 'ice':('얼음 스킬','mon',now('skill_blue'),a('ice'),b('ice'),c('ice/ice-spikes',R(1,62,3),-42)),
 'wind':('바람 스킬','mon',now('skill_green'),a('wind'),b('wind'),c('nature/leaf-storm',[i*3 for i in range(20)],0,[.3,.7]+[1]*14+[.75,.5,.3,.1])),
}
def gif(fs,ks,fn):                       # 바뀌지 않은 점은 비워서 파일을 줄인다
    pal=Image.new('RGB',(fs[0].width,fs[0].height*4)); [pal.paste(fs[k],(0,fs[0].height*m)) for m,k in enumerate(ks)]; pal=pal.quantize(255,method=Image.Quantize.MEDIANCUT,dither=0)
    a=[np.array(f.quantize(palette=pal,dither=0)) for f in fs]; p=(pal.getpalette()+[0]*768)[:768]; out=[]
    for i,q in enumerate(a):
        z=q.copy(); 
        if i: z[q==a[i-1]]=255
        im=Image.fromarray(z,'P'); im.putpalette(p); im.info['transparency']=255; out.append(im)
    out[0].save(fn,save_all=True,append_images=out[1:],duration=60,loop=0,optimize=False,disposal=1,transparency=255); return Path(fn).stat().st_size//1024
def panel(base,L,i,lab,hero):
    im=base.copy()
    if 0<=i<len(L): im=put(im,L[i][0],L[i][1]-(4 if hero else 0),L[i][2])
    if hero and lab!='지금': im=Image.alpha_composite(im,hero)
    im=im.convert('RGB').resize((PW*Z,PH*Z),0); d=ImageDraw.Draw(im); d.text((8,4),lab,font=fnt(lab),fill='#ffffff' if lab=='지금' else '#ffe27a',stroke_width=3,stroke_fill='#1e1428'); return im
if __name__=='__main__':
    want=sys.argv[1:] or list(SET); chk=[]
    for n in want:
        t,b_,*cols=SET[n]; base=bg(b_); hero=None
        if b_=='hero':
            d=np.abs(np.array(base).astype(int)-np.array(bg('none')).astype(int))[...,:3].sum(-1); yy,xx=np.mgrid[:PH,:PW]; m=(d>30)&(abs(xx-54)<16)&(yy>62)&(yy<=84); h=np.array(base); h[~m]=0; hero=Image.fromarray(h)
        T=max(map(len,cols))+7; fs=[]; g=6
        for i in range(-2,T-2):
            o=Image.new('RGB',(PW*Z*2+g,PH*Z*2+g),'#1e1428')
            for j,(L,lab) in enumerate(zip(cols,('지금','A','B','C'))): o.paste(panel(base,L,i,lab,hero),((j%2)*(PW*Z+g),(j//2)*(PH*Z+g)))
            fs.append(o)
        print(n,T,[len(x) for x in cols],gif(fs,(4,7,10,14),S+f'fx/시안_{n}.gif'),'KB')
        r=Image.new('RGB',(8*PW,4*PH)); 
        for j,L in enumerate(cols):
            for m in range(8): 
                i=[0,2,4,6,9,12,15,18][m]; r.paste(panel(base,L,i,('지금','A','B','C')[j],hero).resize((PW,PH),0),(m*PW,j*PH))
        r.resize((r.width*2,r.height*2),0).save(S+f'fx/chk_{n}.png')
