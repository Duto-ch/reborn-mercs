"""받은 무너진 회랑(원화.webp)에서 앞 기둥만 남기고 흐릿한 뒷벽을 걷어낸다. python3 peel.py 나올파일"""
import sys
import numpy as np
from pathlib import Path
from PIL import Image
from scipy import ndimage as nd
a=np.array(Image.open(Path(__file__).with_name('원화.webp')).convert('RGBA'));H,W=a.shape[:2]
on=a[...,3]>128;v=np.where(on,a[...,:3].max(2),255)
keep=np.zeros((H,W),bool)   # 앞에 선 것: 기둥 넷, 작은 기둥 셋, 부서진 선반, 난간, 등불
for x0,y0,x1,y1 in [(50,265,178,H),(414,265,494,H),(398,492,513,H),(850,265,932,H),(830,492,952,H),(1166,265,1298,H),(208,404,262,H),(1080,404,1130,H),(662,404,714,H),(155,362,308,412),(228,404,268,440),(1036,362,1190,412),(1078,404,1118,440),(618,362,855,404),(640,404,712,424),(688,336,855,376),(155,336,212,372),(1118,336,1190,372),(512,228,549,310),(1136,230,1174,328),(1268,336,W,H),(0,336,78,404)]: keep[y0:y1,x0:x1]=1
keep[404:,:46]=0;keep[404:,1300:]=0
core=on&~keep&(nd.minimum_filter(v,9)>38);core=nd.binary_opening(core,iterations=2)
l,n=nd.label(core);sz=nd.sum(core,l,range(n+1));core=np.isin(l,np.where(sz>500)[0][np.where(sz>500)[0]>0])
m=nd.binary_dilation(core,iterations=6)&~keep&(v>28)
for x0,y0,x1,y1 in [(513,346,646,386),(262,346,320,364),(1022,346,1060,364),(394,330,414,492),(494,330,513,492),(832,424,850,492),(932,330,952,492)]: m[y0:y1,x0:x1]=1   # 뒷벽의 난간
r=on&~m;l,n=nd.label(r,np.ones((3,3)));sz=nd.sum(r,l,range(n+1));r&=sz[l]>400   # 떨어져 남은 조각
a[~r]=0;Image.fromarray(a).save(sys.argv[1],lossless=True)
