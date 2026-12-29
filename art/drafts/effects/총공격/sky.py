"""PixelLab 원본(하늘/sky_*, bank_*)을 게임용으로: 구름 띠는 색을 하늘에 맞추고 아래를 점점이 지운다"""
import numpy as np
from PIL import Image
D='/home/user/merc-idle/art/drafts/effects/총공격/'
B=np.array([0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5]).reshape(4,4)/16+1/32
for v,t in dict(a=(.74,.6,.74),b=(.74,.86,.92),c=(1,1,1)).items():
    im=Image.open(D+f'하늘/bank_{v}.png').convert('RGBA');im=im.crop((0,im.getbbox()[1],396,im.getbbox()[1]+92));a=np.array(im).astype(float);a[...,:3]*=t
    h,w=a.shape[:2];y=np.arange(h)[:,None];k=np.clip((h-1-y)/26,0,1)
    a[...,3]=np.where((a[...,3]>127)&(k>np.tile(B,(h//4+1,w//4+1))[:h,:w]),255,0);b=Image.fromarray(a.round().astype('uint8'))
    s=Image.open(D+f'하늘/sky_{v}.png').convert('RGBA');o=Image.new('RGBA',(396,256+92));o.paste(s,(0,0));o.paste(b,(0,256));o.save(D+f'sky_{v}.webp',lossless=True)
