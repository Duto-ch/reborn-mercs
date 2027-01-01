// 유니크 여섯의 걷기 여덟 칸. node walk.js → 칸.png(확인용), 나온/<id>_walk.png 와 나온/walk.json(게임에 넣을 것)
// 머리, 몸통, 옷자락은 사용자 PSD의 도트 그대로 밀고, 다리만 그 용병의 색으로 찍는다. 팔은 게임의 손과 무기(rf)가 흔들린다. 발과 팔의 타이밍은 레온딘(../leo/walk.js)과 같다
const P = require(process.env.CODIXEL || '/root/.claude/skills/codixel/core/pixel.js'), fs = require('fs'), at = (f) => __dirname + '/' + f;
const hx = (s) => { const n = parseInt(s, 16); return (255 << 24 | (n & 255) << 16 | (n & 0xff00) | n >> 16) >>> 0; }, INK = hx('2b1d2f');
const W = 40, H = 34, GY = 31;   // 칸 크기와 발이 닿는 줄
//          0 1  2  3  4  5  6  7
const UP = [1, 0, 0, 1, 1, 0, 0, 1];
const NEAR = [[0, 0], [-1, -1], [-1, 0], [1, 0], [2, 0], [2, 0], [2, 0], [1, 0]], FAR = [[0, 0], [1, -1], [1, 0], [0, 0], [-1, 0], [-1, -1], [-1, -1], [0, 0]], DEG = [-3, -9, -7, -1, 5, 11, 9, 3];
const NL = [[2, 1], [3, 0], [2, 0], [0, 0], [-2, 0], [-4, 0], [-3, 1], [-1, 1]], FL = [[-2, 0], [-4, 0], [-3, 1], [-1, 1], [2, 1], [3, 0], [2, 0], [0, 0]];   // 발 [앞뒤, 뜬 도트]
const SWAY = [0, -1, -1, 0, 0, -1, -1, 0];   // 옷자락은 뒤로 끌린다
// cx 몸 가운데 칸, hip 이 줄부터는 다리보다 뒤에 그리는 옷자락, cut 지울 예전 다리 [x0, x1, y0], leg [허벅지 밝은 쪽, 어두운 쪽, 신발 가까운, 신발 먼]  tail 늦게 따라오는 좌우 칸
const M = {
  ragnar: { cx: 10, hip: 15, cut: [7, 13, 16], leg: ['818697', '5a3a2a', '6b3a2a', '361c16'], deg: .8 },
  arthur: { cx: 7, hip: 16, cut: [6, 9, 16], leg: ['f7f2ef', '4e6299', '374e90', '201839'], deg: .7 },
  ivar: { cx: 7, hip: 16, cut: [4, 9, 17], leg: ['5a3a2a', '3e281d', '413b43', '2b1d2f'], deg: 1 },
  richard: { cx: 8, hip: 14, cut: [6, 10, 15], leg: ['4a3020', '332116', '332116', '2b1d2f'], deg: .6 },
  william: { cx: 9, hip: 15, cut: [7, 11, 16], leg: ['f7f2ef', 'b9b2b5', '3a3040', '2b1d2f'], deg: .5 },
  freydis: { cx: 12, hip: 10, cut: [7, 17, 11], leg: ['f6d2b0', 'c18263', '2a7d36', '2a5733'], tail: [6, 18], deg: .7 },
};
function cell(id, i) {
  const m = M[id], s = m.img ||= P.load(at(id + '.png')), b = new P.Buf(W, H), u = UP[i], lag = UP[(i + 7) % 8], ox = W / 2 - m.cx, oy = GY - s.h + 1, c = m.leg.map(hx);
  const late = (x, y) => !!(m.tail && y > 3 && (x < m.tail[0] || x > m.tail[1]));
  const gone = (x, y) => y >= m.cut[2] && x >= m.cut[0] && x <= m.cut[1];
  const put = (x, y, dx, dy) => { const q = !gone(x, y) && s.get(x, y); if (q) b.pset(x + ox + dx, y + oy + dy, q); };
  const leg = ([f, z], near) => { const hip = near ? -1 : 0, F = GY; for (let y = F - 2 - u; y <= F - 1 - z; y++) { const k = (y - F + 2 + u) / (2 + u - z), X = Math.round(W / 2 + hip + (f - hip) * k); for (const j of [0, 1]) b.pset(X + j, y, near ? c[j ? 1 : 0] : c[1]); } for (const j of [0, 1]) b.pset(W / 2 + f + j, F - z, near ? c[2] : c[3]); b.pset(W / 2 + f + 2, F - z, INK); };
  for (const y of [1, 2]) for (let j = -2; j < 3; j++) b.pset(W / 2 + j, GY - y - u, y > 1 ? c[1] : 0);   // 다리가 벌어져도 골반은 비지 않게
  leg(FL[i], 0);
  for (let y = m.hip; y < s.h; y++) for (let x = 0; x < s.w; x++) late(x, y) || put(x, y, SWAY[i], -u);   // 옷자락
  leg(NL[i], 1);
  
  for (const k of [1, 0]) for (let y = 0; y < s.h; y++) for (let x = 0; x < s.w; x++) if ((k || y < m.hip) && late(x, y) === !!k) put(x, y, 0, k ? -lag : -u);
  return b;
}
const J = JSON.parse(fs.readFileSync(at('../../../../site/art/art.json'))).chars, out = {}; fs.mkdirSync(at('나온'), { recursive: true }); const show = [];
for (const id in M) {
  const cells = [...Array(8).keys()].map((i) => cell(id, i)), o = new P.Buf(W * 8, H), [x, y, d, , hs] = J[id].rf[0];
  cells.forEach((c, i) => { const holes = []; for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) if (!c.get(x, y) && c.get(x - 1, y) && c.get(x + 1, y) && c.get(x, y - 1) && c.get(x, y + 1)) c.pset(x, y, c.get(x, y - 1)), holes.push([x, y]); if (holes.length) console.log(id, i, '메운 구멍', holes.length);
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const q = c.get(x, y); if (q) o.pset(i * W + W - 1 - x, y, q); } const z = new P.Buf(26, 24); z.rect(0, 0, 26, 24, hx('6b8c55')); for (let y = 0; y < 24; y++) for (let x = 0; x < 26; x++) { const q = c.get(x + 7, y + 9); if (q) z.pset(x, y, q); } show.push({ buf: z, label: id.slice(0, 3) + (i + 1), scale: 7 }); });
  P.save(o, at(`나온/${id}_walk.png`));
  const up0 = 0, h = hs[1] || hs[0]; out[id] = { foot: [W / 2, GY + 1], rf: UP.map((u, i) => [x - FAR[i][0], y - u + FAR[i][1], Math.round(d - DEG[i] * M[id].deg), 0, [[hs[0][0] - FAR[i][0], hs[0][1] - u + FAR[i][1]], [h[0] - NEAR[i][0], h[1] - u + NEAR[i][1]]]]) };
}
fs.writeFileSync(at('나온/walk.json'), JSON.stringify(out)); P.save(P.sheet(show, { cols: 8 }), at('칸.png'));
