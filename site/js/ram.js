// 돌격 버튼: 안에 쇳물이 차오르며 심장처럼 뛴다. 1칸 = 1도트, 버튼은 가운데 (32, 60)
const W = 64, H = 84, CX = 32, CY = 60, R = Math.round, PI = Math.PI, hash = (n) => { const v = Math.sin(n * 127.1 + 3.7) * 43758.5; return v - Math.floor(v); }, px = (g, x, y, w, h, c) => { g.fillStyle = c; g.fillRect(R(x), R(y), w, h); };
const PAL = [['#46508a', '#6f7cc8', '#b9c4ff'], ['#3f8a4a', '#62b85a', '#d2ffb0'], ['#c9781a', '#f5b02e', '#fff0a8'], ['#d13a22', '#ff7a2a', '#ffe98a'], ['#ffb02e', '#ffe98a', '#ffffff']];
/** 카드 테두리에서 r 만큼 바깥으로 한 바퀴 */
const ring = (g, r, c, gap) => { const w = 30 + r * 2, h = 32 + r * 2, n = 2 * (w + h); for (let i = 0; i < n; i += gap ? 2 : 1) { let d = i, x, y; if (d < w) [x, y] = [d, 0]; else if ((d -= w) < h) [x, y] = [w - 1, d]; else if ((d -= h) < w) [x, y] = [w - 1 - d, h - 1]; else [x, y] = [0, h - 1 - (d - w)]; y += CY - 16 - r; px(g, CX - 16 - r + x + R((CY - y) * .123), y, 1, 1, c); } };
export const HTML = `<i><canvas width="32" height="26"></canvas></i><canvas width="${W}" height="${H}"></canvas>`;
/** 한 프레임. l 단계, p 찬 정도(0~1), run 돌격 중, hot 되튕길 때, t 흐른 시간, u 누른 뒤 초. 버튼 크기 배율을 돌려준다 */
export const draw = (g, n, { l, p, run, hot, t, u }) => {
  const go = u < .42, q = u / .42, L = run ? 3 : l, f = (t * [0, 1.1, 1.5, 2.3][L]) % 1, pu = L ? Math.max(0, Math.exp(-f * 9) - Math.exp(-f * 40)) : 0, C = PAL[hot ? 4 : go ? 3 : L], lv = go && !run ? 1 - q : Math.min(1, p * .95 + pu * .3 * (L > 2 ? .4 : 1)), A = [1, 1.4, 1.8, 2.4][L] + pu * 3, v = [2, 3, 4, 7][L], top = 25 - lv * 24;
  px(n, 0, 0, 32, 26, '#2b1d2f'); for (let x = 0; x < 32; x++) { const X = x + 16, a = R(top + Math.sin(X * .42 + t * v) * A + Math.sin(X * .23 - t * v * .7) * A * .6); px(n, x, top - 1 + Math.sin(X * .36 - t * v * .8 + 2) * A, 1, 32, C[0]); px(n, x, a, 1, 32, C[1]); px(n, x, a, 1, L > 2 ? 2 : 1, C[2]); }
  for (let i = 0; i < 2 + L * 2; i++) { const s = t * (.4 + L * .22) + hash(i), y = 25 - (s % 1) * lv * 23; if (y > top + 2) { const z = L > 1 && i % 2 ? 2 : 1; px(n, 5 + hash(i * 7 + Math.floor(s)) * 22, y, z, z, C[2]); } }
  g.clearRect(0, 0, W, H);
  if (go) { for (let j = 0; j < 3; j++) { const e = q * 1.35 - j * .2; if (e > 0 && e < 1) ring(g, R(e * 17), ['#ffffff', '#ffe27a', '#ff9a3a'][j], e > .6); } for (let i = 0; i < 26; i++) { const a = -PI / 2 + (hash(i) - .5) * 2.1, s = 55 + hash(i * 3) * 75, T = u * 1.25, z = q < .4 ? 3 : 2; px(g, CX + Math.cos(a) * s * T, CY - 12 + Math.sin(a) * s * T + 150 * T * T, z, z, ['#fff0a8', '#ffb83a', '#ff7a2a'][i % 3]); } }
  else if (!run && l) { if (l > 1 && f < .8) ring(g, R(f * [0, 0, 7, 11][l]) + 1, f < .4 ? C[2] : C[1], f > .5); if (l > 2 && f < .6) for (let i = 0; i < 5; i++) { const a = -PI / 2 + (i - 2) * .42, s = 46 * f; px(g, CX + (i - 2) * 6 + Math.cos(a) * s, CY - 16 + Math.sin(a) * s + 60 * f * f, 2, 2, f < .3 ? '#fff0a8' : '#ff9a3a'); } }
  return go || run ? 1 : [1, 1.04, 1.08, 1.14][l] + pu * (l > 1 ? .14 : .07);
};
