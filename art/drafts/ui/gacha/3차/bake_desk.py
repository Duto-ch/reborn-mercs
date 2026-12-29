"""책상 그림에서 켜진 촛불을 지우고(불꽃은 코드가 그린다) 188×390으로 잘라 board/play/desk_*.png로 굽는다. 고른 C는 art/ui/deed_desk.png로도"""
from pathlib import Path
from PIL import Image
D=Path(__file__).resolve().parent; P=D.parents[4]/'board/play'
# 원본, 자르는 자리, 불꽃 상자(원본 좌표)
for k,n,ox,oy,(x0,y0,x1,y1) in (('a',0,8,14,(43,19,55,39)),('b',2,14,28,(153,34,167,55)),('c',1,16,14,(43,17,54,39))):
    im=Image.open(D/f'그림/desk{n}.png').convert('RGB'); s=im.load()
    for y in range(y0,y1+1):
        m=(x0+x1)//2; L=[s[x0-1-i,y] for i in range(m-x0+1)]; Q=[s[x1+1+i,y] for i in range(x1-m)]
        for i in range(m-x0+1): s[x0+i,y]=L[i]          # 왼쪽 절반은 왼쪽 이웃, 오른쪽 절반은 오른쪽 이웃을 뒤집어 채운다
        for i in range(x1-m): s[x1-i,y]=Q[i]
    if k=='c': im.save(D.parents[4]/'art/ui/deed_desk.png')          # 고른 것: 게임은 자르지 않은 그림을 쓴다
    im.crop((ox,oy,ox+188,oy+390)).save(P/f'desk_{k}.png',optimize=True)
