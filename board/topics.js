// tools/board.py가 만든 것
export default [
 {
  "id": "ch10bg",
  "g": "배경",
  "name": "10장 배경: 태엽 기사, 해골 병사, 서큐버스가 나오는 곳",
  "open": 1,
  "game": "a",
  "rec": "a",
  "o": [
   {
    "k": "now",
    "n": "전: 10장이 없어 1장으로 돌아감",
    "w": 780,
    "h": 1145,
    "img": "img/ch10bg-now.webp"
   },
   {
    "k": "a",
    "n": "한밤의 태엽 축제 (GPT). 임시로 게임에 넣음",
    "w": 780,
    "h": 1145,
    "img": "img/ch10bg-a.webp"
   },
   {
    "k": "b",
    "n": "붉은 장미 궁정 (제미나이)",
    "w": 780,
    "h": 1145,
    "img": "img/ch10bg-b.webp"
   },
   {
    "k": "c",
    "n": "멈춘 태엽 성채 (GPT)",
    "w": 780,
    "h": 1145,
    "img": "img/ch10bg-c.webp"
   }
  ]
 },
 {
  "id": "forgehit7",
  "g": "화면",
  "name": "대장간 강화 7차: 6차 A와 C에서 테두리만 바꿈 (성공 → 실패 → 다섯 단계째 성공 차례로 나옴)",
  "open": 1,
  "game": "now",
  "rec": "a",
  "o": [
   {
    "k": "now",
    "n": "지금: 커졌다 돌아오고 조각",
    "w": 382,
    "h": 275,
    "img": "img/forgehit7-now.webp"
   },
   {
    "k": "a",
    "n": "6차 A + 꼬인 금밧줄이 칸을 한 바퀴 감음",
    "w": 382,
    "h": 275,
    "img": "img/forgehit7-a.webp"
   },
   {
    "k": "b",
    "n": "6차 A + 모서리에서 덩굴 장식이 자라남",
    "w": 382,
    "h": 275,
    "img": "img/forgehit7-b.webp"
   },
   {
    "k": "c",
    "n": "6차 A + 붉은 테에 금구슬. 불빛이 돎",
    "w": 382,
    "h": 275,
    "img": "img/forgehit7-c.webp"
   },
   {
    "k": "d",
    "n": "6차 C + 꼬인 금밧줄이 칸을 한 바퀴 감음",
    "w": 382,
    "h": 275,
    "img": "img/forgehit7-d.webp"
   },
   {
    "k": "e",
    "n": "6차 C + 모서리에서 덩굴 장식이 자라남",
    "w": 382,
    "h": 275,
    "img": "img/forgehit7-e.webp"
   },
   {
    "k": "f",
    "n": "6차 C + 붉은 테에 금구슬. 불빛이 돎",
    "w": 382,
    "h": 275,
    "img": "img/forgehit7-f.webp"
   }
  ]
 },
 {
  "id": "forgehit6",
  "g": "화면",
  "name": "대장간 강화 6차: 5차 B를 기준으로 (성공 → 실패 → 다섯 단계째 성공 차례로 나옴)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금: 커졌다 돌아오고 조각",
    "w": 382,
    "h": 275,
    "img": "img/forgehit7-now.webp"
   },
   {
    "k": "a",
    "n": "기준: 5차 B 그대로",
    "w": 382,
    "h": 275,
    "img": "img/forgehit6-a.webp"
   },
   {
    "k": "b",
    "n": "타일이 대각선으로 뒤집히며 참. 실패하면 타일이 떨어짐. 다섯 단계째는 타일이 칸을 한 바퀴 두름",
    "w": 382,
    "h": 275,
    "img": "img/forgehit6-b.webp"
   },
   {
    "k": "c",
    "n": "네모가 바깥에서 안으로 조여 옴. 실패하면 튕겨 열림. 다섯 단계째는 두 겹 금테와 마름모 징",
    "w": 382,
    "h": 275,
    "img": "img/forgehit6-c.webp"
   },
   {
    "k": "d",
    "n": "테두리만 한 바퀴 참. 장비가 안 가려짐. 다섯 단계째는 금테에 왕관",
    "w": 382,
    "h": 275,
    "img": "img/forgehit6-d.webp"
   },
   {
    "k": "e",
    "n": "단마다 구리, 은, 금으로 바뀌며 참. 실패하면 은에서 내려감. 다섯 단계째는 세 겹 테",
    "w": 382,
    "h": 275,
    "img": "img/forgehit6-e.webp"
   }
  ]
 },
 {
  "id": "forgehit5",
  "g": "화면",
  "name": "대장간 강화 5차: 도구 없이 장비와 칸만 움직임 (성공 → 실패 → 다섯 단계째 성공 차례로 나옴)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금: 커졌다 돌아오고 조각",
    "w": 382,
    "h": 275,
    "img": "img/forgehit7-now.webp"
   },
   {
    "k": "a",
    "n": "장비가 뛰어올라 한 바퀴 돌고 착지. 실패하면 풀썩 기움. 다섯 단계째는 칸 밖으로 크게 솟아 세 바퀴",
    "w": 382,
    "h": 275,
    "img": "img/forgehit5-a.webp"
   },
   {
    "k": "b",
    "n": "칸이 아래부터 금빛으로 딱딱 차오르고 숫자가 굴러 바뀜. 실패하면 차다가 내려감. 다섯 단계째는 금테가 칸을 두름",
    "w": 382,
    "h": 275,
    "img": "img/forgehit6-a.webp"
   },
   {
    "k": "c",
    "n": "장비 모양의 밝은 판이 겹겹이 모여 하나가 됨. 실패하면 어긋나 흩어짐. 다섯 단계째는 칸 밖에서부터 모임",
    "w": 382,
    "h": 275,
    "img": "img/forgehit5-c.webp"
   }
  ]
 },
 {
  "id": "forgehit4",
  "g": "화면",
  "name": "대장간 강화 4차: 네모 칸 안에서만, 다섯 단계째만 밖으로 (성공 → 실패 → 다섯 단계째 성공 차례로 나옴)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금: 커졌다 돌아오고 조각",
    "w": 382,
    "h": 275,
    "img": "img/forgehit7-now.webp"
   },
   {
    "k": "a",
    "n": "망치질. 실패하면 망치가 튕김. 다섯 단계째는 세 번 두드리고 월계수가 칸을 두름",
    "w": 382,
    "h": 275,
    "img": "img/forgehit4-a.webp"
   },
   {
    "k": "b",
    "n": "숫돌에 갈아 날을 세움. 실패하면 돌이 걸려 멈춤. 다섯 단계째는 훈장 리본이 칸을 두름",
    "w": 382,
    "h": 275,
    "img": "img/forgehit4-b.webp"
   },
   {
    "k": "c",
    "n": "톱니바퀴가 맞물려 딸깍. 실패하면 헛돌다 빠짐. 다섯 단계째는 큰 톱니가 칸 밖까지 돎",
    "w": 382,
    "h": 275,
    "img": "img/forgehit4-c.webp"
   }
  ]
 },
 {
  "id": "forgehit3",
  "g": "화면",
  "name": "대장간 강화 3차: 이펙트를 모두 새로 그림 (성공 → 실패 → 다섯 단계째 성공 차례로 나옴)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금: 커졌다 돌아오고 조각",
    "w": 382,
    "h": 275,
    "img": "img/forgehit7-now.webp"
   },
   {
    "k": "a",
    "n": "망치에 쇳물 방울이 튐. 다섯 단계째는 금빛 띠와 월계수",
    "w": 382,
    "h": 275,
    "img": "img/forgehit3-a.webp"
   },
   {
    "k": "b",
    "n": "불에 달군 장비를 물 띠가 감아 식힘. 다섯 단계째는 물꽃이 핌",
    "w": 382,
    "h": 275,
    "img": "img/forgehit3-b.webp"
   },
   {
    "k": "c",
    "n": "강화석에서 수정이 자라 장비를 감쌌다가 벌어짐. 실패하면 잿빛으로 무너짐",
    "w": 382,
    "h": 275,
    "img": "img/forgehit3-c.webp"
   }
  ]
 },
 {
  "id": "forgehit2",
  "g": "화면",
  "name": "대장간 강화 2차: 폭발 없이 (성공 → 실패 → 다섯 단계째 성공 차례로 나옴)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금: 커졌다 돌아오고 조각",
    "w": 382,
    "h": 275,
    "img": "img/forgehit7-now.webp"
   },
   {
    "k": "a",
    "n": "망치로 땅. 달아올랐다 식음. 다섯 단계째는 세 번 두드리고 빛줄기",
    "w": 382,
    "h": 275,
    "img": "img/forgehit2-a.webp"
   },
   {
    "k": "b",
    "n": "불에 달궜다가 물에 담가 식힘. 실패하면 김만 샘",
    "w": 382,
    "h": 275,
    "img": "img/forgehit2-b.webp"
   },
   {
    "k": "c",
    "n": "강화석이 스며들어 공중제비 뒤 착지. 실패하면 돌이 튕겨 나옴",
    "w": 382,
    "h": 275,
    "img": "img/forgehit2-c.webp"
   }
  ]
 },
 {
  "id": "forgehit",
  "g": "화면",
  "name": "대장간 강화 (성공 → 실패 → 다섯 단계째 성공 차례로 나옴)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금: 커졌다 돌아오고 조각",
    "w": 382,
    "h": 275,
    "img": "img/forgehit7-now.webp"
   },
   {
    "k": "a",
    "n": "망치로 쾅. 실패하면 망치가 튕겨 날아감",
    "w": 382,
    "h": 275,
    "img": "img/forgehit-a.webp"
   },
   {
    "k": "b",
    "n": "불길에 달궈 불기둥. 실패하면 김이 나며 식음",
    "w": 382,
    "h": 275,
    "img": "img/forgehit-b.webp"
   },
   {
    "k": "c",
    "n": "강화석이 빨려 들어가 공중제비 뒤 쿵. 실패하면 돌이 튕겨 나옴",
    "w": 382,
    "h": 275,
    "img": "img/forgehit-c.webp"
   }
  ]
 },
 {
  "id": "uniwalk",
  "g": "몬스터",
  "name": "유니크 여섯 걷기: 라크노, 아르젠, 이바크, 리켈트, 프레이엔, 월레인",
  "game": "a",
  "rec": "a",
  "o": [
   {
    "k": "now",
    "n": "전: 통째로 뜨고 기움",
    "w": 780,
    "h": 389,
    "img": "img/uniwalk-now.webp"
   },
   {
    "k": "a",
    "n": "발을 번갈아 딛고 팔과 무기가 흔들림",
    "w": 780,
    "h": 389,
    "img": "img/uniwalk-a.webp"
   }
  ]
 },
 {
  "id": "starup",
  "g": "화면",
  "name": "용병 별 승급",
  "game": "a",
  "rec": "a",
  "o": [
   {
    "k": "now",
    "n": "지금: 금빛 조각만",
    "w": 382,
    "h": 222,
    "img": "img/starup-now.webp"
   },
   {
    "k": "a",
    "n": "별이 모여 내려와 몸을 뚫고, 새 별이 줄에 박힘",
    "w": 382,
    "h": 222,
    "img": "img/starup-a.webp"
   },
   {
    "k": "b",
    "n": "떠올라 하얗게 물들었다가 빛이 날개처럼 뻗으며 각성",
    "w": 382,
    "h": 222,
    "img": "img/starup-b.webp"
   },
   {
    "k": "c",
    "n": "뛰어올라 별을 잡고 쾅 내려옴",
    "w": 382,
    "h": 222,
    "img": "img/starup-c.webp"
   }
  ]
 },
 {
  "id": "skbtn",
  "live": "skbtn",
  "g": "화면",
  "name": "스킬 버튼을 누르는 순간",
  "game": "a",
  "rec": "b",
  "o": [
   {
    "k": "now",
    "n": "지금: 속성 빛만",
    "w": 376,
    "h": 320,
    "img": "img/skbtn-now.webp"
   },
   {
    "k": "a",
    "n": "버튼이 펑 커졌다가 통통 돌아옴",
    "w": 376,
    "h": 320,
    "img": "img/skbtn-a.webp"
   },
   {
    "k": "b",
    "n": "용병이 빛살과 함께 튀어나옴",
    "w": 376,
    "h": 320,
    "img": "img/skbtn-b.webp"
   },
   {
    "k": "c",
    "n": "카드가 한 바퀴 돌며 날아올라 쾅, 옆 버튼도 들썩",
    "w": 376,
    "h": 320,
    "img": "img/skbtn-c.webp"
   },
   {
    "k": "d",
    "n": "카드가 베였다가 착 붙음",
    "w": 376,
    "h": 320,
    "img": "img/skbtn-d.webp"
   }
  ]
 },
 {
  "id": "chibi_gobatk",
  "g": "몬스터",
  "name": "치비 고블린 공격",
  "game": "c",
  "rec": "c",
  "o": [
   {
    "k": "now",
    "n": "지금 게임",
    "w": 800,
    "h": 500,
    "img": "img/chibi_gobatk-now.webp"
   },
   {
    "k": "a",
    "n": "픽셀랩 원본: 글로 지시",
    "w": 800,
    "h": 500,
    "img": "img/chibi_gobatk-a.webp"
   },
   {
    "k": "b",
    "n": "픽셀랩 원본: 뼈대 방식",
    "w": 800,
    "h": 500,
    "img": "img/chibi_gobatk-b.webp"
   },
   {
    "k": "c",
    "n": "A에서 몽둥이 크기를 맞추고 하얀 점을 지움",
    "w": 800,
    "h": 500,
    "img": "img/chibi_gobatk-c.webp"
   }
  ]
 },
 {
  "id": "chibi_gobwalk",
  "g": "몬스터",
  "name": "치비 고블린 걷기: 팔과 다리는 반대로",
  "game": "b",
  "rec": "c",
  "o": [
   {
    "k": "now",
    "n": "지금 게임",
    "w": 800,
    "h": 440,
    "img": "img/chibi_gobwalk-now.webp"
   },
   {
    "k": "a",
    "n": "픽셀랩 원본: 글로 지시",
    "w": 800,
    "h": 440,
    "img": "img/chibi_gobwalk-a.webp"
   },
   {
    "k": "b",
    "n": "픽셀랩 원본: 뼈대 방식",
    "w": 800,
    "h": 440,
    "img": "img/chibi_gobwalk-b.webp"
   },
   {
    "k": "c",
    "n": "B의 팔과 몸 + 다리는 직접 찍음",
    "w": 800,
    "h": 440,
    "img": "img/chibi_gobwalk-c.webp"
   }
  ]
 },
 {
  "id": "chibi_goblin3",
  "g": "몬스터",
  "name": "치비 몽둥이 고블린 3차: 정면 (픽셀랩 원본 그대로)",
  "game": "now",
  "rec": "b",
  "o": [
   {
    "k": "now",
    "n": "지금 게임 (32x28도트)",
    "w": 850,
    "h": 895,
    "img": "img/chibi_goblin3-now.webp"
   },
   {
    "k": "a",
    "n": "정면 1 (16x16)",
    "w": 850,
    "h": 895,
    "img": "img/chibi_goblin3-a.webp"
   },
   {
    "k": "b",
    "n": "정면 2 (21x17)",
    "w": 850,
    "h": 895,
    "img": "img/chibi_goblin3-b.webp"
   },
   {
    "k": "c",
    "n": "지난번 2차 B (15x15)",
    "w": 850,
    "h": 895,
    "img": "img/chibi_goblin3-c.webp"
   }
  ]
 },
 {
  "id": "chibi_goblin2",
  "g": "몬스터",
  "name": "치비 몽둥이 고블린 2차: 용병 크기 (픽셀랩 원본 그대로)",
  "game": "now",
  "rec": "a",
  "o": [
   {
    "k": "now",
    "n": "지금 게임 (32x28도트)",
    "w": 850,
    "h": 895,
    "img": "img/chibi_goblin3-now.webp"
   },
   {
    "k": "a",
    "n": "2차: 밑그림을 주고 다시 그림 (22x16)",
    "w": 850,
    "h": 895,
    "img": "img/chibi_goblin2-a.webp"
   },
   {
    "k": "b",
    "n": "2차: 글로만 시킴 (15x15)",
    "w": 850,
    "h": 895,
    "img": "img/chibi_goblin3-c.webp"
   },
   {
    "k": "c",
    "n": "1차 원본: 밑그림 (32x24)",
    "w": 850,
    "h": 895,
    "img": "img/chibi_goblin2-c.webp"
   },
   {
    "k": "d",
    "n": "1차 원본: 글 (33x29)",
    "w": 850,
    "h": 895,
    "img": "img/chibi_goblin2-d.webp"
   }
  ]
 },
 {
  "id": "chibi_goblin",
  "g": "몬스터",
  "name": "치비 몽둥이 고블린 1차 (너무 큼)",
  "game": "now",
  "rec": "a",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 850,
    "h": 525,
    "img": "img/chibi_goblin-now.webp"
   },
   {
    "k": "a",
    "n": "용병처럼 머리가 크고 몸이 작음",
    "w": 850,
    "h": 525,
    "img": "img/chibi_goblin-a.webp"
   },
   {
    "k": "b",
    "n": "키는 그대로, 그림만 단순하게",
    "w": 850,
    "h": 525,
    "img": "img/chibi_goblin-b.webp"
   }
  ]
 },
 {
  "id": "chibi_armor",
  "g": "몬스터",
  "name": "치비 망령 갑옷",
  "game": "now",
  "rec": "a",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 850,
    "h": 525,
    "img": "img/chibi_armor-now.webp"
   },
   {
    "k": "a",
    "n": "용병처럼 머리가 크고 몸이 작음",
    "w": 850,
    "h": 525,
    "img": "img/chibi_armor-a.webp"
   },
   {
    "k": "b",
    "n": "키는 그대로, 그림만 단순하게",
    "w": 850,
    "h": 525,
    "img": "img/chibi_armor-b.webp"
   }
  ]
 },
 {
  "id": "sk_ragnar",
  "g": "전투 이펙트",
  "name": "라크노 스킬: 종언의 불기둥 (유니크)",
  "game": "a",
  "rec": "a",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/sk_ragnar-now.webp"
   },
   {
    "k": "a",
    "n": "땅이 차례로 터지며 달려가 큰 불기둥이 솟음",
    "w": 390,
    "h": 377,
    "img": "img/sk_ragnar-a.webp"
   },
   {
    "k": "b",
    "n": "운석이 떨어진 자리에서 불기둥이 솟음",
    "w": 390,
    "h": 377,
    "img": "img/sk_ragnar-b.webp"
   },
   {
    "k": "c",
    "n": "불 회오리 셋이 모여 불기둥이 됨",
    "w": 390,
    "h": 377,
    "img": "img/sk_ragnar-c.webp"
   }
  ]
 },
 {
  "id": "sk_oberon",
  "g": "전투 이펙트",
  "name": "오벨린 스킬: 꽃잎 폭풍 (유니크)",
  "game": "a",
  "rec": "a",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/sk_oberon-now.webp"
   },
   {
    "k": "a",
    "n": "꽃잎 회오리와 바람이 적들을 휩쓺",
    "w": 390,
    "h": 377,
    "img": "img/sk_oberon-a.webp"
   },
   {
    "k": "b",
    "n": "적마다 연꽃이 피고 꽃잎이 터짐",
    "w": 390,
    "h": 377,
    "img": "img/sk_oberon-b.webp"
   },
   {
    "k": "c",
    "n": "큰 마법진 위로 꽃잎 칼날이 몰아침",
    "w": 390,
    "h": 377,
    "img": "img/sk_oberon-c.webp"
   }
  ]
 },
 {
  "id": "sk_greta",
  "g": "전투 이펙트",
  "name": "그레치아 스킬: 잿더미 장례 (언커먼, 새 이름)",
  "game": "b",
  "rec": "a",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/sk_greta-now.webp"
   },
   {
    "k": "a",
    "n": "이름 \"재만 남기는 불\": 불타서 재로 흩날림",
    "w": 390,
    "h": 377,
    "img": "img/sk_greta-a.webp"
   },
   {
    "k": "b",
    "n": "이름 \"잿속의 손아귀\": 땅에서 손이 솟아 붙잡음",
    "w": 390,
    "h": 377,
    "img": "img/sk_greta-b.webp"
   }
  ]
 },
 {
  "id": "sk_einar",
  "g": "전투 이펙트",
  "name": "에이델 스킬: 멎지 않는 분노 (언커먼)",
  "game": "a",
  "rec": "b",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/sk_einar-now.webp"
   },
   {
    "k": "a",
    "n": "분노에 휩싸여 할퀴듯 벰",
    "w": 390,
    "h": 377,
    "img": "img/sk_einar-a.webp"
   },
   {
    "k": "b",
    "n": "분노에 휩싸여 핏빛으로 두 번 벰",
    "w": 390,
    "h": 377,
    "img": "img/sk_einar-b.webp"
   }
  ]
 },
 {
  "id": "sk_arthur",
  "g": "전투 이펙트",
  "name": "아르젠 스킬: 잠들지 않는 호수",
  "game": "a",
  "rec": "a",
  "o": [
   {
    "k": "now",
    "n": "지금 (금빛 오라)",
    "w": 390,
    "h": 377,
    "img": "img/sk_arthur-now.webp"
   },
   {
    "k": "a",
    "n": "용병마다 발밑에서 물이 튀고 물결이 두 번 퍼짐",
    "w": 390,
    "h": 377,
    "img": "img/sk_arthur-a.webp"
   },
   {
    "k": "b",
    "n": "물기둥이 아르젠부터 차례로 솟음",
    "w": 390,
    "h": 377,
    "img": "img/sk_arthur-b.webp"
   }
  ]
 },
 {
  "id": "sk_thorsten",
  "g": "전투 이펙트",
  "name": "토르칸 스킬: 전열을 깨우는 호령",
  "game": "a",
  "rec": "a",
  "o": [
   {
    "k": "now",
    "n": "지금 (검은 구멍)",
    "w": 390,
    "h": 377,
    "img": "img/sk_thorsten-now.webp"
   },
   {
    "k": "a",
    "n": "외침이 붉은 파동으로 세 번 퍼져 나감",
    "w": 390,
    "h": 377,
    "img": "img/sk_thorsten-a.webp"
   },
   {
    "k": "b",
    "n": "발을 굴러 적들의 땅이 차례로 꺼짐",
    "w": 390,
    "h": 377,
    "img": "img/sk_thorsten-b.webp"
   },
   {
    "k": "c",
    "n": "종소리처럼 금빛 고리가 세 번 울림",
    "w": 390,
    "h": 377,
    "img": "img/sk_thorsten-c.webp"
   }
  ]
 },
 {
  "id": "rwbox2",
  "g": "전투 이펙트",
  "name": "보상 받기: 모닥불 보상 창 2차",
  "game": "c",
  "rec": "a",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 780,
    "h": 1520,
    "img": "img/rwbox2-now.webp"
   },
   {
    "k": "a",
    "n": "빨리감기: 낮과 밤이 지나는 동안 용병들이 사냥하고 숫자가 차오름",
    "w": 780,
    "h": 1520,
    "img": "img/rwbox2-a.webp"
   },
   {
    "k": "b",
    "n": "귀환: 용병들이 전리품을 이고 와서 차례로 쏟아 놓음",
    "w": 780,
    "h": 1520,
    "img": "img/rwbox2-b.webp"
   },
   {
    "k": "c",
    "n": "창 없이 화면 가운데에 큰 상자가 쿵 떨어져 열림",
    "w": 780,
    "h": 1520,
    "img": "img/rwbox2-c.webp"
   }
  ]
 },
 {
  "id": "rwbox",
  "g": "전투 이펙트",
  "name": "보상 받기: 모닥불 보상 창",
  "game": "now",
  "rec": "c",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 780,
    "h": 1520,
    "img": "img/rwbox2-now.webp"
   },
   {
    "k": "a",
    "n": "상자가 쿵 떨어져 들썩이다 열리고 동전이 솟음",
    "w": 780,
    "h": 1520,
    "img": "img/rwbox-a.webp"
   },
   {
    "k": "b",
    "n": "동전이 비처럼 쏟아져 쌓이고, 받으면 한꺼번에 빨려 올라감",
    "w": 780,
    "h": 1520,
    "img": "img/rwbox-b.webp"
   },
   {
    "k": "c",
    "n": "밤 모닥불 곁에 용병들이 모여 상자를 엶",
    "w": 780,
    "h": 1520,
    "img": "img/rwbox-c.webp"
   }
  ]
 },
 {
  "id": "rwquest",
  "g": "전투 이펙트",
  "name": "보상 받기: 임무 보상",
  "game": "a",
  "rec": "a",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 780,
    "h": 1520,
    "img": "img/rwquest-now.webp"
   },
   {
    "k": "a",
    "n": "보석이 튀어올라 차례로 위 칸에 꽂힘 (1초)",
    "w": 780,
    "h": 1520,
    "img": "img/rwquest-a.webp"
   },
   {
    "k": "b",
    "n": "전장에 쏟아져 튀었다가 빨려 올라감 (1.9초)",
    "w": 780,
    "h": 1520,
    "img": "img/rwquest-b.webp"
   },
   {
    "k": "c",
    "n": "인장을 쾅 찍고 임무가 뒤집히며 큰 보석이 날아감 (1.2초)",
    "w": 780,
    "h": 1520,
    "img": "img/rwquest-c.webp"
   }
  ]
 },
 {
  "id": "window2",
  "g": "화면",
  "name": "창 다듬기 2차: 용병 정보와 탑 입장",
  "game": "a",
  "rec": "d",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 1456,
    "h": 1360,
    "img": "img/window2-now.webp"
   },
   {
    "k": "a",
    "n": "지난번 B 그대로 (후보)",
    "w": 1456,
    "h": 1360,
    "img": "img/window2-a.webp"
   },
   {
    "k": "b",
    "n": "수배서: 뜯긴 양피지에 도장",
    "w": 1456,
    "h": 1360,
    "img": "img/window2-b.webp"
   },
   {
    "k": "c",
    "n": "수집 카드: 등급 색 테두리에 이름 띠와 메달",
    "w": 1456,
    "h": 1360,
    "img": "img/window2-c.webp"
   },
   {
    "k": "d",
    "n": "비스듬한 판: 스킬 버튼, 보스 소개와 같은 기울기",
    "w": 1456,
    "h": 1360,
    "img": "img/window2-d.webp"
   }
  ]
 },
 {
  "id": "window1",
  "g": "화면",
  "name": "창 다듬기: 용병 정보와 탑 입장",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 1456,
    "h": 1360,
    "img": "img/window2-now.webp"
   },
   {
    "k": "a",
    "n": "금테 장부: 크림 종이 그대로, 금테와 이름판",
    "w": 1456,
    "h": 1360,
    "img": "img/window1-a.webp"
   },
   {
    "k": "b",
    "n": "큰 그림 카드: 그림이 창 위쪽을 꽉 채움",
    "w": 1456,
    "h": 1360,
    "img": "img/window2-a.webp"
   },
   {
    "k": "c",
    "n": "밤 창: 어두운 보랏빛 바탕에 금테",
    "w": 1456,
    "h": 1360,
    "img": "img/window1-c.webp"
   }
  ]
 },
 {
  "id": "dmgnum",
  "g": "전투 이펙트",
  "name": "피해 숫자의 움직임",
  "game": "c",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 780,
    "h": 754,
    "img": "img/dmgnum-now.webp"
   },
   {
    "k": "a",
    "n": "하얗게 크게 떠서 쿵 박힘",
    "w": 780,
    "h": 754,
    "img": "img/dmgnum-a.webp"
   },
   {
    "k": "b",
    "n": "자릿수가 차례로 통통 튀어오름",
    "w": 780,
    "h": 754,
    "img": "img/dmgnum-b.webp"
   },
   {
    "k": "c",
    "n": "맞은 쪽으로 튕겨 날아가 땅에 튐",
    "w": 780,
    "h": 754,
    "img": "img/dmgnum-c.webp"
   }
  ]
 },
 {
  "id": "chnext4",
  "g": "전투 이펙트",
  "name": "스테이지 넘어가기 4차: 새로운 장 (3차 A 다듬기)",
  "game": "b",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/chnext4-now.webp"
   },
   {
    "k": "a",
    "n": "지난번에 고른 A 그대로",
    "w": 390,
    "h": 377,
    "img": "img/chnext4-a.webp"
   },
   {
    "k": "b",
    "n": "땅이 늘어났다가 새 땅으로 튕겨 돌아옴 (1.4초)",
    "w": 390,
    "h": 377,
    "img": "img/chnext4-b.webp"
   },
   {
    "k": "c",
    "n": "B + 용병이 남아 빛줄기를 끌며 달림 (1.4초)",
    "w": 390,
    "h": 377,
    "img": "img/chnext4-c.webp"
   },
   {
    "k": "d",
    "n": "B + 달이 지나가고 동이 트며 도착 (2초)",
    "w": 390,
    "h": 377,
    "img": "img/chnext4-d.webp"
   }
  ]
 },
 {
  "id": "chnext3",
  "g": "전투 이펙트",
  "name": "스테이지 넘어가기 3차: 새로운 장",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/chnext4-now.webp"
   },
   {
    "k": "a",
    "n": "튀어 나가면 땅이 색 줄기로 번지며 바뀜 (1.4초)",
    "w": 390,
    "h": 377,
    "img": "img/chnext4-a.webp"
   },
   {
    "k": "b",
    "n": "크게 다가와 내달리다 한꺼번에 튀어 나감 (2초)",
    "w": 390,
    "h": 377,
    "img": "img/chnext3-b.webp"
   },
   {
    "k": "c",
    "n": "멈추지 않고 달려 새 땅의 경계를 넘음 (1.8초)",
    "w": 390,
    "h": 377,
    "img": "img/chnext3-c.webp"
   }
  ]
 },
 {
  "id": "stgnext2",
  "g": "전투 이펙트",
  "name": "스테이지 넘어가기 2차: 일반 칸",
  "game": "c",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/stgnext2-now.webp"
   },
   {
    "k": "a",
    "n": "번호가 쿵쿵쿵 박히고 들이받아 날림",
    "w": 390,
    "h": 377,
    "img": "img/stgnext2-a.webp"
   },
   {
    "k": "b",
    "n": "앞을 막은 방책을 부수고 돌파",
    "w": 390,
    "h": 377,
    "img": "img/stgnext2-b.webp"
   },
   {
    "k": "c",
    "n": "전원이 튀어 나갔다 미끄러져 들어옴",
    "w": 390,
    "h": 377,
    "img": "img/stgnext2-c.webp"
   }
  ]
 },
 {
  "id": "chnext2",
  "g": "전투 이펙트",
  "name": "스테이지 넘어가기 2차: 새로운 장",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/chnext4-now.webp"
   },
   {
    "k": "a",
    "n": "성문이 쾅 닫혔다가 박살 나며 열림",
    "w": 390,
    "h": 377,
    "img": "img/chnext2-a.webp"
   },
   {
    "k": "b",
    "n": "용병단이 거대한 깃발을 끌고 가로지름",
    "w": 390,
    "h": 377,
    "img": "img/chnext2-b.webp"
   },
   {
    "k": "c",
    "n": "노을을 등진 행군",
    "w": 390,
    "h": 377,
    "img": "img/chnext2-c.webp"
   },
   {
    "k": "d",
    "n": "화면이 조각조각 뒤집힘",
    "w": 390,
    "h": 377,
    "img": "img/chnext2-d.webp"
   }
  ]
 },
 {
  "id": "stgnext",
  "g": "전투 이펙트",
  "name": "스테이지 넘어가기: 일반 칸",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/stgnext2-now.webp"
   },
   {
    "k": "a",
    "n": "이정표 깃발이 펴지고 그 곁을 지나감",
    "w": 390,
    "h": 377,
    "img": "img/stgnext-a.webp"
   },
   {
    "k": "b",
    "n": "질주하며 번호 띠가 가로지름",
    "w": 390,
    "h": 377,
    "img": "img/stgnext-b.webp"
   },
   {
    "k": "c",
    "n": "문장이 쾅 찍히고 번호가 넘어감",
    "w": 390,
    "h": 377,
    "img": "img/stgnext-c.webp"
   }
  ]
 },
 {
  "id": "chnext",
  "g": "전투 이펙트",
  "name": "스테이지 넘어가기: 새로운 장",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/chnext4-now.webp"
   },
   {
    "k": "a",
    "n": "여정 지도에서 다음 땅 속으로 (2.2초)",
    "w": 390,
    "h": 377,
    "img": "img/chnext-a.webp"
   },
   {
    "k": "b",
    "n": "새 땅이 비스듬한 판으로 밀려듦 (1.9초)",
    "w": 390,
    "h": 377,
    "img": "img/chnext-b.webp"
   },
   {
    "k": "c",
    "n": "구름 위로 뛰어올라 착지 (2.5초)",
    "w": 390,
    "h": 377,
    "img": "img/chnext-c.webp"
   }
  ]
 },
 {
  "id": "ult_richard",
  "g": "전투 이펙트",
  "name": "리켈트 필살기: 마지막 사냥감",
  "game": "b",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/ult_richard-now.webp"
   },
   {
    "k": "a",
    "n": "흑백 반전 → 정적 → 대폭발 (1.1초)",
    "w": 390,
    "h": 377,
    "img": "img/ult_richard-a.webp"
   },
   {
    "k": "b",
    "n": "집중선 속 돌진 → A (1.7초)",
    "w": 390,
    "h": 377,
    "img": "img/ult_richard-b.webp"
   },
   {
    "k": "c",
    "n": "검에 불이 붙는 클로즈업 → B (2.3초)",
    "w": 390,
    "h": 377,
    "img": "img/ult_richard-c.webp"
   }
  ]
 },
 {
  "id": "cut_richard",
  "g": "전투 이펙트",
  "name": "화면 잘림: 리켈트 · 마지막 사냥감 (대검으로 크게 한칼)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "안 넣음",
    "w": 390,
    "h": 377,
    "img": "img/cut_richard-now.webp"
   },
   {
    "k": "a",
    "n": "한칼에 화면이 두 쪽",
    "w": 390,
    "h": 377,
    "img": "img/cut_richard-a.webp"
   },
   {
    "k": "b",
    "n": "세 번 베어 조각조각",
    "w": 390,
    "h": 377,
    "img": "img/cut_richard-b.webp"
   },
   {
    "k": "c",
    "n": "갈라진 틈에 그 용병이 크게",
    "w": 390,
    "h": 377,
    "img": "img/cut_richard-c.webp"
   },
   {
    "k": "d",
    "n": "유리처럼 깨짐",
    "w": 390,
    "h": 377,
    "img": "img/cut_richard-d.webp"
   }
  ]
 },
 {
  "id": "cut_ivar",
  "g": "전투 이펙트",
  "name": "화면 잘림: 이바크 · 칼날 소용돌이 (쌍칼로 여러 번 벰)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "안 넣음",
    "w": 390,
    "h": 377,
    "img": "img/cut_ivar-now.webp"
   },
   {
    "k": "a",
    "n": "한칼에 화면이 두 쪽",
    "w": 390,
    "h": 377,
    "img": "img/cut_ivar-a.webp"
   },
   {
    "k": "b",
    "n": "세 번 베어 조각조각",
    "w": 390,
    "h": 377,
    "img": "img/cut_ivar-b.webp"
   },
   {
    "k": "c",
    "n": "갈라진 틈에 그 용병이 크게",
    "w": 390,
    "h": 377,
    "img": "img/cut_ivar-c.webp"
   },
   {
    "k": "d",
    "n": "유리처럼 깨짐",
    "w": 390,
    "h": 377,
    "img": "img/cut_ivar-d.webp"
   }
  ]
 },
 {
  "id": "cut_william",
  "g": "전투 이펙트",
  "name": "화면 잘림: 월레인 · 해일 관통 (화살이 일직선으로 뚫음)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "안 넣음",
    "w": 390,
    "h": 377,
    "img": "img/cut_william-now.webp"
   },
   {
    "k": "a",
    "n": "한칼에 화면이 두 쪽",
    "w": 390,
    "h": 377,
    "img": "img/cut_william-a.webp"
   },
   {
    "k": "b",
    "n": "세 번 베어 조각조각",
    "w": 390,
    "h": 377,
    "img": "img/cut_william-b.webp"
   },
   {
    "k": "c",
    "n": "갈라진 틈에 그 용병이 크게",
    "w": 390,
    "h": 377,
    "img": "img/cut_william-c.webp"
   },
   {
    "k": "d",
    "n": "유리처럼 깨짐",
    "w": 390,
    "h": 377,
    "img": "img/cut_william-d.webp"
   }
  ]
 },
 {
  "id": "cut_ragnar",
  "g": "전투 이펙트",
  "name": "화면 잘림: 라크노 · 종언의 불기둥 (도끼)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "안 넣음",
    "w": 390,
    "h": 377,
    "img": "img/cut_ragnar-now.webp"
   },
   {
    "k": "a",
    "n": "한칼에 화면이 두 쪽",
    "w": 390,
    "h": 377,
    "img": "img/cut_ragnar-a.webp"
   },
   {
    "k": "b",
    "n": "세 번 베어 조각조각",
    "w": 390,
    "h": 377,
    "img": "img/cut_ragnar-b.webp"
   },
   {
    "k": "c",
    "n": "갈라진 틈에 그 용병이 크게",
    "w": 390,
    "h": 377,
    "img": "img/cut_ragnar-c.webp"
   },
   {
    "k": "d",
    "n": "유리처럼 깨짐",
    "w": 390,
    "h": 377,
    "img": "img/cut_ragnar-d.webp"
   }
  ]
 },
 {
  "id": "bossin2",
  "g": "전투 이펙트",
  "name": "보스 등장 2차",
  "game": "a",
  "o": [
   {
    "k": "a",
    "n": "대각선으로 떨어져 쿵 → 비스듬한 판에 소개",
    "w": 390,
    "h": 377,
    "img": "img/bossin2-a.webp"
   },
   {
    "k": "b",
    "n": "소개를 먼저 하고 불꼬리를 끌며 낙하",
    "w": 390,
    "h": 377,
    "img": "img/bossin2-b.webp"
   },
   {
    "k": "c",
    "n": "떨어지다 멈춰 소개하고 마저 떨어짐",
    "w": 390,
    "h": 377,
    "img": "img/bossin2-c.webp"
   },
   {
    "k": "d",
    "n": "땅을 뚫고 솟구쳐 내려찍고 소개",
    "w": 390,
    "h": 377,
    "img": "img/bossin2-d.webp"
   }
  ]
 },
 {
  "id": "uniqcut",
  "g": "전투 이펙트",
  "name": "유니크 스킬: 화면이 잘린다",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/cut_ragnar-now.webp"
   },
   {
    "k": "a",
    "n": "한칼에 화면이 두 쪽",
    "w": 390,
    "h": 377,
    "img": "img/cut_ragnar-a.webp"
   },
   {
    "k": "b",
    "n": "세 번 베어 조각조각",
    "w": 390,
    "h": 377,
    "img": "img/cut_ragnar-b.webp"
   },
   {
    "k": "c",
    "n": "갈라진 틈에 그 용병이 크게",
    "w": 390,
    "h": 377,
    "img": "img/cut_ragnar-c.webp"
   },
   {
    "k": "d",
    "n": "유리처럼 깨짐",
    "w": 390,
    "h": 377,
    "img": "img/cut_ragnar-d.webp"
   }
  ]
 },
 {
  "id": "bossin",
  "g": "전투 이펙트",
  "name": "보스 등장",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/bossin-now.webp"
   },
   {
    "k": "a",
    "n": "하늘에서 쿵 떨어지며 땅이 갈라짐",
    "w": 390,
    "h": 377,
    "img": "img/bossin-a.webp"
   },
   {
    "k": "b",
    "n": "어둠 속 그림자로 걸어 나와 포효",
    "w": 390,
    "h": 377,
    "img": "img/bossin-b.webp"
   },
   {
    "k": "c",
    "n": "비스듬한 판에 크게 잡고 등장",
    "w": 390,
    "h": 377,
    "img": "img/bossin-c.webp"
   }
  ]
 },
 {
  "id": "bossout",
  "g": "전투 이펙트",
  "name": "보스 처치",
  "game": "a",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/bossout-now.webp"
   },
   {
    "k": "a",
    "n": "몸에서 빛이 새다가 폭발",
    "w": 390,
    "h": 377,
    "img": "img/bossout-a.webp"
   },
   {
    "k": "b",
    "n": "화면이 멎고 한칼에 두 동강",
    "w": 390,
    "h": 377,
    "img": "img/bossout-b.webp"
   },
   {
    "k": "c",
    "n": "재가 되어 날아가고 동전 비",
    "w": 390,
    "h": 377,
    "img": "img/bossout-c.webp"
   }
  ]
 },
 {
  "id": "fevlogo2",
  "g": "전투 이펙트",
  "name": "FEVER 글자에 연출 더하기",
  "game": "a",
  "o": [
   {
    "k": "now",
    "n": "더하기 전",
    "w": 390,
    "h": 377,
    "img": "img/fevlogo2-now.webp"
   },
   {
    "k": "a",
    "n": "떨어지고 뛰고 흩어진다",
    "w": 390,
    "h": 377,
    "img": "img/fevlogo2-a.webp"
   }
  ]
 },
 {
  "id": "atk2_ragnar",
  "g": "용병 공격 모션",
  "name": "라크노 기본 공격 (무기는 원본 그대로)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 312,
    "h": 208,
    "img": "img/atk2_ragnar-now.webp"
   },
   {
    "k": "a",
    "n": "치켜들어 내려찍기",
    "w": 312,
    "h": 208,
    "img": "img/atk2_ragnar-a.webp"
   }
  ]
 },
 {
  "id": "atk2_ivar",
  "g": "용병 공격 모션",
  "name": "이바크 기본 공격 (무기는 원본 그대로)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 312,
    "h": 208,
    "img": "img/atk2_ivar-now.webp"
   },
   {
    "k": "a",
    "n": "파고들어 두 번 베기",
    "w": 312,
    "h": 208,
    "img": "img/atk2_ivar-a.webp"
   }
  ]
 },
 {
  "id": "atk2_richard",
  "g": "용병 공격 모션",
  "name": "리켈트 기본 공격 (무기는 원본 그대로)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 312,
    "h": 208,
    "img": "img/atk2_richard-now.webp"
   },
   {
    "k": "a",
    "n": "크게 휘둘러 베기",
    "w": 312,
    "h": 208,
    "img": "img/atk2_richard-a.webp"
   }
  ]
 },
 {
  "id": "atk2_william",
  "g": "용병 공격 모션",
  "name": "월레인 기본 공격 (무기는 원본 그대로)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 312,
    "h": 208,
    "img": "img/atk2_william-now.webp"
   },
   {
    "k": "a",
    "n": "힘껏 당겨 쏘기",
    "w": 312,
    "h": 208,
    "img": "img/atk2_william-a.webp"
   }
  ]
 },
 {
  "id": "atk2_bjorn",
  "g": "용병 공격 모션",
  "name": "비오크 기본 공격 (무기는 원본 그대로)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 312,
    "h": 208,
    "img": "img/atk2_bjorn-now.webp"
   },
   {
    "k": "a",
    "n": "힘껏 당겨 쏘기",
    "w": 312,
    "h": 208,
    "img": "img/atk2_bjorn-a.webp"
   }
  ]
 },
 {
  "id": "atk2_isolde",
  "g": "용병 공격 모션",
  "name": "이솔렌 기본 공격 (무기는 원본 그대로)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 312,
    "h": 208,
    "img": "img/atk2_isolde-now.webp"
   },
   {
    "k": "a",
    "n": "불을 모아 뿜기",
    "w": 312,
    "h": 208,
    "img": "img/atk2_isolde-a.webp"
   }
  ]
 },
 {
  "id": "atk2_solveig",
  "g": "용병 공격 모션",
  "name": "솔베나 기본 공격 (무기는 원본 그대로)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 312,
    "h": 208,
    "img": "img/atk2_solveig-now.webp"
   },
   {
    "k": "a",
    "n": "얼음을 모아 뿜기",
    "w": 312,
    "h": 208,
    "img": "img/atk2_solveig-a.webp"
   }
  ]
 },
 {
  "id": "atk2_oberon",
  "g": "용병 공격 모션",
  "name": "오벨린 기본 공격 (무기는 원본 그대로)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 312,
    "h": 208,
    "img": "img/atk2_oberon-now.webp"
   },
   {
    "k": "a",
    "n": "날개 펴고 꽃빛 모으기",
    "w": 312,
    "h": 208,
    "img": "img/atk2_oberon-a.webp"
   }
  ]
 },
 {
  "id": "atk2_asta",
  "g": "용병 공격 모션",
  "name": "아스테나 기본 공격 (무기는 원본 그대로)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 312,
    "h": 208,
    "img": "img/atk2_asta-now.webp"
   },
   {
    "k": "a",
    "n": "땋은 머리 펄럭, 저주 모으기",
    "w": 312,
    "h": 208,
    "img": "img/atk2_asta-a.webp"
   }
  ]
 },
 {
  "id": "atk2_eleanor",
  "g": "용병 공격 모션",
  "name": "엘레나드 기본 공격 (무기는 원본 그대로)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 312,
    "h": 208,
    "img": "img/atk2_eleanor-now.webp"
   },
   {
    "k": "a",
    "n": "빛을 모아 뿜기",
    "w": 312,
    "h": 208,
    "img": "img/atk2_eleanor-a.webp"
   }
  ]
 },
 {
  "id": "atk2_freydis",
  "g": "용병 공격 모션",
  "name": "프레이엔 기본 공격 (무기는 원본 그대로)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 312,
    "h": 208,
    "img": "img/atk2_freydis-now.webp"
   },
   {
    "k": "a",
    "n": "양갈래 펄럭, 잎빛 모으기",
    "w": 312,
    "h": 208,
    "img": "img/atk2_freydis-a.webp"
   }
  ]
 },
 {
  "id": "numfont3",
  "g": "화면",
  "name": "숫자 3차: 게임 곳곳에 넣어 본 모습",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "갈무리 (지금 게임)",
    "w": 1572,
    "h": 1230,
    "img": "img/numfont3-now.webp"
   },
   {
    "k": "a",
    "n": "통통한 숫자",
    "w": 1572,
    "h": 1230,
    "img": "img/numfont3-a.webp"
   },
   {
    "k": "b",
    "n": "달리는 숫자 (기울임)",
    "w": 1572,
    "h": 1230,
    "img": "img/numfont3-b.webp"
   },
   {
    "k": "c",
    "n": "갈무리, 필드만 명암",
    "w": 1572,
    "h": 1230,
    "img": "img/numfont3-c.webp"
   },
   {
    "k": "d",
    "n": "Press Start 2P",
    "w": 1572,
    "h": 1230,
    "img": "img/numfont3-d.webp"
   },
   {
    "k": "e",
    "n": "Jersey 10",
    "w": 1572,
    "h": 1230,
    "img": "img/numfont3-e.webp"
   },
   {
    "k": "f",
    "n": "Jersey 15",
    "w": 1572,
    "h": 1230,
    "img": "img/numfont3-f.webp"
   }
  ]
 },
 {
  "id": "numfont2",
  "g": "전투 이펙트",
  "name": "피해 숫자 2차: 도트 숫자만",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "갈무리 (획 고른 지금 게임)",
    "w": 752,
    "h": 528,
    "img": "img/numfont2-now.webp"
   },
   {
    "k": "a",
    "n": "통통한 숫자",
    "w": 752,
    "h": 528,
    "img": "img/numfont2-a.webp"
   },
   {
    "k": "b",
    "n": "달리는 숫자 (기울임)",
    "w": 752,
    "h": 528,
    "img": "img/numfont2-b.webp"
   },
   {
    "k": "c",
    "n": "갈무리에 명암",
    "w": 752,
    "h": 528,
    "img": "img/numfont2-c.webp"
   },
   {
    "k": "d",
    "n": "Press Start 2P",
    "w": 752,
    "h": 528,
    "img": "img/numfont2-d.webp"
   },
   {
    "k": "e",
    "n": "Jersey 10",
    "w": 752,
    "h": 528,
    "img": "img/numfont2-e.webp"
   },
   {
    "k": "f",
    "n": "Jersey 15",
    "w": 752,
    "h": 528,
    "img": "img/numfont2-f.webp"
   }
  ]
 },
 {
  "id": "numfont",
  "g": "화면",
  "name": "숫자 글꼴 (위는 피해 숫자, 아래는 메뉴)",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "갈무리11",
    "w": 752,
    "h": 600,
    "img": "img/numfont-now.webp"
   },
   {
    "k": "a",
    "n": "카페24 당당해의 숫자",
    "w": 752,
    "h": 600,
    "img": "img/numfont-a.webp"
   },
   {
    "k": "b",
    "n": "Lilita One",
    "w": 752,
    "h": 600,
    "img": "img/numfont-b.webp"
   },
   {
    "k": "c",
    "n": "Russo One",
    "w": 752,
    "h": 600,
    "img": "img/numfont-c.webp"
   },
   {
    "k": "d",
    "n": "Bangers",
    "w": 752,
    "h": 600,
    "img": "img/numfont-d.webp"
   },
   {
    "k": "e",
    "n": "Anton",
    "w": 752,
    "h": 600,
    "img": "img/numfont-e.webp"
   },
   {
    "k": "f",
    "n": "Jersey 25",
    "w": 752,
    "h": 600,
    "img": "img/numfont-f.webp"
   },
   {
    "k": "g",
    "n": "Bungee",
    "w": 752,
    "h": 600,
    "img": "img/numfont-g.webp"
   }
  ]
 },
 {
  "id": "rambtn3",
  "live": "ram3",
  "g": "화면",
  "name": "돌격 버튼 3차: 쇳물 + 두근거림",
  "game": "a",
  "o": [
   {
    "k": "now",
    "n": "불만 뺀 것",
    "w": 285,
    "h": 314,
    "img": "img/rambtn3-now.webp"
   },
   {
    "k": "a",
    "n": "쇳물이 심장처럼 뛴다",
    "w": 285,
    "h": 314,
    "img": "img/rambtn3-a.webp"
   },
   {
    "k": "b",
    "n": "넘쳐서 테두리로 흐른다",
    "w": 285,
    "h": 314,
    "img": "img/rambtn3-b.webp"
   },
   {
    "k": "c",
    "n": "하얗게 달아오른다",
    "w": 285,
    "h": 314,
    "img": "img/rambtn3-c.webp"
   }
  ]
 },
 {
  "id": "fever4",
  "g": "전투 이펙트",
  "name": "피버 3차: 축제의 밤 + 오락실",
  "game": "a",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/fever4-now.webp"
   },
   {
    "k": "a",
    "n": "오락실 축제",
    "w": 390,
    "h": 377,
    "img": "img/fevlogo2-now.webp"
   },
   {
    "k": "b",
    "n": "밤의 놀이공원",
    "w": 390,
    "h": 377,
    "img": "img/fever4-b.webp"
   },
   {
    "k": "c",
    "n": "네온 거리",
    "w": 390,
    "h": 377,
    "img": "img/fever4-c.webp"
   }
  ]
 },
 {
  "id": "fevlogo",
  "g": "전투 이펙트",
  "name": "FEVER 글자",
  "game": "a",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 780,
    "h": 280,
    "img": "img/fevlogo-now.webp"
   },
   {
    "k": "a",
    "n": "입체 오락실",
    "w": 780,
    "h": 280,
    "img": "img/fevlogo-a.webp"
   },
   {
    "k": "b",
    "n": "전구 간판",
    "w": 780,
    "h": 280,
    "img": "img/fevlogo-b.webp"
   },
   {
    "k": "c",
    "n": "네온관",
    "w": 780,
    "h": 280,
    "img": "img/fevlogo-c.webp"
   }
  ]
 },
 {
  "id": "font3",
  "g": "화면",
  "name": "글꼴 3차",
  "game": "c",
  "o": [
   {
    "k": "now",
    "n": "해바라기",
    "w": 752,
    "h": 886,
    "img": "img/font3-now.webp"
   },
   {
    "k": "a",
    "n": "원스토어 모바일POP",
    "w": 752,
    "h": 886,
    "img": "img/font3-a.webp"
   },
   {
    "k": "b",
    "n": "넥슨 풋볼고딕",
    "w": 752,
    "h": 886,
    "img": "img/font3-b.webp"
   },
   {
    "k": "c",
    "n": "카페24 당당해",
    "w": 752,
    "h": 886,
    "img": "img/font3-c.webp"
   },
   {
    "k": "d",
    "n": "검은고딕",
    "w": 752,
    "h": 886,
    "img": "img/font3-d.webp"
   },
   {
    "k": "e",
    "n": "도현체",
    "w": 752,
    "h": 886,
    "img": "img/font3-e.webp"
   },
   {
    "k": "f",
    "n": "카페24 아네모네",
    "w": 752,
    "h": 886,
    "img": "img/font3-f.webp"
   },
   {
    "k": "g",
    "n": "티몬 몬소리체",
    "w": 752,
    "h": 886,
    "img": "img/font3-g.webp"
   },
   {
    "k": "h",
    "n": "태나다체",
    "w": 752,
    "h": 886,
    "img": "img/font3-h.webp"
   },
   {
    "k": "i",
    "n": "어그로체",
    "w": 752,
    "h": 886,
    "img": "img/font3-i.webp"
   },
   {
    "k": "j",
    "n": "원스토어 제목체",
    "w": 752,
    "h": 886,
    "img": "img/font3-j.webp"
   }
  ]
 },
 {
  "id": "rambtn2",
  "live": "ram2",
  "g": "화면",
  "name": "돌격 버튼 2차",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "불만 뺀 것",
    "w": 285,
    "h": 314,
    "img": "img/rambtn3-now.webp"
   },
   {
    "k": "a",
    "n": "용병들이 안에서 뛴다",
    "w": 285,
    "h": 314,
    "img": "img/rambtn2-a.webp"
   },
   {
    "k": "b",
    "n": "쇳물이 차올라 끓는다",
    "w": 285,
    "h": 314,
    "img": "img/rambtn2-b.webp"
   },
   {
    "k": "c",
    "n": "두근거리며 커진다",
    "w": 285,
    "h": 314,
    "img": "img/rambtn2-c.webp"
   }
  ]
 },
 {
  "id": "fever3",
  "g": "전투 이펙트",
  "name": "피버 2차",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/fever4-now.webp"
   },
   {
    "k": "a",
    "n": "축제의 밤",
    "w": 390,
    "h": 377,
    "img": "img/fever3-a.webp"
   },
   {
    "k": "b",
    "n": "금빛 각성",
    "w": 390,
    "h": 377,
    "img": "img/fever3-b.webp"
   },
   {
    "k": "c",
    "n": "오락실",
    "w": 390,
    "h": 377,
    "img": "img/fever3-c.webp"
   }
  ]
 },
 {
  "id": "font2",
  "g": "화면",
  "name": "글꼴 2차: 게임에 입힌 화면",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "해바라기",
    "w": 564,
    "h": 1170,
    "img": "img/font2-now.webp"
   },
   {
    "k": "a",
    "n": "메이플스토리체",
    "w": 564,
    "h": 1170,
    "img": "img/font2-a.webp"
   },
   {
    "k": "b",
    "n": "배찌체",
    "w": 564,
    "h": 1170,
    "img": "img/font2-b.webp"
   },
   {
    "k": "c",
    "n": "여기어때 잘난체",
    "w": 564,
    "h": 1170,
    "img": "img/font2-c.webp"
   },
   {
    "k": "d",
    "n": "카페24 써라운드",
    "w": 564,
    "h": 1170,
    "img": "img/font2-d.webp"
   },
   {
    "k": "e",
    "n": "원스토어 모바일POP",
    "w": 564,
    "h": 1170,
    "img": "img/font2-e.webp"
   },
   {
    "k": "f",
    "n": "던파 비트비트체",
    "w": 564,
    "h": 1170,
    "img": "img/font2-f.webp"
   },
   {
    "k": "g",
    "n": "카페24 당당해",
    "w": 564,
    "h": 1170,
    "img": "img/font2-g.webp"
   },
   {
    "k": "h",
    "n": "넥슨 풋볼고딕",
    "w": 564,
    "h": 1170,
    "img": "img/font2-h.webp"
   },
   {
    "k": "i",
    "n": "G마켓 산스",
    "w": 564,
    "h": 1170,
    "img": "img/font2-i.webp"
   }
  ]
 },
 {
  "id": "rambtn",
  "live": "ram",
  "g": "화면",
  "name": "돌격 버튼 1차: 불 대신",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "불만 뺀 것",
    "w": 285,
    "h": 314,
    "img": "img/rambtn-now.webp"
   },
   {
    "k": "a",
    "n": "검이 뽑혀 나온다",
    "w": 285,
    "h": 314,
    "img": "img/rambtn-a.webp"
   },
   {
    "k": "b",
    "n": "번개가 감긴다",
    "w": 285,
    "h": 314,
    "img": "img/rambtn-b.webp"
   },
   {
    "k": "c",
    "n": "화살표가 솟는다",
    "w": 285,
    "h": 314,
    "img": "img/rambtn-c.webp"
   }
  ]
 },
 {
  "id": "press",
  "live": "press",
  "g": "화면",
  "name": "버튼 누르는 맛",
  "game": "a",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 285,
    "h": 314,
    "img": "img/press-now.webp"
   },
   {
    "k": "a",
    "n": "통통 튀고 테두리가 퍼짐",
    "w": 285,
    "h": 314,
    "img": "img/press-a.webp"
   },
   {
    "k": "b",
    "n": "깊게 눌리고 빛이 쓸고 감",
    "w": 285,
    "h": 314,
    "img": "img/press-b.webp"
   },
   {
    "k": "c",
    "n": "번쩍이고 충격선이 터짐",
    "w": 285,
    "h": 314,
    "img": "img/press-c.webp"
   }
  ]
 },
 {
  "id": "fever2",
  "g": "전투 이펙트",
  "name": "피버 1차",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 377,
    "img": "img/fever4-now.webp"
   },
   {
    "k": "a",
    "n": "붉은 무대",
    "w": 390,
    "h": 377,
    "img": "img/fever2-a.webp"
   },
   {
    "k": "b",
    "n": "질주",
    "w": 390,
    "h": 377,
    "img": "img/fever2-b.webp"
   },
   {
    "k": "c",
    "n": "황금 들판",
    "w": 390,
    "h": 377,
    "img": "img/fever2-c.webp"
   }
  ]
 },
 {
  "id": "font",
  "g": "화면",
  "name": "글꼴 1차",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "해바라기 + 갈무리11",
    "w": 600,
    "h": 744,
    "img": "img/font-now.webp"
   },
   {
    "k": "a",
    "n": "갈무리11",
    "w": 600,
    "h": 744,
    "img": "img/font-a.webp"
   },
   {
    "k": "b",
    "n": "갈무리14",
    "w": 600,
    "h": 744,
    "img": "img/font-b.webp"
   },
   {
    "k": "c",
    "n": "네오둥근모",
    "w": 600,
    "h": 744,
    "img": "img/font-c.webp"
   },
   {
    "k": "d",
    "n": "주아",
    "w": 600,
    "h": 744,
    "img": "img/font-d.webp"
   },
   {
    "k": "e",
    "n": "도현",
    "w": 600,
    "h": 744,
    "img": "img/font-e.webp"
   },
   {
    "k": "f",
    "n": "검은고딕",
    "w": 600,
    "h": 744,
    "img": "img/font-f.webp"
   },
   {
    "k": "g",
    "n": "베이글팻",
    "w": 600,
    "h": 744,
    "img": "img/font-g.webp"
   },
   {
    "k": "h",
    "n": "구기",
    "w": 600,
    "h": 744,
    "img": "img/font-h.webp"
   },
   {
    "k": "i",
    "n": "동글",
    "w": 600,
    "h": 744,
    "img": "img/font-i.webp"
   },
   {
    "k": "j",
    "n": "연성",
    "w": 600,
    "h": 744,
    "img": "img/font-j.webp"
   },
   {
    "k": "k",
    "n": "송명",
    "w": 600,
    "h": 744,
    "img": "img/font-k.webp"
   },
   {
    "k": "l",
    "n": "함렛",
    "w": 600,
    "h": 744,
    "img": "img/font-l.webp"
   }
  ]
 },
 {
  "id": "magichit",
  "g": "전투 이펙트",
  "name": "마법사의 기본 공격이 맞을 때",
  "game": "b",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 624,
    "h": 304,
    "img": "img/magichit-now.webp"
   },
   {
    "k": "a",
    "n": "별빛이 터지고 고리",
    "w": 624,
    "h": 304,
    "img": "img/magichit-a.webp"
   },
   {
    "k": "b",
    "n": "얇은 마법진",
    "w": 624,
    "h": 304,
    "img": "img/magichit-b.webp"
   }
  ]
 },
 {
  "id": "snipehit",
  "g": "전투 이펙트",
  "name": "저격수의 기본 공격이 맞을 때",
  "game": "c",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 624,
    "h": 304,
    "img": "img/snipehit-now.webp"
   },
   {
    "k": "a",
    "n": "쇳소리 나는 불티",
    "w": 624,
    "h": 304,
    "img": "img/snipehit-a.webp"
   },
   {
    "k": "b",
    "n": "총알 자국과 연기",
    "w": 624,
    "h": 304,
    "img": "img/snipehit-b.webp"
   },
   {
    "k": "c",
    "n": "뚫고 지나가는 불꽃",
    "w": 624,
    "h": 304,
    "img": "img/snipehit-c.webp"
   }
  ]
 },
 {
  "id": "succubus84",
  "rec": "a",
  "g": "몬스터",
  "name": "서큐버스 보스 2차, 84x84로 뽑은 것",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금 보스",
    "w": 750,
    "h": 600,
    "img": "img/succubus84-now.webp"
   },
   {
    "k": "a",
    "n": "보디슈트, 72x96 (제미나이)",
    "w": 750,
    "h": 600,
    "img": "img/succubus84-a.webp"
   },
   {
    "k": "b",
    "n": "여왕 드레스, 69x90 (제미나이)",
    "w": 750,
    "h": 600,
    "img": "img/succubus84-b.webp"
   },
   {
    "k": "c",
    "n": "보디슈트, 111x157 (피그마 GPT)",
    "w": 750,
    "h": 600,
    "img": "img/succubus84-c.webp"
   },
   {
    "k": "d",
    "n": "여왕 드레스, 122x176 (피그마 GPT)",
    "w": 750,
    "h": 600,
    "img": "img/succubus84-d.webp"
   },
   {
    "k": "e",
    "n": "가죽 재킷, 127x174 (피그마 GPT)",
    "w": 750,
    "h": 600,
    "img": "img/succubus84-e.webp"
   }
  ]
 },
 {
  "id": "succubus",
  "rec": "b",
  "g": "몬스터",
  "name": "서큐버스 보스 1차",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금 보스",
    "w": 750,
    "h": 600,
    "img": "img/succubus84-now.webp"
   },
   {
    "k": "a",
    "n": "여왕 드레스 (피그마 GPT)",
    "w": 750,
    "h": 600,
    "img": "img/succubus-a.webp"
   },
   {
    "k": "b",
    "n": "보디슈트와 타이츠 (제미나이)",
    "w": 750,
    "h": 600,
    "img": "img/succubus-b.webp"
   },
   {
    "k": "c",
    "n": "가죽 재킷 (피그마 GPT)",
    "w": 750,
    "h": 600,
    "img": "img/succubus-c.webp"
   }
  ]
 },
 {
  "id": "abyssprop",
  "g": "배경",
  "name": "8장 심연의 균열 소품",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "소품 없음",
    "w": 1100,
    "h": 736,
    "img": "img/abyssprop-now.webp"
   },
   {
    "k": "a",
    "n": "GPT",
    "w": 1100,
    "h": 736,
    "img": "img/abyssprop-a.webp"
   },
   {
    "k": "b",
    "n": "제미나이",
    "w": 1100,
    "h": 736,
    "img": "img/abyssprop-b.webp"
   }
  ]
 },
 {
  "id": "castleprop",
  "g": "배경",
  "name": "9장 마왕의 성 소품",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "소품 없음",
    "w": 1100,
    "h": 736,
    "img": "img/castleprop-now.webp"
   },
   {
    "k": "a",
    "n": "GPT",
    "w": 1100,
    "h": 736,
    "img": "img/castleprop-a.webp"
   },
   {
    "k": "b",
    "n": "제미나이",
    "w": 1100,
    "h": 736,
    "img": "img/castleprop-b.webp"
   }
  ]
 },
 {
  "id": "abyssbg",
  "g": "배경",
  "name": "8장 심연의 균열 배경",
  "game": "e",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 780,
    "h": 1097,
    "img": "img/abyssbg-now.webp"
   },
   {
    "k": "a",
    "n": "GPT",
    "w": 780,
    "h": 1097,
    "img": "img/abyssbg-a.webp"
   },
   {
    "k": "b",
    "n": "제미나이",
    "w": 780,
    "h": 1097,
    "img": "img/abyssbg-b.webp"
   },
   {
    "k": "d",
    "n": "받은 그림, 네 층",
    "w": 780,
    "h": 1097,
    "img": "img/abyssbg-d.webp"
   },
   {
    "k": "e",
    "n": "받은 새 하늘",
    "w": 780,
    "h": 1097,
    "img": "img/abyssbg-e.webp"
   }
  ]
 },
 {
  "id": "abyssair",
  "g": "배경",
  "name": "8장 대기 원근",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "적용 전",
    "w": 1100,
    "h": 1470,
    "img": "img/abyssair-now.webp"
   },
   {
    "k": "a",
    "n": "전체 적용",
    "w": 1100,
    "h": 1470,
    "img": "img/abyssair-a.webp"
   },
   {
    "k": "b",
    "n": "산맥만",
    "w": 1100,
    "h": 1470,
    "img": "img/abyssair-b.webp"
   }
  ]
 },
 {
  "id": "castleair",
  "g": "배경",
  "name": "9장 대기 원근",
  "game": "b",
  "o": [
   {
    "k": "now",
    "n": "적용 전",
    "w": 1100,
    "h": 1470,
    "img": "img/castleair-now.webp"
   },
   {
    "k": "a",
    "n": "전체 적용",
    "w": 1100,
    "h": 1470,
    "img": "img/castleair-a.webp"
   },
   {
    "k": "b",
    "n": "벽과 회랑만",
    "w": 1100,
    "h": 1470,
    "img": "img/castleair-b.webp"
   }
  ]
 },
 {
  "id": "castlebg",
  "g": "배경",
  "name": "9장 마왕의 성 배경",
  "game": "d",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 780,
    "h": 1097,
    "img": "img/castlebg-now.webp"
   },
   {
    "k": "a",
    "n": "GPT",
    "w": 780,
    "h": 1097,
    "img": "img/castlebg-a.webp"
   },
   {
    "k": "b",
    "n": "제미나이",
    "w": 780,
    "h": 1097,
    "img": "img/castlebg-b.webp"
   },
   {
    "k": "d",
    "n": "받은 그림, 세 층",
    "w": 780,
    "h": 1097,
    "img": "img/castlebg-d.webp"
   }
  ]
 },
 {
  "id": "orcatk",
  "g": "몬스터",
  "name": "오크 공격: 두 손과 한 손",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "두 손 내려찍기",
    "w": 720,
    "h": 540,
    "img": "img/orcatk-now.webp"
   },
   {
    "k": "a",
    "n": "한 손 휘두르기",
    "w": 720,
    "h": 540,
    "img": "img/orcatk-a.webp"
   }
  ]
 },
 {
  "id": "orcmove2",
  "g": "몬스터",
  "name": "오크 움직임, 픽셀랩",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "걷기",
    "w": 720,
    "h": 540,
    "img": "img/orcmove2-now.webp"
   },
   {
    "k": "a",
    "n": "도끼 내려찍기",
    "w": 720,
    "h": 540,
    "img": "img/orcatk-now.webp"
   }
  ]
 },
 {
  "id": "orcmove",
  "g": "몬스터",
  "name": "오크 움직임, 손으로 찍은 것",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "걷기",
    "w": 720,
    "h": 540,
    "img": "img/orcmove-now.webp"
   },
   {
    "k": "a",
    "n": "공격",
    "w": 720,
    "h": 540,
    "img": "img/orcmove-a.webp"
   }
  ]
 },
 {
  "id": "orc3",
  "g": "몬스터",
  "name": "오크, 처음부터 42x42로 뽑은 것",
  "rec": "b",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 750,
    "h": 600,
    "img": "img/orc3-now.webp"
   },
   {
    "k": "a",
    "n": "고른 원본",
    "w": 750,
    "h": 600,
    "img": "img/orc3-a.webp"
   },
   {
    "k": "b",
    "n": "42x42로 뽑은 것 (피그마 GPT)",
    "w": 750,
    "h": 600,
    "img": "img/orc3-b.webp"
   },
   {
    "k": "c",
    "n": "게임 안에서",
    "w": 752,
    "h": 264,
    "img": "img/orc3-c.webp"
   }
  ]
 },
 {
  "id": "orc2",
  "g": "몬스터",
  "name": "오크, 손으로 옮긴 것",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 750,
    "h": 600,
    "img": "img/orc3-now.webp"
   },
   {
    "k": "a",
    "n": "원본",
    "w": 750,
    "h": 600,
    "img": "img/orc3-a.webp"
   },
   {
    "k": "b",
    "n": "손으로 옮긴 것",
    "w": 750,
    "h": 600,
    "img": "img/orc2-b.webp"
   },
   {
    "k": "c",
    "n": "게임 안에서",
    "w": 752,
    "h": 264,
    "img": "img/orc2-c.webp"
   }
  ]
 },
 {
  "id": "orc",
  "g": "몬스터",
  "name": "오크 원본",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 750,
    "h": 600,
    "img": "img/orc3-now.webp"
   },
   {
    "k": "a",
    "n": "도끼 전사 (GPT)",
    "w": 750,
    "h": 600,
    "img": "img/orc-a.webp"
   },
   {
    "k": "b",
    "n": "철갑 중보병 (제미나이)",
    "w": 750,
    "h": 600,
    "img": "img/orc-b.webp"
   },
   {
    "k": "c",
    "n": "쌍칼 광전사 (피그마)",
    "w": 750,
    "h": 600,
    "img": "img/orc-c.webp"
   }
  ]
 },
 {
  "id": "castlemon2",
  "g": "몬스터",
  "name": "마왕의 성 새 몬스터 2차",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 750,
    "h": 600,
    "img": "img/orc3-now.webp"
   },
   {
    "k": "a",
    "n": "보물 상자 미믹 (GPT)",
    "w": 750,
    "h": 600,
    "img": "img/castlemon2-a.webp"
   },
   {
    "k": "b",
    "n": "뿔투구 방패병 (제미나이)",
    "w": 750,
    "h": 600,
    "img": "img/castlemon2-b.webp"
   },
   {
    "k": "c",
    "n": "불갈기 악몽마 (피그마)",
    "w": 750,
    "h": 600,
    "img": "img/castlemon2-c.webp"
   }
  ]
 },
 {
  "id": "castlemon",
  "g": "몬스터",
  "name": "마왕의 성 새 몬스터 1차",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 750,
    "h": 600,
    "img": "img/orc3-now.webp"
   },
   {
    "k": "a",
    "n": "보물 상자 미믹 (GPT)",
    "w": 750,
    "h": 600,
    "img": "img/castlemon-a.webp"
   },
   {
    "k": "b",
    "n": "뿔투구 방패병 (제미나이)",
    "w": 750,
    "h": 600,
    "img": "img/castlemon-b.webp"
   },
   {
    "k": "c",
    "n": "불갈기 악몽마 (피그마)",
    "w": 750,
    "h": 600,
    "img": "img/castlemon-c.webp"
   }
  ]
 },
 {
  "id": "houndwalk2",
  "g": "몬스터",
  "name": "수호견 걷기",
  "game": "d",
  "o": [
   {
    "k": "now",
    "n": "픽셀랩",
    "w": 720,
    "h": 432,
    "img": "img/houndwalk2-now.webp"
   },
   {
    "k": "d",
    "n": "직접 다시 그림",
    "w": 720,
    "h": 432,
    "img": "img/houndwalk2-d.webp"
   },
   {
    "k": "c",
    "n": "고관절까지 + 양감",
    "w": 720,
    "h": 432,
    "img": "img/houndwalk2-c.webp"
   },
   {
    "k": "b",
    "n": "고관절까지",
    "w": 720,
    "h": 432,
    "img": "img/houndwalk2-b.webp"
   },
   {
    "k": "a",
    "n": "다리만 다시 그림",
    "w": 720,
    "h": 432,
    "img": "img/houndwalk2-a.webp"
   },
   {
    "k": "e",
    "n": "GPT 시트",
    "w": 720,
    "h": 432,
    "img": "img/houndwalk2-e.webp"
   }
  ]
 },
 {
  "id": "houndatk",
  "g": "몬스터",
  "name": "수호견 공격: 픽셀랩과 GPT",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "픽셀랩 (지금 게임)",
    "w": 720,
    "h": 432,
    "img": "img/houndatk-now.webp"
   },
   {
    "k": "a",
    "n": "GPT 시트",
    "w": 720,
    "h": 432,
    "img": "img/houndatk-a.webp"
   }
  ]
 },
 {
  "id": "skymon",
  "g": "몬스터",
  "name": "천공 성소 새 몬스터",
  "game": "c",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 750,
    "h": 600,
    "img": "img/skymon-now.webp"
   },
   {
    "k": "a",
    "n": "구름 양",
    "w": 750,
    "h": 600,
    "img": "img/skymon-a.webp"
   },
   {
    "k": "b",
    "n": "새끼 그리핀",
    "w": 750,
    "h": 600,
    "img": "img/skymon-b.webp"
   },
   {
    "k": "c",
    "n": "대리석 수호견",
    "w": 750,
    "h": 600,
    "img": "img/skymon-c.webp"
   }
  ]
 },
 {
  "id": "allout5",
  "g": "전투 이펙트",
  "name": "총공격: 달과 구름이 사라지는 방법",
  "game": "s",
  "o": [
   {
    "k": "now",
    "n": "지금 게임",
    "w": 390,
    "h": 404,
    "img": "img/allout5-now.webp"
   },
   {
    "k": "p",
    "n": "지난 A안(위로 빠짐)",
    "w": 390,
    "h": 404,
    "img": "img/allout5-p.webp"
   },
   {
    "k": "a",
    "n": "제자리에서 페이드 아웃",
    "w": 390,
    "h": 404,
    "img": "img/allout5-a.webp"
   },
   {
    "k": "b",
    "n": "달은 위로, 구름은 좌우로 갈라지며 페이드 아웃",
    "w": 390,
    "h": 404,
    "img": "img/allout5-b.webp"
   },
   {
    "k": "s",
    "n": "B에 산데비스탄 잔상",
    "w": 390,
    "h": 404,
    "img": "img/allout5-s.webp"
   }
  ]
 },
 {
  "id": "allout4",
  "g": "전투 이펙트",
  "name": "총공격: 달 색 고르기",
  "game": "a",
  "o": [
   {
    "k": "now",
    "n": "지금 게임",
    "w": 390,
    "h": 404,
    "img": "img/allout5-now.webp"
   },
   {
    "k": "p",
    "n": "지난 A안(한 장 그림)",
    "w": 390,
    "h": 404,
    "img": "img/allout4-p.webp"
   },
   {
    "k": "a",
    "n": "황금 보름달과 뭉게구름",
    "w": 390,
    "h": 404,
    "img": "img/allout5-p.webp"
   },
   {
    "k": "b",
    "n": "푸른 달과 물결 구름",
    "w": 390,
    "h": 404,
    "img": "img/allout4-b.webp"
   },
   {
    "k": "c",
    "n": "붉은 월식과 폭풍 구름",
    "w": 390,
    "h": 404,
    "img": "img/allout4-c.webp"
   }
  ]
 },
 {
  "id": "allout3",
  "g": "전투 이펙트",
  "name": "총공격: 달과 구름 1차",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금 게임",
    "w": 390,
    "h": 404,
    "img": "img/allout5-now.webp"
   },
   {
    "k": "p",
    "n": "지난 B안",
    "w": 390,
    "h": 404,
    "img": "img/allout3-p.webp"
   },
   {
    "k": "a",
    "n": "황금 보름달과 뭉게구름",
    "w": 390,
    "h": 404,
    "img": "img/allout4-p.webp"
   },
   {
    "k": "b",
    "n": "푸른 달과 물결 구름",
    "w": 390,
    "h": 404,
    "img": "img/allout3-b.webp"
   },
   {
    "k": "c",
    "n": "붉은 월식과 폭풍 구름",
    "w": 390,
    "h": 404,
    "img": "img/allout3-c.webp"
   }
  ]
 },
 {
  "id": "allout2",
  "g": "전투 이펙트",
  "name": "총공격 2차",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 404,
    "img": "img/allout5-now.webp"
   },
   {
    "k": "a",
    "n": "사선 컷인을 가르면 땅이 갈라진다",
    "w": 390,
    "h": 404,
    "img": "img/allout2-a.webp"
   },
   {
    "k": "b",
    "n": "달을 등지고 연달아 꽂혀 대폭발",
    "w": 390,
    "h": 404,
    "img": "img/allout3-p.webp"
   },
   {
    "k": "c",
    "n": "띠에서 돌진해 베고 벼락이 떨어진다",
    "w": 390,
    "h": 404,
    "img": "img/allout2-c.webp"
   }
  ]
 },
 {
  "id": "allout",
  "g": "전투 이펙트",
  "name": "총공격 1차",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 390,
    "h": 404,
    "img": "img/allout5-now.webp"
   },
   {
    "k": "a",
    "n": "사선 컷인을 한 칼에 가르기",
    "w": 390,
    "h": 404,
    "img": "img/allout-a.webp"
   },
   {
    "k": "b",
    "n": "달을 등지고 뛰어올라 유성처럼 꽂기",
    "w": 390,
    "h": 404,
    "img": "img/allout-b.webp"
   },
   {
    "k": "c",
    "n": "가로 띠에서 다 함께 돌진",
    "w": 390,
    "h": 404,
    "img": "img/allout-c.webp"
   }
  ]
 },
 {
  "id": "relic",
  "g": "화면",
  "name": "유물 고르기 창",
  "game": "b",
  "o": [
   {
    "k": "now",
    "n": "지금",
    "w": 780,
    "h": 1120,
    "img": "img/relic-now.webp"
   },
   {
    "k": "a",
    "n": "조명 진열대",
    "w": 780,
    "h": 1120,
    "img": "img/relic-a.webp"
   },
   {
    "k": "b",
    "n": "보물 상자",
    "w": 780,
    "h": 1120,
    "img": "img/relic-b.webp"
   },
   {
    "k": "c",
    "n": "유물 카드",
    "w": 780,
    "h": 1120,
    "img": "img/relic-c.webp"
   }
  ]
 },
 {
  "id": "death4",
  "g": "전투 이펙트",
  "name": "처치 연기: 셋을 무작위로",
  "game": "c",
  "o": [
   {
    "k": "now",
    "n": "한 가지",
    "w": 768,
    "h": 252,
    "img": "img/death4-now.webp"
   },
   {
    "k": "a",
    "n": "닮은 셋",
    "w": 768,
    "h": 252,
    "img": "img/death4-a.webp"
   },
   {
    "k": "b",
    "n": "모양이 다른 셋",
    "w": 768,
    "h": 252,
    "img": "img/death4-b.webp"
   },
   {
    "k": "c",
    "n": "닮은 셋, 밝게",
    "w": 768,
    "h": 252,
    "img": "img/death4-c.webp"
   }
  ]
 },
 {
  "id": "death3",
  "g": "전투 이펙트",
  "name": "처치: 탱글, 팝콘, 퐁퐁퐁",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "뭉게구름",
    "w": 336,
    "h": 300,
    "img": "img/death3-now.webp"
   },
   {
    "k": "a",
    "n": "탱글",
    "w": 336,
    "h": 300,
    "img": "img/death3-a.webp"
   },
   {
    "k": "b",
    "n": "팝콘",
    "w": 336,
    "h": 300,
    "img": "img/death3-b.webp"
   },
   {
    "k": "c",
    "n": "퐁퐁퐁",
    "w": 336,
    "h": 300,
    "img": "img/death3-c.webp"
   }
  ]
 },
 {
  "id": "death2",
  "g": "전투 이펙트",
  "name": "처치: 고리와 버섯구름",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "뭉게구름",
    "w": 336,
    "h": 300,
    "img": "img/death3-now.webp"
   },
   {
    "k": "a",
    "n": "고리 연기",
    "w": 336,
    "h": 300,
    "img": "img/death2-a.webp"
   },
   {
    "k": "b",
    "n": "버섯구름",
    "w": 336,
    "h": 300,
    "img": "img/death2-b.webp"
   }
  ]
 },
 {
  "id": "skillrow2",
  "g": "화면",
  "name": "여섯 명 스킬 버튼 줄",
  "game": "c",
  "o": [
   {
    "k": "now",
    "n": "칸만 좁힌 것",
    "w": 780,
    "h": 696,
    "img": "img/skillrow2-now.webp"
   },
   {
    "k": "a",
    "n": "얼굴 칸",
    "w": 780,
    "h": 696,
    "img": "img/skillrow2-a.webp"
   },
   {
    "k": "b",
    "n": "두 줄 넓은 칸",
    "w": 780,
    "h": 696,
    "img": "img/skillrow2-b.webp"
   },
   {
    "k": "c",
    "n": "빗금 카드",
    "w": 780,
    "h": 696,
    "img": "img/skillrow2-c.webp"
   }
  ]
 },
 {
  "id": "gacha3",
  "g": "화면",
  "name": "모집 연출",
  "game": "c",
  "play": "gacha3",
  "o": [
   {
    "k": "now",
    "n": "카드팩",
    "w": 376,
    "h": 780,
    "img": "img/gacha3-now.webp"
   },
   {
    "k": "a",
    "n": "계약서: 술자리 탁자",
    "w": 376,
    "h": 780,
    "img": "img/gacha3-a.webp"
   },
   {
    "k": "b",
    "n": "계약서: 방패와 검",
    "w": 376,
    "h": 780,
    "img": "img/gacha3-b.webp"
   },
   {
    "k": "c",
    "n": "계약서: 지도",
    "w": 376,
    "h": 780,
    "img": "img/gacha3-c.webp"
   }
  ]
 },
 {
  "id": "gacha2",
  "g": "화면",
  "name": "모집 연출 2차",
  "game": "now",
  "play": "gacha2",
  "o": [
   {
    "k": "now",
    "n": "카드팩",
    "w": 376,
    "h": 780,
    "img": "img/gacha3-now.webp"
   },
   {
    "k": "a",
    "n": "계약서에 인장 찍기",
    "w": 376,
    "h": 780,
    "img": "img/gacha2-a.webp"
   },
   {
    "k": "b",
    "n": "주점 문 두드리기",
    "w": 376,
    "h": 780,
    "img": "img/gacha2-b.webp"
   },
   {
    "k": "c",
    "n": "금화 열 닢",
    "w": 376,
    "h": 780,
    "img": "img/gacha2-c.webp"
   }
  ]
 },
 {
  "id": "gacha",
  "g": "화면",
  "name": "모집 연출 1차",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "카드팩",
    "w": 376,
    "h": 780,
    "img": "img/gacha3-now.webp"
   },
   {
    "k": "a",
    "n": "계약서와 사자 인장",
    "w": 376,
    "h": 780,
    "img": "img/gacha-a.webp"
   },
   {
    "k": "b",
    "n": "주점 문",
    "w": 376,
    "h": 780,
    "img": "img/gacha-b.webp"
   },
   {
    "k": "c",
    "n": "도트 카드팩",
    "w": 376,
    "h": 780,
    "img": "img/gacha-c.webp"
   }
  ]
 },
 {
  "id": "tavern",
  "g": "화면",
  "name": "모집 탭 그림",
  "game": "a",
  "o": [
   {
    "k": "now",
    "n": "주점",
    "w": 376,
    "h": 257,
    "img": "img/tavern-now.webp"
   },
   {
    "k": "a",
    "n": "벽난로가 있는 실내",
    "w": 376,
    "h": 257,
    "img": "img/tavern-a.webp"
   },
   {
    "k": "b",
    "n": "불빛이 새는 문 앞",
    "w": 376,
    "h": 257,
    "img": "img/tavern-b.webp"
   }
  ]
 },
 {
  "id": "forgebar",
  "g": "화면",
  "name": "대장간 막대",
  "game": "b",
  "o": [
   {
    "k": "now",
    "n": "막대",
    "w": 376,
    "h": 220,
    "img": "img/forgebar-now.webp"
   },
   {
    "k": "a",
    "n": "달군 쇠와 망치",
    "w": 376,
    "h": 220,
    "img": "img/forgebar-a.webp"
   },
   {
    "k": "b",
    "n": "놋쇠 계기판",
    "w": 376,
    "h": 220,
    "img": "img/forgebar-b.webp"
   },
   {
    "k": "c",
    "n": "칼날",
    "w": 376,
    "h": 220,
    "img": "img/forgebar-c.webp"
   }
  ]
 },
 {
  "id": "hit",
  "g": "전투 이펙트",
  "name": "기본 공격",
  "game": "b",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/hit-now.webp"
   },
   {
    "k": "a",
    "n": "번쩍이는 별",
    "w": 336,
    "h": 266,
    "img": "img/hit-a.webp"
   },
   {
    "k": "b",
    "n": "날카로운 불꽃",
    "w": 336,
    "h": 266,
    "img": "img/hit-b.webp"
   },
   {
    "k": "c",
    "n": "둔탁한 먼지",
    "w": 336,
    "h": 266,
    "img": "img/hit-c.webp"
   }
  ]
 },
 {
  "id": "skillhit",
  "g": "전투 이펙트",
  "name": "스킬 타격",
  "game": "b",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/skillhit-now.webp"
   },
   {
    "k": "a",
    "n": "갈라지는 고리",
    "w": 336,
    "h": 266,
    "img": "img/skillhit-a.webp"
   },
   {
    "k": "b",
    "n": "큰 섬광",
    "w": 336,
    "h": 266,
    "img": "img/skillhit-b.webp"
   },
   {
    "k": "c",
    "n": "가벼운 고리와 별",
    "w": 336,
    "h": 266,
    "img": "img/skillhit-c.webp"
   }
  ]
 },
 {
  "id": "slash",
  "g": "전투 이펙트",
  "name": "베기",
  "game": "b",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/slash-now.webp"
   },
   {
    "k": "a",
    "n": "굵은 초승달",
    "w": 336,
    "h": 266,
    "img": "img/slash-a.webp"
   },
   {
    "k": "b",
    "n": "푸른 검기",
    "w": 336,
    "h": 266,
    "img": "img/slash-b.webp"
   },
   {
    "k": "c",
    "n": "붉은 X자",
    "w": 336,
    "h": 266,
    "img": "img/slash-c.webp"
   }
  ]
 },
 {
  "id": "death",
  "g": "전투 이펙트",
  "name": "처치",
  "game": "b",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/death-now.webp"
   },
   {
    "k": "a",
    "n": "구름과 별",
    "w": 336,
    "h": 266,
    "img": "img/death-a.webp"
   },
   {
    "k": "b",
    "n": "펑 터지는 연기",
    "w": 336,
    "h": 266,
    "img": "img/death-b.webp"
   },
   {
    "k": "c",
    "n": "바닥 먼지",
    "w": 336,
    "h": 266,
    "img": "img/death-c.webp"
   }
  ]
 },
 {
  "id": "pillar",
  "g": "전투 이펙트",
  "name": "빛기둥",
  "game": "c",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/pillar-now.webp"
   },
   {
    "k": "a",
    "n": "굵은 금빛 기둥",
    "w": 336,
    "h": 266,
    "img": "img/pillar-a.webp"
   },
   {
    "k": "b",
    "n": "가는 빛기둥",
    "w": 336,
    "h": 266,
    "img": "img/pillar-b.webp"
   },
   {
    "k": "c",
    "n": "내리꽂히는 벼락",
    "w": 336,
    "h": 266,
    "img": "img/pillar-c.webp"
   }
  ]
 },
 {
  "id": "buff",
  "g": "전투 이펙트",
  "name": "강화",
  "game": "now",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/buff-now.webp"
   },
   {
    "k": "a",
    "n": "솟는 칼",
    "w": 336,
    "h": 266,
    "img": "img/buff-a.webp"
   },
   {
    "k": "b",
    "n": "금빛 기둥",
    "w": 336,
    "h": 266,
    "img": "img/buff-b.webp"
   },
   {
    "k": "c",
    "n": "둥근 보호막",
    "w": 336,
    "h": 266,
    "img": "img/buff-c.webp"
   }
  ]
 },
 {
  "id": "heal",
  "g": "전투 이펙트",
  "name": "치유",
  "game": "a",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/heal-now.webp"
   },
   {
    "k": "a",
    "n": "초록 십자",
    "w": 336,
    "h": 266,
    "img": "img/heal-a.webp"
   },
   {
    "k": "b",
    "n": "연꽃과 빛 고리",
    "w": 336,
    "h": 266,
    "img": "img/heal-b.webp"
   },
   {
    "k": "c",
    "n": "피어나는 꽃",
    "w": 336,
    "h": 266,
    "img": "img/heal-c.webp"
   }
  ]
 },
 {
  "id": "stun",
  "g": "전투 이펙트",
  "name": "기절",
  "game": "b",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/stun-now.webp"
   },
   {
    "k": "a",
    "n": "도는 별",
    "w": 336,
    "h": 266,
    "img": "img/stun-a.webp"
   },
   {
    "k": "b",
    "n": "별과 새",
    "w": 336,
    "h": 266,
    "img": "img/stun-b.webp"
   },
   {
    "k": "c",
    "n": "물음표",
    "w": 336,
    "h": 266,
    "img": "img/stun-c.webp"
   }
  ]
 },
 {
  "id": "poison",
  "g": "전투 이펙트",
  "name": "독",
  "game": "d",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/poison-now.webp"
   },
   {
    "k": "a",
    "n": "거품",
    "w": 336,
    "h": 266,
    "img": "img/poison-a.webp"
   },
   {
    "k": "b",
    "n": "튀는 산성액",
    "w": 336,
    "h": 266,
    "img": "img/poison-b.webp"
   },
   {
    "k": "c",
    "n": "독 웅덩이",
    "w": 336,
    "h": 266,
    "img": "img/poison-c.webp"
   },
   {
    "k": "d",
    "n": "받은 그림: 연금술 거품",
    "w": 336,
    "h": 266,
    "img": "img/poison-d.webp"
   }
  ]
 },
 {
  "id": "forge",
  "g": "전투 이펙트",
  "name": "대장간·모집 불티",
  "game": "a",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/forge-now.webp"
   },
   {
    "k": "a",
    "n": "금빛 별 조각",
    "w": 336,
    "h": 266,
    "img": "img/forge-a.webp"
   },
   {
    "k": "b",
    "n": "쇠 불꽃",
    "w": 336,
    "h": 266,
    "img": "img/forge-b.webp"
   },
   {
    "k": "c",
    "n": "퍼지는 고리",
    "w": 336,
    "h": 266,
    "img": "img/forge-c.webp"
   }
  ]
 },
 {
  "id": "levelup",
  "g": "전투 이펙트",
  "name": "레벨 업",
  "game": "a",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/levelup-now.webp"
   },
   {
    "k": "a",
    "n": "굵은 만화풍",
    "w": 336,
    "h": 266,
    "img": "img/levelup-a.webp"
   },
   {
    "k": "b",
    "n": "그림풍",
    "w": 336,
    "h": 266,
    "img": "img/levelup-b.webp"
   },
   {
    "k": "c",
    "n": "빛 입자풍",
    "w": 336,
    "h": 266,
    "img": "img/levelup-c.webp"
   }
  ]
 },
 {
  "id": "boom",
  "g": "전투 이펙트",
  "name": "폭발",
  "game": "c",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/boom-now.webp"
   },
   {
    "k": "a",
    "n": "굵은 만화풍",
    "w": 336,
    "h": 266,
    "img": "img/boom-a.webp"
   },
   {
    "k": "b",
    "n": "그림풍",
    "w": 336,
    "h": 266,
    "img": "img/boom-b.webp"
   },
   {
    "k": "c",
    "n": "빛 입자풍",
    "w": 336,
    "h": 266,
    "img": "img/boom-c.webp"
   }
  ]
 },
 {
  "id": "fire",
  "g": "전투 이펙트",
  "name": "불 스킬",
  "game": "c",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/fire-now.webp"
   },
   {
    "k": "a",
    "n": "굵은 만화풍",
    "w": 336,
    "h": 266,
    "img": "img/fire-a.webp"
   },
   {
    "k": "b",
    "n": "그림풍",
    "w": 336,
    "h": 266,
    "img": "img/fire-b.webp"
   },
   {
    "k": "c",
    "n": "빛 입자풍",
    "w": 336,
    "h": 266,
    "img": "img/fire-c.webp"
   }
  ]
 },
 {
  "id": "ice",
  "g": "전투 이펙트",
  "name": "얼음 스킬",
  "game": "c",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/ice-now.webp"
   },
   {
    "k": "a",
    "n": "굵은 만화풍",
    "w": 336,
    "h": 266,
    "img": "img/ice-a.webp"
   },
   {
    "k": "b",
    "n": "그림풍",
    "w": 336,
    "h": 266,
    "img": "img/ice-b.webp"
   },
   {
    "k": "c",
    "n": "빛 입자풍",
    "w": 336,
    "h": 266,
    "img": "img/ice-c.webp"
   }
  ]
 },
 {
  "id": "wind",
  "g": "전투 이펙트",
  "name": "바람 스킬",
  "game": "c",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 336,
    "h": 266,
    "img": "img/wind-now.webp"
   },
   {
    "k": "a",
    "n": "굵은 만화풍",
    "w": 336,
    "h": 266,
    "img": "img/wind-a.webp"
   },
   {
    "k": "b",
    "n": "그림풍",
    "w": 336,
    "h": 266,
    "img": "img/wind-b.webp"
   },
   {
    "k": "c",
    "n": "빛 입자풍",
    "w": 336,
    "h": 266,
    "img": "img/wind-c.webp"
   }
  ]
 },
 {
  "id": "stars",
  "g": "화면",
  "name": "별자리",
  "game": "c",
  "o": [
   {
    "k": "now",
    "n": "예전",
    "w": 448,
    "h": 366,
    "img": "img/stars-now.webp"
   },
   {
    "k": "a",
    "n": "모서리 테두리와 섬광",
    "w": 448,
    "h": 366,
    "img": "img/stars-a.webp"
   },
   {
    "k": "b",
    "n": "도는 고리와 별조각",
    "w": 448,
    "h": 366,
    "img": "img/stars-b.webp"
   },
   {
    "k": "c",
    "n": "내려오는 빛과 별똥별",
    "w": 448,
    "h": 366,
    "img": "img/stars-c.webp"
   }
  ]
 },
 {
  "id": "menu",
  "g": "화면",
  "name": "메뉴 디자인",
  "game": "cur",
  "o": [
   {
    "k": "cur",
    "n": "지금 메뉴",
    "w": 752,
    "h": 1560,
    "img": "img/menu-cur.webp"
   },
   {
    "k": "1",
    "n": "하늘",
    "w": 752,
    "h": 1560,
    "img": "img/menu-1.webp"
   },
   {
    "k": "2",
    "n": "밤하늘",
    "w": 752,
    "h": 1560,
    "img": "img/menu-2.webp"
   },
   {
    "k": "3",
    "n": "모험 수첩",
    "w": 752,
    "h": 1560,
    "img": "img/menu-3.webp"
   },
   {
    "k": "4",
    "n": "넓은 전장",
    "w": 752,
    "h": 1560,
    "img": "img/menu-4.webp"
   },
   {
    "k": "5",
    "n": "만화책",
    "w": 752,
    "h": 1560,
    "img": "img/menu-5.webp"
   },
   {
    "k": "6",
    "n": "젤리",
    "w": 752,
    "h": 1560,
    "img": "img/menu-6.webp"
   },
   {
    "k": "7",
    "n": "고전 RPG",
    "w": 752,
    "h": 1560,
    "img": "img/menu-7.webp"
   },
   {
    "k": "8",
    "n": "포근한 카드",
    "w": 752,
    "h": 1560,
    "img": "img/menu-8.webp"
   },
   {
    "k": "9",
    "n": "마름모",
    "w": 752,
    "h": 1560,
    "img": "img/menu-9.webp"
   },
   {
    "k": "10",
    "n": "청록 금장",
    "w": 752,
    "h": 1560,
    "img": "img/menu-10.webp"
   },
   {
    "k": "11",
    "n": "나무 간판",
    "w": 752,
    "h": 1560,
    "img": "img/menu-11.webp"
   }
  ]
 },
 {
  "id": "skyboss",
  "g": "몬스터",
  "name": "천공 성소 보스",
  "game": "l0",
  "o": [
   {
    "k": "l0",
    "n": "구름사자 1",
    "w": 112,
    "h": 112,
    "img": "img/skyboss-l0.webp"
   },
   {
    "k": "l1",
    "n": "구름사자 2",
    "w": 112,
    "h": 112,
    "img": "img/skyboss-l1.webp"
   },
   {
    "k": "l2",
    "n": "구름사자 3",
    "w": 112,
    "h": 112,
    "img": "img/skyboss-l2.webp"
   },
   {
    "k": "l3",
    "n": "구름사자 4",
    "w": 112,
    "h": 112,
    "img": "img/skyboss-l3.webp"
   },
   {
    "k": "g0",
    "n": "그리핀 1",
    "w": 112,
    "h": 112,
    "img": "img/skyboss-g0.webp"
   },
   {
    "k": "g1",
    "n": "그리핀 2",
    "w": 112,
    "h": 112,
    "img": "img/skyboss-g1.webp"
   },
   {
    "k": "g2",
    "n": "그리핀 3",
    "w": 112,
    "h": 112,
    "img": "img/skyboss-g2.webp"
   },
   {
    "k": "g3",
    "n": "그리핀 4",
    "w": 112,
    "h": 112,
    "img": "img/skyboss-g3.webp"
   }
  ]
 }
];
