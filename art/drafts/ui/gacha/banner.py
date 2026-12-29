# 모집 탭: 지금, A 실내, B 문 앞
import sys,base64,io; sys.path[:0]=['/tmp/claude-0/s/578638611783/scratchpad','/tmp/claude-0/s/578638611783/scratchpad/fx']; sys.argv=['x','T1','1']
exec(open('/tmp/claude-0/s/578638611783/scratchpad/gc/film.py').read().split('async def f')[0].replace('N=sys.argv[1]','N="T1"'))
import comp as K
async def f(pg,shot):
    await pg.evaluate("(a)=>(0,eval)(a[0])(a[1])",[open(D+'scene.js').read().strip().split('\n',1)[1].rstrip(),A]); src=Image.open(SP+'gnow0.png').convert('RGB'); F=[]
    def tag(im,l): d=K.ImageDraw.Draw(im); d.text((im.width-14,16),l,font=K.fnt(l),fill='#fff' if l=='지금' else '#ffe27a',stroke_width=3,stroke_fill='#1e1428',anchor='ra'); return im
    for i in range(25):
        c=[tag(src.crop((0,876,752,1390)).resize((376,257)),'지금')]
        for n,l in (('T1','A'),('T2','B')):
            b=Image.open(io.BytesIO(base64.b64decode((await pg.evaluate("([n,t])=>DRAW(n,t)",[n,i/12.5])).split(',')[1]))).convert('RGB').crop((0,0,358,170)); im=src.crop((0,876,752,1390)).resize((376,257)); im.paste(b,(9,9)); c.append(tag(im,l))
        o=Image.new('RGB',(376,257*3+12),'#1e1428'); [o.paste(a,(0,j*263)) for j,a in enumerate(c)]; F.append(o)
    q=F[3].quantize(255,dither=0); P=[a.quantize(palette=q,dither=0) for a in F]; P[0].save(D+'T.gif',save_all=True,append_images=P[1:],duration=80,loop=0,optimize=False); F[5].save(D+'chk_T.png')
run(f,376,780,1)
