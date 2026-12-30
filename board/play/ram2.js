// 돌격 버튼 시안 2차: 버튼 밖으로 튀어나오지 않고 안이 살아난다. a 용병이 뛴다, b 쇳물이 차오른다, c 두근거리며 커진다
import load, { W, H, CX, CY } from './ram.js';
const R = Math.round, PI = Math.PI; export const hash = (n) => { const v = Math.sin(n * 127.1 + 3.7) * 43758.5; return v - Math.floor(v); }, px = (g, x, y, w, h, c) => { g.fillStyle = c; g.fillRect(R(x), R(y), w, h); };
const lean = (y) => R((CY - y) * .123), run = new Image(); run.src = new URL('./run.png', import.meta.url);
/** 카드 안쪽 캔버스(32×26, 카드가 기울여 잘라 준다)에 버튼과 같은 좌표로 그린다 */
export const inside = (n, f) => { n.clearRect(0, 0, 32, 26); n.save(); n.translate(16 - CX, 13 - CY); f(n); n.restore(); };
const man = (g, i, fr, x, y) => { g.imageSmoothingEnabled = false; g.drawImage(run, fr * 30, i * 30, 30, 30, R(x) - 15, R(y) - 28, 30, 30); };
/** 카드 테두리 한 바퀴에서 a(0~1) 자리. r 만큼 바깥 */
export const edge = (a, r) => { const w = 30 + r * 2, h = 32 + r * 2, L = 2 * (w + h); let d = ((a % 1) + 1) % 1 * L, x, y; if (d < w) [x, y] = [d, 0]; else if ((d -= w) < h) [x, y] = [w - 1, d]; else if ((d -= h) < w) [x, y] = [w - 1 - d, h - 1]; else [x, y] = [0, h - 1 - (d - w)]; y += CY - 16 - r; return [CX - 16 - r + x + lean(y), y]; };
export const ring = (g, r, c, gap) => { const n = 2 * (62 + r * 4); for (let i = 0; i < n; i++) if (!gap || i % (gap + 1)) { const [x, y] = edge(i / n, r); px(g, x, y, 1, 1, c); } };
export function fx(g, k, l, t, u, p, b, n2) {
  g.clearRect(0, 0, W, H); const go = u < .42, q = u / .42;
  if (k === 'a') {                                                    // 단계가 오르면 함께 뛰는 용병이 늘고, 누르면 버튼을 박차고 나간다
    const C = [['#3d2c47', '#564164'], ['#3f7a4a', '#5fa05a'], ['#c98a1f', '#f0b83a'], ['#d8452e', '#ff7a3a']][l], sp = [0, 30, 60, 110][l], P = [[], [[0, 0]], [[-5, 1], [6, 0]], [[-7, 1], [7, 2], [0, 0]]][l];
    inside(n2, (g) => { px(g, CX - 16, CY - 13, 32, 26, C[0]); const h = R(p * 26); px(g, CX - 16, CY + 13 - h, 32, h, C[1]); for (let i = 0; i < l * 4; i++) { const y = CY - 12 + (i * 7.3) % 24, w = 4 + i * 5 % 7, x = CX + 14 - ((t * sp * (1 + hash(i) * .6) + i * 11) % 40); px(g, x, y, w, 1, '#ffffff66'); }
      if (!l) { const x = CX, y = CY + 9; man(g, 0, Math.floor(t * 5) % 8, x, y); } else if (!go) P.forEach(([x, m], i) => man(g, m, Math.floor(t * 8 + i * 3) % 8, CX + x + Math.sin(t * 5 + i) * (l > 1 ? 1 : 0), CY + 10 - Math.abs(Math.sin(t * (7 + l * 2.2) + i * 1.1)) * (2 + l) - (i === 2 ? -3 : l > 2 ? 3 : 1))); });
    if (go) for (const [i, m] of [[0, 1], [1, 2], [2, 0]]) for (let j = 2; j >= 0; j--) { const e = Math.max(0, q * 1.3 - i * .12 - j * .07), x = CX - 6 + e * e * 74; g.globalAlpha = j ? .3 : 1; if (x < W + 14) man(g, m, 2, x, CY + 6 + i * 2 - Math.sin(Math.min(1, e) * PI) * 12); g.globalAlpha = 1; }
  } else if (k === 'b') {                                             // 쇳물이 출렁이며 차오르고, 가득 차면 끓는다. 누르면 솟구쳐 튄다
    const C = [['#46508a', '#6f7cc8', '#b9c4ff'], ['#3f8a4a', '#62b85a', '#d2ffb0'], ['#c9781a', '#f5b02e', '#fff0a8'], ['#d13a22', '#ff7a2a', '#ffe98a']][l], A = [1, 1.4, 1.8, 2.6][l], v = [2, 3, 4, 7][l];
    inside(n2, (g) => { px(g, CX - 16, CY - 13, 32, 26, '#2b1d2f'); const top = CY + 12 - (go ? 26 * (1 - q) : p * 23); for (let x = CX - 15; x < CX + 16; x++) { const a = top + Math.sin(x * .42 + t * v) * A + Math.sin(x * .23 - t * v * .7) * A * .6, d = top - 1 + Math.sin(x * .36 - t * v * .8 + 2) * A; px(g, x, d, 1, 30, C[0]); px(g, x, a, 1, 30, C[1]); px(g, x, a, 1, 1, C[2]); if (l > 2) px(g, x, a + 1, 1, 1, '#ffb83a'); }
      for (let i = 0; i < 2 + l * 2; i++) { const f = (t * (.4 + l * .22) + hash(i)) % 1, s = Math.floor(t * (.4 + l * .22) + hash(i)), y = CY + 12 - f * p * 22; if (y > top + 2) { const x = CX - 11 + hash(i * 7 + s) * 22, z = l > 1 && i % 2 ? 2 : 1; px(g, x, y, z, z, C[2]); } } });
    if (l > 2 && !go) for (let i = 0; i < 4; i++) { const f = (t * 1.6 + i * .25) % 1, s = Math.floor(t * 1.6 + i * .25), x = CX - 11 + hash(i * 3 + s * 5) * 24, dx = (hash(i + s) - .5) * 9; px(g, x + dx * f, CY - 15 - Math.sin(f * PI) * 9, f < .7 ? 2 : 1, 2, f < .5 ? '#ffe98a' : '#ff7a2a'); }
    if (go) for (let i = 0; i < 26; i++) { const a = -PI / 2 + (hash(i) - .5) * 1.9, s = 55 + hash(i * 3) * 75, T = u * 1.25, x = CX + Math.cos(a) * s * T, y = CY - 12 + Math.sin(a) * s * T + 150 * T * T, z = q < .4 ? 3 : 2; px(g, x, y, z, z, ['#fff0a8', '#ffb83a', '#ff7a2a'][i % 3]); }
  } else if (k === 'c') {                                             // 단계마다 버튼이 커지고 심장처럼 뛴다. 테두리를 빛이 돌고, 가득 차면 테두리가 울려 퍼진다
    const s = [1, 1.05, 1.12, 1.22][l], bt = [0, 1.1, 1.5, 2.3][l], f = (t * bt) % 1, pu = l ? Math.max(0, Math.exp(-f * 9) - Math.exp(-f * 40)) * .16 : 0; b.style.scale = go ? '' : String(R((s + pu * (l > 1 ? 1 : .5)) * 100) / 100);
    if (go) { for (let j = 0; j < 3; j++) { const e = q * 1.35 - j * .2; if (e > 0 && e < 1) { const r = R(e * 17); ring(g, r, ['#ffffff', '#ffe27a', '#ff9a3a'][j], e > .6 ? 1 : 0); if (e < .5) ring(g, r + 1, ['#ffffff', '#ffe27a', '#ff9a3a'][j]); } } return; }
    if (l) { const n = l, len = [0, 14, 20, 26][l]; for (let j = 0; j < n; j++) for (let i = 0; i < len; i++) { const [x, y] = edge(t * (.3 + l * .16) + j / n - i / 130, 0); px(g, x, y, 1, 1, i < 4 ? '#ffffff' : i < len * .6 ? '#ffe98a' : '#ffb83a'); if (l > 1 && i < len * .5) { const [X, Y] = edge(t * (.3 + l * .16) + j / n - i / 130, 1); px(g, X, Y, 1, 1, i < 4 ? '#ffffff' : '#ffd23a'); } } }
    if (l > 1) { const r = R(f * [0, 0, 6, 10][l]); if (f < .8) ring(g, r + 1, f < .4 ? '#fff0b0' : '#ffb83a', f > .5 ? 1 : 0); }
  }
}
export default async () => { await run.decode(); return load(fx, 'ab'); };
