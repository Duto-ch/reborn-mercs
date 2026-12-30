// 피버 시안 셋. 게임이 뜬 뒤 끼워 넣는다: window.FV = 'a' | 'b' | 'c'
// a 붉은 무대: 배경이 주황 두 색으로 눌리고 용병과 적만 제 색. b 질주: 땅과 하늘에 빛줄기가 흐르고 용병이 잔상을 끈다. c 황금 들판: 금빛 물결이 땅을 덮고 때릴 때마다 금화가 튄다
import { hexc } from './js/gl.js';
const { view: V, ui, B } = window.G, K = window.FV, R = Math.random, PI = Math.PI, $ = (q) => document.querySelector(q), W = 0xffffffff;
const cl = (v) => Math.max(0, Math.min(1, v)), eo = (k) => 1 - (1 - k) ** 3;
const css = document.createElement('style'); css.textContent = {
  a: `.fvb:before{background:repeating-linear-gradient(105deg,#ff3a2a 0 22px,#ff5a32 22px 44px)!important;background-size:92px 100%!important}`,
  b: `.fvb{animation-duration:1.1s!important}.fvb:before{background:linear-gradient(90deg,#ff7a1f,#ffd23a 50%,#ff7a1f)!important;inset:26px -12%!important}.fvw{animation:zip 1.1s forwards!important}.fvw i,.fvw .f{animation:none!important}@keyframes zip{0%{translate:-460px 0}22%{translate:0 0}26%{scale:1.12}34%,74%{scale:1;translate:0 0}100%{translate:520px 0}}`,
  c: `.fvb:before{display:none}.fvw{transform:none!important}.fvw i{animation:hop .5s calc(var(--i)*.06s) backwards cubic-bezier(.2,1.6,.4,1)!important}.fvw .m{color:#a8520c!important;-webkit-text-stroke-color:#a8520c!important}@keyframes hop{0%{translate:0 90px;scale:1 .2;opacity:0}60%{translate:0 -18px;scale:.95 1.12;opacity:1}}`,
}[K] || ''; document.head.append(css);
// 막대: 피버 동안 굵어지고 끝이 빛난다 (셋 모두)
css.textContent += `.fv #fev{height:8px!important;bottom:91px!important}.fv #fev i{background:linear-gradient(#fff6d0 0 2px,#ffc23a 2px 5px,#ff8a1f 5px)!important}.fv #fev i{box-shadow:0 0 0 0 #fff}`;
let t0 = 0, on = 0, wx = 0; const fever = ui.fever.bind(ui); ui.fever = (f) => { fever(f); if (f) { t0 = V.t; V.ca = .02; V.shake(4); const h = B.h.filter((q) => !q.dead); wx = h.reduce((s, q) => s + q.x, 0) / h.length; } };
const old = V.feverDraw, dots = (r, y0, y1, c, s, o) => { for (let y = y0; y < y1; y += s) { const k = (y - y0) / (y1 - y0), q = Math.round(k * s * .8 * r.S) / r.S; if (q > .4) for (let x = -(o % s) + ((y - y0) / s % 2) * s / 2 - s; x < V.vw + s; x += s) r.rect(r.A, x, y, q, q, c, 3); } };
V.feverDraw = K === 'now' ? old : function (b, dt) {
  const r = this.r, k = this.fk, t = this.t, vw = this.vw, vh = this.vh, hy = this.hy, u = t - t0, bio = this.bio; bio.am0 ||= bio.amb; bio.tn0 ||= bio.tint; bio.amb = bio.am0; bio.tint = bio.tn0; if (k < .02) return; if (K !== 'b') { const w = K === 'a' ? [1.04, .97, .95] : [1.08, 1, .86]; bio.amb = bio.am0.map((v, i) => v + (w[i] - v) * k); if (Array.isArray(bio.tint)) bio.tint = bio.tn0.map((v, i) => v + ([1, 1, 1][i] - v) * k); } const L = b.h.filter((h) => !h.dead), Z = (h) => h.ball ? h.ball.z : 0;
  if (K === 'a') {
    r.rect(r.A, -10, -10, vw + 20, hy + 10, hexc('#a81c30', .88 * k)); r.rect(r.A, -10, hy, vw + 20, vh, hexc('#ff9030', .86 * k)); r.rect(r.A, -10, hy - 1, vw + 20, 2, hexc('#ffe27a', .9 * k));
    dots(r, hy - 64, hy, hexc('#ff7a3a', .55 * k), 7, t * 26); for (let i = 0; i < 6; i++) { const w = vw / 4, x = ((i * w * 1.1 - t * 60) % (w * 6.6) + w * 6.6) % (w * 6.6) - w; r.poly(r.A, [x + 40, hy, x + 40 + w * .4, hy, x - 40, vh, x - 40 + w * .4, vh], hexc('#ffd23a', .28 * k), 0); }
    for (const h of L) if (R() < dt * 9) this.part({ x: h.x + (R() - .5) * 18, y: this.sy(h), z: R() * 8 + Z(h), vz: 40 + R() * 40, c: hexc(R() < .5 ? '#fff3c8' : '#ffd23a'), s: 2, life: .6 });
  } else if (K === 'b') {
    r.rect(r.A, -10, -10, vw + 20, vh + 20, hexc('#2a1440', .45 * k));
    for (let i = 0; i < 26; i++) { const g = i % 3, sp = 260 + (i * 73 % 200), y = i < 10 ? 34 + (i * 37 % Math.max(20, hy - 40)) : hy + 6 + ((i * 53) % Math.max(20, vh - hy - 60)), l = 26 + (i * 31 % 50), x = vw + 60 - ((t * sp + i * 97) % (vw + 170)); r.rect(r.A, x, Math.round(y), l, g ? 1 : 2, hexc(['#ffd23a', '#ff8a3a', '#fff3c8'][g], (.35 + .2 * g / 2) * k), 3); }
    for (const h of L) { const T = h.fvt ||= []; T.push([h.x, this.sy(h) - Z(h), t]); while (T.length && t - T[0][2] > .22) T.shift(); const fr = h.fr; const y = this.sy(h) - Z(h); if (fr != null && !h.ball) for (const [j, c, a] of [[3, '#ff3a5a', .3], [2, '#ff8a2a', .42], [1, '#ffe27a', .55]]) r.spr(r.A, `c/${h.id}/${fr}`, h.x - j * (4 + Math.sin(t * 14 + h.y) * 1.2), y, hexc(c, a * k), { mode: 2, flip: true }); r.rect(r.A, h.x - 30, y - 3, 22, 1, hexc('#ffe27a', .7 * k), 3); r.rect(r.A, h.x - 38, y - 9, 26, 1, hexc('#ff8a3a', .6 * k), 3); }
  } else {
    const q = cl(u / .7), rad = eo(q) * vw * 1.25; r.rect(r.A, -10, -10, vw + 20, hy + 10, hexc('#5a2a10', .5 * k)); const x0 = Math.max(-10, wx - rad), x1 = Math.min(vw + 10, wx + rad); r.rect(r.A, x0, hy, x1 - x0, vh, hexc('#ffb52a', .74 * k)); r.rect(r.A, x0, hy - 1, x1 - x0, 2, hexc('#fff3c8', .9 * k), 3);
    for (let i = 0; i < 5; i++) { const y = hy + 10 + i * i * 6 + i * 8, o = Math.sin(t * 2.4 + i * 1.3) * 14; for (let j = 0; j < 7; j++) { const x = ((j * 52 + i * 23 - t * 24 + o) % (vw + 80) + vw + 80) % (vw + 80) - 40; if (Math.abs(x - wx) < rad) r.rect(r.A, x, y, 14 + i * 4, 1, hexc('#fff6d0', (.5 + .3 * Math.sin(t * 5 + j + i)) * k), 3); } }
    if (q < 1) for (const s of [-1, 1]) { const x = wx + s * rad; r.glow(x, hy + 40, 60, hexc('#fff0b0', .8 * (1 - q)), r.A); for (let i = 0; i < 3; i++) this.part({ x, y: hy + R() * (vh - hy - 50), vz: 60 + R() * 60, g: 200, c: hexc('#ffe27a'), s: 2, life: .5 }); }
    for (const h of L) { const y = this.sy(h) - Z(h); r.glow(h.x, y - 9, 24, hexc('#ffd23a', .42 * k), r.A); } if (R() < dt * 26 * k) this.part({ x: R() * vw, y: hy + R() * 80, vz: 30 + R() * 34, c: hexc(R() < .4 ? '#fff6d0' : '#ffd23a'), s: R() < .4 ? 2 : 1, life: 1.2 });
  }
};
// c: 때릴 때마다 금화가 튄다
if (K === 'c') { let ht = 0; const num = V.num; if (num) V.num = function (...a) { const r = num.apply(this, a); if (B.fevT > 0 && V.t - ht > .07) { ht = V.t; const m = B.near && B.m.find((q) => q.hp > 0); if (m) for (let i = 0; i < 2; i++) V.part({ x: m.x, y: V.sy(m), z: 14, vx: (R() - .5) * 90, vz: 90 + R() * 60, g: 320, c: hexc(R() < .5 ? '#ffd23a' : '#fff0b0'), s: 2, life: .7, floor: 1 }); } return r; }; }
