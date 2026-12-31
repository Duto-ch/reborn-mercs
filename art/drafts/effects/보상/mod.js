// 보상 받기 시안. window.RW = 'a'|'b'|'c'. 임무 보상은 ui.act('quest'), 모닥불 보상은 ui.reward → ui.act('close') 를 가로챈다
import * as D from './js/data.js';
const F = D.fmt;
const { ui, st } = G, s = st.s, V = window.RW, $ = (q, o = document) => o.querySelector(q), A = ui.art.fr;
const PC = {}; for (const k in META) { PC[k] = new Image(); PC[k].src = IMGS[k]; }
const now = () => performance.now() / 1000, R = (a, b) => a + Math.random() * (b - a);
let Z = 2, cv, g, L = [], last = 0;
const css = document.createElement('style'); css.textContent = `#rwf{position:fixed;inset:0;z-index:60;pointer-events:none;image-rendering:pixelated}.pl{position:fixed;z-index:61;font:18px/1 Gal;color:#fff;text-shadow:var(--ol);pointer-events:none}
.box{height:112px}.bin{height:128px;margin:8px 0 0;background:#241829;border:4px solid var(--ink);box-shadow:inset 0 6px 0 #1a1020,inset 0 -4px 0 #4a3552}.rwi.off{opacity:0}
.hero.cf{height:228px;background:#141230}.cf .nbg{position:absolute;inset:0;background:-90px -126px/auto 630px;image-rendering:pixelated;filter:brightness(.42) saturate(.8)}.cf .nv{position:absolute;inset:0;background:linear-gradient(#0c1040b0,#1a1a5060 55%,transparent)}.cf .gl{position:absolute;left:50%;bottom:22px;width:300px;height:190px;translate:-50% 38%;background:radial-gradient(closest-side,#ffb35a70 0 26%,#ff8a3a4a 26% 52%,#ff6a2a2a 52% 78%,#ff5a2018 78% 99%,transparent 100%);mix-blend-mode:screen}.hero.cf h2{z-index:1;bottom:auto;top:12px;left:12px}.cf small{position:absolute;left:13px;top:46px;font:15px/1 Sun;color:#ffe27a;text-shadow:var(--ol)}`; document.head.append(css);
/** 아직 도착하지 않은 몫은 위 칸의 숫자에서 뺀다 */
const pend = { gem: 0, gold: 0, stone: 0, exp: 0 }, live = ui.live.bind(ui); ui.live = () => { const a = s.gem, b = s.gold; s.gem -= Math.round(pend.gem); s.gold -= pend.gold; live(); s.gem = a; s.gold = b; };
const KIND = { gem: ['x/gem', '#pm'], gold: ['x/coin0', '#pg'], stone: ['x/stone', '[data-tab=forge]'], exp: ['i/r_estate_deed', '#lv'] };
const at = (q) => { const r = (typeof q === 'string' ? $(q) : q).getBoundingClientRect(); return { x: (r.left + r.width / 2) / Z, y: (r.top + r.height / 2) / Z, l: r.left / Z, t: r.top / Z, r: r.right / Z, b: r.bottom / Z }; };
const pin = (k) => { const q = KIND[k][1], p = at(q); return k === 'gem' || k === 'gold' ? { ...p, x: p.l + 24 / Z } : p; };
const spr = (n, x, y, sx = 1, sy = sx) => { const f = A[n]; if (sx === 1 && sy === 1) return g.drawImage(ui.at, f[1], f[2], f[3], f[4], Math.round(x - f[3] / 2), Math.round(y - f[4]), f[3], f[4]); const w = Math.round(f[3] * sx), h = Math.round(f[4] * sy); g.drawImage(ui.at, f[1], f[2], f[3], f[4], Math.round(x - w / 2), Math.round(y - h), w, h); };
const strip = (n, x, y, t, loop) => { const [w, h, px, py, c, ms] = META[n]; let i = Math.floor(t * 1000 / ms); if (loop) i %= c; else if (i >= c) return false; g.drawImage(PC[n], i * w, 0, w, h, Math.round(x - px), Math.round(y - py), w, h); return true; };
const add = (f) => { f.t = now(); L.push(f); return f; }, fx = (n, x, y, d = 0) => add({ d: (t) => t < d || strip(n, x, y, t - d) }), wait = (t, f) => add({ d: (q) => { if (q < t) return true; f(); return false; } });
function start(z) { Z = z; if (!cv) { cv = document.createElement('canvas'); cv.id = 'rwf'; document.body.append(cv); requestAnimationFrame(tick); } cv.width = Math.ceil(innerWidth / z); cv.height = Math.ceil(innerHeight / z); cv.style.width = cv.width * z + 'px'; cv.style.height = cv.height * z + 'px'; g = cv.getContext('2d'); g.imageSmoothingEnabled = false; }
function tick() { requestAnimationFrame(tick); const n = now(), dt = Math.min(.05, n - last); last = n; g.clearRect(0, 0, cv.width, cv.height); for (const o of [...L]) if (o.d(n - o.t, dt) === false) L.splice(L.indexOf(o), 1); }
const bump = (q, k = 1.22) => { const e = $(q); e.getAnimations().forEach((a) => a.id === 'rb' && a.cancel()); e.animate([{ scale: k, filter: 'brightness(1.7)' }, { scale: .94, filter: 'brightness(1)', offset: .5 }, { scale: 1 }], { duration: 230, easing: 'ease-out', id: 'rb' }); };
const plus = (k, v) => { const r = $(KIND[k][1]).getBoundingClientRect(), e = document.createElement('b'), up = k === 'stone'; e.className = 'pl'; e.textContent = '+' + F(v); document.body.append(e); const w = e.getBoundingClientRect().width; e.style.left = Math.max(6, Math.min(innerWidth - w - 6, r.left + r.width / 2 - w / 2)) + 'px'; e.style.top = (up ? r.top - 26 : r.bottom + 8) + 'px'; e.animate([{ translate: `0 ${up ? 12 : -12}px`, opacity: 0 }, { translate: '0 0', opacity: 1, offset: .18 }, { translate: '0 0', opacity: 1, offset: .75 }, { translate: `0 ${up ? -8 : 8}px`, opacity: 0 }], { duration: 950 }).onfinish = () => e.remove(); };
/** 튀어나와 땅에 튀고, go 초가 되면 휘어서 제자리로 날아간다 */
function loot({ k, x, y, vx, vy, gy = 1e4, go, dur = .32, v, last: end, tot, G: gr = 520, spin = R(0, 9), quiet }) {
  let p = 0, fx0, fy0, H = []; const [im, q] = KIND[k];
  add({ d(t, dt) {
    if (t < go) { vy += gr * dt; x += vx * dt; y += vy * dt; if (y > gy && vy > 0) { y = gy; vy = vy > 60 ? -vy * .45 : 0; vx *= .5; } if (x < 5 || x > cv.width - 5) { vx *= -.6; x = Math.max(5, Math.min(cv.width - 5, x)); } }
    else { if (!p) { p = 1; fx0 = x; fy0 = y; } const e = Math.min(1, (t - go) / dur), u = e * e * (1.6 - .6 * e), to = pin(k), cx = (fx0 + to.x) / 2 + (fx0 < to.x ? -1 : 1) * 26, cy = Math.max(fy0, to.y) + 6; H.unshift([x, y]); H.length = Math.min(H.length, 4); x = (1 - u) ** 2 * fx0 + 2 * u * (1 - u) * cx + u * u * to.x; y = (1 - u) ** 2 * fy0 + 2 * u * (1 - u) * cy + u * u * (to.y + 4);
      H.forEach(([a, b], i) => { g.globalAlpha = .5 - i * .11; spr(i < 2 ? 'x/star' : 'x/spark', a, b - 1); }); g.globalAlpha = 1;
      if (e >= 1) { pend[k] = Math.max(0, pend[k] - v); if (end) { pend[k] = 0; plus(k, tot); } if (!quiet) fx('hit', to.x, to.y); bump(q); ui.live(); return false; } }
    if (gy < 9e3 && !p && vy >= 0) { g.fillStyle = '#2b1d2f66'; g.fillRect(Math.round(x) - 4, gy - 1, 8, 2); }
    spr(k === 'gold' ? 'x/coin' + [0, 1, 2, 3][Math.floor(t * 14 + spin) % 4] : im, x, y);
  } });
}
const slide = () => { const q = $('#quest .q'), r = $('#quest .rw'); for (const [e, d] of [[q, 0], [r, 50]]) e.animate([{ translate: '60px 0', opacity: 0 }, { translate: '-6px 0', opacity: 1, offset: .7 }, { translate: '0 0', opacity: 1 }], { duration: 260, delay: d, fill: 'backwards', easing: 'ease-out' }); };
// ── 임무 보상 ──
let ok = 1; const prog = st.qProg.bind(st); st.qProg = () => { const q = prog(); return ok ? { ...q, v: q.n, ok: true } : { ...q, v: 0, ok: false }; }; const act = ui.act.bind(ui);
function claim() {
  start(2); const q = st.qProg(), k = q.r.gem ? 'gem' : 'stone', n = q.r[k], o = at('#quest .rw'), row = $('#quest'); pend[k] = n;
  const next = () => { ok = 0; ui.quest(); }; st.qNext(); ui.live();
  if (V === 'a') { next(); slide(); row.animate([{ filter: 'brightness(1.9)' }, { filter: 'none' }], { duration: 260 }); fx('hit', o.x, o.y); const N = 8; for (let i = 0; i < N; i++) loot({ k, x: o.x, y: o.y, vx: R(-95, 25), vy: R(-250, -140), go: .3 + i * .055, dur: .3, v: n / N, last: i === N - 1, tot: n }); }
  if (V === 'b') { next(); slide(); fx('hit', o.x, o.y); const f = at('#field'), N = 9; for (let i = 0; i < N; i++) loot({ k, x: o.x, y: o.y, vx: -10 - i * 24, vy: R(-660, -610), G: 1300, gy: f.b - 88 + i * 7 % 24, go: 1.15 + i * .045, dur: .34, v: n / N, last: i === N - 1, tot: n }); }
  if (V === 'c') {
    const e = document.createElement('div'); e.innerHTML = '<img class="px" alt="" src="./ui/deed_seal.png" width="56" height="56">'; const r = row.getBoundingClientRect(); e.style.cssText = `position:fixed;z-index:59;left:${r.left + r.width / 2 - 28}px;top:${r.top + r.height / 2 - 28}px;rotate:-12deg`; document.body.append(e); e.animate([{ scale: 3.2, opacity: 0 }, { scale: .86, opacity: 1, offset: .75 }, { scale: 1 }], { duration: 170, easing: 'ease-in' });
    wait(.13, () => { row.animate([{ translate: '0 7px', filter: 'brightness(1.8)' }, { translate: '0 -3px' }, { translate: '0 0', filter: 'none' }], { duration: 190 }); });
    wait(.34, () => { const fl = { duration: 120, easing: 'ease-in' }; e.animate([{ transform: 'none' }, { transform: 'scaleY(0)' }], fl).onfinish = () => e.remove(); row.animate([{ transform: 'none' }, { transform: 'scaleY(0)' }], fl).onfinish = () => { next(); row.animate([{ transform: 'scaleY(0)' }, { transform: 'scaleY(1.12)', offset: .7 }, { transform: 'none' }], { duration: 200, easing: 'ease-out' }); };
      let x = o.x, y = o.y; const X = x, Y = y; fx('hit', X, Y); add({ d(t) { const to = pin(k), p = Math.min(1, t / .62), h = 95 * 4 * p * (1 - p); x = X + (to.x - X) * p; y = Y + (to.y + 9 - Y) * p * p - h * (1 - p * .6); const c = Math.cos(t * 15), k2 = 3 - p * 1.2; for (let i = 1; i < 5; i++) { const pp = Math.max(0, p - i * .035); g.globalAlpha = .6 - i * .12; spr('x/star', X + (to.x - X) * pp, Y + (to.y + 9 - Y) * pp * pp - 95 * 4 * pp * (1 - pp) * (1 - pp * .6) - 8); } g.globalAlpha = 1; spr(KIND[k][0], x, y, Math.max(.35, Math.abs(c)) * k2, k2);
        if (p >= 1) { fx('done', to.x, to.y); bump('#pm', 1.45); let c0 = n, a = now(); add({ d() { const u = Math.min(1, (now() - a) / .3); pend[k] = c0 * (1 - u); ui.live(); if (u >= 1) { pend[k] = 0; ui.live(); return false; } }, t: 0 }); plus(k, n); return false; } } }); });
  }
}
// ── 모닥불 보상 ──
let box = null; const KS = ['gold', 'stone', 'exp'];
const roll = (e, v, d = .4) => { const b = $('span', e), t0 = now(); add({ d() { const u = Math.min(1, (now() - t0) / d); b.textContent = F(Math.round(v * (1 - (1 - u) ** 2))); if (u >= 1) return false; } }); };
const show = (e, v, d) => { e.classList.remove('off'); e.animate([{ scale: .3, translate: '0 16px' }, { scale: 1.16, translate: '0 -5px', offset: .55 }, { scale: 1, translate: '0 0' }], { duration: 260, easing: 'ease-out' }); roll(e, v, d); };
const shake = (y = 7) => $('#modal .sh,#modal .nf')?.animate([{ translate: `0 ${y}px` }, { translate: `0 ${-y / 2}px` }, { translate: '0 0' }], { duration: 170 });
ui.reward = (t, sub, a, btn) => {
  start(V === 'c' ? 2 : 3); const slots = `<div class="rw3">${a.map(([i, v]) => `<div class="rwi slot off" style="color:#ffe9b0">${ui.img(i, 3)}<span>${F(v)}</span></div>`).join('')}</div><div class="two"><button class="btn" data-a="close">${btn}</button><button class="btn honey"><span>${ui.adm()}2배 받기</span></button></div>`; a.forEach(([, v], i) => pend[KS[i]] = v); box = { a, on: 1 }; const bg = $('#modal');
  if (V !== 'c') ui.modal(`<h2>${t}</h2><p style="text-align:center;color:var(--sub)">${sub}</p><div class="${V === 'a' ? 'box' : 'bin'}"></div>${slots}`, 1, 0);
  else { ui.modal(`<div class="hero cf"><div class="nbg" style="background-image:var(--bg)"></div><div class="nv"></div><i class="gl"></i><h2>${t}</h2><small>${sub}</small></div>${slots}`, 1, 0); }
  const E = [...document.querySelectorAll('.rwi')]; ui.live();
  if (V === 'a') {
    const o = at('.box'), X = o.x, Y = o.b - 3, C = box.C = { open: 0, land: 0 }; box.src = [X, Y - 14];
    add({ d(t) { if (!box) return false; const f = .26; let y = Y, sx = 1, sy = 1, x = X; if (t < f) { y = Y - (Y + 10) * (1 - (t / f) ** 2); sy = 1.2; sx = .9; } else { if (!C.land) { C.land = 1; shake(9); } const q = t - f; if (q < .16) { sy = .7 + q * 1.9; sx = 1.25 - q * 1.5; } else if (t > .55 && t < .95) { x += Math.round(Math.sin(t * 70)) * 1; y -= Math.abs(Math.sin((t - .55) * 15.7)) * 5; } }
      if (t >= 1 && !C.open) { C.open = 1; shake(5); fx('rays', X, Y - 16); for (let i = 0; i < 16; i++) { const c = { x: X + R(-6, 6), y: Y - 20, vx: R(-85, 85), vy: R(-230, -120), s: R(0, 9), g: Y + R(0, 4) }; (box.C.coins ||= []).push(c); } a.forEach(([, v], i) => wait(.12 + i * .16, () => show(E[i], v))); }
      if (C.open) { const q = t - 1; sy = q < .12 ? 1.3 - q * 2.5 : 1; sx = q < .12 ? .8 + q * 1.6 : 1; } spr(C.open ? 'm/chest_open' : 'm/chest', x, y, sx, sy); } });
    add({ d(t, dt) { if (!box) return false; for (const c of C.coins || []) { if (!c.z) { c.vy += 520 * dt; c.x += c.vx * dt; c.y += c.vy * dt; if (c.x < o.l + 5 || c.x > o.r - 5) { c.vx *= -.5; c.x = Math.max(o.l + 5, Math.min(o.r - 5, c.x)); } if (c.y > c.g) { c.y = c.g; if (c.vy < 70) c.z = 1; c.vy *= -.42; c.vx *= .55; } } spr(c.z ? 'x/coin0' : 'x/coin' + Math.floor(t * 14 + c.s) % 4, c.x, c.y); } } });
  }
  if (V === 'b') {
    const o = at('.bin'), n0 = Math.floor((o.r - o.l - 12) / 4), H = Array(n0).fill(0), P = box.P = []; for (let i = 0; i < 170; i++) { let c = Math.floor((Math.random() + Math.random()) / 2 * n0); for (;;) { const m = [c - 1, c + 1].filter((q) => q >= 0 && q < n0).sort((a, b) => H[a] - H[b])[0]; if (H[m] < H[c] - 2.5) c = m; else break; } P.push({ x: o.l + 8 + c * 4 + i % 2, y: o.b - 3 - H[c], t: .1 + i * .0075, k: i % 9 === 4 ? 'stone' : i % 23 === 11 ? 'exp' : 'gold', s: R(0, 9), f: R(-3, 3) }); H[c] += 2.6; }
    a.forEach(([, v], i) => wait(.65 + i * .1, () => show(E[i], v, 1.1)));
    let n = 0; add({ d(t) { if (!box) return false; for (const p of P) { const q = t - p.t; if (q < 0) continue; const h = p.y + 10, f = Math.sqrt(2 * h / 900); if (q < f) spr(p.k === 'gold' ? 'x/coin' + Math.floor(t * 16 + p.s) % 4 : KIND[p.k][0], p.x + p.f * (1 - q / f) * 4, 450 * q * q - 10); else { const u = q - f, b = u < .16 ? 5 * Math.sin(u / .16 * Math.PI) : 0; if (!p.l) { p.l = 1; if (++n % 40 === 0) shake(3); } spr(KIND[p.k][0], p.x, p.y - b); } } if (t > 1.9) { box.gl ??= 0; if (t - box.gl > .5) { box.gl = t; const p = P[Math.floor(R(110, 169))]; fx('hit', p.x, p.y - 4); } } } });
  }
  if (V === 'c') {
    const o = at('.cf'), ids = ['arthur', 'ragnar', 'isolde', 'elias'], ch = ui.art.chars, by = o.b - 18, cx = Math.round(o.x), M = [[cx + 60, by - 15, -1], [cx - 33, by - 7, 1], [cx + 33, by - 8, -1], [cx - 59, by + 3, 1]], fire = [cx, by + 4], chx = cx + 60, chy = by + 12, hop = [9, 9, 9, 9]; box.src = [chx, chy - 14]; box.hop = hop; let open = 0;
    add({ d(t, dt) { if (!box) return false; const o = at('.cf'); g.save(); g.beginPath(); g.rect(o.l, o.t, o.r - o.l, o.b - o.t - 1.3); g.clip(); $('.gl').style.scale = [1, 1.04, .98][Math.floor(t * 9) % 3];
      M.forEach(([x, y, d], i) => { hop[i] += dt; const h = hop[i] < .3 ? Math.sin(hop[i] / .3 * Math.PI) * 9 : 0, c = ch[ids[i]]; g.fillStyle = '#0a0a1890'; g.fillRect(Math.round(x) - 8, Math.round(y) - 1, 16, 2); g.fillRect(Math.round(x) - 6, Math.round(y) + 1, 12, 1); g.save(); g.translate(Math.round(x), Math.round(y - h)); g.scale(d, 1); ui.drawMerc(g, ids[i], c.idle[Math.floor(t * 6 + i * 3) % c.idle.length], 0, 0, 1); g.restore(); });
      strip('fire', fire[0], fire[1], t, 1); if (t > .45 && !open) { open = 1; fx('rays', chx, chy - 16); } const q = t - .45; spr(open ? 'm/chest_open' : 'm/chest', chx + (t > .15 && t < .45 ? Math.round(Math.sin(t * 70)) : 0), chy, open && q < .12 ? .8 + q * 1.6 : 1, open && q < .12 ? 1.3 - q * 2.5 : 1); g.restore(); } });
    a.forEach(([i, v], k) => wait(.55 + k * .24, () => { const e = E[k], to = at(e), x0 = chx, y0 = chy - 20; hop[k] = 0; add({ d(t) { const u = Math.min(1, t / .34); spr(i, x0 + (to.x - x0) * u, y0 + (to.y - y0) * u - 34 * 4 * u * (1 - u), 2.5 - u); if (u >= 1) { show(e, v); fx('hit', to.x, to.y - 3); shake(3); return false; } } }); }));
  }
};
let take = function () {
  const { a } = box, S = box.src, E = [...document.querySelectorAll('.rwi')].map((e) => at(e)), P = box.P; const b = box; const done = () => { box = null; $('#modal').innerHTML = ''; };
  const fly = (n, from, base) => a.forEach(([, v], i) => { const N = n[i], k = KS[i]; for (let j = 0; j < N; j++) { const f = from(i); loot({ k, x: f[0] + R(-7, 7), y: f[1], vx: R(-32, 32) * Z, vy: R(-84, -37) * 6 / Z * (Z / 2), go: base + i * .1 + j * .038, dur: .34, v: v / N, last: j === N - 1, tot: v, quiet: j % 2 && j !== N - 1 }); } });
  if (V === 'a') { for (const c of b.C.coins) loot({ k: 'gold', x: c.x, y: c.y, vx: R(-40, 40), vy: R(-190, -90), go: .28 + R(0, .3), dur: .34, v: a[0][1] / 24, quiet: 1 }); done(); fly([8, 5, 3], (i) => i ? [E[i].x, E[i].y] : S, .34); }
  if (V === 'b') { done(); const L2 = P.map((p) => p).sort((x, y) => x.y - y.y), T = { gold: 0, stone: 0, exp: 0 }; L2.forEach((p) => T[p.k]++); const c = { gold: 0, stone: 0, exp: 0 }; L2.forEach((p, i) => { c[p.k]++; loot({ k: p.k, x: p.x, y: p.y, vx: (i % 2 ? 1 : -1) * R(4, 20), vy: R(-60, -20), G: 0, go: .04 + i * .0055, dur: .4, v: a[KS.indexOf(p.k)][1] / T[p.k], last: c[p.k] === T[p.k], tot: a[KS.indexOf(p.k)][1], quiet: c[p.k] % 9 && c[p.k] !== T[p.k] }); }); }
  if (V === 'c') { b.hop.fill(0); b.hop.forEach((_, i) => b.hop[i] = -i * .05); fx('rays', S[0], S[1]); shake(4); wait(.26, () => { done(); }); wait(.02, () => fly([12, 5, 3], (i) => i ? [E[i].x, E[i].y] : S, .34)); }
};
ui.act = (x, ...r) => x === 'quest' && ok ? claim() : x === 'close' && box?.on ? (box.on = 0, take()) : act(x, ...r); ui.quest(); ui.live();
