"""GPT가 아홉 마리 시트(axe42_아홉_피그마.png, 한 칸 약 7.3픽셀)로 뽑은 오크 → 42x42 도트 orc.png
sheet3.png은 시트의 셋째 칸을 퍼펙트 픽셀로 되돌린 것(42x44). 비슷한 줄 둘을 빼서 42줄로 맞추고, 색을 A 원본의 색으로 바꾼다.
python3 art/drafts/monsters/orc/make42.py"""
import os,numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/';a=np.array(Image.open(H+'sheet3.png').convert('RGBA')).astype(int)
# 배경 마젠타가 번진 도트는 옆 도트 색으로
for y,x in zip(*np.where((a[...,3]>0)&(a[...,0]-a[...,1]>60)&(a[...,2]-a[...,1]>40))): print('번진 도트',x,y,a[y,x]);a[y,x]=a[y,x+1]
while a.shape[0]>42:
    d=[np.abs(a[y]-a[y+1]).sum() if 4<y<a.shape[0]-3 else 1e9 for y in range(a.shape[0]-1)];y=int(np.argmin(d));print('뺀 줄',y);a=np.delete(a,y,0)
# 색: 재질마다 A 원본(axe_gpt.png)의 색을 어두운 것부터. 재질은 색상으로 가르고, 그 안에서 밝기 순서로 대응시킨다
R={'skin':'3f4632 5f6341 7d7f4b 989655 b3ae6a','hide':'542f29 6b3b2b 884a2e 9e5932','fur':'b88b6e dfbc96 edd9b7','iron':'443c54 5a5066 756574','eye':'d8700f ffb01c'}
R={k:np.array([tuple(bytes.fromhex(c)) for c in v.split()]) for k,v in R.items()}
def kind(r,g,b):
    if max(r,g,b)<46: return None
    if r>190 and b<110: return 'eye'
    if r>150 and b>95: return 'fur'
    if b>r: return 'iron'
    return 'skin' if g>=r*.93 else 'hide'
hs,ws=np.where(a[...,3]>0);K=[kind(*a[y,x][:3]) for y,x in zip(hs,ws)];o=np.zeros(a.shape,'uint8');L=a[...,:3]@[.3,.59,.11]
for k in {*K}:
    I=[i for i,q in enumerate(K) if q==k]
    if k is None: v=[(0x2b,0x1d,0x2f)]*len(I)
    else: l=np.array([L[hs[i],ws[i]] for i in I]);lo,hi=np.percentile(l,[4,96]);v=R[k][np.clip((l-lo)/(hi-lo+1e-6)*len(R[k]),0,len(R[k])-1).astype(int)]
    print(k,len(I))
    for i,c in zip(I,v): o[hs[i],ws[i]]=(*c,255)
assert o.shape[:2]==(42,42),o.shape
for x,y,c in ((17,11,'ffb01c'),(18,11,'6b5d55'),(17,12,'5f6341'),(1,31,'dfbc96'),(11,21,'dfbc96')): o[y,x]=(*bytes.fromhex(c),255) # 흐려진 눈, 날과 소매에 튄 점
Image.fromarray(o).save(H+'orc.png')
