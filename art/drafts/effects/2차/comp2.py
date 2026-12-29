# 두 번째 묶음 비교판: 지금, A(직접 그림), B와 C(pixelfx)
import math
import comp as K; from comp import *; import a2 as A2
Y=-14
def aa(n,dy=0): return [(im,CX-A.CX,FY-A.G+dy) for im in A2.ALL2[n]()]
def x(n,pick,dy=0,dx=0,fade=None,sq=None):
    m=json.load(open(S+f'fx/r/{n}.json')); b=open(S+f'fx/r/{n}.bin','rb').read(); z=m['w']*m['h']*4; L=[]
    for i,f in enumerate(pick):
        im=Image.frombytes('RGBA',(m['w'],m['h']),b[f%m['n']*z:f%m['n']*z+z]); t=np.array(im); t[t[...,3]<26]=0; im=Image.fromarray(t); ox=m['ox']
        if fade and i<len(fade) and fade[i]<1: im.putalpha(im.getchannel('A').point(lambda v:int(v*fade[i])))
        if sq and sq[i]<1: w=max(1,round(im.width*sq[i])); im=im.resize((w,im.height),0); ox=round(ox*sq[i])
        L.append((im,CX-ox+dx,FY-m['oy']+3+dy))
    return L
def healnow():
    L=[]; P=[(-5,0),(4,6),(1,11)]
    for f in range(11):
        o=Image.new('RGBA',(PW,PH)); d=ImageDraw.Draw(o); q=int(255*min(1,(1-f/11)*2.5))
        for dx,z in P: a,b=CX+dx,FY-4-z-int(f*1.6); d.line([a-1,b,a+1,b],fill=(166,255,184,q)); d.line([a,b-1,a,b+1],fill=(166,255,184,q))
        L.append((o,0,0))
    return L
def strong(L):                            # 밝은 풀밭에서도 보이게: 금빛 기둥을 깔고 빛 조각에 테두리를 두른다
    from scipy.ndimage import binary_dilation
    o=[]
    for i,(im,px,py) in enumerate(L):
        g=min(1,(i+1)/3,(len(L)-i)/5); a=np.array(im); hot=(a[...,3]>150)&(a[...,:3].min(-1)>120); b=np.array(Image.new('RGBA',im.size)); X=CX-px; Yb=FY-py
        for r,al in ((13,70),(8,80)):
            yy,xx=np.mgrid[:im.height,:im.width]; m=(abs(xx-X)<=r)&(yy<=Yb)&(yy>Yb-74); f=np.clip((yy-(Yb-74))/34,0,1); b[...,:3][m]=(255,206,96); b[...,3]=np.where(m,np.minimum(255,b[...,3]+al*f*g),b[...,3]).astype(np.uint8)
        e=binary_dilation(hot)&~hot; b[e]=(138,74,16,int(230*g)); a[...,3]=np.where(hot,int(255*g),0); o.append((Image.alpha_composite(Image.fromarray(b),Image.fromarray(a)),px,py))
    return o
lp=lambda n,k: [i*2%n for i in range(k)]
SET2={
 1:('기본공격','mon',now('hit_star',Y),aa('hit'),x('hitB',range(0,15,2),4),x('hitC',range(0,27,2),6)),
 2:('스킬타격','mon',now('u_hit_red',Y),aa('shit'),x('shitB',range(0,27,2),10),x('shitC',range(0,40,3),4)),
 3:('베기','mon',now('slash',Y),aa('slash'),x('slashB',range(1,23,2),0,-12),x('slashC',range(0,24,2),0,-18)),
 4:('처치','mon',now('death',Y),aa('die'),x('dieB',range(0,48,3)),x('dieC',range(0,48,3))),
 5:('빛기둥','mon',now('ultimate'),aa('pillar'),x('pillarB',range(0,36,2),sq=[.15,.6]+[1]*11+[.8,.6,.4,.2,.08]),x('pillarC',range(18,84,3))),
 6:('강화','hero',now('u_buff_self_red',-3),aa('buff'),strong(x('buffB',range(0,60,3))),x('buffC',range(0,60,3),fade=[.4,.8]+[1]*14+[.8,.6,.4,.2])),
 7:('치유','hero',healnow(),aa('heal'),x('healB',range(2,56,3)),x('healC',range(4,99,5))),
 8:('기절','mon',[],aa('stun',1),x('stunB',lp(60,60),6),x('stunC',lp(72,60),6)),
 9:('독','mon',now('c_dot_green'),aa('dot'),x('dotB',range(6,83,3)),x('dotC',lp(120,60))),
}
LOOP={8}
def grid(cells,g=6):
    w,h=cells[0].size; o=Image.new('RGB',(w*2+g,h*2+g),'#1e1428'); [o.paste(c,((j%2)*(w+g),(j//2)*(h+g))) for j,c in enumerate(cells)]; return o
def tag(im,lab): d=ImageDraw.Draw(im); d.text((8,4),lab,font=fnt(lab),fill='#ffffff' if lab=='지금' else '#ffe27a',stroke_width=3,stroke_fill='#1e1428'); return im
def pan(base,L,i,lab,hero):
    im=base.copy()
    if 0<=i<len(L): im=put(im,L[i][0],L[i][1]-(4 if hero else 0),L[i][2])
    if hero and lab in 'AB': im=Image.alpha_composite(im,hero)
    return tag(im.convert('RGB').resize((PW*Z,PH*Z),0),lab)
def forge(i,lab):
    q=0<=i<12; im=Image.open(S+(f'fx/r/forge{i}.png' if q and lab=='지금' else 'fx/r/forge11.png')).convert('RGBA').crop((0,952,336,1252))
    if lab!='지금' and FG[lab] and 0<=i<len(FG[lab]):
        e,ex,ey=FG[lab][i]; o=Image.new('RGBA',(84,75)); o.paste(e,(ex-CX+35,ey-FY+45)); im=Image.alpha_composite(im,o.resize((336,300),0))
    return tag(im.convert('RGB'),lab)
FG={'A':[(im,CX-A.CX,FY-(A.G-46)) for im in A2.forge()],'B':x('forgeB',range(6,32,2),-3),'C':x('forgeC',range(0,40,3),19)}
def gif2(fs,fn):                          # 이펙트에만 있는 색이 팔레트에서 밀려나지 않게 절반을 이펙트 색으로 채운다
    A_=[np.array(f) for f in fs]; b=A_[0] if n not in LOOP else np.array(grid([tag(base.convert('RGB').resize((PW*Z,PH*Z),0),l) for l in T4]))
    px=np.concatenate([a[(a!=b).any(-1)] for a in A_]); px=px[::max(1,len(px)//120000)]
    def pal(p,k): m=len(p)//256; return np.array(Image.fromarray(p[:m*256].reshape(m,256,3)).quantize(k,method=Image.Quantize.MEDIANCUT).getpalette()[:k*3]).reshape(-1,3)
    P_=np.concatenate([pal(px,127),pal(b.reshape(-1,3),128)]); q=Image.new('P',(1,1)); q.putpalette(list(P_.astype(int).ravel())+[0]*(768-P_.size))
    I=[np.array(f.quantize(palette=q,dither=0)) for f in fs]; out=[]
    for i,a in enumerate(I):
        z=a.copy()
        if i: z[a==I[i-1]]=255
        im=Image.fromarray(z,'P'); im.putpalette(q.getpalette()); im.info['transparency']=255; out.append(im)
    out[0].save(fn,save_all=True,append_images=out[1:],duration=60,loop=0,optimize=False,disposal=1,transparency=255); return Path(fn).stat().st_size//1024
if __name__=='__main__':
    T4=('지금','A','B','C'); OUT=S+'drafts/2차/'; Path(OUT).mkdir(parents=True,exist_ok=True)
    for n in map(int,sys.argv[1:] or range(1,11)):
        if n==10: name='강화불티'; T=18; fs=[grid([forge(i,l) for l in T4]) for i in range(-2,T-2)]
        else:
            name,b_,*cols=SET2[n]; base=bg(b_); hero=None
            if b_=='hero': d=np.abs(np.array(base).astype(int)-np.array(bg('none')).astype(int))[...,:3].sum(-1); yy,xx=np.mgrid[:PH,:PW]; m=(d>30)&(abs(xx-54)<16)&(yy>62)&(yy<=84); h=np.array(base); h[~m]=0; hero=Image.fromarray(h)
            if n==8: cols[1]=(cols[1]*4)[:60]
            if n==9: cols[2]=cols[2]+[(Image.new('RGBA',(1,1)),0,0)]*2
            if n==9: cols[1]=cols[1][:36]; cols[3]=cols[3][:36]
            T=60 if n in LOOP else max(map(len,cols))+6; off=0 if n in LOOP else 2; fs=[grid([pan(base,L,i,l,hero) for L,l in zip(cols,T4)]) for i in range(-off,T-off)]
        k=[min(T-1,q) for q in (4,6,9,13)]; print(n,name,T,gif2(fs,OUT+f'{n:02d}_{name}.gif'),'KB')
        r=Image.new('RGB',(7*fs[0].width//3,fs[0].height//3)); [r.paste(fs[min(T-1,q)].resize((fs[0].width//3,fs[0].height//3),0),(i*(fs[0].width//3),0)) for i,q in enumerate((3,4,6,8,11,15,19))]; r.save(S+f'fx/r/chk{n}.png')
