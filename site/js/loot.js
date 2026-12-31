// 보상이 튀어올라 제자리(위 칸, 대장간 탭, 레벨 칸)로 차례로 날아가 꽂힌다. 받은 양은 이미 저장돼 있고, 도착할 때까지 보이는 숫자에서만 빼 둔다(ui.pend)
import { fmt as F } from './data.js';
import { audio } from './audio.js';
let Z = 2, box; // Z: 1도트의 크기(css px). box: 모닥불 보상의 상자
const KIND = { gem: ['x/gem', '#pm'], gold: ['x/coin0', '#pg'], stone: ['x/stone', '[data-tab=forge]'], exp: ['i/r_estate_deed', '#lv'] };
const HIT = { w: 32, n: 10, ms: 60 }, hit = new Image(), R = (a, b) => a + Math.random() * (b - a), $ = (q) => document.querySelector(q); hit.src = './ui/coinhit.png';
const rays = new Image(); rays.src = './ui/rays.png';
let cv, g, L = [], ui, pins, last = 0;
const pin = (k) => pins[k] ||= (() => { const r = $(KIND[k][1]).getBoundingClientRect(); return { x: (k === 'gem' || k === 'gold' ? r.left + 24 : r.left + r.width / 2) / Z, y: (r.top + r.height / 2) / Z }; })();
const spark = (x, y) => L.push({ hit: 1, x, y, t: 0 });
function fit() { cv.width = Math.ceil(innerWidth / Z); cv.height = Math.ceil(innerHeight / Z); cv.style.width = cv.width * Z + 'px'; cv.style.height = cv.height * Z + 'px'; g = cv.getContext('2d'); }
function spr(n, x, y, a = 1, b = a) { const f = ui.art.fr[n], w = Math.round(f[3] * a), h = Math.round(f[4] * b); g.drawImage(ui.at, f[1], f[2], f[3], f[4], Math.round(x - w / 2), Math.round(y - h), w, h); }
function land(o) {
  const p = pin(o.k), e = $(KIND[o.k][1]); ui.pend[o.k] = o.end && !L.some((q) => q !== o && q.k === o.k) ? 0 : ui.pend[o.k] - o.v; spark(p.x, p.y); ui.live();
  e.animate([{ scale: 1.22, filter: 'brightness(1.7)' }, { scale: .94, filter: 'brightness(1)', offset: .5 }, { scale: 1 }], { duration: 230, easing: 'ease-out' });
  if (!o.end) return; const r = e.getBoundingClientRect(), b = document.createElement('b'), up = o.k === 'stone' ? 1 : -1; b.className = 'ltn'; b.textContent = '+' + F(o.end); document.body.append(b); const w = b.offsetWidth;
  b.style.left = Math.max(6, Math.min(innerWidth - w - 6, r.left + (r.width - w) / 2)) + 'px'; b.style.top = (up > 0 ? r.top - 26 : r.bottom + 8) + 'px';
  b.animate([{ translate: `0 ${up * 12}px`, opacity: 0 }, { translate: '0 0', opacity: 1, offset: .18 }, { translate: '0 0', opacity: 1, offset: .75 }, { translate: `0 ${-up * 8}px`, opacity: 0 }], { duration: 950 }).onfinish = () => b.remove();
}
function tick(now) {
  const dt = Math.min(.05, (now - last) / 1000); last = now; pins = {}; g.clearRect(0, 0, cv.width, cv.height);
  for (const o of [...L]) {
    o.t += dt; let out = 0;
    if (o.d) out = o.d(o.t, dt) === false;
    else if (o.hit) { const i = Math.floor(o.t * 1000 / HIT.ms); if (i >= HIT.n) out = 1; else if (hit.complete) g.drawImage(hit, i * HIT.w, 0, HIT.w, HIT.w, Math.round(o.x) - HIT.w / 2, Math.round(o.y) - HIT.w / 2, HIT.w, HIT.w); }
    else {
      if (o.t < o.go) { o.vy += 520 * dt; o.x += o.vx * dt; o.y += o.vy * dt; if (o.x < 5 || o.x > cv.width - 5) { o.vx *= -.6; o.x = Math.max(5, Math.min(cv.width - 5, o.x)); } }
      else {
        const p = pin(o.k), e = Math.min(1, (o.t - o.go) / .3), u = e * e * (1.6 - .6 * e), v = 1 - u; o.a ||= [o.x, o.y, []]; const [x, y, H] = o.a; H.unshift([o.x, o.y]); H.length = Math.min(4, H.length);
        o.x = v * v * x + 2 * u * v * ((x + p.x) / 2 + (x < p.x ? -26 : 26)) + u * u * p.x; o.y = v * v * y + 2 * u * v * (Math.max(y, p.y) + 6) + u * u * (p.y + 4);
        H.forEach(([a, b], i) => { g.globalAlpha = .5 - i * .11; spr(i < 2 ? 'x/star' : 'x/spark', a, b - 1); }); g.globalAlpha = 1; if (e >= 1) { land(o); out = 1; }
      }
      if (!out) spr(o.k === 'gold' ? 'x/coin' + Math.floor(o.t * 14 + o.s) % 4 : KIND[o.k][0], o.x, o.y);
    }
    if (out) L.splice(L.indexOf(o), 1);
  }
  if (L.length) requestAnimationFrame(tick); else { cv.remove(); cv = null; }
}
function run() { if (cv) return; cv = document.createElement('canvas'); cv.id = 'loot'; document.body.append(cv); fit(); last = performance.now(); requestAnimationFrame(tick); }
function size(z) { if (Z === z) return; const k = Z / z; for (const o of L) if (!o.d) { o.x *= k; o.y *= k; o.a = null; } Z = z; if (cv) fit(); }
/** got: { gem: 120, stone: 5 } 꼴. from: 튀어나올 자리(요소). z: 1도트의 크기 */
export function loot(u, got, from, z = 2) {
  ui = u; size(z); const r = from.getBoundingClientRect(), x = (r.left + r.width / 2) / Z, y = (r.top + r.height / 2) / Z; let d = 0;
  for (const k in got) {
    const v = got[k], n = Math.min(8, v); if (!(v > 0)) continue; ui.pend[k] += v;
    for (let i = 0; i < n; i++) L.push({ k, x, y, t: 0, s: R(0, 9), vx: (z > 2 ? R(-64, 64) : R(-95, 25) * (x < innerWidth / Z / 2 ? -1 : 1)), vy: R(-250, -140) * 2 / z, go: .3 + d + i * .055, v: v / n, end: i === n - 1 && v }); d += .12;
  }
  if (!L.length) return; spark(x, y); ui.live(); run();
}
const roll = (e, v, t0 = performance.now()) => { const f = (t) => { const k = Math.min(1, (t - t0) / 350); e.textContent = F(Math.round(v * k)); if (k < 1) requestAnimationFrame(f); }; f(t0); };
/** 모닥불 보상: 상자가 쿵 떨어져 들썩이다 열리고, 보상이 튀어나와 E 의 칸에 앉는다. a: [[그림, 양], …] */
export function chest(u, a, hole, E) {
  ui = u; size(4); const C = [], me = box = { d }; let land = 0, open = 0;
  const at = () => { const r = hole.getBoundingClientRect(); return [Math.round((r.left + r.width / 2) / Z), Math.round(r.bottom / Z - 6)]; }, shake = (y) => hole.parentNode.animate([{ translate: `0 ${y}px` }, { translate: `0 ${-y / 2}px` }, { translate: '0 0' }], { duration: 180 });
  function d(t, dt) {
    if (box !== me || !hole.isConnected) return false; let [x, y] = at(), sx = 1, sy = 1; const X = x, Y = y, q = t - .12, op = t - .95; if (q < 0) return;
    if (q < .24) { y -= 130 * (1 - (q / .24) ** 2); sy = 1.15; } else { if (!land) { land = 1; shake(8); audio.wallHit(true); } if (q < .38) { sy = .72 + (q - .24) * 2; sx = 1.22 - (q - .24) * 1.6; } else if (op > -.3 && op < 0) x += Math.round(Math.sin(t * 70)); }
    if (op >= 0 && !open) {
      open = 1; shake(4); audio.sell(); for (let i = 0; i < 22; i++) C.push({ x: X + R(-6, 6), y: Y - 20, vx: R(-75, 75), vy: R(-130, -60), s: R(0, 9), k: i % 5 === 4 });
      a.forEach(([n, v], i) => L.push({ t: -.12 - i * .2, d(q) { if (box !== me) return false; if (q < 0) return; const u = Math.min(1, q / .3), r = E[i].getBoundingClientRect(), tx = (r.left + r.width / 2) / Z, ty = (r.top + 34) / Z; spr(n, X + (tx - X) * u, Y - 22 + (ty - Y + 22) * u - 48 * u * (1 - u), 1.7 - u * .7); if (u < 1) return; E[i].classList.remove('off'); E[i].animate([{ scale: .3 }, { scale: 1.16, offset: .55 }, { scale: 1 }], { duration: 260, easing: 'ease-out' }); roll(E[i].querySelector('span'), v); spark(tx, ty - 5); audio.coin(); return false; } }));
    }
    if (open && op < .12) { sy = 1.3 - op * 2.5; sx = .8 + op * 1.6; } spr(open ? 'm/chest_open' : 'm/chest', x, y, sx, sy);
    const i = Math.floor(op * 1000 / 70); if (open && i < 18 && rays.complete) g.drawImage(rays, i * 72, 0, 72, 80, X - 36, Y - 74, 72, 80);
    for (const c of C) { c.vy += 420 * dt; c.x += c.vx * dt; c.y += c.vy * dt; if (c.y < cv.height + 9) spr(c.k ? 'x/stone' : 'x/coin' + Math.floor(t * 14 + c.s) % 4, c.x, c.y); }
  }
  L.push({ t: 0, d }); run();
}
