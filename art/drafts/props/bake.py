"""사용자가 준 소품을 art/props 로. 도트는 그대로 두고 여백과 땅에 묻힐 밑동만 자른다. python3 bake.py → python3 tools/atlas.py"""
import pathlib
from PIL import Image
P = pathlib.Path(__file__).resolve().parent; O = P.parents[1] / 'props'
# 받은 그림(사막과정원, 묘지의 받은것/): (놓을 곳, 땅에 묻을 줄 수). 항아리와 해골은 모래에 반쯤 묻히고, 비스듬히 쓰러진 기둥은 낮은 쪽이 묻혀야 뜨지 않는다
for n, (to, sink) in dict(barrel_cactus=('desert/s_cactus', 0), sandstone_rocks=('desert/s_stones', 0), sandstone_boulder=('desert/s_rock', 0), golden_grass=('desert/s_grass', 0), thorny_shrub=('desert/s_shrub', 0),
    amphora=('desert/s_jar', 17), clay_pots=('desert/s_pots', 5), cattle_skull=('desert/s_skull', 9), fallen_sandstone_column=('desert/s_fallen', 8),
    white_stones=('sky/s_stones', 0), green_grass=('sky/s_grass', 0), fallen_marble_column=('sky/s_fallen', 0),
    teal_grass=('grave/s_grass', 0), dark_boulder=('grave/s_rock', 0), small_tombstone=('grave/s_tomb3', 0), dead_shrub=('grave/s_shrub', 0), stone_cross=('grave/s_cross', 0)).items():
    a = Image.open(next(P.glob(f'*/받은것/{n}.png'))).convert('RGBA'); x0, y0, x1, y1 = a.getbbox(); a = a.crop((x0, y0, x1, y1 - sink)); a.crop(a.getbbox()).save(O / f'{to}.png')
