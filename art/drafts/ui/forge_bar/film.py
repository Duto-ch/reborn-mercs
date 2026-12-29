import sys; sys.path[:0]=['/tmp/claude-0/s/578638611783/scratchpad/bar','/tmp/claude-0/s/578638611783/scratchpad','/tmp/claude-0/s/578638611783/scratchpad/fx']
from bars import *; import comp as K
from pathlib import Path
S='/tmp/claude-0/s/578638611783/scratchpad/'; src=Image.open(S+'fx/forge_full.png').convert('RGBA'); box=(0,1000,752,1440)
clean=src.copy(); clean.paste((252,243,224,255),(28,1238,726,1312))
def cell(lab,t,p,hit):
    im=(src if lab=='지금' else clean).copy(); x0=36
    if lab=='지금':
        d=ImageDraw.Draw(im); d.rectangle([36,1236,716,1314],fill=(252,243,224)); d.rectangle([36,1248,716,1303],fill=(36,24,41)); d.rectangle([36+int(.32*680),1250,36+int(.68*680),1301],fill=(127,159,92)); d.rectangle([36+int(.44*680),1250,36+int(.56*680),1301],fill=(255,210,58)); X=36+int(p*680); d.rectangle([X-10,1238,X+10,1313],fill=(51,36,58)); d.rectangle([X-6,1242,X+6,1309],fill=(255,255,255))
    else: b=dict(A=A,B=B,C=C)[lab](t,p,hit); im.alpha_composite(b.resize((W*4,H*4),0),(36,1250-T0*4))
    im=im.crop(box).convert('RGB').resize((376*1,220),0 if 0 else Image.NEAREST); d=ImageDraw.Draw(im); return im
def frames(fps=20):
    F=[]; g=0; HIT={34:0}; ph=0
    for f in range(56):
        if f<34: g=.4+f/20*1.5*.9; hit=None
        else: hit=f-34
        p=.5-.5*math.cos(g*math.pi) if f<34 else .5
        if 28<=f<34: p=p+(.5-p)*((f-27)/7)
        if f>=46: hit=None; p=.5-.5*math.cos((.5+(f-46)/20*1.5*.9)*math.pi)
        F.append((f/20,p,hit))
    return F
if __name__=='__main__':
    fr=[]
    for t,p,h in frames():
        cs=[]
        for lab in ('지금','A','B','C'):
            c=cell(lab,t,p,h); fo=K.fnt(lab); dd=ImageDraw.Draw(c); dd.text((8,9),lab,font=fo,fill='#fff' if lab=='지금' else '#ffe27a',stroke_width=3,stroke_fill='#1e1428'); cs.append(c)
        o=Image.new('RGB',(376*2+6,220*2+6),'#1e1428'); [o.paste(c,((j%2)*382,(j//2)*226)) for j,c in enumerate(cs)]; fr.append(o)
    big=Image.new('RGB',(376*2,220*2)); 
    pal=Image.new('RGB',(fr[0].width,fr[0].height*4)); [pal.paste(fr[k],(0,i*fr[0].height)) for i,k in enumerate((5,20,36,40))]; q=pal.quantize(255,dither=0)
    P=[f.quantize(palette=q,dither=0) for f in fr]; P[0].save(S+'bar/bar.gif',save_all=True,append_images=P[1:],duration=50,loop=0,optimize=False); print(Path(S+'bar/bar.gif').stat().st_size//1024,'KB')
    o=Image.new('RGB',(fr[0].width,fr[0].height*2)); o.paste(fr[12],(0,0)); o.paste(fr[36],(0,fr[0].height)); o.save(S+'bar/chk.png')
