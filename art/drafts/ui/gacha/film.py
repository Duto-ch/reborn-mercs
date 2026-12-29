import sys,base64,io,json; sys.path.insert(0,'/tmp/claude-0/s/578638611783/scratchpad'); N=sys.argv[1]; T=float(sys.argv[2]); FPS=float(sys.argv[3]) if len(sys.argv)>3 else 12.5; ONLY=[float(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else None
from h import *
D=SP+'gc/'; u=lambda f:'data:image/png;base64,'+base64.b64encode(open(D+f,'rb').read()).decode()
A=dict(door=u('door.png'),table=u('table.png'),paper=u('paper.png'),seal=u('seal3.png'),stamp=u('stamp20.png'.replace('20','4')),pack=u('pack1.png'),back=u('back12.png'),tav=u('tav.png'))
async def f(pg,shot):
    await pg.evaluate("(a)=>(0,eval)(a[0])(a[1])",[open(D+'scene.js').read().strip().split('\n',1)[1].rstrip(),A])
    F=[]; ts=ONLY or [i/FPS for i in range(int(T*FPS))]
    for t in ts: F.append(Image.open(io.BytesIO(base64.b64decode((await pg.evaluate("([n,t])=>DRAW(n,t)",[N,t])).split(',')[1]))).convert('RGB'))
    if ONLY: o=Image.new('RGB',(376*len(F),780)); [o.paste(a,(i*376,0)) for i,a in enumerate(F)]; o.save(D+f'chk_{N}.png'); return
    pick=[F[int(len(F)*q)] for q in (.05,.15,.22,.3,.45,.6,.72,.8,.9,.98)]; pal=Image.new('RGB',(376,780*len(pick))); [pal.paste(a,(0,780*i)) for i,a in enumerate(pick)]; q=pal.quantize(255,dither=0); P=[a.quantize(palette=q,dither=0) for a in F]; P[0].save(D+f'{N}.gif',save_all=True,append_images=P[1:],duration=int(1000/FPS),loop=0,optimize=False); import os; print(N,len(F),os.path.getsize(D+f'{N}.gif')//1024,'KB')
run(f,376,780,1)
