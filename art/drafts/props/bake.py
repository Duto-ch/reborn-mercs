"""사용자가 준 소품을 art/props 로. 도트는 그대로 두고 여백과 땅에 묻힐 밑동만 자른다(SMALL 만 줄인다). python3 bake.py → python3 tools/atlas.py"""
import pathlib, numpy as np
from PIL import Image
from scipy import ndimage as nd
P = pathlib.Path(__file__).resolve().parent; O = P.parents[1] / 'props'
SMALL = dict(amphora=.66, clay_pots=.66, cattle_skull=.66, barrel=.66, red_mushrooms=.66, apple_crate=.66, pumpkins=.72)   # 앞의 셋은 사용자가 작게 해 달라고 함. 나머지도 실제로 작은 물건이라 용병(약 26도트)과 비슷한 키로
def epx(a):   # 도트 모양을 살려 두 배로(Scale2x)
    p=np.pad(a,((1,1),(1,1),(0,0)),'edge');e=lambda u,v:(u==v).all(-1)
    A,B,C,D=p[:-2,1:-1],p[1:-1,2:],p[1:-1,:-2],p[2:,1:-1];o=np.repeat(np.repeat(a,2,0),2,1)
    for (y,x),m,s in (((0,0),e(C,A)&~e(C,D)&~e(A,B),A),((0,1),e(A,B)&~e(A,C)&~e(B,D),B),((1,0),e(D,C)&~e(D,B)&~e(C,A),C),((1,1),e(B,D)&~e(B,A)&~e(D,C),D)):
        t=o[y::2,x::2];t[m]=s[m]
    return o
def shrink(im,k,trim=1):   # 움직이는 그림은 칸마다 자리가 달라지지 않게 여백을 그대로 둔다
    a=np.array(im.crop(im.getbbox()) if trim else im);h,w=a.shape[:2];H,W=round(h*k),round(w*k);L=a[...,:3]@np.array([.3,.59,.11])
    M=a[...,3]>0;edge=M&~nd.binary_erosion(M,nd.generate_binary_structure(2,1));ink=np.median(a[edge][:,:3],0)
    pal=np.unique(a[M][:,:3],axis=0).astype(float)
    b=epx(epx(a)).astype(float);S=b.shape[0]/H,b.shape[1]/W;o=np.zeros((H,W,4),np.uint8)
    for y in range(H):
        for x in range(W):
            c=b[int(y*S[0]):max(int(y*S[0])+1,int((y+1)*S[0])),int(x*S[1]):max(int(x*S[1])+1,int((x+1)*S[1]))].reshape(-1,4);v=c[c[:,3]>0]
            if len(v)<len(c)*.5: continue
            l=v[:,:3]@np.array([.3,.59,.11]);d=l<45      # 어두운 선이 셋 중 하나를 넘으면 선, 아니면 선을 뺀 색
            q=v[d,:3].mean(0) if d.mean()>.42 else v[~d,:3].mean(0);o[y,x,:3]=pal[((pal-q)**2).sum(1).argmin()];o[y,x,3]=255
    m=o[...,3]>0;r=m&~nd.binary_erosion(m,nd.generate_binary_structure(2,1));o[r,:3]=ink
    return Image.fromarray(o)
# 배치 고치기에서 사용자가 줄여 놓은 것: 이름@%. 이미 줄인 소품은 받은 원본에서 한 번에 줄인다. GIF 는 칸마다 줄인다
VAR = {'grass/s_log': (50, 1), 'grass/cart': (75, 1), 'grass/s_barrel': (75, 'barrel'), 'grass/s_grass': (66, 1), 'desert/s_pots': (50, 'clay_pots'), 'desert/s_skull': (50, 'cattle_skull'), 'grave/s_skulls': (66, 1), 'sky/s_crystal': (66, 1), 'snow/s_shrub': (75, 1)}
SINK = {}
# 받은 그림(지역마다 받은것/): (놓을 곳, 땅에 묻을 줄 수). 항아리와 해골은 모래에 반쯤 묻히고, 비스듬히 쓰러진 기둥은 낮은 쪽이 묻혀야 뜨지 않는다
for n, (to, sink) in dict(barrel_cactus=('desert/s_cactus', 0), sandstone_rocks=('desert/s_stones', 0), sandstone_boulder=('desert/s_rock', 0), golden_grass=('desert/s_grass', 0), thorny_shrub=('desert/s_shrub', 0),
    amphora=('desert/s_jar', 4), clay_pots=('desert/s_pots', 4), cattle_skull=('desert/s_skull', 5), fallen_sandstone_column=('desert/s_fallen', 8),
    white_stones=('sky/s_stones', 0), green_grass=('sky/s_grass', 0), fallen_marble_column=('sky/s_fallen', 0),
    teal_grass=('grave/s_grass', 0), dark_boulder=('grave/s_rock', 0), small_tombstone=('grave/s_tomb3', 0), dead_shrub=('grave/s_shrub', 0), stone_cross=('grave/s_cross', 0),
    berry_bush=('grass/s_bush_berry', 0), white_bush=('grass/s_bush_flower', 0), signpost=('grass/s_sign', 0), fallen_log=('grass/s_log', 0), mossy_stump=('grass/s_stump', 4), barrel=('grass/s_barrel', 0), firewood=('grass/s_wood', 0),
    orange_bush=('autumn/s_bush_orange', 0), red_bush=('autumn/s_bush_red', 0), leafy_boulder=('autumn/s_rock', 0), brown_stones=('autumn/s_stones', 0), leaf_pile=('autumn/s_leaves', 0), orange_grass=('autumn/s_grass', 0),
    mushroom_log=('autumn/s_log', 0), red_mushrooms=('autumn/s_mushroom', 0), apple_crate=('autumn/s_crate', 0), pumpkins=('autumn/s_pumpkin', 0)).items():
    a = Image.open(next(P.glob(f'*/받은것/{n}.png'))).convert('RGBA'); a = shrink(a, SMALL[n]) if n in SMALL else a; x0, y0, x1, y1 = a.getbbox(); a = a.crop((x0, y0, x1, y1 - sink)); a.crop(a.getbbox()).save(O / f'{to}.png'); SINK[n] = sink
for to, (z, src) in VAR.items():
    if (O / f'{to}.gif').exists():
        g = Image.open(O / f'{to}.gif'); F = []
        for i in range(g.n_frames): g.seek(i); F.append(g.convert('RGBA'))
        b = [m(v) for m, v in zip((min, min, max, max), zip(*(c.getbbox() for c in F)))]; F = [shrink(c.crop(b), z / 100, 0) for c in F]
        F[0].save(O / f'{to}@{z}.gif', save_all=True, append_images=F[1:], duration=150, loop=0, disposal=2)
    elif src == 1: shrink(Image.open(O / f'{to}.png').convert('RGBA'), z / 100).save(O / f'{to}@{z}.png')
    else: a = shrink(Image.open(next(P.glob(f'*/받은것/{src}.png'))).convert('RGBA'), SMALL[src] * z / 100); a.crop((0, 0, a.width, a.height - round(SINK[src] * z / 100))).save(O / f'{to}@{z}.png')
