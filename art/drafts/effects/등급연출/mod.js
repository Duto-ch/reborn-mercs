// 라크노·오벨린은 유니크라 화려하게, 그레치아·에이델은 언커먼이라 짧고 작게. window.CUT = now | a | b | c. 그림은 조각.py, 찍기는 shoot.py
import { SKILL_HIT } from './js/data.js';
const { view: v } = G, r = v.r, K = window.CUT, M = window.META, S = v.art.size, cv = document.createElement('canvas'); cv.width = cv.height = S; const g = cv.getContext('2d'); let X = 0, Y = 0, H = 0;
for (const k in M) { const m = M[k], im = new Image(); im.src = window.IMGS[k]; await im.decode(); for (let i = 0; i < m.n; i++) { if (X + m.w > S) { X = 0; Y += H; H = 0; } g.drawImage(im, i * m.w, 0, m.w, m.h, X, Y, m.w, m.h); r.fr[`f/z_${k}/${i}`] = v.art.fr[`f/z_${k}/${i}`] = [1.5, X, Y, m.w, m.h, -m.ax, -m.ay]; X += m.w; H = Math.max(H, m.h); } v.art.fx['z_' + k] = { n: m.n, ms: Array(m.n).fill(m.ms), top: 1 }; }
if (Y + H > S) console.error('텍스처가 넘침', Y + H, S); r.setTexture(3, cv);
if (K !== 'now') {
  const play = v.play.bind(v), P = (k, x, y, d = 0, o = {}) => play('z_' + k, x, y, { d, ...o }), Y0 = (q) => v.sy(q), big = (n) => ({ o: { sx: n, sy: n } });
  const sheet = v.sheet.bind(v); v.sheet = (f, dt) => { if (f.vx && f.t >= 0) f.x += f.vx * dt; sheet(f, dt); };
  const run = (k, x, y, d, n, vx, o) => { const T = M[k].n * M[k].ms / 1000; for (let i = 0; i < n; i++) P(k, x + vx * T * i, y, d + T * i, { vx, ...o }); };   // 되풀이되는 띠를 이어 틀며 옮긴다
  const spread = (T, n = 5, gap = 26) => { const at = []; for (const m of [...new Set(T)]) if (at.length < n && at.every((q) => Math.hypot(q.x - m.x, Y0(q) - Y0(m)) > gap)) at.push(m); return at; };
  const W = { ragnar: { a: .72, b: .6, c: .8 }, oberon: { a: .7, b: .75, c: .7 }, greta: { a: .3, b: .34, c: .5 }, einar: { a: .3, b: .3, c: .4 } };
  const pillar = (x, y, d) => play('ragnar_3', x, y, { d }), quake = (d, n) => v.b.later(d, () => v.shake(n));
  const DO = {
    ragnar(h, T, cx, cy) { const m = T[0], x = m ? m.x : cx, y = m ? Y0(m) : cy, hx = h.x, hy = Y0(h);
      if (K === 'a') { const n = Math.max(3, Math.min(6, Math.round(Math.abs(x - hx) / 26))); for (let i = 1; i <= n; i++) P('lava', hx + (x - hx) * i / (n + 1), hy + (y - hy) * i / (n + 1) + 4, .02 + .45 * i / n); pillar(x, y, .44); P('ring', x, y, .66, { back: 1 }); quake(.1, 3); quake(.72, 8); }
      if (K === 'b') { P('meteor', x, y, 0, big(2)); pillar(x, y, .34); P('ring', x, y, .64, { back: 1 }); quake(.6, 9); }
      if (K === 'c') { for (const [s, e] of [[-60, 0], [60, 1]]) run('twist', x + s, y + (e ? 8 : -8), 0, 1, -s / .8, {}); P('twist', x, y + 12, .1); pillar(x, y, .52); P('ring', x, y, .78, { back: 1 }); quake(.8, 8); } },
    oberon(h, T, cx, cy) { const E = spread(T, 5); P('sigil', h.x, Y0(h), 0, { back: 1 });
      if (K === 'a') { run('torn', cx - 60, cy + 6, .1, 2, 60, big(2)); run('petals', cx - 50, cy + 10, .1, 1, 50, big(2)); P('gust', cx - 40, cy - 14, .35, big(2)); P('gust', cx + 10, cy - 30, .7, big(2)); P('petals', cx + 10, cy + 10, .6, big(2)); quake(.7, 6); }
      if (K === 'b') { P('petals', cx, cy + 10, .1, big(2)); E.forEach((m, i) => { P('lotus', m.x, Y0(m) + 3, .1 + i * .08); P('leaf', m.x, Y0(m) - 12, .72 + i * .06); }); P('petals', cx + 30, cy + 10, .7, big(2)); quake(.75, 6); }
      if (K === 'c') { P('sigil', cx, cy, .1, { back: 1, ...big(2) }); P('petals', cx - 30, cy + 10, .1, big(2)); P('petals', cx + 40, cy + 10, .5, big(2)); for (let i = 0; i < 4; i++) P('leaf', cx + [-34, 26, -8, 44][i], cy + [-10, -22, -34, -6][i], .5 + i * .13, big(i === 2 ? 2 : 1)); quake(.7, 6); } },
    greta(h, T) { const E = spread(T, 5);
      if (K === 'a') E.forEach((m, i) => P('ash', m.x, Y0(m) + 2, .1 + i * .06));
      if (K === 'b') E.forEach((m, i) => P('grave', m.x, Y0(m) + 2, .1 + i * .06));
      if (K === 'c') E.forEach((m, i) => { const T0 = .45 + i * .04, w = (m.x - h.x) / T0; P('wisp', h.x, Y0(h) - 16, 0, { vx: w, end0: T0 }); P('soot', m.x, Y0(m) - 10, T0 + .04); }); },
    einar(h, T) { const E = spread(T, 4); P('flare', h.x, Y0(h) + 2, 0, { fol: h, back: 1, up: -2 });
      if (K === 'a') E.forEach((m, i) => P('claw', m.x, Y0(m) - 12, .2 + i * .07));
      if (K === 'b') E.forEach((m, i) => { P('gore', m.x, Y0(m) - 12, .16 + i * .07); P('gore', m.x, Y0(m) - 14, .34 + i * .07, { o: { flip: 1 } }); });
      if (K === 'c') { const m = E[0]; if (m) P('smash', m.x, Y0(m) + 4, .28, { back: 1, ...big(2) }); E.forEach((q, i) => P('claw', q.x, Y0(q) - 12, .4 + i * .05)); quake(.4, 4); } } };
  for (const k in W) SKILL_HIT[k + '_3'] = W[k][K];
  const shp = v.sheet; v.sheet = (f, dt) => { if (f.end0 && f.t > f.end0) { f.end = 1; return; } shp(f, dt); };
  const fx = v.castFx.bind(v); let mute = 0; v.castFx = (h, sk, T, pr, ...a) => { const k = sk.id.slice(0, -2); if (!DO[k]) return fx(h, sk, T, pr, ...a); mute = sk.id; fx(h, sk, T, pr, ...a); mute = 0; const n = T.length || 1; DO[k](h, T, T.length ? T.reduce((s, m) => s + m.x, 0) / n : pr.x, T.length ? T.reduce((s, m) => s + Y0(m), 0) / n : Y0(pr)); };
  v.play = (k, x, y, o) => mute && (k === mute || /^(hit|skill|[cu])_/.test(k)) ? 0 : play(k, x, y, o);
}
