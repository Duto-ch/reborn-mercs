// 일반 칸을 처음 깼을 때: 용병단이 오른쪽으로 튀어 나가고, 땅이 휙 흐른 뒤 왼쪽에서 미끄러져 들어온다. 보이는 자리만 옮기고 전투는 그대로 흐른다
import { rgba, hexc } from './gl.js';
import { STG, fmt as F } from './data.js';
const PI = Math.PI, W = 0xffffffff, GOLD = hexc('#ffd968'), EDGE = hexc('#8a4a1c'), cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), out = (k) => 1 - (1 - k) ** 3, inn = (k) => k ** 3, back = (k) => 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2, seg = (t, a, b) => cl((t - a) / (b - a)), rnd = (n) => { const s = Math.sin(n * 127.1) * 43758.5; return s - Math.floor(s); };
const END = 1.75;
export function start(v, n, rw) { v.go = { t: 0, n: [...STG.name(n + 1)], rw }; }
/** 한 프레임: 용병을 잠깐 옮겨 놓고 draw 로 그린 뒤 제자리로 되돌린다. 시간은 전투의 시간이라 배속과 멈춤을 따른다 */
export function frame(v, b, dt, draw) {
  const g = v.go; if (!v.ult?.up) g.t += dt; const t = g.t, X = b.h.map((h) => h.x); if (t > .1 && t < .7) b.scroll += 536 * dt;
  b.h.forEach((h, j) => { const o = seg(t, .06 + j * .03, .34 + j * .03), i = seg(t, .52 + j * .04, .86 + j * .04); if (!h.dead) h.x += o < 1 ? inn(o) * (v.vw + 70) - 10 * Math.sin(PI * cl(o * 3)) : i < 1 ? (out(i) - 1) * 170 : 0; });
  draw(); b.h.forEach((h, j) => { h.x = X[j]; }); if (t > END) v.go = null;
}
/** 용병 위에: 속도선, 번호, 보상 */
export function over(v) {
  const g = v.go; if (!g) return; const { t } = g, r = v.r, vw = v.vw, c = vw / 2;
  if (t > .12 && t < .85) for (let i = 0; i < 22; i++) { const z = rnd(i), w = vw + 160; r.rect(r.N, ((i * 61 - t * (900 + z * 500)) % w + w) % w - 90, v.hy - 30 + z * (v.vh - v.hy + 30), 50 + z * 60, i % 4 ? 1 : 2, rgba(255, 250, 230, .55)); }
  if (t > .8 && !g.d) { g.d = 1; v.shake(4); for (const h of v.b.h) if (!h.dead) v.play('dust', h.x + 8, v.sy(h) + 2); }
  const a = seg(t, .3, .46); if (a > 0) { const x = c + (out(a) - 1) * vw + inn(seg(t, 1, 1.2)) * vw; g.n.forEach((h, i, L) => { const X = x + (i - (L.length - 1) / 2) * 27 - (v.art.glyph[h] ?? 5) * 1.5; for (let q = 4; q >= 0; q--) r.spr(r.N, 'g/' + h, X, v.hy - 24 + q, q ? EDGE : GOLD, { sx: 3, sy: 3, free: true }); }); }
  if (t > .6) { // 다이아는 위의 재화 칸으로, 강화석은 아래 대장간 쪽으로
    if (!g.to) { const f = document.querySelector('#field')?.getBoundingClientRect(), p = document.querySelector('#pm')?.getBoundingClientRect(); g.to = p?.width ? [(p.left - f.left + 12) / f.width * vw, (p.top + p.height / 2 - f.top) / f.width * vw] : [vw * .75, 0]; }
    const u = t - .6; [['x/gem', g.rw.gem, g.to], ['x/stone', g.rw.stone, [c, v.vh + 12]]].forEach(([k, n, to], i) => { const p = back(seg(u, i * .07, .25 + i * .07)), f = inn(seg(u, .62 + i * .08, .95 + i * .08)); if (u <= i * .07 || f >= 1) return; const x = c - 34 + i * 48 * p, y = v.hy + 26 - Math.sin(PI * seg(u, 0, .3)) * 10; r.spr(r.N, k, x + (to[0] - x) * f, y + (to[1] - y) * f, W); if (!f) r.text(r.N, '+' + F(n), x + 7, y - 5, GOLD, 1, 0); });
  }
}
