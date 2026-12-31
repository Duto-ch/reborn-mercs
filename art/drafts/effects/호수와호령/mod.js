// 아르젠 '잠들지 않는 호수'와 토르칸 '전열을 깨우는 호령' 시안. window.CUT = now | a | b | c. 그림은 조각.py, 찍기는 shoot.py
import { SKILL_HIT } from './js/data.js';
const { view: v } = G, r = v.r, K = window.CUT, M = window.META, S = v.art.size, cv = document.createElement('canvas'); cv.width = cv.height = S; const g = cv.getContext('2d'); let X = 0, Y = 0, H = 0;
for (const k in M) { const m = M[k], im = new Image(); im.src = window.IMGS[k]; await im.decode(); for (let i = 0; i < m.n; i++) { if (X + m.w > S) { X = 0; Y += H; H = 0; } g.drawImage(im, i * m.w, 0, m.w, m.h, X, Y, m.w, m.h); r.fr[`f/z_${k}/${i}`] = v.art.fr[`f/z_${k}/${i}`] = [1.5, X, Y, m.w, m.h, -m.ax, -m.ay]; X += m.w; H = Math.max(H, m.h); } v.art.fx['z_' + k] = { n: m.n, ms: Array(m.n).fill(m.ms), top: 1 }; }
r.setTexture(3, cv);
if (K !== 'now') {
  SKILL_HIT.thorsten_3 = .34; const play = v.play.bind(v), P = (k, x, y, d = 0, o = {}) => play('z_' + k, x, y, { d, ...o }), Y0 = (q) => v.sy(q);
  const spread = (T, n = 5) => { const at = []; for (const m of [...new Set(T)]) if (at.length < n && at.every((q) => Math.hypot(q.x - m.x, Y0(q) - Y0(m)) > 22)) at.push(m); return at; };
  const lake = (h) => { const L = [...v.b.h].filter((q) => !q.dead).sort((a, b) => Math.abs(a.x - h.x) - Math.abs(b.x - h.x)); P('wcast', h.x, Y0(h) - 14, 0, { fol: h, up: 14 });
    L.forEach((q, i) => { const d = .3 + i * .1, back = { fol: q, back: 1 };
      if (K === 'a') { P('splash', q.x, Y0(q), d, back); P('ripple', q.x, Y0(q), d + .15, back); P('ripple', q.x, Y0(q), d + .75, back); }
      if (K === 'b') { P('geyser', q.x, Y0(q), d, back); P('ripple', q.x, Y0(q), d + .35, back); }
      if (K === 'c') { P('ripple', q.x, Y0(q), d, back); P('bubble', q.x, Y0(q), d + .08, { fol: q }); P('burst', q.x, Y0(q) - 14, d + 1.28, { fol: q, up: 14 }); } }); };
  const shout = (h, T, cx, cy) => { const x = h.x, y = Y0(h), E = spread(T), big = { o: { sx: 2, sy: 2 } }; v.b.later(.02, () => { h.hop = 1; v.shake(4); });
    if (K === 'a') { P('lines', x, y - 24, 0, big); for (let i = 0; i < 3; i++) P('cone', x + 10, y - 12, i * .16, big); P('wave', x, y, .05, { back: 1, ...big }); }
    if (K === 'b') { P('slam', x + 6, y, 0, { back: 1, ...big }); E.forEach((m, i) => P('crater', m.x, Y0(m), .28 + i * .07)); }
    if (K === 'c') { for (let i = 0; i < 3; i++) P('bell', x, y - 14, i * .2, big); }
  };
  const own = v.castOwn.bind(v); v.castOwn = (k, f, h, ...a) => k === 'arthur_3' ? lake(h) : own(k, f, h, ...a);
  const fx = v.castFx.bind(v); let c = null; v.castFx = (h, sk, T, ...a) => { c = sk.id === 'thorsten_3' ? [h, T] : null; fx(h, sk, T, ...a); c = null; };
  v.play = (k, x, y, o) => k === 'thorsten_3' ? c && shout(...c, x, y + 8) : c && /^(hit|skill)_/.test(k) ? 0 : play(k, x, y, o); // 호령이 묻히지 않게 공용 타격은 뺀다
}
