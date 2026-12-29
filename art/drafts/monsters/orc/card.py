"""오크 원본 셋을 시안 카드로. 아직 게임 크기로 줄이지 않는다(고른 것만). 지시문: axe.txt, 나머지 둘은 무기와 차림만 다르고 각도와 화풍 문장은 같다.
python3 art/drafts/monsters/orc/card.py"""
import os,numpy as np
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__))+'/'
for k,f in (('a','axe_gpt.png'),('b','heavy_제미나이.png'),('c','berserk_피그마.png')):
    a=np.array(Image.open(H+f).convert('RGBA'))
    if a[3,3,3]>10: d=np.abs(a[...,:3].astype(int)-a[3,3,:3].astype(int)).sum(-1)<150;a[d,3]=0
    m=Image.fromarray(a);m=m.crop(m.getbbox());s=min(700/m.width,560/m.height);m=m.resize((round(m.width*s),round(m.height*s)),Image.LANCZOS)
    W=Image.new('RGBA',(750,600),(236,226,204,255));W.alpha_composite(m,((750-m.width)//2,585-m.height));W.convert('RGB').save(H+f'card_{k}.png')
Image.open(H+'../castle1/card_now.png').save(H+'card_now.png')
