import sys,math,random,os
S='/tmp/claude-0/s/578638611783/scratchpad/'; sys.path[:0]=[S,S+'fx']
from PIL import Image
import a as A; from a import C,star4,over,hx,eo
from comp import FT,ImageDraw,PW,PH,gif,fnt
Z=4
L=lambda n:Image.open(S+f'fx/sky_{n}.png').convert('RGBA')
CX,CY=64,58; OX,OY=-8,0; O='#5a3208'
def spin(f,k=1):                                      # B: 별 둘레를 도는 고리
    o=Image.new('RGBA',(128,112)); r=round(5+10*eo(k/3)); c=C()
    for m in range(3): q=math.degrees(f*.16)+m*120; c.d.arc([CX-r,CY-r,CX+r,CY+r],q+18,q+102,fill=hx('#ffe27a'),width=2)
    over(o,c.out(O,False))
    for j in range(3): q=f*.16+j*math.pi*2/3; c=C(); star4(c,CX+math.cos(q)*(r+1),CY+math.sin(q)*(r+1),4,'#ffffff'); over(o,c.out(O,False))
    return o
def petals(k):                                        # B: 별조각 여덟이 꽃처럼 퍼진다
    o=Image.new('RGBA',(128,112)); 
    if k<3: c=C(); c.disc(CX,CY,[8,13,9][k],'#ffffff'); over(o,c.out('#ffc83a',False))
    if k<11:
        z=eo((k+1)/9); c=C()
        for i in range(8):
            q=i*math.pi/4+.39*(i%2==0)*0+math.pi/8; d=6+z*(36 if i%2 else 28); t=max(3,(1-k/11)*22); w=max(.8,3.2*(1-k/12)); u,v=math.cos(q),math.sin(q); h=(CX+u*d,CY+v*d); b=(CX+u*max(3,d-t),CY+v*max(3,d-t))
            c.poly([(h[0]-v*w,h[1]+u*w),(h[0]+u*w*1.6,h[1]+v*w*1.6),(h[0]+v*w,h[1]-u*w),b],'#ffe884' if k<5 else '#ffb52a')
            if k<7: c.poly([(h[0]-v*w*.4,h[1]+u*w*.4),(h[0]+u*w,h[1]+v*w),(h[0]+v*w*.4,h[1]-u*w*.4),(h[0]-u*t*.4,h[1]-v*t*.4)],'#ffffff')
        over(o,c.out(O,False))
    if 2<=k<12:
        for i in range(8): q=i*math.pi/4; d=14+eo((k-2)/8)*24; c=C(); star4(c,CX+math.cos(q)*d,CY+math.sin(q)*d,[2,4,5,5,4,4,3,3,2,1][k-2],'#ffe27a','#ffffff'); over(o,c.out(O,False))
    return o
def beam(f,k=9):                                      # C: 위에서 비추는 빛과 까딱이는 화살표
    o=Image.new('RGBA',(128,112)); g=min(1,k/3); w=11*g
    for j,(q,al) in enumerate(((1,60),(.55,80))):
        t=Image.new('RGBA',(128,112)); d=A.ImageDraw.Draw(t); d.polygon([(CX-w*.45*q,0),(CX+w*.45*q,0),(CX+w*q,CY+9),(CX-w*q,CY+9)],fill=(255,206,96,al)); o=Image.alpha_composite(o,t)
    y=CY-21+[0,0,1,1,2,2,2,1,1,0][f%10]; c=C(); c.poly([(CX-6,y-5),(CX+6,y-5),(CX,y+3)],'#ffc83a'); c.poly([(CX-6,y-5),(CX+6,y-5),(CX+3,y-2),(CX-3,y-2)],'#fff3b0'); return over(o,c.out(O,False))
def meteor(k):                                        # C: 별똥별이 내려와 박힌다
    o=Image.new('RGBA',(128,112)); 
    if k<4:
        q=(k+1)/4; x,y=CX+46*(1-q),CY-58*(1-q); c=C(); t=26; u,v=.621,-.784; c.poly([(x-v*3,y+u*3),(x+u*t,y+v*t),(x+v*3,y-u*3)],'#ffc83a'); c.poly([(x-v*1.5,y+u*1.5),(x+u*t*.6,y+v*t*.6),(x+v*1.5,y-u*1.5)],'#ffffff'); over(o,c.out(O,False)); c=C(); star4(c,x,y,8,'#ffe884','#ffffff'); over(o,c.out(O,False))
    elif k<16:
        j=k-4; c=C()
        if j<4: star4(c,CX,CY,[14,26,20,12][j],'#ffe884','#ffffff'); over(o,c.out('#ffb52a',False))
        rd=random.Random(4)
        for i in range(12):
            q=-math.pi*(.04+.92*i/11); v=rd.uniform(2.6,5.2); x=CX+math.cos(q)*(9+v*j*1.2); y=CY+math.sin(q)*(9+v*j*1.05)+.34*j*j; r=[2,4,4,4,3,3,3,2,2,1,1,0][j]
            if r and j: c=C(); star4(c,x,y,r+(i%3==0),'#ffd23a' if i%2 else '#fff3b0','#ffffff'); over(o,c.out(O,False))
    return o
off,lit,un=L('new_off'),L('new_lit'),L('new_a0'); P=lambda b,e:Image.alpha_composite(b,e.crop((8,0,8+PW,PH)).resize(b.size,0))
N={k:L('now_'+k) for k in ['a0']+[f's{i}' for i in range(8)]+[f'u{i}' for i in range(8)]+['lit']}; E={k:L('new_'+k) for k in ['a0']+[f's{i}' for i in range(8)]+[f'u{i}' for i in range(16)]}
T=54; fs=[]
for f in range(T):
    s,u=f-6,f-26
    n=N['a0'] if s<0 else N[f's{s%8}'] if u<0 else N[f'u{u}' if u<8 else 'lit']
    e=E['a0'] if s<0 else E[f's{min(s,7)}'] if u<0 else E[f'u{min(u,15)}']
    b=un if s<0 else P(off,spin(f,s)) if u<0 else P(P(off if u<1 else lit,spin(f,9)),petals(u)) 
    c=un if s<0 else P(off,beam(f,s)) if u<0 else P(P(off if u<4 else lit,beam(f)),meteor(u))
    o=Image.new('RGB',(PW*Z*2+6,PH*Z*2+6),'#0c0a18')
    for j,(im,lab) in enumerate(((n,'지금'),(e,'A'),(b,'B'),(c,'C'))):
        q=im.convert('RGB'); d=ImageDraw.Draw(q); d.text((8,4),lab,font=fnt(lab),fill='#ffffff' if j<1 else '#ffe27a',stroke_width=3,stroke_fill='#1e1428'); o.paste(q,((j%2)*(PW*Z+6),(j//2)*(PH*Z+6)))
    fs.append(o)
print(gif(fs,(15,29,32,36),S+'fx/시안_별자리.gif'),'KB')
o=Image.new('RGB',(5*fs[0].width//3,2*fs[0].height//3))
for i,k in enumerate((3,14,27,29,30,31,33,35,38,46)): o.paste(fs[k].resize((fs[0].width//3,fs[0].height//3)),((i%5)*(fs[0].width//3),(i//5)*(fs[0].height//3)))
o.save(S+'fx/chk_sky.png'); print(o.size)
