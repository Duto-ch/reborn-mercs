// 돌격 버튼 시안 3차: 2차의 쇳물(b)과 두근거림(c)을 합친 것. a 쇳물이 심장처럼 뛴다, b 넘쳐서 테두리를 타고 흐른다, c 달아올라 하얗게 끓는다
import load, { W, H, CX, CY } from './ram.js';
import { px, hash, inside, edge, ring } from './ram2.js';
const R = Math.round, PI = Math.PI, beat = (f) => Math.max(0, Math.exp(-f * 9) - Math.exp(-f * 40));
const COOL = [['#46508a', '#6f7cc8', '#b9c4ff'], ['#3f8a4a', '#62b85a', '#d2ffb0'], ['#c9781a', '#f5b02e', '#fff0a8'], ['#d13a22', '#ff7a2a', '#ffe98a']], HOT = [['#5a2a3a', '#8a3a40', '#d8705a'], ['#a83222', '#e0522a', '#ffb060'], ['#e06a1c', '#ffa52e', '#fff0a8'], ['#ffb02e', '#ffe98a', '#ffffff']];
/** 쇳물. lv 0~1 높이, amp 출렁임 */
const melt = (g, C, lv, amp, v, t, l) => { px(g, CX - 16, CY - 13, 32, 26, '#2b1d2f'); const top = CY + 12 - lv * 24; for (let x = CX - 16; x < CX + 16; x++) { const a = top + Math.sin(x * .42 + t * v) * amp + Math.sin(x * .23 - t * v * .7) * amp * .6, d = top - 1 + Math.sin(x * .36 - t * v * .8 + 2) * amp; px(g, x, d, 1, 32, C[0]); px(g, x, a, 1, 32, C[1]); px(g, x, a, 1, l > 2 ? 2 : 1, C[2]); }
  for (let i = 0; i < 2 + l * 2; i++) { const s = .4 + l * .22, f = (t * s + hash(i)) % 1, n = Math.floor(t * s + hash(i)), y = CY + 12 - f * lv * 23; if (y > top + 2) { const z = l > 1 && i % 2 ? 2 : 1; px(g, CX - 11 + hash(i * 7 + n) * 22, y, z, z, C[2]); } } };
const splash = (g, u, C) => { for (let i = 0; i < 26; i++) { const a = -PI / 2 + (hash(i) - .5) * 2.1, s = 55 + hash(i * 3) * 75, T = u * 1.25, z = u < .17 ? 3 : 2; px(g, CX + Math.cos(a) * s * T, CY - 12 + Math.sin(a) * s * T + 150 * T * T, z, z, C[i % 3]); } };
const waves = (g, q) => { for (let j = 0; j < 3; j++) { const e = q * 1.35 - j * .2; if (e > 0 && e < 1) ring(g, R(e * 17), ['#ffffff', '#ffe27a', '#ff9a3a'][j], e > .6 ? 1 : 0); } };
export function fx(g, k, l, t, u, p, b, n2) {
  g.clearRect(0, 0, W, H); const go = u < .42, q = u / .42, f = (t * [0, 1.1, 1.5, 2.3][l]) % 1, pu = l ? beat(f) : 0, C = (k === 'c' ? HOT : COOL)[go ? 3 : l], big = [1, 1.05, 1.12, 1.22][l], r2 = (v) => R(v * 100) / 100;
  if (go) b.style.scale = ''; else if (k === 'c') b.style.scale = `${r2(big * (1 + pu * .2))} ${r2(big * (1 - pu * .13))}`; else b.style.scale = String(r2(big + pu * (l > 1 ? .16 : .08)));
  // 뛸 때마다 쇳물도 함께 치솟는다
  const lv = go ? 1 - q : p * .95 + pu * (k === 'a' ? .3 : .12) * (l > 2 ? .4 : 1);
  inside(n2, (g) => melt(g, C, lv, [1, 1.4, 1.8, 2.4][l] + pu * 3, [2, 3, 4, 7][l], t, l));
  if (go) { waves(g, q); splash(g, u, k === 'c' ? ['#ffffff', '#ffe98a', '#ffb83a'] : ['#fff0a8', '#ffb83a', '#ff7a2a']); return; }
  if (k === 'a' && l) {                                               // 뛰는 박자에 맞춰 테두리가 울려 퍼진다
    if (l > 1 && f < .8) ring(g, R(f * [0, 0, 7, 11][l]) + 1, f < .4 ? C[2] : C[1], f > .5 ? 1 : 0);
    if (l > 2) for (let i = 0; i < 5; i++) if (f < .6) { const a = -PI / 2 + (i - 2) * .42, s = 46 * f; px(g, CX + (i - 2) * 6 + Math.cos(a) * s, CY - 16 + Math.sin(a) * s + 60 * f * f, 2, 2, f < .3 ? '#fff0a8' : '#ff9a3a'); }
  } else if (k === 'b' && l) {                                        // 테두리를 쇳물이 채우고, 가득 차면 넘쳐 방울져 떨어진다
    const n = 132, fill = l > 2 ? 1 : p * 1.4; for (let i = 0; i < n; i++) { const a = i / n, up = 1 - Math.abs(((a + .32) % 1) * 2 - 1); if (up > fill) continue; const [x, y] = edge(a, 0), w = Math.sin(i * .35 - t * 6); px(g, x, y, 1, 1, w > .5 ? C[2] : C[1]); if (l > 1) { const [X, Y] = edge(a, 1); px(g, X, Y, 1, 1, w > .75 ? C[2] : w > -.2 ? C[1] : C[0]); } }
    if (l > 2) for (let i = 0; i < 6; i++) { const e = (t * .9 + hash(i)) % 1, x = CX - 13 + i * 5, L = R(Math.min(1, e * 2) * (3 + hash(i * 5) * 5)), y = CY + 16; if (e < .6) { px(g, x, y, 2, L, C[1]); px(g, x, y + L, 2, 2, C[2]); } else px(g, x, y + L + (e - .6) ** 2 * 130, 2, 2, C[1]); }
  } else if (k === 'c' && l) {                                        // 테두리를 하얀 빛이 돌고, 가득 차면 빛이 새어 나온다
    const m = l, len = [0, 12, 18, 24][l]; for (let j = 0; j < m; j++) for (let i = 0; i < len; i++) for (let o = 0; o < (l > 1 ? 2 : 1); o++) { const [x, y] = edge(t * (.3 + l * .16) + j / m - i / 130, o); px(g, x, y, 1, 1, i < 5 ? '#ffffff' : C[2]); }
    if (l > 2) for (let i = 0; i < 12; i++) { const a = i / 12 + t * .05, [x, y] = edge(a, 3), [X, Y] = edge(a, 5 + pu * 14 + (i % 2) * 2); for (let s = 0; s <= 6; s++) px(g, x + (X - x) * s / 6, y + (Y - y) * s / 6, 1, 1, s < 3 ? '#ffffff' : '#ffe27a'); }
  }
}
export default async () => load(fx, 'abc');
