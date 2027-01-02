// 전투를 그린다 — 배경 시차, 용병·몬스터 움직임, 입자, 동전, 피해 숫자, 화면 연출
import * as BS from './boss.js';
import * as FN from './finisher.js';
import * as GO from './stage.js';
import * as D from './data.js';
import { Renderer, lens, rgba, hexc } from './gl.js';
import { LANE, SWING } from './battle.js';
import { lay, field } from './scene.js';
const FALL = { leaf: 'leaves', snow: 'snowfall' }; // 날리는 것: 128칸 타일 96장짜리 그림(site/bg)
const FLOW = { sky: { im: 'sky_water', n: 24, y: 40, h: 112, fps: 14 } }; // 흐르는 물: 하늘 그림의 폭포 자리에 겹치는 n장짜리 띠(tools/water.py)
export const HIT = 1.8; // 총공격(ult.js)의 대폭발까지 걸리는 시간
const R = Math.random, PI = Math.PI, cl = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t;
const hash = (n) => { const s = Math.sin(n * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };
const W = 0xffffffff, INK = hexc('#2b1d2f'), HOT = ['', '#ffe27a', '#ffb03a', '#ff5a3a'];
const NIGHT = ['#ffd23a', '#ff6aa8', '#7fd4ff', '#ffffff', '#b98aff'];  // 피버의 불꽃과 바닥 색
// 원경에서 빛나는 자리 [원경 x, 지평선 위 높이, 크기, 색, 깜빡임]
const SPOTS = { grass: [], desert: [], autumn: [], snow: [], volcano: [], grave: [], sky: [] };
/** 걷는 그림이 가만히 서 있어도 어울리는 보스 */
const CALM = new Set(['b_abyss', 'b_slime', 'b_lich', 'b_treant', 'b_scorpion']);
/** 피해 숫자가 떠난 자리에서 간 거리 [오른쪽, 위]: 맞은 쪽으로 튕겨 날아가 땅에 한 번 튄다 */
const FT = .46, FB = .24, fly = (n, t) => { const u = cl((t - FT) / FB, 0, 1); return [n.dx * Math.min(t, FT + FB), t < FT ? 4 * n.up * (t / FT) * (1 - t / FT) - t / FT * 7 : 1.2 * n.up * u * (1 - u) - 7]; };
export class View {
  constructor(cv, art, atlas, walk, fx, fx2) { this.stopT = -9; this.rt = 0; this.bk = -9;
    this.art = art; this.r = new Renderer(cv, art); this.r.setTexture(0, atlas); this.r.setTexture(2, walk); this.r.setTexture(4, fx); if (fx2) this.r.setTexture(6, fx2); this.t = 0; this.p = []; this.fxs = []; this.coins = []; this.nums = []; this.cam = { x: 0, y: 0, z: 1, px: .5, py: .6 }; this.sh = 0; this.fl = 0; this.flc = [1, 1, 1]; this.ca = 0; this.dim = 0; this.dimT = 0; this.ts = 1; this.slowT = 0; this.zoom = 1; this.zoomT = 1; this.trans = 0; this.bios = {}; this.bio = null; this.hud = { x: 20, y: 14 }; this.bumps = {}; this.rings = []; this.lights = []; this.cl = 0; this.cs = 0; this.fk = 0; this.walls = []; this.kx = this.ky = 0; this.links = []; this.orbs = []; this.pc = []; this.rk = []; this.cf = [130, 120]; this.cc = D.ATTR.red; this.amb = Array.from({ length: 26 }, () => ({ x: R() * 260, y: R() * 240, z: .4 + R() * 1.1, ph: R() * 9, c: Math.floor(R() * 3), v: .6 + R() * .8 }));
    const c = document.createElement('canvas'); c.width = atlas.width; c.height = atlas.height; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(atlas, 0, 0); this.shards = {};
    for (const k in art.mons) { const f = art.fr['m/' + k], d = g.getImageData(f[1], f[2], f[3], f[4]).data, st = f[4] > 50 ? 4 : 2, l = []; for (let y = 0; y < f[4]; y += st) for (let x = 0; x < f[3]; x += st) { const i = (y * f[3] + x) * 4; if (d[i + 3] > 128) l.push([x + f[5], y + f[6], rgba(d[i], d[i + 1], d[i + 2])]); } this.shards[k] = { st, l }; }
  }
  resize(w, h, dpr) { const r = this.r, W = r.W, S = r.S; r.resize(w, h, dpr); this.dpr = dpr; if (W !== r.W) this.put(r.S, this.sky(w, h)[1]); else { r.scale(S); this.aim(w, h); } }
  /** 배율과 지평선 높이 */
  sky(w, h) { const H = h * this.dpr, S = lens(w * this.dpr, H), v = H / S; return [S, Math.max(45, Math.min(v * .39, v - 120, this.meta?.hz || 140))]; } // 하늘 그림보다 높이 올라가지 않는다
  put(S, hy) { const r = this.r; r.scale(S); this.vw = r.view.w; this.vh = r.view.h; this.hy = Math.round(hy); this.ly = this.hy + 27; this.tw = null; }
  /** 화면 높이가 바뀔 때 그림이 튀지 않게 옮겨 간다 */
  /** top: 메뉴를 끄는 동안 메뉴 위로 보이는 높이 */
  aim(w, h) { const b = this.sky(w, this.top || h), t = this.tw; if (t && t.b[0] === b[0]) t.b = b; else if (!t && b[0] === this.r.S && (this.top || Math.round(b[1]) === this.hy)) this.put(...b); else this.tw = { k: 0, a: [this.r.S, this.hy], b }; }
  async biome(b, now) {
    const nx = this.nx; this.nx = this.mv = null;
    this.hb ||= []; this.want = b; if (this.bio === b) { this.swap = () => {}; return; } const w = FLOW[b.id], ex = w?.im || FALL[b.pt], [im, lf] = await Promise.all([this.loadBg(b.id), ex && this.loadBg(ex).catch(() => 0)]); if (this.want !== b) return; const set = () => { if (lf) this.r.setTexture(3, lf, !!w); this.flow = lf && w; this.fxs = []; this.p = []; this.pc = []; this.rk = []; this.fn = this.fb = this.go = null; this.r.setTexture(1, im, true); this.bio = b; this.meta = this.art.bg[b.id]; this.far = lay(b.id, 'far', this.art.props[b.id]); this.near = lay(b.id, 'near', this.art.props[b.id]); this.field = field(b.id, this.meta, this.art.props[b.id]); this.put(this.r.S, this.sky(this.r.W / this.dpr, this.r.H / this.dpr)[1]); };
    if (now || !this.bio) set(); else if (nx) GO.depart(this, b, im, set, nx); else { this.trans = this.dy ? Math.min(.001, (this.dy.t - this.dy.len - .88) * 1.25) : this.fxs.some((f) => f.key === 'boss_death') ? -1.1 : .001; this.swap = set; } // 보스 폭발을 보고 나서 넘어간다
  }
  loadBg(id) { return this.bios[id] ||= loadImg(`./bg/${id}.webp`).catch((e) => { delete this.bios[id]; throw e; }); }
  // ── 연출 도우미 ──
  /** 부딪힌 쪽으로 화면을 툭 민다 (배경 여백이 8도트라 4까지만) */
  kick(x, y) { this.kx = cl(this.kx + x, -4, 4); this.ky = cl(this.ky + y, -4, 4); }
  shake(v) { this.sh = Math.min(9, Math.max(this.sh, v)); } flash(v, c = [1, 1, 1]) { this.fl = Math.max(this.fl, v); this.flc = c; } slow(s, t) { this.ts = s; this.slowT = t; }
  /** 히트스톱: 맞는 순간 전투를 s초(실제 시간) 얼린다. 뚝뚝 끊기지 않게 앞선 멈춤이 끝나고 gap초가 지나야 다시 멈춘다. 흔들림과 숫자는 계속 움직인다 */
  stop(s, gap) { if (this.stopT <= -gap) this.stopT = s; }
  /** 보스가 큰 기술에 휘청인다. hold초 동안 밀린 채 버티다 돌아온다. 보이는 것만이고 보스의 공격은 끊기지 않는다 */
  reel(m, s, hold = 0) { if (m.boss && (!(m.rt < .5) || s > m.rs)) { m.rt = -hold; m.rs = s; } }
  play(key, x, y, o = {}) { const f = this.art.fx[key]; if (!f || !f.n || this.fxs.length > 150) return; this.fxs.push({ key, x, y, t: -(o.d || 0), n: f.n, ms: f.ms, ...o }); const b = this.art.fx[key + '_back']; if (b && !o.back) this.fxs.push({ key: key + '_back', x, y, t: -(o.d || 0), n: b.n, ms: b.ms, ...o, back: 1 }); }
  part(o) { if (this.p.length < 900) this.p.push({ vx: 0, vy: 0, z: 0, vz: 0, g: 0, t: 0, life: .6, s: 2, c: W, ...o }); }
  spark(x, y, n, c, v = 60, o = {}) { for (let i = 0; i < n; i++) { const a = R() * PI * 2, k = v * (.35 + R() * .8); this.part({ x, y, vx: Math.cos(a) * k, vy: Math.sin(a) * k * .7, c, add: 1, life: .25 + R() * .3, s: R() < .3 ? 2 : 1, drag: 4, ...o }); } }
  ring(x, y, r0, r1, c, life = .4, fol) { this.rings.push({ x, y, r0, r1, c, t: 0, life, fol }); }
  /** 숫자. 떠 있는 것과 지금 자리나 내려앉을 자리가 겹치면 위아래 빈 줄로 비키고, 빈 줄이 없으면 작은 숫자는 안 뜨고 큰 숫자는 깔린 것을 지운다. 화면 밖, 스테이지 이름, 스킬 버튼, CHAIN 글자를 피한다. dir -1 은 왼쪽으로(맞은 용병), still 은 제자리에서 살짝만 */
  num(x, y, s, c, sc = 1, o = {}) {
    const G = this.r.art.glyph, k0 = this.dpr / this.r.S, h = 12 * sc, w = [...s].reduce((a, k) => a + (G[k] ?? 5), 0) * sc * .44 + 1, top = 92 * k0 + 25, bot = this.vh - (this.cl > 1 ? 146 : 98) * k0 - h / 2, d = o.dir || 1; let q;
    x = cl(x + (R() - .5) * 20, w + 2, Math.max(w + 2, this.vw - w - 4)); y = Math.max(top, Math.min(y + (R() - .5) * 5, bot));
    const n = { s, c, sc, w, h, t: 0, life: .8 * (o.cr > 1 ? 1.25 : 1), up: o.still ? 6 : 11 + sc * 8 + (o.cr || 0) * 5, dx: o.still ? 6 : d * Math.min(26 + R() * 26 + (o.cr || 0) * 12, Math.max(0, (d > 0 ? this.vw - w - 3 - x : x - w - 3) / (FT + FB))), ...o }, E = fly(n, 9);
    const near = (m, Y, [a, b], u, v) => Math.abs(m.x + a - x - u) < m.w + w && Math.abs(m.y - b - Y + v) < (m.h + h) / 2, hit = (m, Y) => near(m, Y, fly(m, m.t), 0, 0) || near(m, Y, fly(m, 9), ...E);
    for (const k of [0, -1, 1, -2, 2, -3, -4]) { const Y = y + k * h; if (Y >= top && Y <= bot + 1 && !this.nums.some((m) => hit(m, Y))) { q = Y; break; } }
    if (q === undefined) { if (sc < 1) return; q = y; this.nums = this.nums.filter((m) => !hit(m, y)); }
    this.nums.push({ ...n, x, y: q });
  }
  coin(x, y, z, n) { for (let i = 0; i < n && this.coins.length < 70; i++) this.coins.push({ x, y: y + (R() - .5) * 6, z, vx: (R() - .35) * 62, vz: 50 + R() * 62, t: -R() * .06, ph: R() * 4, st: 0, w: .5 + R() * .5 }); }
  sy(e) { return this.ly + e.y; }
  // ── 전투에서 부르는 사건 ──
  hooks(ui, au) {
    const v = this, A = (h) => D.ATTR[h.c.at], CC = (h) => hexc(A(h).c), F = D.fmt, N = (a) => F(Math.max(1, Math.round(a))), bgm = (n = 'battle') => au.playMusic({ col: 'arena', dun: 'dungeon', tow: 'tower' }[v.b.md?.k] || n);
    const burst = (m, g, st) => {
        const s = v.shards[m.k], y = v.sy(m), bs = m.boss; for (const [ox, oy, c] of s.l) { if (!bs && R() < .25) continue; const a = Math.atan2(oy + m.h * .4, ox + 8), k = bs ? 50 + R() * 90 : 30 + R() * 70; v.part({ x: m.x + ox, y: y + 1, z: m.fly - oy, vx: Math.cos(a) * k * .6 + 34, vy: (R() - .5) * 18, vz: 30 + R() * (bs ? 130 : 80), g: 320, c, s: s.st, life: .6 + R() * (bs ? 1.1 : .55), floor: 1 }); }
        const cy = y - m.fly - m.h * .4; if (!bs) v.play(['death', 'death2', 'death3'][R() * 3 | 0], m.x, y - m.fly); v.ring(m.x, cy, 4, bs ? 90 : 22, hexc('#fff2c8', .9), bs ? .6 : .28); v.coin(m.x, y, m.fly + m.h * .3, bs ? 34 : m.elite ? 12 : 3); if (st) v.loot('x/stone', m.x, y, bs ? 6 : 1); au.kill();
        if (m.elite) v.stop(.09, .5); if (bs) { v.bk = v.rt; v.play('boss_death', m.x, y, { real: 1 }); v.shake(8); v.flash(.75); v.slow(.22, .7); v.ca = .02; au.bossKill(); ui.bossEnd(); }
      };
    v.land = (n) => ui.land?.(n);
    return {
      stage: (n, keep) => { const b = v.b.bio; if (b.n !== v.want?.n) v.biome(b.n === v.bio?.n ? v.bio : b).catch(() => { v.want = v.bio; }); ui.stage(n, keep); bgm(); }, wave: () => ui.wave(),
      wind: (h, s) => au.shoot(h.c.st, s / v.b.st.s.opt.spd),   // 때리기 s초 전. 소리의 가장 큰 때를 때리는 순간에 맞춘다
      swing: (h, T) => { const k = h.c.st; if (!h.S.melee) { const z = D.muzzle(h); v.spark(h.x + 12, v.sy(h) - z, k === 'heavy' ? 9 : 6, CC(h), k === 'heavy' ? 90 : 60); v.ring(h.x + 13, v.sy(h) - z, 2, 15, hexc(A(h).c, .8), .24); if (k === 'heavy') { v.r && v.shake(.8); } } },
      hit: (m, d, cr, h, o) => {
        const x = m.x - m.w * .12, y = v.sy(m) - m.fly - m.h * .42; if (o.dot) { v.num(m.x, y - 6, N(d), hexc('#c9f58a'), .5, { life: .5, lo: 1 }); return; } const all = o.kind === 'all', rm = o.kind === 'ram' && h.ball;
        v.num(m.x + (m.boss ? (R() - .6) * 24 : 0), y - (o.small ? 2 : 8), N(d) + '!'.repeat(cr), hexc(cr > 1 ? '#f07aff' : cr ? '#ffd23a' : o.skill ? '#ffb27a' : rm ? '#ffe9b0' : '#ffffff'), (o.skill ? (cr ? 1 : .9) + Math.max(0, v.cl - 1) * .07 + (cr > 1 ? .3 : 0) : cr ? cr > 1 ? 1.35 : 1 : rm ? .7 + rm.p * .08 : .63), { cr, lo: !cr && !o.skill && !rm }); if (rm) v.ramHit(m, h, x, y, cr, au);
        if (o.skill && (all || v.cl >= 5)) all ? v.reel(m, 1, 1.1) : v.reel(m, .6); if (o.skill && !all && h.snd) { au.castHit(h.snd); h.snd = ''; } if (o.small) return; v.spark(x, y, cr ? 9 : 4, cr ? hexc('#ffe27a') : CC(h), cr ? 110 : 60); if (cr > 1) { v.stop(.06, 1.5); v.spark(x, y, 14, hexc('#f07aff'), 150); v.ring(x, y, 4, 34, hexc('#ffd0ff', .9), .3); v.shake(1.6); } if (!cr && (o.kind === 'melee' || o.kind === h.c.st)) au.land(h.c.st); if (cr) { au.crit(cr); v.shake(m.boss ? 1.6 : 1.1); v.ring(x, y, 3, 17, hexc('#ffe9a0', .8), .22); }
        if (!all && !o.skill && !rm) { const k = o.kind; if (k === 'melee') v.play('hit', x, y, { c: hexc(cr ? '#ffe27a' : '#ffffff') }); else if (k === 'heavy') { v.play('hit_snipe', x, y); v.shake(1.2); } else if (k === 'blast' || k === 'hex' || k === 'aid') v.play('magic_' + h.c.at, x, y); else if (k === 'tap') v.play('hit', x, y, { c: hexc('#ffe9b0') }); }
      },
      burst: (T, at) => { v.ring(T.x, v.sy(T) - 4, 5, 26, hexc(D.ATTR[at].c, .7), .3); },
      die: (m, g, st) => { if (m.boss) BS.dieStart(v, m, v.b.md && v.b.md.k !== 'dun', (x) => { m.x = x; burst(m, g, st); }); else burst(m, g, st); }, // 보스는 빛이 샌 다음 터진다
      heal: (h, a) => { v.num(h.x, v.sy(h) - 26, '+' + N(a), hexc('#8ef0a0'), .66, { still: 1 }); if (!v.fxs.some((f) => f.key === 'heal' && f.fol === h)) v.play('heal', h.x, v.sy(h), { fol: h, back: 1 }); },
      wound: (h, a, m, hv) => { v.num(h.x, v.sy(h) - 24, N(a), hexc('#ff8a7a'), hv ? 1.05 : .72, { dir: -1 }); v.spark(h.x + 5, v.sy(h) - 10, hv ? 8 : 3, hexc('#ff9a8a'), 60); if (hv) v.flash(.12, [1, .3, .25]); },
      fall: (h) => { v.play('death', h.x, v.sy(h)); au.debuff(); }, charge: () => au.debuff(), slam: (m) => { m.sl = SWING[1][1]; v.shake(6); v.flash(.25, [1, .5, .4]); v.ring(m.x - m.w * .5, v.sy(m), 10, 130, hexc('#ff9a6a', .9), .45); au.wallHit(true); for (let i = 0; i < 26; i++) v.part({ x: R() * m.x, y: v.sy({ y: R() * LANE }), vz: 40 + R() * 70, g: 260, c: hexc('#fff0d8', .8), s: 2, life: .7, floor: 1 }); },
      cast: (h, sk, T, pr, ch) => { v.castFx(h, sk, T, pr, ch, ui, au); FN.start(v, h, sk, T, ch); }, chain: (n) => { v.chainUp(n); ui.chain(n); }, all: (L) => v.allFx(L, ui, au),
      intro: (m) => v.en?.m === m && (v.en.full || v.en.st < 2),
      boss: (m, b) => { ui.boss(m, b); bgm('boss'); BS.appear(v, ui, au, m, b, v.b.md ? v.b.md.k === 'dun' : !v.b.st.s.farm); },
      clear: (n, first, rw) => { ui.clear(n, first, rw); v.nx = first && rw && D.STG.boss(n) ? n + 1 : null; if (first && rw && !v.nx) GO.start(v, n, rw); if (first && !v.b.boss) au.levelUp(); /* 보스를 잡았을 때는 멜로디 없이 폭발음만 */ if (D.STG.boss(n)) bgm(); }, drop: (t) => ui.gain(t), won: (m, r, go) => { ui.won(m, r, go); if (!v.b.boss) au.levelUp(); bgm(); }, lost: (m, t) => { ui.lost(m, t); bgm(); v.flash(.4, [.1, .05, .1]); }, lose: (t, b) => { ui.lose(t, b); bgm(); v.flash(.4, [.1, .05, .1]); }, offer: () => ui.offer(),
      shield: (m) => { const y = v.sy(m) - m.h * .45; v.spark(m.x, y, 40, hexc('#cfe8ff'), 170, { life: .7 }); v.ring(m.x, y, 20, 100, hexc('#cfe8ff'), .4); v.shake(4); au.itemCombine(); ui.big('<div class="word">보호막 파괴!</div>', 900); },
      summon: (m) => { v.ring(m.x - m.w * .3, v.sy(m), 6, 60, hexc('#b8ff9a', .9), .4); v.shake(2.5); au.debuff(); }, regen: (m) => v.part({ x: m.x + (R() - .5) * m.w * .7, y: v.sy(m), z: R() * m.h * .7, vz: 24, c: hexc('#a6ff8a'), add: 1, life: .8, n: 'x/spark' }),
      slot: (n) => ui.toast(`${n}번째 편성 자리가 열렸습니다`, 'i/emblem_knight'), silence: (h) => { v.play('debuff', h.x, v.sy(h), { fol: h }); v.num(h.x, v.sy(h) - 26, '봉인', hexc('#d8a0ff'), .9, { still: 1 }); au.debuff(); }, burn: (m) => { for (let i = 0; i < 12; i++) v.part({ x: m.x - m.w * .3 - R() * 46, y: v.sy({ y: R() * LANE }), vz: 30 + R() * 30, c: hexc(R() < .5 ? '#ffb03a' : '#ff6a2a'), add: 1, life: .6, s: 2 }); }, rage: (m) => { v.flash(.4, [1, .2, .25]); v.shake(6); v.ring(m.x, v.sy(m) - m.h * .4, 10, 120, hexc('#ff4a5a'), .5); au.bossAppear(); ui.big('<div class="word r">광폭화!</div>', 1000); },
      ram: (lv, hs) => { ui.ram(); const q = v.btn; if (q) { v.ring(q.x, q.y, 12, 60 + lv * 14, hexc(HOT[lv]), .4, 1); v.spark(q.x, q.y, 16 + lv * 10, hexc('#ffe9a0'), 150 + lv * 40, { life: .5, fol: 1 }); for (const h of hs) v.orbs.push({ a: { x: q.x, y: q.y - v.ly + 12 }, b: h, c: A(h), t: 0 }); } v.slow(.45, .3); v.zoom = 1.05 + lv * .02; v.flash(.1 + lv * .06, [1, .92, .7]); v.shake(1 + lv * 1.5); if (lv > 2) au.ult(); else au.skill(lv + 2, 'red'); for (const h of hs) { v.ring(h.x, v.sy(h) - 6, 34, 6, CC(h), .3); v.spark(h.x, v.sy(h) - 8, 6 * lv, CC(h), 70); } },
      launch: (h) => { const y = v.sy(h); v.ring(h.x, y - 4, 4, 30, W, .25); for (let i = 0; i < 8; i++) v.part({ x: h.x - 4, y, vx: -30 - R() * 60, vz: 10 + R() * 30, c: hexc('#fff3d8', .8), s: 2, life: .4, g: 60 }); au.shoot('brawl'); v.shake(1.5); },
      bounce: (h, s) => { const y = v.sy(h) - h.ball.z - 8, c = A(h).c; v.walls.push({ s, x: h.x, y, c, t: 0 }); v.spark(h.x, y, 6, CC(h), 90); if (s !== 'b') au.wallHit(); const k = 3 + h.ball.p * .4; v.kick(s === 'l' ? -k : s === 'r' ? k : 0, s === 't' ? -k : s === 'b' ? k : 0); },
      flip: (a) => { if (!a.length) return; ui.flip(); v.stop(.07, 0); for (const h of a) { const y = v.sy(h) - h.ball.z - 8; v.ring(h.x, y, 4, 34, hexc(HOT[h.ball.p]), .3); v.spark(h.x, y, 14, hexc(HOT[h.ball.p]), 150); } au.chain(Math.min(5, 1 + Math.max(...a.map((h) => h.ball.p)) + (a.length > 1))); v.kick(4, 0); v.shake(4); v.flash(.07, [1, .9, .55]); },
      ramEnd: () => ui.ramEnd(), fever: (on) => {
        ui.fever(on); if (!on) return; const gold = ['#fff6d0', '#ffd25a', '#ff9a3a'], up = () => { for (const h of v.b.h) if (!h.dead) { h.hop = 1; v.spark(h.x, v.sy(h) - 8, 12, hexc('#ffd25a'), 90); v.ring(h.x, v.sy(h), 4, 30, hexc('#ffe9a0', .9), .4); } };
        au.ult(); v.flash(.35, [1, .92, .6]); v.zoom = 1.06; for (let i = 0; i < 5; i++) setTimeout(() => v.shake(3), 280 + i * 70);
        setTimeout(() => { v.flash(.5, [1, .92, .6]); v.shake(8); v.zoom = 1.12; up(); for (let i = 0; i < 3; i++) v.ring(v.vw / 2, v.ly + 10, 10, 130 + i * 40, hexc(gold[i], .8), .5 + i * .12); }, 620);
      },
      gob: (on) => ui.gob(on), gobHit: (g, a) => { const y = v.ly + g.y - 14; v.num(g.x, y - 14, F(a), hexc('#ffd23a'), .85); v.coin(g.x, v.ly + g.y, 14, 5); v.spark(g.x, y, 8, hexc('#ffe27a'), 90); v.shake(1); au.coin(); }, gobDie: (g, b, gem) => { v.coin(g.x, v.ly + g.y, 14, 30); v.loot('x/gem', g.x, v.ly + g.y, 8); v.play('boss_death', g.x, v.ly + g.y); v.flash(.35, [1, .9, .5]); v.shake(4); au.gem(); ui.toast(`보물 고블린을 잡았습니다 · 골드 ${F(b)} · 다이아 ${gem}`, 'x/gem'); }
    };
  }
  loot(n, x, y, k) { for (let i = 0; i < k; i++) this.coins.push({ x, y, z: 12, vx: (R() - .4) * 70, vz: 70 + R() * 60, t: 0, ph: 0, st: 0, w: .8 + R() * .5, n }); }
  // 그림 하나로 다 보여 주는 스킬. pk: 가장 밝은 순간(초)을 피해에 맞춘다. up: 발밑이 아니라 몸통에(아군은 올릴 도트). fl: 바닥이라 몸 뒤에. 공용 타격 그림은 겹치지 않는다
  castOwn(key, f, h, T, cx, cy, w) {
    const o = { d: Math.max(0, w - f.pk), back: f.fl }, H = this.b.h;
    if (key === 'arthur_3') { // 호수: 아르젠부터 차례로 발밑에서 물이 튀고 물결이 두 번 퍼진다
      this.play('lake_cast', h.x, this.sy(h) - 14, { fol: h, up: 14 }); H.filter((q) => !q.dead).sort((a, b) => Math.abs(a.x - h.x) - Math.abs(b.x - h.x)).forEach((q, i) => { const d = .3 + i * .1, u = { fol: q, back: 1 }; this.play(key, q.x, this.sy(q), { d, ...u }); for (const e of [.15, .75]) this.play('lake_ripple', q.x, this.sy(q), { d: d + e, ...u }); }); return;
    }
    if (key === 'thorsten_3') { // 호령: 외침이 붉은 파동으로 세 번 퍼져 나간다
      const x = h.x, y = this.sy(h), z = { o: { sx: 2, sy: 2 } }; this.b.later(.02, () => { h.hop = 1; this.shake(4); }); this.play('roar_wave', x, y, { d: .05, back: 1, ...z }); this.play('roar_lines', x, y - 24, z); for (let i = 0; i < 3; i++) this.play(key, x + 10, y - 12, { d: i * .16, ...z }); return;
    }
    if (key === 'ragnar_3') { // 불기둥: 땅이 차례로 터지며 달려가 적 밑에서 큰 불기둥이 솟는다
      const X = h.x, Y = this.sy(h), dx = cx - X, dy = cy - Y, n = Math.max(3, Math.min(6, Math.round(Math.abs(dx) / 26))); for (let i = 1; i <= n; i++) this.play('lava_step', X + dx * i / (n + 1), Y + dy * i / (n + 1) + 4, { d: .02 + .45 * i / n }); this.play(key, cx, cy, o); this.play('flame_ring', cx, cy, { d: w - .06, back: 1 }); this.b.later(.1, () => this.shake(3)); return;
    }
    if (key === 'oberon_3') { // 꽃잎 폭풍: 꽃잎 회오리와 바람이 적들을 훑는다(vx: 1초에 흐르는 도트)
      const z = { o: { sx: 2, sy: 2 } }, len = f.ms.reduce((a, b) => a + b, 0) / 1000; this.play('petal_sigil', h.x, this.sy(h), { back: 1 });
      for (let i = 0; i < 2; i++) this.play(key, cx - 60 + 60 * len * i, cy + 6, { d: .1 + len * i, vx: 60, ...z }); this.play('petal_fly', cx - 50, cy + 10, { d: .1, vx: 50, ...z }); this.play('petal_fly', cx + 10, cy + 10, { d: .6, ...z }); this.play('petal_gust', cx - 40, cy - 14, { d: .35, ...z }); this.play('petal_gust', cx + 10, cy - 30, { d: .7, ...z }); return;
    }
    if (key === 'greta_3' || key === 'einar_3') { // 잿속의 손아귀: 적마다 땅에서 손이 솟는다. 멎지 않는 분노: 불길에 휩싸여 적마다 할퀸다
      const at = [], e = key === 'einar_3'; if (e) this.play('rage_flare', h.x, this.sy(h) + 2, { fol: h, back: 1, up: -2 }); for (const m of new Set(T)) if (at.length < 5 && at.every((q) => Math.hypot(q.x - m.x, this.sy(q) - this.sy(m)) > 26)) { this.play(key, m.x, this.sy(m) + (e ? -12 : 2), { d: (e ? .22 : .1) + at.length * .06 }); at.push(m); } return;
    }
    if (f.kind === 'ally') for (const q of H) this.play(key, q.x, this.sy(q), { ...o, fol: q, up: f.up });
    else if (f.kind === 'party') this.play(key, H.reduce((s, q) => s + q.x, 0) / H.length, Math.max(...H.map((q) => this.sy(q))), o);
    else if (f.kind === 'cast') this.play(key, h.x + 8, this.sy(h) - 10, o);
    else if (f.kind === 'target') { const at = [], far = (m) => Math.hypot(m.x - cx, this.sy(m) - cy), L = [...new Set(T)]; if (f.gap) L.sort((a, b) => far(a) - far(b)); for (const m of L) if (at.length < 5 && at.every((x) => Math.abs(x - m.x) > (f.gap || 0))) { this.play(key, m.x, this.sy(m) - (f.up ? m.h * .4 + m.fly : 0), { ...o, d: o.d + at.length * .06 }); at.push(m.x); } }
    else this.play(key, cx, f.kind === 'front' && T.length ? Math.max(...T.map((m) => this.sy(m))) : cy - (f.up ? 12 : 0), o);
  }
  castFx(h, sk, T, pr, ch, ui, au) {
    const v = this, X = h.x, Y = v.sy(h), a = D.ATTR[h.c.at], c = hexc(a.c), k = h.c.at, f = sk.fx || {}, A = sk.area; ui.cast(h, sk, ch); const snd = D.kindOf[sk.id.split('_')[0]]; h.snd = snd; au.cast(h.c.g + 1, snd); if (h.c.g >= 4) { au.legend(); v.slow(.35, .45); v.dim = .5; } v.ring(X, Y - 8, 4, 34, hexc(a.c, .9), .35); v.spark(X, Y - 10, 16, c, 90); v.lights ||= []; v.lights.push({ x: X, y: Y - 10, r: 80, c: a.l, t: 0, life: .7 });
    const cx = T.length ? T.reduce((s, m) => s + m.x, 0) / T.length : pr.x, cy = T.length ? T.reduce((s, m) => s + v.sy(m), 0) / T.length : v.sy(pr), w = D.SKILL_HIT[sk.id] || .34, d = w - .04, tier = h.c.g < 2 ? 'c' : 'u', key = (n) => `${tier}_${n}_${k}`; if (ch) v.chainFx(h, ch, cx, cy, T, au);
    const own = sk.sig && v.art.fx[sk.id]; if (own?.pk != null) v.castOwn(sk.id, own, h, T, cx, cy, w); else if (sk.sig) { const kd = own?.kind; if (kd === 'target') [...new Set(T)].slice(0, 6).forEach((m, i) => v.play(sk.id, m.x, v.sy(m) - m.h * .3, { d: d + i * .05 })); else if (kd === 'ally') for (const q of v.b.h) v.play(sk.id, q.x, v.sy(q), { d: .1, fol: q }); else v.play(sk.id, cx, cy - 8, { d: D.SKILL_HIT[sk.id] ? 0 : d - .1 }); }
    else if (A) { const u = f.slow ? 'slow' : f.dot ? 'dot' : f.push ? 'push' : ''; if (A.type === 'circle' && u) v.play(key(u), pr.x, v.sy(pr), { d: d - .05 }); }
    if (T.length) { const at = [], hs = []; if (own?.pk == null) [...new Set(T)].slice(0, 9).forEach((m, i) => { const my = v.sy(m) - m.h * .4 - m.fly; if ((A.type === 'multi' || A.type === 'single' || !sk.sig) && at.every((x) => Math.abs(x - m.x) > 44)) { at.push(m.x); v.play(`skill_${k}`, m.x, v.sy(m), { d: d + i * .05 }); } if (hs.every((x) => Math.abs(x - m.x) > 44)) { hs.push(m.x); v.play(`hit_${k}`, m.x, my, { d: d + i * .04 }); } }); v.b.later(w, () => { v.shake(h.c.g >= 4 ? 6 : 2.5); v.flash(h.c.g >= 4 ? .4 : .12, a.l.map((q) => q / 255)); v.lights.push({ x: cx, y: cy - 12, r: 120, c: a.l, t: 0, life: .6 }); v.ring(cx, cy - 6, 10, 80, hexc(a.c, .8), .45); for (let i = 0; i < 22; i++) v.part({ x: cx + (R() - .5) * 80, y: cy + (R() - .5) * 30, vz: 40 + R() * 90, g: 120, c, add: 1, s: R() < .4 ? 2 : 1, life: .5 + R() * .5 }); if (h.c.g >= 4) v.ca = .016; }); }
    if (sk.buff && !sk.sig) for (const q of v.b.h) v.play(key('buff_self'), q.x, v.sy(q) - 3, { d: .3, fol: q });
  }
  // ── 연계: 이어질수록 고리 → 번개 → 집중선 → 빛살이 한 겹씩 쌓인다 ──
  chainUp(n) { if (n < 2) this.links = []; this.cl = Math.min(6, n); }
  chainFx(h, n, cx, cy, T, au) {
    const v = this, a = D.ATTR[h.c.at], c = hexc(a.c), L = Math.min(6, n), p = v.links[v.links.length - 1]; v.links.push({ h, c: a }); v.cc = a; v.cf = [cx, cy - 10]; if (L < 2) return; au.chain(L); if (p && p.h !== h) v.orbs.push({ a: p.h, b: h, c: p.c, t: 0 });
    for (let i = 1; i < L; i++) v.b.later(i * .06, () => v.ring(h.x, v.sy(h) - 8, 4, 28 + L * 9, hexc(a.c, .9), .35)); v.spark(h.x, v.sy(h) - 10, 8 * L, c, 80 + 25 * L, { life: .35 + L * .07 }); v.shake(L * .7);
    for (let i = 0; i < L * 6; i++) v.part({ x: h.x + (R() - .5) * 26, y: v.sy(h), z: R() * 8, vz: 45 + R() * 22 * L, c: R() < .4 ? W : c, add: 1, s: R() < .4 ? 2 : 1, life: .4 + R() * .4 });
    v.b.later(.35, () => {
      const m = [...new Set(T)].filter((q) => q.hp > 0), at = () => [cx + (R() - .5) * (30 + L * 14), cy - 14 + (R() - .5) * 34]; v.ring(cx, cy - 6, 8, 60 + L * 20, hexc('#ffffff', .4), .4); v.spark(cx, cy - 12, 12 * L, c, 110 + 30 * L, { life: .45 + L * .06 }); v.lights.push({ x: cx, y: cy - 12, r: 90 + L * 26, c: a.l, t: 0, life: .5 + L * .08 }); v.flash(.08 + L * .05, a.l.map((q) => q / 255)); v.shake(1.5 + L * 1.1);
      if (L >= 3) { for (let i = 0; i < L; i++) v.play('slash', ...at(), { d: i * .06, o: { sx: i % 2 ? -1 : 1 } }); v.ring(cx, cy + 2, 14, 50 + L * 28, hexc(a.c, .5), .6); for (let i = 0; i < L * 7; i++) v.part({ x: cx + (R() - .5) * 70, y: cy + (R() - .5) * 26, vx: (R() - .5) * 90, vz: 60 + R() * 80, g: 300, c: hexc(R() < .5 ? '#f5e2c0' : '#a8896a'), s: 2, life: .8, floor: 1 }); }
      if (L >= 4) { v.smite(m.length ? m : [{ x: cx, y: cy - v.ly }], 3); v.ca = Math.max(v.ca, .015); v.slow(.35, .22); }
      if (L >= 5) { v.play('boss_death', cx, cy, { c: hexc('#ffffff', .7) }); v.ring(cx, cy - 6, 20, 190, hexc('#fff2c0', .5), .7); v.spark(cx, cy - 12, 50, hexc('#ffe9a0'), 260, { life: .9 }); v.slow(.2, .4); v.ca = .026; }
    });
  }
  // ── 돌격: 몸을 던져 튕겨 다니는 용병, 벽 울림 ──
  ramHit(m, h, x, y, cr, au) { const b = h.ball, p = b.p; this.play('hit', x, y, { c: hexc(p ? HOT[p] : '#ffffff') }); this.ring(x, y, 4, 24 + p * 7, hexc(D.ATTR[h.c.at].c, .9), .26); this.spark(x, y, 6 + p * 4, hexc(HOT[p] || '#fff3d8'), 120 + p * 30); const q = Math.hypot(b.vx, b.vz) || 1, f = 2.4 + p * .5; this.kick(-b.vx / q * f, b.vz / q * f); if (p) this.shake(1 + p * .6); if (this.b.fevT > 0) this.coin(m.x, this.sy(m), m.fly + m.h * .4, 1); au.wallHit(p > 1); if (cr && !(this.slowT > 0)) this.slow(.3, .05); }
  ballDraw(h, y, dt) {
    const r = this.r, b = h.ball, c = h.c, at = D.ATTR[c.at], x = h.x, cy = y - b.z - 10, wind = b.w > 0, fly = !wind && !b.r, T = b.tr ||= [], fr = h.fr = c.atk[Math.min(c.hit || 0, c.atk.length - 1)], hot = HOT[b.p] || at.c; if (fly) T.push([x, cy, this.t]); while (T.length && this.t - T[0][2] > .17) T.shift();
    for (let i = 1; i < T.length; i++) { const k = i / T.length; this.seg(r.F, T[i - 1][0], T[i - 1][1], T[i][0], T[i][1], 2 + 11 * k, hexc(hot, .34 * k), 3); this.seg(r.F, T[i - 1][0], T[i - 1][1], T[i][0], T[i][1], 1 + 2.5 * k, hexc('#fff6dc', .4 * k), 3); }
    const rot = fly ? Math.floor(this.t * 22) * PI / 4 * (b.vx < 0 ? -1 : 1) : wind ? -.3 : 0, put = (px, py) => [px - 10 * Math.sin(rot), py + 10 * Math.cos(rot)], n = `c/${h.id}/${fr}`;
    if (fly) for (const i of [Math.floor(T.length * .3), Math.floor(T.length * .65)]) if (T[i]) r.spr(r.A, n, ...put(T[i][0], T[i][1]), hexc(hot, .45), { mode: 2, flip: true, rot: rot - .8 });
    const near = fly && this.b.near().includes(h); if (near) r.glow(x, cy, 22, hexc('#ffd23a', .5)); const [X, Y] = put(x + (wind ? (R() - .5) * 2 : 0), cy); if ((b.p || near) && fly) for (const [e, g] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) r.spr(r.N, n, X + e, Y + g, hexc(near ? '#fff2a8' : hot), { mode: 2, flip: true, rot: rot || .001 });
    this.puppet(r.N, c, h.id, fr, fr, 0, X, Y, W, { mode: 1, flip: true, rot, flash: wind ? .3 + .3 * Math.sin(this.t * 40) : 0 }); r.light(x, cy, 46 + b.p * 10, rgba(...at.l, .4)); if (wind) { r.glow(x, cy, 16, hexc(at.c, .5)); const a = R() * 7; this.part({ x: x + Math.cos(a) * 26, y: cy + Math.sin(a) * 20, vx: -Math.cos(a) * 110, vy: -Math.sin(a) * 85, c: hexc(at.c), add: 1, s: 2, life: .22 }); } else if (R() < dt * 40) this.part({ x, y: cy, vy: (R() - .5) * 30, c: hexc(hot), add: 1, s: R() < .5 ? 2 : 1, life: .35 });
  }
  /** 돌격 버튼에서 튀는 불티. 버튼 자리(btn)는 ui.js 의 meter 가 알려 준다 */
  btnUp() { const q = this.btn; this.ring(q.x, q.y, 12, 26 + q.l * 9, hexc(HOT[q.l]), .35, 1); this.spark(q.x, q.y, 8 + q.l * 8, hexc(HOT[q.l]), 90 + q.l * 30, { life: .5, fol: 1 }); }
  ramDraw(b, dt) {
    const r = this.r, q = this.btn; if (q?.l) { r.glow(q.x, q.y - q.h * .4, 20 + q.l * 8, hexc(HOT[q.l], .12 * q.l));  }
    this.walls = this.walls.filter((w) => { w.t += dt / .22; const k = 1 - w.t; if (k <= 0) return false; const L = 26 * (1 - k * .4), c = hexc(w.c, k); if (w.s === 'l' || w.s === 'r') r.rect(r.F, w.s === 'l' ? 0 : this.vw - 3, w.y - L, 3, L * 2, c, 3); else r.rect(r.F, w.x - L, w.y - (w.s === 't' ? 8 : -8), L * 2, 2, c, 3); r.glow(w.x, w.y, 18 * k + 6, hexc(w.c, k * .4)); return true; });
  }
  /** 피버: 밤하늘에 불꽃놀이가 터지고 바닥이 춤판처럼 켜진다 */
  feverDraw(b, dt) {
    const r = this.r, k = this.fk, t = this.t, vw = this.vw, vh = this.vh, hy = this.hy, W = Math.round, F = this.fw ||= []; if (k < .02) { F.length = 0; return; } const box = (x, y, w, h, c, a = 1) => r.rect(r.A, x, y, w, h, hexc(c, a * k));
    box(-10, -10, vw + 20, hy + 10, '#0e1236', .94); for (let i = 0; i < 26; i++) box((i * 47.3) % vw, 6 + (i * 29 % Math.max(20, hy - 14)), 1, 1, '#dfe8ff', .35 + .35 * Math.sin(t * 3 + i * 2));
    this.fwt = (this.fwt || 0) - dt; if (this.fwt <= 0 && b.fevT > .5) { this.fwt = b.fevT > D.FEVER.dur - 1 ? .11 : .22 + R() * .18; F.push({ x: 14 + R() * (vw - 28), y: hy - 48 + R() * 34, t: -.3, c: NIGHT[Math.floor(R() * 5)], n: 14 + Math.floor(R() * 8), s: 30 + R() * 20, a: R() }); }
    let hit = 0; this.fw = F.filter((f) => { f.t += dt; if (f.t < 0) { box(W(f.x), W(hy + (f.y - hy) * (1 + f.t / .3)), 1, 6, '#ffffff', .9); return true; } const p = f.t / 1.05; if (p >= 1) return false; if (p < .3) hit = Math.max(hit, 1 - p / .3); const rad = f.s * (1 - (1 - p) ** 3); r.glow(f.x, f.y, 34 * (1 - p) + 8, hexc(f.c, .55 * (1 - p) * k), r.A);
      for (let g = 0; g < 2; g++) for (let i = 0; i < f.n; i++) { const a = (i / f.n + f.a) * Math.PI * 2, q = rad * (g ? .55 : 1); if (p > .6 && (i + Math.floor(t * 20)) % 2) continue; for (let j = 0; j < 4; j++) { const e = q * (1 - j * .11), z = j ? 1 : 2; box(W(f.x + Math.cos(a) * e), W(f.y + Math.sin(a) * e + p * p * 16), z, z, j ? f.c : '#fffbe8', (1 - p) * (1 - j * .22)); } } return true; });
    // 바닥은 땅과 같은 속도로 흐르고, 불꽃이 터질 때 켜진 칸이 더 밝아진다
    const cw = 21, j0 = Math.floor(b.scroll / cw), o = b.scroll - j0 * cw, beat = Math.floor(t * 4), z = (y) => 1 + y / 42, X = (j, y) => vw / 2 + (j * cw - o) * z(y); for (let y = 0, i = 0; y < vh - hy; i++) { const y1 = y + 5 + i * 3; for (let j = Math.floor(-vw / 2 / cw) - 1; X(j, y) < vw + 70; j++) { const n = j + j0, v = hash(n * 7 + i * 31 + beat * 3), Q = [X(j, y), hy + y, X(j + 1, y), hy + y, X(j, y1), hy + y1, X(j + 1, y1), hy + y1]; r.poly(r.A, Q, hexc(n + i & 1 ? '#4a2a8c' : '#2a2f7a', .93 * k), 0); if (v > .62) r.poly(r.A, Q, hexc(NIGHT[Math.floor(v * 97) % 5], (.42 + hit * .4) * k), 0); } y = y1; }
    box(-10, hy - 1, vw + 20, 2, '#ff8ac0', .9);
    for (const h of b.h) { if (h.dead) continue; const y = this.sy(h); r.light(h.x, y - 10, 44, 0x77ffc0ff); if (R() < dt * 7 * k) this.part({ x: h.x + (R() - .5) * 18, y, z: 10 + R() * 10 + (h.ball ? h.ball.z : 0), vz: 40 + R() * 30, c: hexc(NIGHT[Math.floor(R() * 5)]), s: 2, life: .6 }); }
  }
  seg(B, x0, y0, x1, y1, w, c, mode) { const d = Math.hypot(x1 - x0, y1 - y0) || 1, nx = -(y1 - y0) / d * w / 2, ny = (x1 - x0) / d * w / 2; this.r.poly(B, [x0 + nx, y0 + ny, x1 + nx, y1 + ny, x0 - nx, y0 - ny, x1 - nx, y1 - ny], c, mode); }
  bolt(x0, y0, x1, y1, c, w, id) { const F = this.r.F, k = Math.floor(this.t * 18), d = Math.hypot(x1 - x0, y1 - y0) || 1, N = Math.max(4, Math.ceil(d / 9)), nx = -(y1 - y0) / d, ny = (x1 - x0) / d; let px = x0, py = y0; for (let i = 1; i <= N; i++) { const j = i === N ? 0 : (hash(i * 7.3 + k * 1.7 + id * 31) - .5) * 11, x = lerp(x0, x1, i / N) + nx * j, y = lerp(y0, y1, i / N) + ny * j; this.seg(F, px, py, x, y, w + 2.4, hexc(c, .55), 3); this.seg(F, px, py, x, y, w, hexc('#ffffff', .95), 0); px = x; py = y; } }
  chainDraw(dt) {
    const r = this.r, s = this.cs, t = this.t; this.orbs = this.orbs.filter((o) => { o.t += dt / .22; if (o.t >= 1) return false; const x = lerp(o.a.x, o.b.x, o.t), y = lerp(this.sy(o.a), this.sy(o.b), o.t) - 12 - Math.sin(PI * o.t) * 18; r.glow(x, y, 15, hexc(o.c.c, .8)); r.spr(r.F, 'x/star', x, y, W, { rot: t * 14, free: true }); this.part({ x, y, c: hexc(o.c.c), add: 1, s: 2, life: .3 }); return true; }); if (s < 1.3) return;
    const l = this.links.filter((e) => !e.h.dead), P = (e) => [e.h.x, this.sy(e.h) - 11 - Math.sin(PI * e.h.hop) * 13]; for (const e of l) { const [x, y] = P(e); r.glow(x, y, 12 + s * 2, hexc(e.c.c, .08 + .045 * s)); if (R() < dt * 9 * s) this.part({ x: x + (R() - .5) * 15, y: this.sy(e.h), z: R() * 6, vz: 24 + s * 9, c: hexc(s > 3.6 && R() < .5 ? '#ffe27a' : e.c.c), add: 1, s: R() < .45 ? 2 : 1, life: .55 }); }
    if (s > 2.4) for (let i = 1; i < l.length; i++) this.bolt(...P(l[i - 1]), ...P(l[i]), l[i].c.c, .7 + (s - 2.4) * .35, i);
    if (s > 3.2) { const [cx, cy] = this.cf, n = Math.floor((s - 3) * 20), k = Math.floor(t * 13), q = this.vw; for (let i = 0; i < n; i++) { const a = hash(i * 3.3 + k) * PI * 2, C = Math.cos(a), S = Math.sin(a), i0 = q * (.56 - (s - 3) * .06) + hash(i * 5.1 + k) * 26, o = q * 1.25, w = 2 + hash(i * 9.7 + k) * 6, x = cx + C * o, y = cy + S * o; r.poly(r.F, [cx + C * i0, cy + S * i0, x - S * w, y + C * w, cx + C * i0, cy + S * i0, x + S * w, y - C * w], hexc(i % 3 ? '#ffffff' : this.cc.c, .5), 0); } }
  }
  rays() { const r = this.r, k = cl(this.cs - 4, 0, 1), [cx, cy] = this.cf; if (k <= .05) return; for (let i = 0; i < 14; i++) { const a = i / 14 * PI * 2 + this.t * .35, w = .12, q = 300; r.poly(r.A, [cx, cy, cx + Math.cos(a - w) * q, cy + Math.sin(a - w) * q, cx, cy, cx + Math.cos(a + w) * q, cy + Math.sin(a + w) * q], hexc(i % 2 ? '#fff0b0' : this.cc.c, k * .2), 3); } }
  allFx(L, ui, au) {
    const v = this, X = L.reduce((s, m) => s + m.x, 0) / L.length, Y = v.sy({ y: Math.max(26, Math.min(42, L.reduce((s, m) => s + m.y, 0) / L.length)) }) - 14, H = v.b.h.filter((h) => !h.dead); for (const h of H) { h.X = h.x; h.Y = v.sy(h); }
    v.ult = null; au.allUp(); v.dim = .85; v.slow(.55 / HIT / v.b.st.s.opt.spd, HIT); v.ult = ui.all(H, v.vw, X, Y); // 피해는 battle.js가 .55초 뒤에 주므로 그때가 대폭발이 되게 늦춘다
    v.b.later(.55, () => { if (v.ult) v.ult.T = HIT; v.stop(.15, 0); v.flash(.35); v.shake(11); v.ca = .03; au.allHit(); au.wallHit(true); v.chainUp(0); v.b.later(.22, () => v.shake(6)); });
  }
  // ── 매 프레임 ──
  frame(b, dt, real) { this.mv ? GO.travel(this, b, dt, real, (d) => this.draw(b, d, real)) : this.go ? GO.frame(this, b, dt, () => this.draw(b, dt, real)) : this.draw(b, dt, real); }
  draw(b, dt, real) {
    const still = this.stopT > 0; this.stopT -= real; this.rl = still ? 0 : real; this.rt += real;
    this.b = b; this.t += dt; if (this.tw) { const w = this.tw, k = w.k = Math.min(1, w.k + real / .28), e = 1 - (1 - k) ** 3; if (k < 1) { this.put(lerp(w.a[0], w.b[0], e), lerp(w.a[1], w.b[1], e)); this.tw = w; } else this.put(...w.b); } const r = this.r, vw = this.vw, vh = this.vh, t = this.t, B = this.bio; if (!B) return; const ds = b.scroll - (this.ps ?? b.scroll); this.ps = b.scroll; if (ds) for (const l of /* 땅에 붙은 것. fol은 용병이나 버튼을 따라다니는 것, st는 재화 칸으로 날아가는 동전 */ [this.fxs, this.p, this.nums, this.coins, this.rings, this.lights]) for (const e of l) if (!e.fol && !e.st) e.x -= ds; r.begin(); r.lk = cl((1.28 - (B.amb[0] + B.amb[1] + B.amb[2]) / 3) * 1.7, .3, 1);
    if (this.slowT > 0) { this.slowT -= real; if (this.slowT <= 0) this.ts = 1; } this.sh *= Math.exp(-real * 9); this.fl *= Math.exp(-real * 7); this.ca *= Math.exp(-real * 6); this.fk += ((b.fevT > 0 ? 1 : 0) - this.fk) * Math.min(1, real * 5); this.dim += ((b.ram ? .5 : this.dimT) - this.dim) * Math.min(1, real * 4); this.zoom += (this.zoomT - this.zoom) * Math.min(1, real * 7);
    if (this.trans) { const o = this.trans; this.trans = this.trans + real * 1.25 || .001; if (o < .5 && this.trans >= .5) this.swap(); if (this.trans >= 1) this.trans = 0; }
    this.kx *= Math.exp(-real * 22); this.ky *= Math.exp(-real * 22); this.cam.x = Math.sin(this.rt * 61) * this.sh * .55 - this.kx; this.cam.y = Math.cos(this.rt * 53) * this.sh * .55 - this.ky; this.cam.z = this.zoom * (1 + this.sh * .004);
    this.cs += (this.cl - this.cs) * Math.min(1, real * (this.cl > this.cs ? 10 : 4)); this.cam.z *= 1 + Math.max(0, this.cs - 1) * .016;
    if (this.ult) { const u = this.ult, C = this.cam, at = (p, c, w, q) => (p - c - w * (1 - 1 / C.z) * q) * C.z; if (!u.up) u.wx = (u.wx ?? u.x) - ds; /* 폭발은 따로 겹친 캔버스라 카메라와 땅이 움직인 만큼 옮겨 준다 */ this.ult = u.step(still ? 0 : real, at(u.wx ?? u.x, C.x, vw, C.px) - u.x, at(u.y, C.y, vh, C.py) - u.y); }
    GO.moving(this) ? GO.land(this, b, t, B) : this.back(b, t, B); this.feverDraw(b, dt); this.rays(); const E = []; for (const h of b.h) E.push([this.sy(h), 0, h]); for (const m of b.m) E.push([this.sy(m), 1, m]); if (b.gob) E.push([this.ly + b.gob.y, 2, b.gob]);
    if (!(GO.moving(this) && this.mv.t > .3 && this.mv.t < 1.1)) for (const q of this.field) if (q.dy < vh - this.hy + 70) { const o = Math.round(b.scroll * q.s * r.S) / r.S; for (let k = Math.floor((o - q.x - 80) / q.P) + 1, x; (x = k * q.P + q.x - o) < vw + 80; k++) E.push([this.hy + q.dy, 3, { q, x }]); } // 필드 소품은 용병, 몬스터와 앞뒤를 맞춰 그린다
    E.sort((p, q) => p[0] - q[0]);
    for (const [y, k, e] of E) this.shadow(k, e, y); for (const f of this.fxs) if (f.back) this.sheet(f, dt); for (const [y, k, e] of E) k === 0 ? this.hero(e, y, dt, b) : k === 1 ? this.mon(e, y, dt, b) : k === 2 ? this.gobl(e, y) : this.prop(e.q, e.x, y, rgba(248, 248, 252));
    BS.dying(this, ds); BS.pieces(this, this.rl, ds); this.ramDraw(b, dt); this.chainDraw(dt); for (const p of b.pj) this.proj(p, dt); this.fxs = this.fxs.filter((f) => { if (!f.back) this.sheet(f, f.real ? real : dt); return !f.end; }); this.parts(this.dy || this.en ? this.rl : dt); this.coinz(dt, real); this.ambient(real, B, b); FN.under(this, real, ds); this.numbers(real); GO.over(this); FN.over(this, real); if (this.en?.cut >= 0) { this.hb.length = 0; BS.cutin(this); } if (this.dy?.on) BS.leak(this); for (const a of this.hb.splice(0)) this.bar(...a); /* 용병 체력 바는 이펙트와 숫자보다도 위에 */ if (this.trans > 0) this.diamond();
    { const d = 1 - (B.amb[0] + B.amb[1] + B.amb[2]) / 3; if (d > .05) for (const h of b.h) if (!h.dead) r.light(h.x + 4, this.sy(h) - 10, 62, rgba(255, 226, 190, Math.min(.2, d))); }
    if (this.lights) this.lights = this.lights.filter((l) => { l.t += dt; const k = 1 - l.t / l.life; if (k <= 0) return false; r.light(l.x, l.y, l.r, rgba(...l.c, k)); return true; });
    const see = this.top ? Math.min(1, this.top * this.dpr / r.H) : 1; // 메뉴를 끄는 동안 캔버스에서 눈에 보이는 몫
    const amb = B.amb, cs = Math.max(0, this.cs - 1), q = 1 - Math.max(this.dim, cs * .19) * .55; r.end({ ed: this.fk > .1 && cs < 2 ? [.7, .35, .95, this.fk * .22] : [...this.cc.l.map((c) => c / 255), cs * .14 * (1 + .18 * Math.sin(t * 9))], amb: amb.map((a, i) => (a + ([.88, .86, 1.04][i] - a) * this.fk) * q), tint: B.tint, rim: B.rim, sat: B.sat + this.fk * .1, vig: B.vig, bloom: B.bloom * (1 - cs * .12), flash: Math.min(.95, this.fl), fl: this.flc, ca: this.ca, dim: 0, time: t, heat: B.heat || 0, see, heatY: 1 - this.hy / vh / see, glowK: { volcano: .55, grave: .5, snow: .2, sky: .16, autumn: .25 }[B.id] || 0, glowT: { volcano: .78, grave: .76, snow: .95, sky: .95, autumn: .93 }[B.id] || 1 }, this.cam);
  }
  back(b, t, B) {
    const r = this.r, M = this.meta, vw = this.vw, hy = this.hy, s = b.scroll, top = M.hz - hy; if (top < 0) r.rect(r.A, -10, -10, vw + 20, -top + 11, rgba(...M.skyTop)); const y0 = Math.max(0, top); r.layer(r.A, 1, -8, y0, vw + 16, M.hz - y0, -8, y0 - top, b.bio.wall ? s * (M.wall || M.bands[0].s) : s * .09 + t * .6);
    const w = this.flow; if (w) r.layer(r.A, 3, -8, Math.floor(t * w.fps) % w.n * w.h, vw + 16, w.h, -8, w.y - top, s * .09 + t * .6);
    const F = M.floor;
    const mid = () => { for (const m of M.mid || []) r.layer(r.A, 1, -8, m.sy, vw + 16, m.h, -8, hy + m.y + Math.round(Math.sin(t * .7) * (m.bob || 0) * r.S) / r.S, s * m.s); }; if (!F) mid(); // 따로 흐르는 층. 9장은 기둥이 바닥을 딛고 서니 바닥 다음에 그린다
    if (F) { // 타일 바닥(9장): 줄마다 원근에 맞는 속도로 흘려 이음새가 이어진다
      for (let y = 0; hy + y < this.vh + 8; y++) { const i = Math.min(y, F.n - 1), k = F.k + F.b * i, p = F.p * k / (i < F.cut ? 1 : 2), w = Math.ceil(p), o = vw / 2 - s * k; for (let n = Math.floor((-8 - o) / p); n * p + o < vw + 8; n++) r.layer(r.A, 1, 0, F.sy + i, w, 1, Math.round((n * p + o) * r.S) / r.S, hy + y, 0); }
      r.layer(r.A, 1, -8, F.gy, vw + 16, F.gh, -8, hy, s * F.k); mid();
    } else {
    for (const d of M.bands) r.layer(r.A, 1, -8, d.sy, vw + 16, d.h, -8, hy + d.dy, s * d.s); const g = M.bands.at(-1); for (let y = hy + g.dy + g.h - 14, i = 1; y < this.vh + 8; y += g.h - 14, i++) r.layer(r.A, 1, -8, g.sy, vw + 16, g.h, -8, y, s * (g.s + i * .25) + i * 149);
    }
    const row = ({ P, list }, y, sp, c) => { const o = Math.round(s * sp * r.S) / r.S; for (let k = Math.floor(o / P) - 1; k * P < o + vw + 80; k++) for (const q of list) { const x = k * P + q.x - o, yy = y + q.dy; if (x < -80 || x > vw + 80) continue; this.shade(q, x, yy); this.prop(q, x, yy, c); } };
    row(this.far, hy + 9, M.bands[1].s, rgba(226, 230, 240)); row(this.near, hy + 21, M.bands[2].s, rgba(238, 238, 244)); // 밑동이 놓인 바닥 띠와 같은 속도라야 미끄러지지 않는다
    if (['grass', 'autumn', 'sky', 'desert'].includes(B.id)) { const c = { grass: [255, 250, 200], autumn: [255, 190, 110], sky: [255, 240, 250], desert: [255, 214, 150] }[B.id]; for (let i = 0; i < 4; i++) { const x = ((i * 71 + t * 3) % (vw + 120)) - 60, a = .05 + .035 * Math.sin(t * .5 + i * 2); const y = this.hy + 90, d = x - (y + 10) * .5; /* 땅까지, 기울기는 늘 같게. 화면 높이로 재면 메뉴를 끌 때 모양이 바뀐다 */ r.beam([x, -10, x + 40, -10, d, y, d + 64, y], rgba(...c, a * 1.5)); } }
  }
  shade(q, x, y) { this.r.spr(this.r.A, 'x/shade', x + q.bx, y - 3, rgba(18, 10, 32, this.bio.sh * 1.4), { sx: (q.b + 2) / 44, sy: .05 + q.b / 1400, free: true }); }
  prop(q, x, y, c) { const t = this.t, i = q.fr ? Math.floor(t * 6.67 + q.x) % q.fr : 0; this.r.spr(this.r.A, i ? `${q.n}/${i}` : q.n, x, y, c, { skew: q.sway ? Math.sin(t * .9 + q.x) * .012 : 0, flip: q.flip }); }
  shadow(k, e, y) {
    if (k === 1 && this.en?.m === e && this.en.st < 2) return;
    if (k === 3) return this.shade(e.q, e.x, y); const r = this.r, sh = this.bio.sh; let x = e.x, w, z = 0; if (k === 0) { if (e.dead > .6) return; w = 9; z = Math.sin(PI * e.hop) * 13 + (e.ball?.z || 0); x -= e.kb; } else { w = k === 1 ? e.w * .42 : 13; z = e.fly || 0; if (k === 1) { z += e.jz || 0; x += e.ox || 0; } }
    const s = 1 - Math.min(.45, z / 60); r.quadShade ? 0 : 0; const f = 'x/shade'; r.spr(r.A, f, x + 1, y - .5, rgba(18, 10, 32, sh * 1.25 * s), { sx: w * s / 24, sy: w * s / 24 * .34, free: true });
    if (k === 0) { const n = `c/${e.id}/${e.fr ?? e.c.idle[0]}`; r.spr(r.A, n, x + z * .5, y - 1 + z * .16, rgba(18, 10, 32, sh * .8), { sy: -.42, skew: .85, mode: 2, flip: e.face > 0 }); } else if (!z || e.boss) r.spr(r.A, e.fr || 'm/' + e.k, x, y - 1, rgba(18, 10, 32, sh * .8), { sy: -.38, skew: .85, mode: 2 });
  }
  hero(h, y, dt, b) {
    if (this.ult?.up) return; // 총공격 화면에 뛰어올라 있다
    if (h.ball) return this.ballDraw(h, y, dt);
    const r = this.r, c = h.c, m = b.phase === 'march'; h.ph += dt; let fr, nx, q = 0; if (h.an > 0) { const tot = h.ad; let e = (tot - h.an) * 1000, i = 0; while (i < c.atk.length - 1 && e >= (c.ams[i] ?? c.ams[0])) { e -= c.ams[i] ?? c.ams[0]; i++; } fr = c.atk[i]; nx = c.atk[Math.min(i + 1, c.atk.length - 1)]; q = cl(e / (c.ams[i] ?? c.ams[0]), 0, 1); } else { let T = 0; for (let i = 0; i < c.idle.length; i++) T += c.ims[i] ?? c.ims[0]; let e = (h.ph * 1000) % T, i = 0; while (i < c.idle.length - 1 && e >= (c.ims[i] ?? c.ims[0])) { e -= c.ims[i] ?? c.ims[0]; i++; } fr = c.idle[i]; nx = c.idle[(i + 1) % c.idle.length]; q = cl(e / (c.ims[i] ?? c.ims[0]), 0, 1); }
    const run = (m && b.sv > 20) || h.mv, wk = run && c.walk && !(h.an > 0) && !h.dead; if (wk) { fr = nx = 'w' + Math.floor(h.ph / .08) % c.walk; q = 0; } h.fr = fr; const bob = run && !h.dead && !wk ? Math.abs(Math.sin(h.ph * 11)) * 3.4 : 0; let X = h.x - h.kb, Y = y - bob - Math.sin(PI * h.hop) * 13, col = W, rot = run && !wk ? .07 * h.face + Math.sin(h.ph * 11) * .04 : 0; if (h.an > 0 && !h.dead && !h.S.melee) { const [dx, dz, a] = this.cast(h, X, Y); X += dx * h.face; Y -= dz; rot += a * h.face; } const o = { mode: 1, flip: h.face > 0, flash: h.flash * .75, rot }; if (run && !h.dead && R() < dt * 7) this.part({ x: X - 5, y, vx: -14, vz: 10, c: hexc('#ffffff', .35), s: 2, life: .35, g: 20 });
    if (h.dead) { const k = Math.min(1, h.dead * 3); o.rot = -k * PI / 2 * h.face; o.flash = 0; col = rgba(150, 150, 185, Math.max(.35, 1 - h.dead * .3)); Y += k * 1; } const bf = this.buffOn(h); if (bf) { const F = this.art.fx.buff, i = Math.floor(this.t * 10) % F.n; r.spr(r.F, `f/buff/${i}`, X, y, rgba(255, 255, 255, .8)); }
    if (!h.dead) { if (h.ice > 0) { col = rgba(140, 200, 255); if (R() < dt * 9) this.part({ x: X + (R() - .5) * 14, y, z: R() * 20, vz: 8, c: hexc('#d8f2ff'), add: 1, life: .5, n: 'x/flake' }); } else if (h.pois > 0 && h.bleed) { col = rgba(255, 190, 180); if (R() < dt * 10) this.part({ x: X + (R() - .5) * 10, y, z: 4 + R() * 9, vz: 14, g: 90, c: hexc(R() < .5 ? '#c8202c' : '#8a1420'), s: 2, life: .5 }); } else if (h.pois > 0) { col = rgba(200, 255, 170); this.loop('bubble', X, Y); } }
    this.puppet(r.A, c, h.id, fr, nx, q, X, Y, col, o); if (!h.dead && (h.hp < h.max * .995 || b.phase === 'fight')) this.hb.push([h.x - h.kb - 9, y + 3, 18, h.hp / h.max, h.hp / h.max < .3 ? '#ff5a4a' : '#7ae06a']);
  }
  /** 후열의 몸동작: 젖히며 모으고, 쏘는 순간 튀어나간다. 저격은 반동으로 밀린다. [앞으로, 위로, 기울기] */
  cast(h, X, Y) {
    const u = 1 - h.an / h.ad, f = h.hitF, A = D.ATTR[h.c.at], s = h.c.st === 'heavy' ? -1 : 1;
    if (u < f) { const w = (u / f) ** 2, x = X + (11 - 6 * w) * h.face, y = Y - 12; if (h.c.st !== 'bow') { this.r.glow(x, y, 3 + 9 * w, hexc(A.c, .7 * w)); this.r.light(x, y, 12 + 22 * w, rgba(...A.l, .6 * w)); } return [-6 * w, 0, -.17 * w]; }
    const k = (u - f) / (1 - f), e = k < .08 ? lerp(-.6 * s, 1, k / .08) : ((1 - k) / .92) ** 3; return [10 * e * s, Math.sin(PI * Math.min(1, k * 2.2)) * 5, .2 * e * s];
  }
  buffOn(h) { return h.buf.some((b) => b.t > 0); }
  /** 몸 + 화면 해상도로 돌리는 무기 + 손 (용병단 디펜스 weaponRig 방식) */
  puppet(B, c, id, fr, nx, q, X, Y, col, o) {
    const r = this.r, sg = o.flip ? -1 : 1, rf = c.rf?.[fr], ro = o.rot || 0, cs = Math.cos(ro), sn = Math.sin(ro), at = (x, y) => { x *= sg; return [X + x * cs - y * sn, Y + x * sn + y * cs]; }, body = () => r.spr(B, `c/${id}/${fr}`, X, Y, col, o); if (!rf) return body(); let [x, y, d, bh, hs] = rf; const n = c.rf[nx]; if (n && n[3] === bh) { let k = n[2] - d; if (k > 180) k -= 360; if (k < -180) k += 360; if (Math.abs(k) < 120) { x += (n[0] - x) * q; y += (n[1] - y) * q; d += k * q; hs = hs.map((e, i) => n[4][i] ? [lerp(e[0], n[4][i][0], q), lerp(e[1], n[4][i][1], q)] : e); } }
    const wp = (k, pv, x, y) => { const f = this.art.fr[`${k}/${id}`]; if (!f) return; const a = d * PI / 180 * sg + ro, [wx, wy] = at(x, y), T = this.art.size, A = Math.cos(a), S = Math.sin(a), p = (u, v) => { u = (u - pv[0]) * sg; v -= pv[1]; return [wx + u * A - v * S, wy + u * S + v * A]; }, l = f[5], t = f[6], e = p(l, t), g = p(l + f[3], t), i = p(l, t + f[4]), j = p(l + f[3], t + f[4]); const fl = (Math.min(255, (o.flash || 0) * 255)) >>> 0; B.quad(...e, ...g, ...i, ...j, f[1] / T, f[2] / T, (f[1] + f[3]) / T, (f[2] + f[4]) / T, col, fl); };
    if (bh) wp('w', c.wp, x, y); body(); if (c.wq) wp('w2', c.wq, hs[1][0] + 1.5, hs[1][1] + 2.5); /* 쌍무기: 뒷손 */ if (!bh) wp('w', c.wp, x, y); const hf = this.art.fr[`h/${id}`]; if (hf) for (const e of hs) { const [hx, hy] = at(e[0] + 2, e[1] + 2); r.spr(B, `h/${id}`, hx - 2, hy - 2, col, { flash: o.flash || 0 }); }
  }
  bar(x, y, w, k, c) { const N = this.r.N; x = Math.round(x); y = Math.round(y); this.r.rect(N, x - 1, y - 1, w + 2, 4, INK); this.r.rect(N, x, y, w, 2, hexc('#5a4650')); this.r.rect(N, x, y, w * cl(k, 0, 1), 2, hexc(c)); this.r.rect(N, x, y, w * cl(k, 0, 1), .8, rgba(255, 255, 255, .45)); }
  /** 몬스터 그림 이름. u = 여덟 칸을 한 바퀴 도는 0~1 (넘치면 되돌아온다), q = 'i' 면 서 있는 그림 */
  step(k, u, q = '') { const i = Math.floor((u % 1) * 8), n = `m/${k}/${q}${i}`; return u && this.art.fr[n] ? n : 'm/' + k; /* 첫 칸은 원화. 걸을 때의 첫 칸이 따로 있으면(0) 그것 */ }
  /** 공격 그림 칸: 준비 1~4(4에서 버틴다), 타격 5, 거두기 6·7. 공격 중이 아니면 0 */
  swing(m, dt) {
    const [all, hit] = SWING[+!!m.boss]; if (m.sl > 0) m.sl -= dt; if (m.stun > 0) return 0;
    if (m.charge > 0) return Math.min(4, 1 + Math.floor((1 - m.charge / m.cht) * 8)); const w = m.wind > 0 ? m.wind : m.sl > 0 ? m.sl : 0; if (!w) return 0;
    return w > hit ? Math.min(4, 1 + Math.floor((all - w) / (all - hit) * 6)) : w > hit * .45 ? 5 : w > hit * .2 ? 6 : 7;
  }
  // 땅을 딛는 몬스터는 발을 그 자리에 두고 몸만 기울인다(+가 왼쪽, 용병 쪽). 앞으로 나가는 것은 날거나 뛰는 몬스터뿐이다
  mon(m, y, dt, b) {
    if (this.en?.m === m && !this.en.pass) return BS.enter(this, m, y, dt, b);
    const r = this.r, t = (m.ph += dt * (m.slow > 0 ? .5 : 1)); let z = m.fly, sx = 1, sy = 1, sk = 0, X = m.x; m.jz = 0; const ent = Math.min(1, m.born * 4), st = m.stun > 0, mv = m.mv || b.phase === 'march', sw = this.swing(m, dt); let u = 0, q = '';
    if (m.boss) { const k = Math.sin(t * 2.2); sy = 1 + k * .018; sx = 1 - k * .012; if (m.mv) { u = t * .8; m.jz = Math.abs(Math.sin(t * 5)) * 2; if (m.jz < .2) this.shake(1.6); } else if (!st) { u = t * .55; q = CALM.has(m.k) ? '' : 'i'; } if (m.charge > 0) { const w = 1 - m.charge / m.cht; sy *= 1 - w * .07; sx *= 1 + w * .05; X += (R() - .5) * w * 2.4; } if (st) { sk = Math.sin(t * 3) * .05; sy *= .95; } }
    else { if (m.fly) { u = t * 1.5; z += Math.sin(t * 4.2) * 3; sy = 1 + Math.sin(t * 9) * .05; sx = 1 - Math.sin(t * 9) * .05; } else if (m.hop) { const p = (t * 1.9) % 1, k = Math.sin(PI * p); if (mv) { u = p; m.jz = k * 8; sy = p < .12 || p > .9 ? .84 : 1 + k * .10; sx = 2 - sy; sx = lerp(1, sx, .8); } else { sy = 1 + Math.sin(t * 5) * .06; sx = 1 - Math.sin(t * 5) * .05; } } else if (mv) { u = t * 1.45; m.jz = Math.abs(Math.sin(t * 9)) * 1.2; } else { sy = 1 + Math.sin(t * 3.6) * .035; sx = 1 - Math.sin(t * 3.6) * .02; } if (m.flash > .3) { sy *= .9; sx *= 1.1; } if (st) sk = Math.sin(t * 6) * .06; }
    if (sw !== 5 && m.fr === `m/${m.k}/a5`) this.play(m.k + '_atk', X, y); // 타격 칸이 끝나면 땅에 남는 불. 그 이름의 이펙트가 있는 몬스터(서큐버스)만
    if (sw) { u = sw / 8; q = 'a'; if (!m.charge) { if (m.fly || m.hop) { X -= [0, 0, 0, 0, 11, 7, 3][sw - 1]; if (m.hop) m.jz = [0, 0, 0, 0, 3, 5, 2][sw - 1]; } sk = [-.03, -.06, -.09, -.11, .15, .08, .03][sw - 1]; } }
    m.ox = 0; if (m.rt < 1) { const e = Math.max(0, m.rt), k = m.rs * (Math.exp(-4.5 * e) * Math.cos(9 * e) + (m.rt < 0 ? Math.sin(m.rt * 50) * .1 : 0)); m.rt += dt; m.ox = 11 * k; X += m.ox; sk -= .2 * k; sy *= 1 - .06 * Math.abs(k); }
    if (m.sq) { sx *= 1 + .3 * m.sq; sy *= 1 - .32 * m.sq; } z += m.jz; const Y = y - z, n = m.fr = this.step(m.k, u, q), col = m.slow > 0 ? (m.boss ? rgba(205, 228, 255) : rgba(150, 200, 255)) : m.charge > 0 && Math.sin(this.t * 34) > 0 ? rgba(255, 150, 130) : m.vul > 0 ? rgba(255, 222, 255) : W; sy *= .4 + .6 * ent;
    const o = { mode: 1, sx, sy, skew: sk, flash: Math.max(0, m.flash - (m.boss ? .45 : 0)) * (m.boss ? .42 : .85) }; if (m.elite || m.charge > 0) { const c = m.elite ? rgba(255, 206, 80, .75 + .25 * Math.sin(this.t * 7)) : rgba(255, 90, 60, .9); for (const [a, e] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) r.spr(r.A, n, X + a, Y + e, c, { ...o, mode: 2, flash: 0 }); if (m.elite) { r.light(X, Y - m.h * .4, 36, rgba(255, 190, 80, .5)); if (R() < dt * 8) this.part({ x: X + (R() - .5) * m.w, y, z: R() * m.h, vz: 18, c: hexc('#ffe27a'), add: 1, life: .6, n: 'x/spark' }); } } r.spr(r.A, n, X, Y, col, o);
    if (m.k === 'flame' || m.k === 'b_lava') { r.light(X, Y - m.h * .4, m.boss ? 100 : 46, rgba(255, 130, 50, .55 + .1 * Math.sin(t * 13))); if (R() < dt * (m.boss ? 22 : 9)) this.part({ x: X + (R() - .5) * m.w * .7, y, z: z + m.h * .5 + R() * m.h * .4, vz: 26 + R() * 20, c: hexc(R() < .5 ? '#ffb03a' : '#ff6a2a'), add: 1, life: .6, s: R() < .4 ? 2 : 1 }); } if (m.k === 'b_lich' || m.k === 'ghost') r.light(X - (m.boss ? m.w * .38 : 0), Y - m.h * (m.boss ? .85 : .5), m.boss ? 60 : 34, m.boss ? rgba(90, 255, 130, .6) : rgba(150, 210, 255, .4));
    if (m.dot > 0 && m.dh?.c.at === 'green') this.loop('bubble', X, Y); else if (m.dot > 0 && R() < dt * 12) this.part({ x: X + (R() - .5) * m.w * .7, y, z: z + R() * m.h, vz: 20, c: hexc(D.ATTR[m.dh?.c.at || 'green'].c), add: 1, life: .5, s: 2 }); if (st) this.loop('stun', X, Y - m.h);
    if (m.shd > 0) { const f = this.art.fr['x/ring'], T = this.art.size, q = m.h * .62 + Math.sin(t * 3) * 1.5, cy = Y - m.h * .48, a = .35 + .4 * m.shd / m.shm; for (const [w, k] of [[q, a], [q * .97, a * .6]]) r.F.quad(X - w, cy - w, X + w, cy - w, X - w, cy + w, X + w, cy + w, f[1] / T, f[2] / T, (f[1] + f[3]) / T, (f[2] + f[4]) / T, hexc('#4f9cf0', k * .75), 3 << 16); } if (m.rage && R() < dt * 26) this.part({ x: X + (R() - .5) * m.w * .8, y, z: R() * m.h, vz: 50, c: hexc('#ff3a4a'), add: 1, life: .5, s: 2 });
    if (m.charge > 0) { const k = 1 - m.charge / m.cht, cx = X - m.w * .1, cy = Y - m.h * .45; r.light(cx, cy, 90 * k + 20, rgba(255, 90, 50, .7 * k)); if (R() < real60(dt) * .9) { const a = R() * 7, d = 60; this.part({ x: cx + Math.cos(a) * d, y: cy + Math.sin(a) * d, vx: -Math.cos(a) * 130, vy: -Math.sin(a) * 130, c: hexc('#ffb070'), add: 1, life: .42, s: 2 }); } }
    if (!m.boss && m.hp < m.max && b.phase === 'fight') this.bar(m.x - 9, y + 3, 18, m.hp / m.max, m.elite ? '#ffb83a' : '#ff6a5a');
  }
  gobl(g, y) { const r = this.r, z = Math.abs(Math.sin(this.t * 11)) * 5, n = this.step('goblin_gold', this.t * 2), o = { mode: 1, flash: g.flash * .8 }, c = rgba(255, 226, 110, .7 + .3 * Math.sin(this.t * 9)); for (const [a, e] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) r.spr(r.A, n, g.x + a, y - z + e, c, { ...o, mode: 2, flash: 0 }); r.spr(r.A, n, g.x, y - z, W, o); r.light(g.x, y - 14, 48, rgba(255, 200, 80, .6)); if (R() < .25) this.part({ x: g.x + 12, y, z: 14 + R() * 8, vx: 20, vz: 20, g: 180, c: hexc('#ffd23a'), s: 2, life: .7, floor: 1 }); this.bar(g.x - 12, y + 3, 24, g.hp / g.max, '#ffd23a'); }
  proj(p, dt) {
    const r = this.r, x = p.x, y = this.ly + p.y - p.z, a = p.a || 0, c = D.ATTR[p.at], k = Math.floor(this.t * 14) % 4; if (p.st === 'bow' && R() < dt * 50) this.part({ x: x - 4, y, c: hexc(c.c, .8), add: 1, life: .22, s: 2 }); if (p.st === 'bow') r.spr(r.F, `f/arrow_${p.at}/${k}`, x + 6, y, W, { rot: a, free: true }); else if (p.st === 'heavy') { r.spr(r.F, `f/arrow_gold/${k}`, x + 8, y, W, { rot: a, free: true }); this.part({ x, y, c: hexc('#ffe9b0', .8), add: 1, life: .16, s: 2 }); }
    else { const w = p.st === 'hex' ? Math.sin(p.t * 16 + p.wob) * 5 : 0, q = p.st === 'blast' ? 10 : 7; r.glow(x, y + w, q * 2, hexc(c.c, .42)); r.spr(r.F, 'x/star', x, y + w, hexc(c.c), { rot: p.t * 9, free: true, sx: q / 5, sy: q / 5 }); r.spr(r.F, 'x/spark', x, y + w, W); if (R() < dt * 60) this.part({ x: x - 2, y: y + w, vx: -20 * R(), vy: (R() - .5) * 14, c: hexc(c.c), add: 1, life: .3, s: R() < .5 ? 2 : 1 }); r.light(x, y + w, 26, rgba(...c.l, .5)); }
  }
  /** 빛기둥: 서로 44도트 넘게 떨어진 적에게만 하나씩 */
  smite(L, n) { const at = []; for (const m of L) if (at.length < n && at.every((x) => Math.abs(x - m.x) > 44)) { this.play('ultimate', m.x, this.sy(m), { d: at.length * .05 }); at.push(m.x); } }
  /** 상태가 이어지는 동안 도는 그림 */
  loop(k, x, y) { const f = this.art.fx[k]; this.r.spr(this.r.N, `f/${k}/${Math.floor(this.t * 1000 / f.ms[0]) % f.n}`, x, y); }
  sheet(f, dt) { f.t += dt * 1000 * (f.t < 0 ? .001 : 1); if (f.t < 0) return; let e = f.t, i = 0; while (i < f.n && e >= f.ms[i]) { e -= f.ms[i]; i++; } if (i >= f.n) { f.end = 1; return; } if (f.vx) f.x += f.vx * dt; if (f.fol) { f.x = f.fol.x; f.y = this.sy(f.fol) - (f.up || 0); } this.r.spr(f.back || f.mat ? this.r.A : this.art.fx[f.key].top ? this.r.N : this.r.F, `f/${f.key}/${i}`, f.x, f.y, f.c || W, f.o); }
  parts(dt) {
    const r = this.r; this.p = this.p.filter((p) => { p.t += dt; const k = 1 - p.t / p.life; if (k <= 0) return false; if (p.drag) { const d = Math.exp(-dt * p.drag); p.vx *= d; p.vy *= d; } p.x += p.vx * dt; p.y += p.vy * dt; p.vz -= p.g * dt; p.z += p.vz * dt; if (p.floor && p.z < 0) { p.z = 0; p.vz *= -.38; p.vx *= .6; p.vy *= .5; } const a = Math.min(1, k * 2.5), al = ((p.c >>> 24) * a) << 24 >>> 0, c = ((p.c & 0xffffff) | al) >>> 0; if (p.n) r.spr(p.add ? r.F : r.A, p.n, p.x, p.y - p.z, c, p.add ? { mode: 3 } : undefined); else r.rect(p.add ? r.F : r.A, Math.round(p.x), Math.round(p.y - p.z - p.s), p.s, p.s, c, p.add ? 3 : 0); return true; });
    this.rings = this.rings.filter((g) => { g.t += dt; const k = g.t / g.life; if (k >= 1) return false; const q = lerp(g.r0, g.r1, 1 - (1 - k) ** 3), f = this.art.fr['x/ring'], T = this.art.size, a = (((g.c >>> 24) * (1 - k)) << 24 | (g.c & 0xffffff)) >>> 0; r.F.quad(g.x - q, g.y - q * .62, g.x + q, g.y - q * .62, g.x - q, g.y + q * .62, g.x + q, g.y + q * .62, f[1] / T, f[2] / T, (f[1] + f[3]) / T, (f[2] + f[4]) / T, a, 3 << 16); return true; });
  }
  coinz(dt, real) {
    const r = this.r; this.coins = this.coins.filter((c) => { c.t += real; if (c.t < 0) return true; if (!c.st) { c.x += c.vx * real; c.vz -= 330 * real; c.z += c.vz * real; if (c.z < 0) { c.z = 0; c.vz *= -.45; c.vx *= .5; } if (c.t > c.w) { c.st = 1; c.t2 = 0; c.sx = c.x; c.sy = c.y - c.z; } }
      else { c.t2 += real * (1.5 + c.t2); const k = Math.min(1, c.t2), e = k * k, h = c.n === 'x/gem' ? this.hud.gem : c.n === 'x/stone' ? this.hud.stone : this.hud.gold; const T = h || { x: 20, y: 10 }; const x = lerp(c.sx, T.x, e), y = lerp(c.sy, T.y, e) - Math.sin(PI * k) * 26; r.spr(r.N, c.n || `x/coin${Math.floor(this.t * 12 + c.ph) % 4}`, x, y); if (k >= 1) { this.onCoin?.(c.n); return false; } return true; }
      r.spr(r.A, 'x/shade', c.x, c.y, rgba(18, 10, 32, .3), { sx: .16, sy: .07, free: true }); r.spr(r.N, c.n || `x/coin${Math.floor(this.t * 10 + c.ph) % 4}`, c.x, c.y - 4 - c.z); return true; });
  }
  /** 날리는 단풍: 사방으로 이어지는 128칸 타일 96장(70ms)을 화면에 깔고 땅에 붙인다(b.scroll) */
  fall(b) {
    const r = this.r, f = Math.floor(this.t * 1000 / 70) % 96, q = 128; if (!r.tex[3]) return;
    const x0 = -Math.round(b.scroll % q * r.S) / r.S;
    for (let y = 0; y < this.vh; y += q) for (let x = x0; x < this.vw; x += q) r.layer(r.A, 3, f % 8 * q, (f >> 3) * q, q, q, x, y, 0);
  }
  ambient(dt, B, b) {
    if (FALL[B.pt]) return GO.moving(this) && !this.mv.sw ? 0 : this.fall(b);
    const r = this.r, vw = this.vw + 30, vh = this.vh, k = B.pt; for (const p of this.amb) { p.ph += dt; const c = hexc(B.pc[p.c % B.pc.length], k === 'dust' ? .5 : .85); p.x -= (b.sv * .8 * p.z + (k === 'dust' ? 26 : 14)) * dt; if (k === 'ember' || k === 'fly') { p.y -= (k === 'ember' ? 20 : 4) * p.v * dt; p.x += Math.sin(p.ph * 1.7) * 10 * dt; } else p.y += (k === 'dust' ? 2 : 13) * p.v * dt; if (p.x < -15) { p.x += vw; p.y = R() * vh; } if (p.y > vh + 6) { p.y = p.y > vh + 30 ? R() * vh : -6; /* 메뉴가 올라와 한꺼번에 가려진 것이 위에 줄지어 나오지 않게 */ p.x = R() * vw; } if (p.y < -8) { p.y = vh; p.x = R() * vw; }
      const x = p.x + Math.sin(p.ph * 2) * 4, y = p.y; if (k === 'ember') { r.rect(r.F, Math.round(x), Math.round(y), p.z > 1 ? 2 : 1, p.z > 1 ? 2 : 1, c, 3); } else if (k === 'fly') { const a = .4 + .6 * Math.max(0, Math.sin(p.ph * 1.3)); r.glow(x, y, 5 * p.z, hexc(B.pc[p.c % 2], .55 * a)); r.rect(r.F, Math.round(x), Math.round(y), 1, 1, hexc('#ffffff', a), 3); } else if (k === 'dust') r.rect(r.F, Math.round(x), Math.round(y), p.z > 1 ? 2 : 1, 1, c, 3); else r.spr(r.A, 'x/petal', x, y, c, { rot: Math.floor(p.ph * 3) * PI / 4 }); }
  }
  /** 치명타와 큰 숫자는 하얗게 크게 떠서 잔상을 끈다 */
  numbers(dt) {
    const r = this.r, put = (n, t, px, c, a) => { const [x, y] = fly(n, t), z = px / r.S; r.text(r.N, n.s, n.x + x, n.y - y - 5 * z, ((c & 0xffffff) | Math.round(a * 255) << 24) >>> 0, z); };
    this.nums = this.nums.filter((n) => {
      const t = n.t += dt, k = t / n.life, B = !n.lo && (n.cr || n.sc >= .85); if (k >= 1) return false; const p = Math.max(n.lo ? 1 : 2, Math.round(n.sc * (n.lo ? 1 : .88) * r.S));
      if (B && !n.still && t < .5) for (let q = n.cr > 1 ? 3 : 2; q; q--) if (t > q * .035) put(n, t - q * .035, p, n.c, .42 - q * .1);
      put(n, t, p + (B && t < .05 ? 1 : 0), t < .04 ? W : n.c, k > .85 ? (1 - k) / .15 : 1); return true;
    });
  }
  diamond() { const r = this.r, k = this.trans < .5 ? this.trans * 2 : 2 - this.trans * 2, s = 18, inn = this.trans < .5; for (let y = -1; y <= this.vh / s + 1; y++) for (let x = -1; x <= this.vw / s + 1; x++) { const o = (x / (this.vw / s)) * .55, q = cl((inn ? k * 1.55 - o : k * 1.55 - (.55 - o)), 0, 1) * s * 1.05; if (q <= 0) continue; const cx = x * s + (y & 1 ? s / 2 : 0), cy = y * s; r.poly(r.N, [cx, cy - q, cx + q, cy, cx - q, cy, cx, cy + q], INK); } }
}
/** 받아서 blob 으로 읽는다 — 어떤 화면 안에서도 그림 데이터를 꺼낼 수 있게 */
export const loadImg = (u) => fetch(u).then((r) => { if (!r.ok) throw new Error(u); return r.blob(); }).then((b) => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = URL.createObjectURL(b); }));
const real60 = (d) => Math.min(1, d * 60);
