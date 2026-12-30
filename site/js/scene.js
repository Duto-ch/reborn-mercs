// 필드 소품 배치. 배경 확인 페이지의 '배치 고치기'가 보내는 글과 같은 꼴이라 받은 글을 그대로 옮긴다. 일곱 장 모두 사용자가 직접 놓은 배치다.
// "이름 x 깊이", 이름 앞 ~는 좌우 뒤집기, 이름 뒤 @50은 그 %로 줄여 구운 그림(art/drafts/props/bake.py 의 VAR). x는 한 바퀴의 왼쪽 끝에서 물건 가운데까지.
// far 는 지평선 줄, near 는 용병 바로 뒷줄이고 깊이는 클수록 앞. P 는 두 줄의 한 바퀴 길이(도트).
// field 는 그 앞, 용병이 싸우는 곳부터 화면 맨 앞까지이고 깊이는 지평선에서 밑동까지의 도트(38부터)다.
const SCENE = {
  grass: { P: { far: 1205, near: 910 }, // 1장
    far: `s_fence 20 0, s_bush_flower 30 4, s_fence 48 0, s_fence 76 0, oak 80 3, ~s_log@50 103 2, s_fence 104 0, s_fence 132 0, s_fence 160 0,
      s_sign 162 5, s_fence 188 0, cart@75 241 3, s_barrel@75 268 7, s_bush_berry 521 3, birch2 563 1, birch1 589 7, ~birch2 633 0, s_stones 775 5,
      ~wall 945 0, birch1 974 3, wall 1004 0, s_bush_berry 1022 4, s_stones 1066 5`,
    near: `s_rock 19 1, s_stones 50 5, s_bush_flower 344 2, s_grass@66 618 0, s_stones 661 4`,
    field: `s_wood 401 59, wall 424 54, s_barrel 457 53, s_log 498 73, s_stump 1351 95`,
  },
  desert: { P: { far: 935, near: 900 }, // 2장
    far: `column 13 0, s_jar 36 6, wall 60 2, s_pots 88 5, column 107 0, s_fallen 152 3, column 196 0, ~s_skull@50 328 0, cactus 349 0,
      s_cactus 379 5, s_grass 403 3, ~cactus 429 2, s_rock 475 4, s_cactus 509 5, s_stones 674 1, s_shrub 725 0, s_skull 757 5, ~s_grass 791 1`,
    near: `s_rock 28 0, s_cactus 66 4, s_stones 341 0, s_cactus 616 1, s_grass 646 3`,
    field: `s_pots@50 230 80`,
  },
  autumn: { P: { far: 1512, near: 973 }, // 3장
    far: `s_fence 24 7, s_leaves 48 5, maple 55 0, shrine 108 3, s_bush_red 134 0, s_fence 196 0, s_fence 225 0, s_fence 254 0, s_fence 283 0,
      s_fence 443 0, s_pumpkin 453 5, s_fence 472 0, ~s_pumpkin 499 6, s_fence 501 0, s_fence 530 0, s_pumpkin 545 5, s_fence 559 0, s_crate 587 5,
      s_fence 588 0, oak 649 3, birch 799 0, ~birch 905 6, birch 931 0, ~maple 981 0, s_crate 1036 4, s_grass 1057 0, ~s_grass 1079 3,
      s_grass 1094 2, ~wall 1206 0, ~s_pumpkin 1221 2, shrine 1236 0, wall 1266 0, s_bush_orange 1311 3, birch 1332 0, s_stones 1363 5, s_fence 1501 7`,
    near: `s_bush_orange 30 0, s_rock 320 1, s_leaves 374 5, s_grass 662 0, s_stones 714 5`,
    field: `s_leaves 272 47, s_mushroom 1062 66, s_log 1292 73`,
  },
  snow: { P: { far: 1147, near: 889 }, // 4장
    far: `fir1 30 1, fir3 51 0, s_drift 56 6, fir2 86 0, s_stones 112 6, fir3 154 8, s_bush 292 5, s_fence 302 0, s_fence 330 0,
      s_fence 358 0, snowman 372 5, s_fence 386 0, s_fence 414 0, s_fence 442 0, s_sign 464 4, fir2 508 5, fir3 520 6, fir3 552 1,
      ~s_shards 648 5, ice 672 0, s_ice 708 4, s_shards 736 5, fir1 865 6, fir2 891 8, ~wall 905 0, fir1 936 3, wall 965 0,
      s_drift 978 5, s_stones 1008 5, fir3 1025 4`,
    near: `s_drift 19 0, s_stones 50 4, s_rock 318 0, s_bush 349 3, s_shrub@75 615 0, s_drift 640 5`,
    field: `s_shrub 1379 127`,
  },
  volcano: { P: { far: 1232, near: 890 }, // 5장
    far: `dead1 34 0, s_shrub 60 5, dead3 86 3, ~dead2 146 0, s_stones 246 5, column 401 1, column 481 1, wall 527 0, s_stones 569 5,
      pillar 738 0, s_ridge 774 3, s_obsidian 802 4, brazier 820 4, s_ribs 1041 4, s_ribs 1065 4, s_stones 1093 5`,
    near: `s_rock 19 0, s_stones 48 -3, s_obsidian 325 4, s_ridge 349 3, s_rock 435 15, s_shrub 615 1, s_stones 641 5`,
    field: `s_crystal 182 89, s_log 325 140, skull 1030 160, s_crystal 1115 120`,
  },
  grave: { P: { far: 1328, near: 942 }, // 6장
    far: `fence 31 0, s_tomb1 32 5, s_cross 83 8, fence 85 0, s_tomb3 114 5, fence 139 0, s_tomb2 152 6, fence 193 0, s_crosses 213 5,
      lantern 236 2, fence 252 0, fence 306 0, fence 360 0, urn 389 2, fence 412 0, fence 435 0, angel 435 1, urn 481 2,
      fence 489 0, ~dead2 541 0, fence 543 0, fence 597 0, fence 651 0, lantern 700 0, s_mushroom 721 6, s_tomb1 797 4, s_skulls@66 820 0,
      s_tomb3 837 5, ~dead3 1013 0, wall 1038 2, s_skulls 1058 6, column 1084 0, ~lantern 1208 0, fence 1251 0, fence 1305 0`,
    near: `s_rock 30 0, s_mushroom 308 0, s_grass 340 -1, s_grass 682 4`,
    field: `s_tomb2 320 64, s_grass 405 132, s_rock 637 69, s_shrub 670 70`,
  },
  sky: { P: { far: 1386, near: 961 }, rail: 's_balustrade', // 난간은 끊기지 않고 끝까지 이어진다
    far: `s_urn 14 1, s_bush_pink 56 5, s_urn 98 1, arch 161 1, s_bush_green 194 5, s_urn 224 1, s_bush_pink 266 5, s_urn 308 1, s_bush_green 338 6,
      column 456 0, cherry 509 5, s_bush_pink 548 5, birch1 559 0, s_grass 592 5, column 772 1, birch2 795 0, wall 821 2, s_fallen 881 4,
      column 931 1, s_rock 969 4, s_crystal@66 1148 3, ~s_crystal 1163 4, s_rock 1206 3`,
    near: `s_bush_green 18 0, s_bush_pink 46 4, s_rock 323 0, s_stones 373 4, s_grass 659 0, s_stones 705 5`,
  },
};
const read = (id, row, props) => (SCENE[id]?.[row] || '').split(',').filter(Boolean).map((t) => {
  const [name, x, dy] = t.trim().split(/\s+/), flip = name[0] === '~', k = flip ? name.slice(1) : name, p = props[k]; if (!p) throw Error(`소품 없음: ${id}/${k}`);
  return { n: `p/${id}/${k}`, x: +x, dy: +dy, flip, bx: flip ? -p[1] : p[1], b: p[2], sway: p[3], fr: p[4] };
});
/** 지평선에서 y 도트 아래 땅이 흐르는 속도. view.js 의 back 이 바닥 띠를 까는 순서와 같다 */
export function speed(M, y) { const g = M.bands.at(-1), h = g.h - 14, i = Math.floor((y - 5 - g.dy) / h); return i > 0 ? g.s + i * .25 : M.bands.filter((d) => d.dy <= y - 5).at(-1).s; }
export const lap = (s) => Math.round(1200 * s);   // 필드 소품의 한 바퀴. 속도가 달라도 같은 때에 돌아온다
export const field = (id, M, props) => read(id, 'field', props).map((q) => { const s = speed(M, q.dy); return { ...q, s, P: lap(s) }; });
export function lay(id, row, props) {
  if (!SCENE[id]) return { P: 1e6, list: [] };   // 던전과 경기장에는 소품이 없다
  const { P: { [row]: P }, rail: k } = SCENE[id], out = read(id, row, props), p = props[k];
  if (row === 'far' && k) for (let x = 0; x < P; x += p[0]) out.unshift({ n: `p/${id}/${k}`, x: x + p[0] / 2, dy: 0, bx: p[1], b: p[2], sway: 0 });   // P 는 난간 폭의 배수라 이음매가 없다
  return { P, list: out.sort((a, b) => a.dy - b.dy) };
}
