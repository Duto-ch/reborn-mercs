// 필살기 연출(지금은 리켈트): 집중선 속 돌진 → 흑백 실루엣이 한 번 뒤집힘 → 까만 정적에 별빛 하나 → 대폭발. 그림은 art/fx 의 star arc rays burst (art/drafts/effects/필살기/조각)
import { rgba, hexc } from './gl.js';
import { SKILL_HIT } from './data.js';
export const WHO = new Set(['richard']);
const W = 0xffffffff, cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), out = (k) => 1 - (1 - k) ** 3, INK = hexc('#0c0612'), PAPER = hexc('#fff6e6'), BURST = 12;
const RUN = .5, INV = .32, MUTE = .45, END = .62; // 돌진 길이. 벤 뒤로 [하얗게 뒤집힘, 정적, 폭발]. 전체 화면이 뒤집히는 것은 1초에 세 번을 넘기지 않는다
const cel = (r, k, i, x, y, c = W, s = 1) => r.spr(r.N, `f/${k}/${i}`, x, y, c, { sx: s, sy: s });
/** 스킬이 맞기 직전에 전투를 얼리고 시작한다. ch 가 0 이면 AUTO 라 돌진을 뺀다. 총공격으로 이어지는 연계에서는 쉰다 */
export function start(v, h, sk, T, ch) {
  if (!WHO.has(h.id) || !T.length || ch >= Math.max(3, v.b.h.filter((q) => !q.dead).length)) return;
  v.b.later(Math.max(0, (SKILL_HIT[sk.id] || .34) - .02), () => {
    const M = v.b.m.filter((m) => m.hp > 0); if (!M.length || v.en || v.dy || v.fn) return; const n = M.length, pre = ch ? RUN : 0;
    v.fn = { h, pre, t: 0, M: M.sort((a, b) => a.boss - b.boss || v.sy(a) - v.sy(b)).slice(M.at(-1).boss ? -1 : -2), x: M.reduce((s, m) => s + m.x, 0) / n, y: M.reduce((s, m) => s + v.sy(m) - m.h * .4, 0) / n };
    const f = v.fn; f.fy = Math.max(...f.M.map((m) => v.sy(m))); f.hx = Math.min(...f.M.map((m) => m.x - m.w * .5)) - 16;
    v.stop(pre + END, -9); document.querySelector('#ribbon')?.replaceChildren();
  });
}
/** 용병을 Z 배로: 게임의 몸, 무기, 손 그대로. mode 2 면 한 색 그림자 */
export function big(v, h, i, X, Y, Z, col = W, mode = 0, Q = v.r.N) {
  const c = h.c, T = v.art.size, at = (x, y) => [X - x * Z, Y + y * Z], rf = c.rf?.[i], put = (n, g) => { const f = v.r.fr[n]; if (f) Q.quad(...g(f[5], f[6]), ...g(f[5] + f[3], f[6]), ...g(f[5], f[6] + f[4]), ...g(f[5] + f[3], f[6] + f[4]), f[1] / T, f[2] / T, (f[1] + f[3]) / T, (f[2] + f[4]) / T, col, f[0] * 2 << 8 | mode << 16); }, body = () => put(`c/${h.id}/${i}`, at);
  if (!rf) return body(); const [wx, wy, d, bh, hs] = rf, a = -d * Math.PI / 180, A = Math.cos(a), S = Math.sin(a), wp = () => put('w/' + h.id, (u, w) => { u = c.wp[0] - u; w -= c.wp[1]; const [x, y] = at(wx, wy); return [x + (u * A - w * S) * Z, y + (u * S + w * A) * Z]; });
  if (bh) wp(); body(); if (!bh) wp(); for (const e of hs) put('h/' + h.id, (x, y) => at(e[0] + 4 - x, e[1] + y));
}
const pose = (h, n) => h.c.atk[cl(h.c.hit + n, 0, h.c.atk.length - 1)], full = (v, c) => v.r.rect(v.r.N, -14, -14, v.vw + 28, v.vh + 28, c);
/** 벤 뒤의 자세: 크기도 자리도 전장 그대로이고, 용병만 적의 왼쪽 앞에 선다 */
function still(v, c, col, mode) { for (const m of c.M) v.r.spr(v.r.N, m.fr || 'm/' + m.k, m.x, v.sy(m) - (m.fly || 0), col, { mode }); big(v, c.h, pose(c.h, 3), c.hx, c.fy, 1, col, mode); }
/** 발밑에서 비스듬히 뻗는 먹선. 1초에 열네 번 자리가 바뀐다 */
function ink(v, c, col) { const q = Math.floor(c.t * 14), R = (n) => { const s = Math.sin(n * 127.1 + q * 311.7) * 43758.5; return s - Math.floor(s); }; for (let i = 0; i < 12; i++) { const x = c.x - 8 + (R(i) - .5) * 130, y = c.fy - 8 + R(i + 40) * 14, L = 12 + R(i + 80) * 26, w = .8 + R(i + 120) * 1.2; v.r.poly(v.r.N, [x, y - w, x - L, y + L * .42, x, y + w, x - L, y + L * .42], col); } }
/** 피해 숫자 밑: 대폭발 */
export function under(v, real, ds) { const f = v.fb; if (!f) return; f.t += real; f.x -= ds; const i = Math.floor(f.t * 1000 / 45); if (i >= BURST) { v.fb = null; return; } cel(v.r, 'burst', i, f.x, f.y); v.r.light(f.x, f.y, 200, rgba(255, 210, 120, .8 * (1 - i / BURST))); }
/** 맨 위: 화면을 다 덮는 장면들 */
export function over(v, real) {
  const c = v.fn; if (!c) return; c.t += real; v.hb.length = 0; const r = v.r, vw = v.vw, cy = v.hy + 14, h = c.h, s = c.t - c.pre, sx = c.x - 6, sy = c.y - 4;
  if (s >= END) { v.fn = null; v.fb = { t: 0, x: c.x, y: c.y }; v.shake(12); v.kick(6, 5); v.ca = .02; v.ring(c.x, c.y, 10, 180, hexc('#fff0b0'), .5); v.spark(c.x, c.y, 30, hexc('#ffc83c'), 220); return; }
  if (s < 0) { // 집중선 속으로 달려들어 벤다
    const u = c.t / RUN, w = cl(u * 2 - 1), k = u < .5 ? .3 * out(u * 2) : .3 + .62 * w * w, q = Math.floor(c.t * 18); full(v, hexc('#5a0f1c')); cel(r, 'rays', q % 4, vw / 2, cy, hexc('#c8262a')); cel(r, 'rays', (q + 2) % 4, vw / 2, cy, hexc('#22060f'), 1.2);
    for (let i = 4; i >= 0; i--) big(v, h, pose(h, u < .5 ? -5 : Math.round(w * 4) - 4), h.x + (c.x + 70 - h.x) * (k - i * (w ? .1 : .035)), Math.min(v.sy(h) + (c.fy - v.sy(h)) * k, cy + 40) /* 스킬 버튼에 가리지 않게 */, 1, i ? hexc(['', '#ffb43c', '#f0641e', '#c8262a', '#7a1420'][i], .75 - i * .12) : W, i ? 2 : 0); return;
  }
  if (s >= MUTE) { full(v, INK); still(v, c, W, 0); full(v, rgba(12, 6, 18, .16)); return cel(r, 'star', Math.min(8, 6 + Math.floor((s - MUTE) / .06)), sx, sy); }
  const inv = s >= INV, fg = inv ? INK : PAPER; full(v, inv ? PAPER : INK); cel(r, 'arc', Math.min(9, Math.floor(s / .035)), c.x, c.y, fg); if (s < .06) return; ink(v, c, fg); still(v, c, fg, 2);
  for (const [x, y, d, z] of [[c.x - 46, c.y - 26, .06, .7], [c.x + 34, c.y + 16, .11, .7], [sx, sy, .17, 1]]) if (s >= d) cel(r, 'star', Math.min(8, Math.floor((s - d) / .035)), x, y, fg, z);
}
