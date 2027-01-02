"""시안 고르기 페이지에 쓸 그림(board/img)과 목록(board/topics.js)을 만든다. 새 시안은 T에 새 id로 한 줄 더한다.
python3 tools/board.py        바뀐 원본만 다시 굽는다
game: 지금 게임에 있는 것, open: 고를 차례, rec: 추천, play: 크게 보기에서 직접 해 보는 코드(board/play/<이름>.js), live: 카드 안에서 바로 눌러 보는 코드(같은 폴더). 고른 것은 페이지의 DB picks/<id>에 쌓인다"""
import hashlib, json, os, sys
from PIL import Image, ImageSequence
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = ROOT + '/art/drafts/'; O = ROOT + '/board/img/'
G = 6                                                      # 비교 그림에서 칸 사이 틈
abc = lambda now, *n: [('now', now), *zip('abc', n)]
def grid(f, c, r, top=0): return lambda k: (D + f, c, r, k, top)   # 비교 그림 한 장을 칸으로 자른다. top: 위에 박힌 '지금, A, B' 글자를 잘라 낼 높이
def each(*fs): return lambda k: (fs[k],)                   # 파일이 따로 있다. 목록이면 장면을 차례로 넘긴다
FX = '전투 이펙트'; UI = '화면'; MON = '몬스터'; BG = '배경'; GA = D + 'ui/gacha/'
fx = lambda id, nm, f, game, *n: dict(id=id, g=FX, name=nm, game=game, o=abc('예전', *n), src=grid('effects/' + f, 2, 2, 34))
R1 = ('굵은 만화풍', '그림풍', '빛 입자풍')
CUT = [('now', '안 넣음'), ('a', '한칼에 화면이 두 쪽'), ('b', '세 번 베어 조각조각'), ('c', '갈라진 틈에 그 용병이 크게'), ('d', '유리처럼 깨짐')]  # 화면이 잘리는 스킬
T = [
  dict(id='ch10bg', g=BG, name='10장 배경: 태엽 기사, 해골 병사, 서큐버스가 나오는 곳', open=1, game='a', rec='a', o=[('now', '전: 10장이 없어 1장으로 돌아감'), ('a', '한밤의 태엽 축제 (GPT). 임시로 게임에 넣음'), ('b', '붉은 장미 궁정 (제미나이)'), ('c', '멈춘 태엽 성채 (GPT)')], src=each(*[D + f'backgrounds/ch10/card_{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='forgehit7', g=UI, name='대장간 강화 7차: 6차 A와 C에서 테두리만 바꿈 (성공 → 실패 → 다섯 단계째 성공 차례로 나옴)', open=1, game='now', rec='a', o=[('now', '지금: 커졌다 돌아오고 조각'), ('a', '6차 A + 꼬인 금밧줄이 칸을 한 바퀴 감음'), ('b', '6차 A + 모서리에서 덩굴 장식이 자라남'), ('c', '6차 A + 붉은 테에 금구슬. 불빛이 돎'), ('d', '6차 C + 꼬인 금밧줄이 칸을 한 바퀴 감음'), ('e', '6차 C + 모서리에서 덩굴 장식이 자라남'), ('f', '6차 C + 붉은 테에 금구슬. 불빛이 돎')], src=each(D + 'ui/강화/now.webp', *[D + f'ui/강화/7차/{k}.webp' for k in 'abcdef'])),
  dict(id='forgehit6', g=UI, name='대장간 강화 6차: 5차 B를 기준으로 (성공 → 실패 → 다섯 단계째 성공 차례로 나옴)', game='now', o=[('now', '지금: 커졌다 돌아오고 조각'), ('a', '기준: 5차 B 그대로'), ('b', '타일이 대각선으로 뒤집히며 참. 실패하면 타일이 떨어짐. 다섯 단계째는 타일이 칸을 한 바퀴 두름'), ('c', '네모가 바깥에서 안으로 조여 옴. 실패하면 튕겨 열림. 다섯 단계째는 두 겹 금테와 마름모 징'), ('d', '테두리만 한 바퀴 참. 장비가 안 가려짐. 다섯 단계째는 금테에 왕관'), ('e', '단마다 구리, 은, 금으로 바뀌며 참. 실패하면 은에서 내려감. 다섯 단계째는 세 겹 테')], src=each(D + 'ui/강화/now.webp', D + 'ui/강화/5차/b.webp', *[D + f'ui/강화/6차/{k}.webp' for k in 'bcde'])),
  dict(id='forgehit5', g=UI, name='대장간 강화 5차: 도구 없이 장비와 칸만 움직임 (성공 → 실패 → 다섯 단계째 성공 차례로 나옴)', game='now', o=[('now', '지금: 커졌다 돌아오고 조각'), ('a', '장비가 뛰어올라 한 바퀴 돌고 착지. 실패하면 풀썩 기움. 다섯 단계째는 칸 밖으로 크게 솟아 세 바퀴'), ('b', '칸이 아래부터 금빛으로 딱딱 차오르고 숫자가 굴러 바뀜. 실패하면 차다가 내려감. 다섯 단계째는 금테가 칸을 두름'), ('c', '장비 모양의 밝은 판이 겹겹이 모여 하나가 됨. 실패하면 어긋나 흩어짐. 다섯 단계째는 칸 밖에서부터 모임')], src=each(D + 'ui/강화/now.webp', *[D + f'ui/강화/5차/{k}.webp' for k in 'abc'])),
  dict(id='forgehit4', g=UI, name='대장간 강화 4차: 네모 칸 안에서만, 다섯 단계째만 밖으로 (성공 → 실패 → 다섯 단계째 성공 차례로 나옴)', game='now', o=[('now', '지금: 커졌다 돌아오고 조각'), ('a', '망치질. 실패하면 망치가 튕김. 다섯 단계째는 세 번 두드리고 월계수가 칸을 두름'), ('b', '숫돌에 갈아 날을 세움. 실패하면 돌이 걸려 멈춤. 다섯 단계째는 훈장 리본이 칸을 두름'), ('c', '톱니바퀴가 맞물려 딸깍. 실패하면 헛돌다 빠짐. 다섯 단계째는 큰 톱니가 칸 밖까지 돎')], src=each(D + 'ui/강화/now.webp', *[D + f'ui/강화/4차/{k}.webp' for k in 'abc'])),
  dict(id='forgehit3', g=UI, name='대장간 강화 3차: 이펙트를 모두 새로 그림 (성공 → 실패 → 다섯 단계째 성공 차례로 나옴)', game='now', o=[('now', '지금: 커졌다 돌아오고 조각'), ('a', '망치에 쇳물 방울이 튐. 다섯 단계째는 금빛 띠와 월계수'), ('b', '불에 달군 장비를 물 띠가 감아 식힘. 다섯 단계째는 물꽃이 핌'), ('c', '강화석에서 수정이 자라 장비를 감쌌다가 벌어짐. 실패하면 잿빛으로 무너짐')], src=each(D + 'ui/강화/now.webp', *[D + f'ui/강화/3차/{k}.webp' for k in 'abc'])),
  dict(id='forgehit2', g=UI, name='대장간 강화 2차: 폭발 없이 (성공 → 실패 → 다섯 단계째 성공 차례로 나옴)', game='now', o=[('now', '지금: 커졌다 돌아오고 조각'), ('a', '망치로 땅. 달아올랐다 식음. 다섯 단계째는 세 번 두드리고 빛줄기'), ('b', '불에 달궜다가 물에 담가 식힘. 실패하면 김만 샘'), ('c', '강화석이 스며들어 공중제비 뒤 착지. 실패하면 돌이 튕겨 나옴')], src=each(D + 'ui/강화/now.webp', *[D + f'ui/강화/2차/{k}.webp' for k in 'abc'])),
  dict(id='forgehit', g=UI, name='대장간 강화 (성공 → 실패 → 다섯 단계째 성공 차례로 나옴)', game='now', o=[('now', '지금: 커졌다 돌아오고 조각'), ('a', '망치로 쾅. 실패하면 망치가 튕겨 날아감'), ('b', '불길에 달궈 불기둥. 실패하면 김이 나며 식음'), ('c', '강화석이 빨려 들어가 공중제비 뒤 쿵. 실패하면 돌이 튕겨 나옴')], src=each(*[D + f'ui/강화/{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='uniwalk', g=MON, name='유니크 여섯 걷기: 라크노, 아르젠, 이바크, 리켈트, 프레이엔, 월레인', game='a', rec='a', o=[('now', '전: 통째로 뜨고 기움'), ('a', '발을 번갈아 딛고 팔과 무기가 흔들림')], src=each(*[D + f'mercs_walk/unique/{k}.webp' for k in ('now', 'a')])),
  dict(id='starup', g=UI, name='용병 별 승급', game='a', rec='a', o=[('now', '지금: 금빛 조각만'), ('a', '별이 모여 내려와 몸을 뚫고, 새 별이 줄에 박힘'), ('b', '떠올라 하얗게 물들었다가 빛이 날개처럼 뻗으며 각성'), ('c', '뛰어올라 별을 잡고 쾅 내려옴')], src=each(*[D + f'ui/승급/{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='skbtn', live='skbtn', g=UI, name='스킬 버튼을 누르는 순간', game='a', rec='b', o=[('now', '지금: 속성 빛만'), ('a', '버튼이 펑 커졌다가 통통 돌아옴'), ('b', '용병이 빛살과 함께 튀어나옴'), ('c', '카드가 한 바퀴 돌며 날아올라 쾅, 옆 버튼도 들썩'), ('d', '카드가 베였다가 착 붙음')], src=each(*[D + f'ui/스킬버튼/sk_{k}.png' for k in ('now', 'a', 'b', 'c', 'd')])),
  dict(id='chibi_gobatk', g=MON, name='치비 고블린 공격', game='c', rec='c', o=[('now', '지금 게임'), ('a', '픽셀랩 원본: 글로 지시'), ('b', '픽셀랩 원본: 뼈대 방식'), ('c', 'A에서 몽둥이 크기를 맞추고 하얀 점을 지움')], src=each(*[D + f'monsters/chibi/공격_{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='chibi_gobwalk', g=MON, name='치비 고블린 걷기: 팔과 다리는 반대로', game='b', rec='c', o=[('now', '지금 게임'), ('a', '픽셀랩 원본: 글로 지시'), ('b', '픽셀랩 원본: 뼈대 방식'), ('c', 'B의 팔과 몸 + 다리는 직접 찍음')], src=each(*[D + f'monsters/chibi/걷기_{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='chibi_goblin3', g=MON, name='치비 몽둥이 고블린 3차: 정면 (픽셀랩 원본 그대로)', game='now', rec='b', o=[('now', '지금 게임 (32x28도트)'), ('a', '정면 1 (16x16)'), ('b', '정면 2 (21x17)'), ('c', '지난번 2차 B (15x15)')], src=each(*[D + f'monsters/chibi/고블린3_{k}.png' for k in ('now', 'a', 'b', 'c')])),
  dict(id='chibi_goblin2', g=MON, name='치비 몽둥이 고블린 2차: 용병 크기 (픽셀랩 원본 그대로)', game='now', rec='a', o=[('now', '지금 게임 (32x28도트)'), ('a', '2차: 밑그림을 주고 다시 그림 (22x16)'), ('b', '2차: 글로만 시킴 (15x15)'), ('c', '1차 원본: 밑그림 (32x24)'), ('d', '1차 원본: 글 (33x29)')], src=each(*[D + f'monsters/chibi/고블린2_{k}.png' for k in ('now', 'a', 'b', 'c', 'd')])),
  dict(id='chibi_goblin', g=MON, name='치비 몽둥이 고블린 1차 (너무 큼)', game='now', rec='a', o=abc('지금', '용병처럼 머리가 크고 몸이 작음', '키는 그대로, 그림만 단순하게'), src=each(*[D + f'monsters/chibi/고블린_비교_{k}.png' for k in ('now', 'a', 'b')])),
  dict(id='chibi_armor', g=MON, name='치비 망령 갑옷', game='now', rec='a', o=abc('지금', '용병처럼 머리가 크고 몸이 작음', '키는 그대로, 그림만 단순하게'), src=each(*[D + f'monsters/chibi/망령갑옷_비교_{k}.png' for k in ('now', 'a', 'b')])),
  dict(id='sk_ragnar', g=FX, name='라크노 스킬: 종언의 불기둥 (유니크)', game='a', rec='a', o=[('now', '지금'), ('a', '땅이 차례로 터지며 달려가 큰 불기둥이 솟음'), ('b', '운석이 떨어진 자리에서 불기둥이 솟음'), ('c', '불 회오리 셋이 모여 불기둥이 됨')], src=each(*[D + f'effects/등급연출/ragnar_{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='sk_oberon', g=FX, name='오벨린 스킬: 꽃잎 폭풍 (유니크)', game='a', rec='a', o=[('now', '지금'), ('a', '꽃잎 회오리와 바람이 적들을 휩쓺'), ('b', '적마다 연꽃이 피고 꽃잎이 터짐'), ('c', '큰 마법진 위로 꽃잎 칼날이 몰아침')], src=each(*[D + f'effects/등급연출/oberon_{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='sk_greta', g=FX, name='그레치아 스킬: 잿더미 장례 (언커먼, 새 이름)', game='b', rec='a', o=[('now', '지금'), ('a', '이름 "재만 남기는 불": 불타서 재로 흩날림'), ('b', '이름 "잿속의 손아귀": 땅에서 손이 솟아 붙잡음')], src=each(*[D + f'effects/등급연출/greta_{k}.webp' for k in ('now', 'a', 'b')])),
  dict(id='sk_einar', g=FX, name='에이델 스킬: 멎지 않는 분노 (언커먼)', game='a', rec='b', o=[('now', '지금'), ('a', '분노에 휩싸여 할퀴듯 벰'), ('b', '분노에 휩싸여 핏빛으로 두 번 벰')], src=each(*[D + f'effects/등급연출/einar_{k}.webp' for k in ('now', 'a', 'b')])),
  dict(id='sk_arthur', g=FX, name='아르젠 스킬: 잠들지 않는 호수', game='a', rec='a', o=[('now', '지금 (금빛 오라)'), ('a', '용병마다 발밑에서 물이 튀고 물결이 두 번 퍼짐'), ('b', '물기둥이 아르젠부터 차례로 솟음')], src=each(*[D + f'effects/호수와호령/arthur_{k}.webp' for k in ('now', 'a', 'b')])),
  dict(id='sk_thorsten', g=FX, name='토르칸 스킬: 전열을 깨우는 호령', game='a', rec='a', o=[('now', '지금 (검은 구멍)'), ('a', '외침이 붉은 파동으로 세 번 퍼져 나감'), ('b', '발을 굴러 적들의 땅이 차례로 꺼짐'), ('c', '종소리처럼 금빛 고리가 세 번 울림')], src=each(*[D + f'effects/호수와호령/thorsten_{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='rwbox2', g=FX, name='보상 받기: 모닥불 보상 창 2차', game='c', rec='a', o=[('now', '지금'), ('a', '빨리감기: 낮과 밤이 지나는 동안 용병들이 사냥하고 숫자가 차오름'), ('b', '귀환: 용병들이 전리품을 이고 와서 차례로 쏟아 놓음'), ('c', '창 없이 화면 가운데에 큰 상자가 쿵 떨어져 열림')], src=each(*[D + f'effects/보상/m_{k}.webp' for k in ('now', 'd', 'e', 'f')])),
  dict(id='rwbox', g=FX, name='보상 받기: 모닥불 보상 창', game='now', rec='c', o=[('now', '지금'), ('a', '상자가 쿵 떨어져 들썩이다 열리고 동전이 솟음'), ('b', '동전이 비처럼 쏟아져 쌓이고, 받으면 한꺼번에 빨려 올라감'), ('c', '밤 모닥불 곁에 용병들이 모여 상자를 엶')], src=each(*[D + f'effects/보상/m_{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='rwquest', g=FX, name='보상 받기: 임무 보상', game='a', rec='a', o=[('now', '지금'), ('a', '보석이 튀어올라 차례로 위 칸에 꽂힘 (1초)'), ('b', '전장에 쏟아져 튀었다가 빨려 올라감 (1.9초)'), ('c', '인장을 쾅 찍고 임무가 뒤집히며 큰 보석이 날아감 (1.2초)')], src=each(*[D + f'effects/보상/q_{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='window2', g=UI, name='창 다듬기 2차: 용병 정보와 탑 입장', game='a', rec='d', o=[('now', '지금'), ('a', '지난번 B 그대로 (후보)'), ('b', '수배서: 뜯긴 양피지에 도장'), ('c', '수집 카드: 등급 색 테두리에 이름 띠와 메달'), ('d', '비스듬한 판: 스킬 버튼, 보스 소개와 같은 기울기')], src=each(*[D + f'ui/창/{k}.webp' for k in ('now', 'b', 'd', 'e', 'f')])),
  dict(id='window1', g=UI, name='창 다듬기: 용병 정보와 탑 입장', game='now', o=[('now', '지금'), ('a', '금테 장부: 크림 종이 그대로, 금테와 이름판'), ('b', '큰 그림 카드: 그림이 창 위쪽을 꽉 채움'), ('c', '밤 창: 어두운 보랏빛 바탕에 금테')], src=each(*[D + f'ui/창/{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='dmgnum', g=FX, name='피해 숫자의 움직임', game='c', o=[('now', '지금'), ('a', '하얗게 크게 떠서 쿵 박힘'), ('b', '자릿수가 차례로 통통 튀어오름'), ('c', '맞은 쪽으로 튕겨 날아가 땅에 튐')], src=each(*[D + f'effects/피해숫자/{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='chnext4', g=FX, name='스테이지 넘어가기 4차: 새로운 장 (3차 A 다듬기)', game='b', o=[('now', '지금'), ('a', '지난번에 고른 A 그대로'), ('b', '땅이 늘어났다가 새 땅으로 튕겨 돌아옴 (1.4초)'), ('c', 'B + 용병이 남아 빛줄기를 끌며 달림 (1.4초)'), ('d', 'B + 달이 지나가고 동이 트며 도착 (2초)')], src=each(D + 'effects/스테이지/ch_now.webp', D + 'effects/스테이지/ch3_a.webp', *[D + f'effects/스테이지/ch4_{k}.webp' for k in 'bcd'])),
  dict(id='chnext3', g=FX, name='스테이지 넘어가기 3차: 새로운 장', game='now', o=[('now', '지금'), ('a', '튀어 나가면 땅이 색 줄기로 번지며 바뀜 (1.4초)'), ('b', '크게 다가와 내달리다 한꺼번에 튀어 나감 (2초)'), ('c', '멈추지 않고 달려 새 땅의 경계를 넘음 (1.8초)')], src=each(D + 'effects/스테이지/ch_now.webp', *[D + f'effects/스테이지/ch3_{k}.webp' for k in 'abc'])),
  dict(id='stgnext2', g=FX, name='스테이지 넘어가기 2차: 일반 칸', game='c', o=[('now', '지금'), ('a', '번호가 쿵쿵쿵 박히고 들이받아 날림'), ('b', '앞을 막은 방책을 부수고 돌파'), ('c', '전원이 튀어 나갔다 미끄러져 들어옴')], src=each(D + 'effects/스테이지/st_now.webp', *[D + f'effects/스테이지/st2_{k}.webp' for k in 'abc'])),
  dict(id='chnext2', g=FX, name='스테이지 넘어가기 2차: 새로운 장', game='now', o=[('now', '지금'), ('a', '성문이 쾅 닫혔다가 박살 나며 열림'), ('b', '용병단이 거대한 깃발을 끌고 가로지름'), ('c', '노을을 등진 행군'), ('d', '화면이 조각조각 뒤집힘')], src=each(D + 'effects/스테이지/ch_now.webp', *[D + f'effects/스테이지/ch2_{k}.webp' for k in 'abcd'])),
  dict(id='stgnext', g=FX, name='스테이지 넘어가기: 일반 칸', game='now', o=[('now', '지금'), ('a', '이정표 깃발이 펴지고 그 곁을 지나감'), ('b', '질주하며 번호 띠가 가로지름'), ('c', '문장이 쾅 찍히고 번호가 넘어감')], src=each(*[D + f'effects/스테이지/st_{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='chnext', g=FX, name='스테이지 넘어가기: 새로운 장', game='now', o=[('now', '지금'), ('a', '여정 지도에서 다음 땅 속으로 (2.2초)'), ('b', '새 땅이 비스듬한 판으로 밀려듦 (1.9초)'), ('c', '구름 위로 뛰어올라 착지 (2.5초)')], src=each(*[D + f'effects/스테이지/ch_{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='ult_richard', g=FX, name='리켈트 필살기: 마지막 사냥감', game='b', o=[('now', '지금'), ('a', '흑백 반전 → 정적 → 대폭발 (1.1초)'), ('b', '집중선 속 돌진 → A (1.7초)'), ('c', '검에 불이 붙는 클로즈업 → B (2.3초)')], src=each(*[D + f'effects/필살기/richard_{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='cut_richard', g=FX, name='화면 잘림: 리켈트 · 마지막 사냥감 (대검으로 크게 한칼)', game='now', o=[*CUT], src=each(*[D + f'effects/화면베기/richard_{k}.webp' for k in ('now', 'a', 'b', 'c', 'd')])),
  dict(id='cut_ivar', g=FX, name='화면 잘림: 이바크 · 칼날 소용돌이 (쌍칼로 여러 번 벰)', game='now', o=[*CUT], src=each(*[D + f'effects/화면베기/ivar_{k}.webp' for k in ('now', 'a', 'b', 'c', 'd')])),
  dict(id='cut_william', g=FX, name='화면 잘림: 월레인 · 해일 관통 (화살이 일직선으로 뚫음)', game='now', o=[*CUT], src=each(*[D + f'effects/화면베기/william_{k}.webp' for k in ('now', 'a', 'b', 'c', 'd')])),
  dict(id='cut_ragnar', g=FX, name='화면 잘림: 라크노 · 종언의 불기둥 (도끼)', game='now', o=[*CUT], src=each(*[D + f'effects/화면베기/ragnar_{k}.webp' for k in ('now', 'a', 'b', 'c', 'd')])),
  dict(id='bossin2', g=FX, name='보스 등장 2차', game='a', o=[('a', '대각선으로 떨어져 쿵 → 비스듬한 판에 소개'), ('b', '소개를 먼저 하고 불꼬리를 끌며 낙하'), ('c', '떨어지다 멈춰 소개하고 마저 떨어짐'), ('d', '땅을 뚫고 솟구쳐 내려찍고 소개')], src=each(*[D + f'effects/보스/in2_{k}.webp' for k in 'abcd'])),
  dict(id='uniqcut', g=FX, name='유니크 스킬: 화면이 잘린다', game='now', o=[('now', '지금'), ('a', '한칼에 화면이 두 쪽'), ('b', '세 번 베어 조각조각'), ('c', '갈라진 틈에 그 용병이 크게'), ('d', '유리처럼 깨짐')], src=each(*[D + f'effects/화면베기/ragnar_{k}.webp' for k in ('now', 'a', 'b', 'c', 'd')])),
  dict(id='bossin', g=FX, name='보스 등장', game='now', o=abc('지금', '하늘에서 쿵 떨어지며 땅이 갈라짐', '어둠 속 그림자로 걸어 나와 포효', '비스듬한 판에 크게 잡고 등장'), src=each(*[D + f'effects/보스/in_{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='bossout', g=FX, name='보스 처치', game='a', o=abc('지금', '몸에서 빛이 새다가 폭발', '화면이 멎고 한칼에 두 동강', '재가 되어 날아가고 동전 비'), src=each(*[D + f'effects/보스/out_{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='fevlogo2', g=FX, name='FEVER 글자에 연출 더하기', game='a', o=[('now', '더하기 전'), ('a', '떨어지고 뛰고 흩어진다')], src=each(D + 'effects/피버3/a.webp', D + 'effects/피버3/game.webp')),
  dict(id='atk2_ragnar', g='용병 공격 모션', name='라크노 기본 공격 (무기는 원본 그대로)', game='now', o=[('now', '지금'), ('a', '치켜들어 내려찍기')], src=each(D + 'mercs_atk/ragnar_now.webp', D + 'mercs_atk/ragnar_b.webp')),
  dict(id='atk2_ivar', g='용병 공격 모션', name='이바크 기본 공격 (무기는 원본 그대로)', game='now', o=[('now', '지금'), ('a', '파고들어 두 번 베기')], src=each(D + 'mercs_atk/ivar_now.webp', D + 'mercs_atk/ivar_b.webp')),
  dict(id='atk2_richard', g='용병 공격 모션', name='리켈트 기본 공격 (무기는 원본 그대로)', game='now', o=[('now', '지금'), ('a', '크게 휘둘러 베기')], src=each(D + 'mercs_atk/richard_now.webp', D + 'mercs_atk/richard_b.webp')),
  dict(id='atk2_william', g='용병 공격 모션', name='월레인 기본 공격 (무기는 원본 그대로)', game='now', o=[('now', '지금'), ('a', '힘껏 당겨 쏘기')], src=each(D + 'mercs_atk/william_now.webp', D + 'mercs_atk/william_b.webp')),
  dict(id='atk2_bjorn', g='용병 공격 모션', name='비오크 기본 공격 (무기는 원본 그대로)', game='now', o=[('now', '지금'), ('a', '힘껏 당겨 쏘기')], src=each(D + 'mercs_atk/bjorn_now.webp', D + 'mercs_atk/bjorn_b.webp')),
  dict(id='atk2_isolde', g='용병 공격 모션', name='이솔렌 기본 공격 (무기는 원본 그대로)', game='now', o=[('now', '지금'), ('a', '불을 모아 뿜기')], src=each(D + 'mercs_atk/isolde_now.webp', D + 'mercs_atk/isolde_b.webp')),
  dict(id='atk2_solveig', g='용병 공격 모션', name='솔베나 기본 공격 (무기는 원본 그대로)', game='now', o=[('now', '지금'), ('a', '얼음을 모아 뿜기')], src=each(D + 'mercs_atk/solveig_now.webp', D + 'mercs_atk/solveig_b.webp')),
  dict(id='atk2_oberon', g='용병 공격 모션', name='오벨린 기본 공격 (무기는 원본 그대로)', game='now', o=[('now', '지금'), ('a', '날개 펴고 꽃빛 모으기')], src=each(D + 'mercs_atk/oberon_now.webp', D + 'mercs_atk/oberon_b.webp')),
  dict(id='atk2_asta', g='용병 공격 모션', name='아스테나 기본 공격 (무기는 원본 그대로)', game='now', o=[('now', '지금'), ('a', '땋은 머리 펄럭, 저주 모으기')], src=each(D + 'mercs_atk/asta_now.webp', D + 'mercs_atk/asta_b.webp')),
  dict(id='atk2_eleanor', g='용병 공격 모션', name='엘레나드 기본 공격 (무기는 원본 그대로)', game='now', o=[('now', '지금'), ('a', '빛을 모아 뿜기')], src=each(D + 'mercs_atk/eleanor_now.webp', D + 'mercs_atk/eleanor_b.webp')),
  dict(id='atk2_freydis', g='용병 공격 모션', name='프레이엔 기본 공격 (무기는 원본 그대로)', game='now', o=[('now', '지금'), ('a', '양갈래 펄럭, 잎빛 모으기')], src=each(D + 'mercs_atk/freydis_now.webp', D + 'mercs_atk/freydis_b.webp')),
  dict(id='numfont3', g=UI, name='숫자 3차: 게임 곳곳에 넣어 본 모습', game='now', o=[('now', '갈무리 (지금 게임)')] + list(zip('abcdef', ('통통한 숫자', '달리는 숫자 (기울임)', '갈무리, 필드만 명암', 'Press Start 2P', 'Jersey 10', 'Jersey 15'))), src=each(*[D + f'ui/숫자3/{k}.png' for k in ('now', *'abcdef')])),
  dict(id='numfont2', g=FX, name='피해 숫자 2차: 도트 숫자만', game='now', o=[('now', '갈무리 (획 고른 지금 게임)')] + list(zip('abcdef', ('통통한 숫자', '달리는 숫자 (기울임)', '갈무리에 명암', 'Press Start 2P', 'Jersey 10', 'Jersey 15'))), src=each(*[D + f'ui/숫자2/{k}.png' for k in ('now', *'abcdef')])),
  dict(id='numfont', g=UI, name='숫자 글꼴 (위는 피해 숫자, 아래는 메뉴)', game='now', o=[('now', '갈무리11')] + list(zip('abcdefg', ('카페24 당당해의 숫자', 'Lilita One', 'Russo One', 'Bangers', 'Anton', 'Jersey 25', 'Bungee'))), src=lambda k: (D + f'ui/숫자/{(["now"] + list("abcdefg"))[k]}.png',)),
  dict(id='rambtn3', live='ram3', g=UI, name='돌격 버튼 3차: 쇳물 + 두근거림', game='a', o=abc('불만 뺀 것', '쇳물이 심장처럼 뛴다', '넘쳐서 테두리로 흐른다', '하얗게 달아오른다'), src=each(*[D + f'ui/버튼연출/ram3_{k}.png' for k in ('now', 'a', 'b', 'c')])),
  dict(id='fever4', g=FX, name='피버 3차: 축제의 밤 + 오락실', game='a', o=abc('지금', '오락실 축제', '밤의 놀이공원', '네온 거리'), src=each(D + 'effects/피버2/now.webp', *[D + f'effects/피버3/{k}.webp' for k in 'abc'])),
  dict(id='fevlogo', g=FX, name='FEVER 글자', game='a', o=abc('지금', '입체 오락실', '전구 간판', '네온관'), src=each(D + 'effects/피버3/글자_now.png', *[D + f'effects/피버3/글자_{k}.webp' for k in 'abc'])),
  dict(id='font3', g=UI, name='글꼴 3차', game='c', o=[('now', '해바라기')] + list(zip('abcdefghij', ('원스토어 모바일POP', '넥슨 풋볼고딕', '카페24 당당해', '검은고딕', '도현체', '카페24 아네모네', '티몬 몬소리체', '태나다체', '어그로체', '원스토어 제목체'))), src=lambda k: (D + f'ui/글꼴3/{(["now"] + list("abcdefghij"))[k]}.png',)),
  dict(id='rambtn2', live='ram2', g=UI, name='돌격 버튼 2차', game='now', o=abc('불만 뺀 것', '용병들이 안에서 뛴다', '쇳물이 차올라 끓는다', '두근거리며 커진다'), src=each(*[D + f'ui/버튼연출/ram2_{k}.png' for k in ('now', 'a', 'b', 'c')])),
  dict(id='fever3', g=FX, name='피버 2차', game='now', o=abc('지금', '축제의 밤', '금빛 각성', '오락실'), src=each(*[D + f'effects/피버2/{k}.webp' for k in ('now', 'd', 'e', 'f')])),
  dict(id='font2', g=UI, name='글꼴 2차: 게임에 입힌 화면', game='now', o=[('now', '해바라기')] + list(zip('abcdefghi', ('메이플스토리체', '배찌체', '여기어때 잘난체', '카페24 써라운드', '원스토어 모바일POP', '던파 비트비트체', '카페24 당당해', '넥슨 풋볼고딕', 'G마켓 산스'))), src=lambda k: (D + f'ui/글꼴/game_{(["now"] + list("abcdefghi"))[k]}.webp',)),
  dict(id='rambtn', live='ram', g=UI, name='돌격 버튼 1차: 불 대신', game='now', o=abc('불만 뺀 것', '검이 뽑혀 나온다', '번개가 감긴다', '화살표가 솟는다'), src=each(*[D + f'ui/버튼연출/ram_{k}.png' for k in ('now', 'a', 'b', 'c')])),
  dict(id='press', live='press', g=UI, name='버튼 누르는 맛', game='a', o=abc('지금', '통통 튀고 테두리가 퍼짐', '깊게 눌리고 빛이 쓸고 감', '번쩍이고 충격선이 터짐'), src=each(*[D + f'ui/버튼연출/press_{k}.png' for k in ('now', 'a', 'b', 'c')])),
  dict(id='fever2', g=FX, name='피버 1차', game='now', o=abc('지금', '붉은 무대', '질주', '황금 들판'), src=each(*[D + f'effects/피버2/{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='font', g=UI, name='글꼴 1차', game='now', o=[('now', '해바라기 + 갈무리11')] + list(zip('abcdefghijkl', ('갈무리11', '갈무리14', '네오둥근모', '주아', '도현', '검은고딕', '베이글팻', '구기', '동글', '연성', '송명', '함렛'))), src=lambda k: (D + f'ui/글꼴/{(["now"] + list("abcdefghijkl"))[k]}.png',)),
  dict(id='magichit', g=FX, name='마법사의 기본 공격이 맞을 때', game='b', o=abc('지금', '별빛이 터지고 고리', '얇은 마법진'), src=each(*[D + f'effects/작은타격/마법탄_{k}.webp' for k in ('now', 'a', 'b')])),
  dict(id='snipehit', g=FX, name='저격수의 기본 공격이 맞을 때', game='c', o=abc('지금', '쇳소리 나는 불티', '총알 자국과 연기', '뚫고 지나가는 불꽃'), src=each(*[D + f'effects/작은타격/저격_{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='succubus84', rec='a', g=MON, name='서큐버스 보스 2차, 84x84로 뽑은 것', game='now', o=abc('지금 보스', '보디슈트, 72x96 (제미나이)', '여왕 드레스, 69x90 (제미나이)', '보디슈트, 111x157 (피그마 GPT)') + [('d', '여왕 드레스, 122x176 (피그마 GPT)'), ('e', '가죽 재킷, 127x174 (피그마 GPT)')], src=each(D + 'monsters/succubus/card_now.png', *[D + f'monsters/succubus/84/card_{k}.png' for k in 'abcde'])),
  dict(id='succubus', rec='b', g=MON, name='서큐버스 보스 1차', game='now', o=abc('지금 보스', '여왕 드레스 (피그마 GPT)', '보디슈트와 타이츠 (제미나이)', '가죽 재킷 (피그마 GPT)'), src=each(*[D + f'monsters/succubus/card_{k}.png' for k in ('now', 'a', 'b', 'c')])),
  dict(id='abyssprop', g=BG, name='8장 심연의 균열 소품', game='now', o=abc('소품 없음', 'GPT', '제미나이'), src=each(*[D + f'backgrounds/props/card_abyss_{k}.webp' for k in ('now', 'a', 'b')])),
  dict(id='castleprop', g=BG, name='9장 마왕의 성 소품', game='now', o=abc('소품 없음', 'GPT', '제미나이'), src=each(*[D + f'backgrounds/props/card_castle_{k}.webp' for k in ('now', 'a', 'b')])),
  dict(id='abyssbg', g=BG, name='8장 심연의 균열 배경', game='e', o=abc('예전', 'GPT', '제미나이') + [('d', '받은 그림, 네 층'), ('e', '받은 새 하늘')], src=each(*[D + f'backgrounds/card_abyss_{k}.webp' for k in ('now', 'a', 'b', 'd', 'e')])),
  dict(id='abyssair', g=BG, name='8장 대기 원근', game='now', o=abc('적용 전', '전체 적용', '산맥만'), src=each(*[D + f'backgrounds/air/card_abyss_{k}.webp' for k in ('now', 'a', 'b')])),
  dict(id='castleair', g=BG, name='9장 대기 원근', game='b', o=abc('적용 전', '전체 적용', '벽과 회랑만'), src=each(*[D + f'backgrounds/air/card_castle_{k}.webp' for k in ('now', 'a', 'b')])),
  dict(id='castlebg', g=BG, name='9장 마왕의 성 배경', game='d', o=abc('예전', 'GPT', '제미나이') + [('d', '받은 그림, 세 층')], src=each(*[D + f'backgrounds/card_castle_{k}.webp' for k in ('now', 'a', 'b', 'd')])),
  dict(id='orcatk', g=MON, name='오크 공격: 두 손과 한 손', game='now', o=[('now', '두 손 내려찍기'), ('a', '한 손 휘두르기')], src=each(*[D + f'monsters/orc/motion/픽셀랩/show_{k}.webp' for k in ('atk', 'atk_한손')])),
  dict(id='orcmove2', g=MON, name='오크 움직임, 픽셀랩', game='now', o=[('now', '걷기'), ('a', '도끼 내려찍기')], src=each(*[D + f'monsters/orc/motion/픽셀랩/show_{k}.webp' for k in ('walk', 'atk')])),
  dict(id='orcmove', g=MON, name='오크 움직임, 손으로 찍은 것', game='now', o=[('now', '걷기'), ('a', '공격')], src=each(*[D + f'monsters/orc/motion/show_{k}.webp' for k in ('walk', 'atk')])),
  dict(id='orc3', g=MON, name='오크, 처음부터 42x42로 뽑은 것', rec='b', game='now', o=abc('지금', '고른 원본', '42x42로 뽑은 것 (피그마 GPT)', '게임 안에서'), src=each(*[D + f'monsters/orc/{k}.png' for k in ('card_now', 'card_orig', 'card_42', 'card_42_small')])),
  dict(id='orc2', g=MON, name='오크, 손으로 옮긴 것', game='now', o=abc('지금', '원본', '손으로 옮긴 것', '게임 안에서'), src=each(*[D + f'monsters/orc/card_{k}.png' for k in ('now', 'orig', 'new', 'small')])),
  dict(id='orc', g=MON, name='오크 원본', game='now', o=abc('지금', '도끼 전사 (GPT)', '철갑 중보병 (제미나이)', '쌍칼 광전사 (피그마)'), src=each(*[D + f'monsters/orc/card_{k}.png' for k in ('now', 'a', 'b', 'c')])),
  dict(id='castlemon2', g=MON, name='마왕의 성 새 몬스터 2차', game='now', o=abc('지금', '보물 상자 미믹 (GPT)', '뿔투구 방패병 (제미나이)', '불갈기 악몽마 (피그마)'), src=each(*[D + f'monsters/castle1/card_{k}.png' for k in ('now', 'a', 'b', 'c')])),
  dict(id='castlemon', g=MON, name='마왕의 성 새 몬스터 1차', game='now', o=abc('지금', '보물 상자 미믹 (GPT)', '뿔투구 방패병 (제미나이)', '불갈기 악몽마 (피그마)'), src=each(*[D + f'monsters/castle1/1차/card_{k}.png' for k in ('now', 'a', 'b', 'c')])),
  dict(id='houndwalk2', g=MON, name='수호견 걷기', game='d', o=[('now', '픽셀랩'), ('d', '직접 다시 그림'), ('c', '고관절까지 + 양감'), ('b', '고관절까지'), ('a', '다리만 다시 그림'), ('e', 'GPT 시트')], src=each(*[D + f'monsters/sky1/motion/gpt/show_walk_{k}.webp' for k in ('pl', 'repaint4', 'repaint3', 'repaint2', 'repaint', 'gpt')])),
  dict(id='houndatk', g=MON, name='수호견 공격: 픽셀랩과 GPT', game='now', o=[('now', '픽셀랩 (지금 게임)'), ('a', 'GPT 시트')], src=each(*[D + f'monsters/sky1/motion/gpt/show_atk_{k}.webp' for k in ('pl', 'gpt')])),
  dict(id='skymon', g=MON, name='천공 성소 새 몬스터', game='c', o=abc('지금', '구름 양', '새끼 그리핀', '대리석 수호견'), src=each(*[D + f'monsters/sky1/card_{k}.png' for k in ('now', 'a', 'b', 'c')])),
  dict(id='allout5', g=FX, name='총공격: 달과 구름이 사라지는 방법', game='s', o=[('now', '지금 게임'), ('p', '지난 A안(위로 빠짐)'), ('a', '제자리에서 페이드 아웃'), ('b', '달은 위로, 구름은 좌우로 갈라지며 페이드 아웃'), ('s', 'B에 산데비스탄 잔상')], src=each(D + 'effects/총공격/now.webp', D + 'effects/총공격/4차/a.webp', *[D + f'effects/총공격/{k}.webp' for k in ('a', 'b', 'final10')])),
  dict(id='allout4', g=FX, name='총공격: 달 색 고르기', game='a', o=[('now', '지금 게임'), ('p', '지난 A안(한 장 그림)'), ('a', '황금 보름달과 뭉게구름'), ('b', '푸른 달과 물결 구름'), ('c', '붉은 월식과 폭풍 구름')], src=each(D + 'effects/총공격/now.webp', D + 'effects/총공격/3차/a.webp', *[D + f'effects/총공격/4차/{k}.webp' for k in 'abc'])),
  dict(id='allout3', g=FX, name='총공격: 달과 구름 1차', game='now', o=[('now', '지금 게임'), ('p', '지난 B안'), ('a', '황금 보름달과 뭉게구름'), ('b', '푸른 달과 물결 구름'), ('c', '붉은 월식과 폭풍 구름')], src=each(D + 'effects/총공격/now.webp', D + 'effects/총공격/2차/b.webp', *[D + f'effects/총공격/3차/{k}.webp' for k in 'abc'])),
  dict(id='allout2', g=FX, name='총공격 2차', game='now', o=abc('지금', '사선 컷인을 가르면 땅이 갈라진다', '달을 등지고 연달아 꽂혀 대폭발', '띠에서 돌진해 베고 벼락이 떨어진다'), src=each(*[D + f'effects/총공격/2차/{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='allout', g=FX, name='총공격 1차', game='now', o=abc('지금', '사선 컷인을 한 칼에 가르기', '달을 등지고 뛰어올라 유성처럼 꽂기', '가로 띠에서 다 함께 돌진'), src=each(*[D + f'effects/총공격/1차/{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='relic', g=UI, name='유물 고르기 창', game='b', o=abc('지금', '조명 진열대', '보물 상자', '유물 카드'), src=each(*[D + f'ui/relic/{k}.webp' for k in ('now', 'a', 'b', 'c')])),
  dict(id='death4', g=FX, name='처치 연기: 셋을 무작위로', game='c', o=[('now', '한 가지'), ('a', '닮은 셋'), ('b', '모양이 다른 셋'), ('c', '닮은 셋, 밝게')], src=each(*[D + f'effects/3차/trio_{k}.webp' for k in ('now', 'a', 'b', 'l')])),
  dict(id='death3', g=FX, name='처치: 탱글, 팝콘, 퐁퐁퐁', game='now', o=abc('뭉게구름', '탱글', '팝콘', '퐁퐁퐁'), src=each(*[D + f'effects/3차/{k}.webp' for k in ('now', 'puff_a', 'puff_b', 'puff_c')])),
  dict(id='death2', g=FX, name='처치: 고리와 버섯구름', game='now', o=[('now', '뭉게구름'), ('a', '고리 연기'), ('b', '버섯구름')], src=each(*[D + f'effects/3차/{k}.webp' for k in ('now', 'a', 'b')])),
  dict(id='skillrow2', g=UI, name='여섯 명 스킬 버튼 줄', game='c', o=abc('칸만 좁힌 것', '얼굴 칸', '두 줄 넓은 칸', '빗금 카드'), src=each(*[D + f'ui/skillrow/{k}.png' for k in ('now', 'a', 'b', 'c')])),
  dict(id='gacha3', g=UI, name='모집 연출', game='c', play='gacha3', o=abc('카드팩', '계약서: 술자리 탁자', '계약서: 방패와 검', '계약서: 지도'), src=each([GA + f'그림/gnow{i}.png' for i in (1, 2, 3, 4)], *[GA + f'3차/모집3_{k}.webp' for k in 'ABC'])),
  dict(id='gacha2', g=UI, name='모집 연출 2차', game='now', play='gacha2', o=abc('카드팩', '계약서에 인장 찍기', '주점 문 두드리기', '금화 열 닢'), src=each([GA + f'그림/gnow{i}.png' for i in (1, 2, 3, 4)], *[GA + f'2차/모집2_{k}.webp' for k in 'ABC'])),
  dict(id='gacha', g=UI, name='모집 연출 1차', game='now', o=abc('카드팩', '계약서와 사자 인장', '주점 문', '도트 카드팩'), src=each([GA + f'그림/gnow{i}.png' for i in (1, 2, 3, 4)], GA + '모집_A_계약서.webp', GA + '모집_B_주점문.webp', GA + '모집_C_카드팩.webp')),
  dict(id='tavern', g=UI, name='모집 탭 그림', game='a', o=[('now', '주점'), ('a', '벽난로가 있는 실내'), ('b', '불빛이 새는 문 앞')], src=grid('ui/gacha/모집탭_그림.gif', 1, 3)),
  dict(id='forgebar', g=UI, name='대장간 막대', game='b', o=abc('막대', '달군 쇠와 망치', '놋쇠 계기판', '칼날'), src=grid('ui/forge_bar/bar.gif', 2, 2)),
  fx('hit', '기본 공격', '2차/01_기본공격.gif', 'b', '번쩍이는 별', '날카로운 불꽃', '둔탁한 먼지'),
  fx('skillhit', '스킬 타격', '2차/02_스킬타격.gif', 'b', '갈라지는 고리', '큰 섬광', '가벼운 고리와 별'),
  fx('slash', '베기', '2차/03_베기.gif', 'b', '굵은 초승달', '푸른 검기', '붉은 X자'),
  fx('death', '처치', '2차/04_처치.gif', 'b', '구름과 별', '펑 터지는 연기', '바닥 먼지'),
  fx('pillar', '빛기둥', '2차/05_빛기둥.gif', 'c', '굵은 금빛 기둥', '가는 빛기둥', '내리꽂히는 벼락'),
  fx('buff', '강화', '2차/06_강화.gif', 'now', '솟는 칼', '금빛 기둥', '둥근 보호막'),
  fx('heal', '치유', '2차/07_치유.gif', 'a', '초록 십자', '연꽃과 빛 고리', '피어나는 꽃'),
  fx('stun', '기절', '2차/08_기절.gif', 'b', '도는 별', '별과 새', '물음표'),
  dict(id='poison', g=FX, name='독', game='d', o=[*abc('예전', '거품', '튀는 산성액', '독 웅덩이'), ('d', '받은 그림: 연금술 거품')], src=lambda k: (D + 'effects/독_받은것/시안_d.webp',) if k == 4 else grid('effects/2차/09_독.gif', 2, 2, 34)(k)),
  fx('forge', '대장간·모집 불티', '2차/10_강화불티.gif', 'a', '금빛 별 조각', '쇠 불꽃', '퍼지는 고리'),
  fx('levelup', '레벨 업', '1_레벨업.gif', 'a', *R1), fx('boom', '폭발', '2_폭발.gif', 'c', *R1), fx('fire', '불 스킬', '3_불스킬.gif', 'c', *R1), fx('ice', '얼음 스킬', '4_얼음스킬.gif', 'c', *R1), fx('wind', '바람 스킬', '5_바람스킬.gif', 'c', *R1),
  dict(id='stars', g=UI, name='별자리', game='c', o=abc('예전', '모서리 테두리와 섬광', '도는 고리와 별조각', '내려오는 빛과 별똥별'), src=grid('effects/6_별자리.gif', 2, 2, 34)),
  dict(id='menu', g=UI, name='메뉴 디자인', game='cur', o=[('cur', '지금 메뉴'), *[(str(i + 1), n) for i, n in enumerate('하늘,밤하늘,모험 수첩,넓은 전장,만화책,젤리,고전 RPG,포근한 카드,마름모,청록 금장,나무 간판'.split(','))]], src=lambda k: (D + 'ui/지금메뉴.png',) if not k else (D + f'ui/시안-비교{["", "2", "3"][k // 4]}.png', (32 + k % 2 * 784, 112 + k % 4 // 2 * 1686, 752, 1560))),
  dict(id='skyboss', g=MON, name='천공 성소 보스', game='l0', o=[(f'l{i}', f'구름사자 {i + 1}') for i in range(4)] + [(f'g{i}', f'그리핀 {i + 1}') for i in range(4)], src=lambda k: (D + f'lion/{"griffin" if k > 3 else "lion"}{k % 4}.png',)),
]
def frames(s, k):
    if isinstance(s[0], list): assert all(abs(w / h - 376 / 780) < .02 for w, h in (Image.open(f).size for f in s[0])), f'세로 화면만 장면으로 넘길 수 있다: {s[0]}'
    if isinstance(s[0], list): return [Image.open(f).convert('RGB').resize((376, 780), Image.BOX) for f in s[0]], 1000
    im = Image.open(s[0]); ms = im.info.get('duration') or 80; box = None
    if len(s) == 5: _, c, r, k, top = s; w = (im.width - G * (c - 1)) // c; h = (im.height - G * (r - 1)) // r; box = (k % c * (w + G), k // c * (h + G)); box = (box[0], box[1] + top, box[0] + w, box[1] + h)
    elif len(s) == 2: x, y, w, h = s[1]; box = (x, y, x + w, y + h)
    return [f.convert('RGBA' if im.mode in ('RGBA', 'P') and 'transparency' in im.info or im.mode == 'RGBA' else 'RGB').crop(box) if box else f.copy() for f in ImageSequence.Iterator(im)], ms
os.makedirs(O, exist_ok=True); same = {}; out = [];   # same: 똑같은 그림은 처음 것 하나만 가리킨다(아티팩트는 파일 512개까지)
ids = [t['id'] for t in T]; assert len(set(ids)) == len(ids)
for t in T:
    src = t.pop('src'); keys = [k for k, _ in t['o']]; assert t['game'] in keys and t.get('rec', 'a') in keys + ['a'], t['id']
    for i, (k, n) in enumerate(t['o']):
        s = src(i); fn = f'{t["id"]}-{k}.webp'; p = O + fn; srcs = s[0] if isinstance(s[0], list) else [s[0]]
        if not os.path.exists(p) or os.path.getmtime(p) < max(map(os.path.getmtime, srcs)):
            if s[0].endswith('.webp') if isinstance(s[0], str) else 0: open(p, 'wb').write(open(s[0], 'rb').read())
            else:
                F, ms = frames(s, i); q = dict(quality=90) if t['id'] == 'menu' else dict(lossless=True); F[0].save(p, method=4, **q, **(dict(save_all=True, append_images=F[1:], duration=ms, loop=0) if len(F) > 1 else {}))
        w, h = Image.open(p).size; t['o'][i] = dict(k=k, n=n, w=w, h=h, img='img/' + same.setdefault(hashlib.sha1(open(p, 'rb').read()).hexdigest(), fn))
    out.append(t)
open(ROOT + '/board/topics.js', 'w').write('// tools/board.py가 만든 것\nexport default ' + json.dumps(out, ensure_ascii=False, indent=1) + ';\n')
print(len(out), '주제', sum(len(t['o']) for t in out), '그림', sum(os.path.getsize(O + f) for f in os.listdir(O)) // 1024, 'KB')
