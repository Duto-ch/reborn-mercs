# 두 번째 묶음에서 고른 것(1~4 B, 5 C, 7 A, 8 B, 9·10 A)을 art/fx에 저장. 기준점: 타격과 베기는 몸 가운데, 기절은 머리 끝, 나머지는 발밑
import sys,json,numpy as np; S='/tmp/claude-0/s/578638611783/scratchpad/'; sys.path[:0]=[S,S+'fx']
from PIL import Image; import comp2 as K, a2 as A2
O='/home/user/merc-idle/art/fx/'; J=json.load(open(O+'fx.json')); CX,FY=K.CX,K.FY
def save(key,L,up=0,soft=1):
    B=[]
    for im,x,y in L:
        a=np.array(im).astype(int)
        if soft: a[...,3]=np.clip((a[...,3]+8)//17*17,0,255); a[a[...,3]<60]=0; a[...,:3]=np.clip((a[...,:3]+4)//9*9,0,255); a[a[...,3]==0]=0
        im=Image.fromarray(a.astype(np.uint8)); B.append((im.getbbox(),x,y,im))
    while not B[-1][0]: B.pop()                          # 끝의 빈 장면은 버린다
    V=[b for b in B if b[0]]; x0=min(b[0][0]+b[1] for b in V); y0=min(b[0][1]+b[2] for b in V); w=int(max(b[0][2]+b[1] for b in V)-x0); h=int(max(b[0][3]+b[2] for b in V)-y0); o=Image.new('RGBA',(w*len(B),h))
    for i,(bb,x,y,im) in enumerate(B):
        if bb: o.paste(im.crop(bb),(i*w+int(bb[0]+x-x0),int(bb[1]+y-y0)))
    if soft: o=o.quantize(96,method=Image.Quantize.FASTOCTREE,dither=0).convert('RGBA')
    o.save(O+key+'.png',optimize=True); J[key]=dict(w=w,h=h,n=len(B),ax=int(CX-x0),ay=int(FY-up-y0),ms=60); print(key,J[key])
hx=lambda s:[int(s[i:i+2],16) for i in (1,3,5)]
RED,BLUE,GREEN=[np.array([hx(c) for c in p.split()],float) for p in ('#2a0510 #5c0a1c #a3142a #e0302c #ff7a2a #ffc23d #fff09a #ffffff','#050f2a #0a2a5c #1450a3 #2c86e0 #4ab8ff #8ae0ff #d4f6ff #ffffff','#052a10 #0a4a1c #147a2a #3aae3a #7ad84a #b6f06a #e6ffb0 #ffffff')]
def tint(L,to):                                          # 붉은 단계색을 다른 속성의 같은 밝기 단계로 옮긴다
    lum=lambda c:c@np.array([.3,.59,.11]); o=[]
    for im,x,y in L:
        a=np.array(im); v=lum(a[...,:3].astype(float))
        for k in range(3): a[...,k]=np.interp(v,lum(RED),to[:,k])
        o.append((Image.fromarray(a),x,y))
    return o
P=lambda n,i: K.SET2[n][2:][i]; H=P(2,2)
save('hit',P(1,2),14); save('hit_red',H,14); save('hit_blue',tint(H,BLUE),14); save('hit_green',tint(H,GREEN),14); save('slash',P(3,2),14); save('death',P(4,2)); save('ultimate',P(5,3))
save('heal',P(7,1),0,0); save('stun',K.x('stunB',range(0,60,2),6),28); save('bubble',K.aa('dot')[:18],0,0)
L=A2.forge(); o=Image.new('RGBA',(128*12,112)); [o.paste(im,(i*128,0)) for i,im in enumerate(L)]; o.save(O+'burst.png',optimize=True)
json.dump(J,open(O+'fx.json','w'),indent=1)
