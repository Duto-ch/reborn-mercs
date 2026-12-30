"""대기 원근 시안: 구운 배경의 층마다 공기색을 섞는다. air.py 사이트복사본"""
import json,sys,numpy as np
from PIL import Image
D=sys.argv[1];J=json.load(open(D+'/art/art.json'))
def mix(z,c,k): z[...,:3]=np.where(z[...,3:]>0,z[...,:3]*(1-k)+np.array(c)*k,z[...,:3])
R=lambda a,b,n:np.linspace(a,b,n)[:,None,None]
for n in('abyss','castle'):
    M=J['bg'][n];p=f'{D}/bg/{n}.webp';a=np.array(Image.open(p).convert('RGBA')).astype(float);hz=M['hz'];L=lambda i:a[M['mid'][i]['sy']:M['mid'][i]['sy']+M['mid'][i]['h']]
    if n=='abyss':
        c=(92,86,190);mix(a[60:hz],c,R(0,.45,hz-60));z=L(0);mix(z,c,R(.12,.62,len(z)));z=L(1);mix(z,c,R(.10,.30,len(z)))
        for b in M['bands']:
            y=np.arange(b['h'])+b['dy'];mix(a[b['sy']:b['sy']+b['h']],c,(.42*np.clip(1-y/50,0,1)**1.3)[:,None,None])
    else:
        c=(112,34,58);mix(a[:hz],c,R(.10,.45,hz));z=L(0);mix(z,c,R(.10,.46,len(z)));z=L(1);h=len(z)-4;mix(z[:h],c,R(0,.16,h))
        F=M['floor'];y=np.arange(F['n']);mix(a[F['sy']:F['sy']+F['n']],c,(.40*np.clip(1-y/55,0,1)**1.3)[:,None,None])
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save(p,lossless=True)
