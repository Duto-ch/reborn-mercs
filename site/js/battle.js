// 전투 규칙 — 그리기와 떨어져 있어 브라우저 없이도 돌릴 수 있다 (밸런스 시뮬레이션용)
import * as D from './data.js';
const { STG, STYLES } = D, R = Math.random, cl = (v, a, b) => v < a ? a : v > b ? b : v, pick = (a) => a[Math.floor(R() * a.length)];
export const LANE = 58, BX = 168;
/** 공격 한 번의 [전체, 맞는 순간부터 남은] 시간(초). 앞은 일반 몬스터, 뒤는 보스. 공격 그림(view.js 의 swing)도 이 시간을 따른다 */
export const SWING = [[.6, .2], [.72, .24]];
export class Battle {
  constructor(st, fx, vw = () => 226) { this.st = st; this.fx = fx; this.vw = vw; this.h = []; this.m = []; this.pj = []; this.scroll = 0; this.sv = 0; this.t = 0; this.chain = 0; this.chainT = -9; this.gobT = 45 + R() * 30; this.gob = null; this.tapT = 0; this.combo = 0; this.comboT = 0; this.fev = 0; this.fevT = 0; this.ram = null; this.wait = []; this.waitT = 0; this.begin(); }
  // ── 원정 ── md 가 있으면 본편 대신 그 원정을 싸운다. { k: 'dun' | 'col' | 'tow', i: 탑 번호, f: 층이나 판, w: 주 번호 }
  /** 몬스터 세기가 본편 몇 번째 칸만큼인가 */
  get n() { const m = this.md; return !m ? this.st.s.cur : m.k === 'dun' ? D.dunE(m.f) : m.k === 'col' ? D.colE(m.f) : m.k === 'bnt' ? D.bntE(m.f) : D.towE(m.f); }
  /** 골드, 경험치, 강화석을 어느 칸 기준으로 주나. 원정에서 본편보다 앞서 벌지는 못한다 */
  get rn() { return this.md ? Math.min(this.n, this.st.s.best + (this.md.k === 'dun' ? 2 : 0)) : this.n; }
  get rk() { return this.md?.k === 'dun' ? 1.5 : 1; }
  get bio() { const m = this.md; return !m ? STG.bio(this.n) : m.k === 'dun' ? D.DUN[(m.f - 1) % 5] : m.k === 'col' ? { ...D.ARENA, ...(({ boss, bn, weak }) => ({ boss, bn, weak }))(D.colFoe(m.f, m.w)) } : m.k === 'bnt' ? D.BIOMES[m.i] : D.TOWER[m.i]; }
  get hasB() { const m = this.md; return !m ? STG.boss(this.n) : m.k !== 'tow' || m.f % 5 === 0; }
  get waves() { return this.md?.k === 'bnt' ? 1 : this.md?.k === 'tow' && !this.hasB ? 2 : D.WAVES; }
  /** 이번 원정의 편성 조건 */
  rule(m = this.md) { return !m ? {} : m.k === 'tow' ? { ban: D.TOWER[m.i].ban } : m.k === 'col' ? { weak: D.colFoe(m.f, m.w).weak } : {}; }
  enter(k, i = 0) {
    const s = this.st.s; this.st.week(); const f = k === 'dun' ? s.dun.cur : k === 'col' ? s.wk.col : k === 'bnt' ? (s.bnt[i = D.bntOf()] || 0) + 1 : s.wk.tow[i]; if (!this.st.open(k) || f > (k === 'col' ? D.COL_MAX : k === 'tow' ? D.TOW_MAX : 1e9)) return false;
    this.md = { k, i, f, w: s.wk.w }; this.combo = 0; this.gob = null; this.lineup(); this.begin(); return true;
  }
  lineup() { this.st.mp = this.st.team(this.md.k + (this.md.k === 'tow' ? this.md.i : ''), this.rule()); this.st.calc(); }
  leave() { if (!this.md) return; this.md = null; this.st.mp = null; this.st.calc(); this.combo = 0; this.begin(); }
  // ── 편성·스테이지 ──
  layout() {
    const C = this.st.art.chars, p = this.st.party.map((i) => ({ i, S: STYLES[C[i].st] })), F = p.filter((o) => o.S.melee), B = p.filter((o) => !o.S.melee), pos = {};
    const put = (l, x) => l.forEach((o, k) => { const d = k - (l.length - 1) / 2; pos[o.i] = [x - Math.abs(d) * 7 + (l.length === 1 ? 0 : (k % 2) * (l.length > 4 ? 15 : 3)), LANE * .52 + d * (l.length > 4 ? 11 : l.length > 3 ? 14 : 22)]; }); put(F, 68); put(B, F.length ? 32 : 54); return pos;
  }
  refresh(full) {
    const pos = this.layout(), C = this.st.art.chars, old = Object.fromEntries(this.h.map((h) => [h.id, h]));
    this.h = this.st.party.map((id) => { const c = C[id], u = this.st.unit(id), o = old[id], cdm = cl((c.sk.cd || 12) * .9, 8, 16) * this.st.m.cool * (1 - (u.own.cool || 0)); const h = o || { id, c, S: STYLES[c.st], x: pos[id][0] - 90, y: pos[id][1], at: R() * .5, an: 0, ad: 0, hitAt: 0, flash: 0, kb: 0, hop: 0, cd: this.st.s.top < 2 && !this.st.s.cnt.skill ? 0 : cdm * (.35 + R() * .3), /* 처음 켜면 바로 스킬을 눌러 볼 수 있다 */ buf: [], dead: 0, ph: R() * 9, face: 1 }; const r = o && !full ? o.hp / o.max : 1; Object.assign(h, u, { max: u.hp, hp: Math.max(.1, u.hp * r), fx: pos[id][0], fy: pos[id][1], cdm }); if (o && o.dead && !full) h.hp = 0; if (full) { h.dead = 0; h.buf = []; h.pois = h.ice = h.rev = 0; if (u.own.start) h.cd = Math.min(h.cd, cdm * (1 - Math.min(1, u.own.start))); } return h; });
  }
  begin(keep) { this.ramEnd(); this.refresh(true); this.m = []; this.pj = []; this.wave = 0; this.boss = null; this.bt = 0; this.phase = 'march'; this.pt = keep ? .4 : 1; this.fx.stage?.(this.n, keep); }
  mob(k, x, y, o = {}) { const n = this.n, v = .9 + R() * .2, w = this.st.art.mons[k]; const hp = STG.hp(n) * v * (o.hp || 1) * (this.md || o.boss ? 1 : STG.early(n)); const m = { k, x, y, w: w[0], h: w[1], hp, max: hp, atk: STG.atk(n) * (o.atk || 1), at: .5 + R(), wind: 0, spd: 24 + R() * 11, ph: R() * 9, flash: 0, kb: 0, slow: 0, sf: 1, stun: 0, vul: 0, vf: 1, dot: 0, df: 0, dt: 0, fly: D.FLY[k] || 0, hop: D.HOP[k], g: o.g || 1, elite: o.elite || 0, boss: 0, born: 0, ...o.set }; this.m.push(m); return m; }
  spawn() {
    this.mt = 60; const n = this.n, B = this.bio, col = this.md?.k === 'col', X = this.vw() + 14; this.wave++;
    if (this.hasB && this.wave === this.waves) { this.boss = this.mob(B.boss, X + 40, LANE * .56, { hp: col ? 45 : 20, atk: col ? 2.2 : 1.7, g: 14, set: { boss: 1, spd: 34, fly: 0, hop: 0, ch: 6, cht: 0, charge: 0 } }); this.boss.tr = B.boss; if (B.weak) this.boss.weak = D.WEAK[(this.st.traits(this.st.party).find((t) => t.k === B.weak)?.l ?? -1) + 1]; this.boss.sum = 5; if (B.boss === 'b_lion') this.boss.shd = this.boss.shm = this.boss.max * .14; this.bt = D.BOSS_TIME; this.fx.boss?.(this.boss, B); return; }
    const c = STG.count(n, this.wave), el = !this.hasB && this.wave === this.waves ? 0 : -1;
    for (let i = 0; i < c; i++) { const e = i === el; this.mob(pick(B.mons), X + (i % 3) * 24 + Math.floor(i / 3) * 30 + R() * 10, cl((i * 23.7 + R() * 12) % LANE, 3, LANE - 2), e ? { hp: 4, atk: 1.5, g: 5, elite: 1 } : {}); }
  }
  alive() { return this.m.filter((m) => m.hp > 0); }
  // ── 매 프레임 ──
  step(dt) {
    const W = this.vw(), k = W / (this.W || W); this.W = W; if (k !== 1) for (const o of [...this.h, ...this.m, ...this.pj, ...(this.gob ? [this.gob] : [])]) o.x *= k; // 메뉴를 내리거나 창을 바꿔 전장 폭이 달라지면 같이 옮긴다. 안 옮기면 화면 밖에 남는다
    this.t += dt; const L = this.alive(), up = this.h.filter((h) => !h.dead);
    this.sv += ((this.phase === 'march' ? 84 : 0) - this.sv) * Math.min(1, dt * (this.phase === 'march' ? 5 : 9)); const ds = this.sv * dt; this.scroll += ds;
    if (this.phase === 'march') { this.pt -= dt; if (this.pt <= 0 && !L.length) this.spawn(); for (const m of L) { m.x -= ds; } if (L.length && Math.min(...L.map((m) => m.x - m.w / 2)) < this.vw() - (this.boss ? 78 : 52)) { this.phase = this.boss ? 'meet' : 'fight'; this.mt = this.boss ? 4 : this.mt; } }
    if (this.phase === 'meet' && ((this.mt -= dt) <= 0 || !this.fx.intro?.(this.boss))) this.phase = 'fight'; // 보스가 땅에 내려와 소개가 끝날 때까지 서로 때리지 않는다(길어도 4초)
    if (this.phase === 'fight') {
      if (this.md && L.length && !this.boss && (this.mt -= dt) <= 0) return this.lose(1); // 원정은 한 무리에 60초
      if (this.boss && this.boss.hp > 0) { this.bt -= dt; if (this.bt <= 0) return this.lose(1); }
      if (!L.length && this.ram && this.wave < this.waves - this.hasB) this.spawn(); // 돌격 중에는 다음 무리가 바로 들어온다
      else if (!L.length && !this.m.some((m) => m.boss && m.hp > 0)) { if (this.wave >= this.waves) this.clear(); else { this.phase = 'march'; this.pt = .55; for (const h of up) h.hp = Math.min(h.max, h.hp + h.max * .14); this.fx.wave?.(this.wave); } }
      else if (!up.length) return this.lose(0);
    }
    for (const h of this.h) this.hero(h, dt, L); for (const m of this.m) this.mon(m, dt, up); this.m = this.m.filter((m) => m.hp > 0);
    for (const p of this.pj) this.shot(p, dt); this.pj = this.pj.filter((p) => !p.end);
    if (this.st.s.opt.auto && this.phase === 'fight' && L.length && !this.ram && this.t - this.chainT > .45) { if (this.ramLv > 1 && (this.boss || L.length > 1)) this.charge(false); const h = this.h.find((q) => !q.dead && q.cd <= 0); if (h && !(h.c.sk.buff && L.length < 2 && !this.boss)) this.cast(this.h.indexOf(h), false); }
    const calm = this.phase !== 'fight' || !L.length || this.ram; if (this.chain && calm) this.chainT += dt; // 때릴 적이 없는 동안에는 연계 시간이 흐르지 않는다
    if (this.wait.length && !calm && this.t >= this.waitT) { const h = this.wait[0]; if (h.dead || !(h.cd > 0) || !this.h.includes(h)) { this.wait.shift(); if (this.cast(this.h.indexOf(h), true)) this.waitT = this.t + .18; } }
    if (this.chain && this.t - this.chainT > 2.8) { this.chain = 0; this.fx.chain?.(0); }
    if (this.due && this.phase === 'fight') this.allAttack();
    this.goblin(dt); this.heatStep(dt);
  }
  buff(h, k) { let v = 0; for (const b of h.buf) v += b[k] || 0; return v; }
  hero(h, dt, L) {
    h.flash = Math.max(0, h.flash - dt * 6); h.kb *= Math.exp(-dt * 12); h.hop = Math.max(0, h.hop - dt * 2.4); h.buf = h.buf.filter((b) => (b.t -= dt) > 0); if (h.cd > 0) h.cd -= dt * (h.dead ? 0 : 1); if (h.dead) { h.dead += dt; return; }
    if (h.ice > 0) h.ice -= dt; if (h.pois > 0) { h.pois -= dt; h.pt = (h.pt || 0) + dt; if (h.pt > 1) { h.pt = 0; this.wound(h, h.pd, null); if (h.dead) return; } }
    if (h.ball) return this.ball(h, dt); if (this.st.m.regen) h.hp = Math.min(h.max, h.hp + h.max * this.st.m.regen * dt);
    let tx = h.fx, ty = h.fy, T = null; const fight = this.phase === 'fight' && L.length;
    if (fight) { let bd = 1e9; for (const m of L) { if (m.hp <= 0 || m.x > this.vw() - 18) continue; const d = Math.abs(m.x - m.w * .35 - h.x) + Math.abs(m.y - h.y) * (h.S.melee ? 1.1 : .35) - (m === h.tg ? 14 : 0); if (d < bd) { bd = d; T = m; } } h.tg = T; if (T && h.S.melee) { tx = Math.min(T.x - T.w * .32 - 9, this.vw() - 58); ty = cl(T.y + (T.boss ? (h.fy - LANE * .5) * .7 : 1), 0, LANE); } else if (T) { // 뒷줄은 닿는 자리에 머문다. 사거리를 벗어나면 다가가고, 적이 코앞까지 오면 그만큼만 물러난다
      const r = T.x - h.x, g = h.S.rng; if (r > g + 8) h.go = 1; else if (r <= g - 6) h.go = 0; ty = h.fy; tx = h.go ? Math.max(h.x, T.x - g + 6) : r < g * .6 ? Math.min(h.x, Math.max(h.fx, T.x - g * .6)) : h.x; } else { tx = h.x; ty = h.y; } }
    const dx = tx - h.x, dy = ty - h.y, d = Math.hypot(dx, dy), sp = (this.phase === 'march' ? 62 : 96) * dt; h.mv = d > 2.5; if (h.S.melee ? h.an <= 0 : h.mv || !fight) { if (d > sp) { h.x += dx / d * sp; h.y += dy / d * sp * .9; } else { h.x = tx; h.y = ty; } }
    h.face = fight && h.mv && h.an <= 0 && dx < -14 ? -1 : 1; const q = 1 + this.buff(h, 'rate') + (this.fevT > 0 ? D.FEVER.rate : 0);
    if (h.an > 0) { h.an -= dt * h.as; if (h.pend && h.an <= h.ad * (1 - h.hitF)) { h.pend = 0; this.strike(h); } } h.at -= dt * q;
    if (T && h.at <= 0 && h.an <= 0 && (h.S.melee ? d < 7 : T.x - h.x <= h.S.rng + 8)) { const c = h.c, tot = c.atk.reduce((a, _, i) => a + (c.ams[i] ?? c.ams[0]), 0) / 1000; h.at = 1 / h.rate; h.ad = tot; h.an = tot; h.as = Math.max(1, tot / (.86 / (h.rate * q))); h.hitF = c.hit / c.atk.length; h.pend = 1; h.aim = T; this.fx.wind?.(h, tot * h.hitF / h.as); }
  }
  strike(h) {
    let T = h.aim; if (!T || T.hp <= 0) T = this.alive()[0]; if (!T) return; const dmg = h.atk * (1 + this.buff(h, 'dmg')); this.fx.swing?.(h, T);
    if (h.S.melee) { this.hurt(T, dmg, h, { kind: 'melee' }); if (h.c.tr.splash) for (const m of this.alive()) if (m !== T && Math.hypot(m.x - T.x, m.y - T.y) < 26) this.hurt(m, dmg * .4, h, { kind: 'melee', small: 1 }); }
    else this.pj.push({ x: h.x + 10, y: h.y, z: D.muzzle(h), T, h, dmg, st: h.c.st, at: h.c.at, v: h.c.st === 'heavy' ? 420 : h.c.st === 'bow' ? 270 : 165, t: 0, wob: R() * 6 });
    if (h.c.st === 'aid') { const w = this.h.filter((q) => !q.dead).sort((a, b) => a.hp / a.max - b.hp / b.max)[0]; if (w && w.hp < w.max * .98) this.heal(w, h.max * .055 + w.max * .02); }
  }
  shot(p, dt) {
    p.t += dt; if (p.T.hp <= 0) { const a = this.alive(); let b = null, bd = 60; for (const m of a) { const d = Math.hypot(m.x - p.x, m.y - p.y); if (d < bd) { bd = d; b = m; } } if (b) p.T = b; else { p.end = 1; return; } }
    const T = p.T, dx = T.x - T.w * .15 - p.x, dy = T.y - p.y, d = Math.hypot(dx, dy), s = p.v * dt; p.a = Math.atan2(dy, dx); p.z += ((T.fly + T.h * .42) - p.z) * Math.min(1, dt * 5);
    if (d <= s + 3) { p.end = 1; const o = { kind: p.st }; this.hurt(T, p.dmg, p.h, o); const S = p.h.S, tr = p.h.c.tr; if (S.splash || tr.splash) { this.fx.burst?.(T, p.at); for (const m of this.alive()) if (m !== T && Math.hypot(m.x - T.x, (m.y - T.y) * 1.3) < (S.splash || 18)) this.hurt(m, p.dmg * .55, p.h, { kind: p.st, small: 1 }); } if (tr.slow) { T.slow = tr.slow[1]; T.sf = 1 - tr.slow[0]; } if (tr.dot) { T.dot = Math.max(T.dot, tr.dot[1]); T.df = Math.max(T.df * (T.dot > 0), p.dmg * tr.dot[0] * .5); T.dh = p.h; } if (tr.vuln) { T.vul = tr.vuln[1]; T.vf = Math.max(T.vf, 1 + tr.vuln[0]); } if (tr.stun && !T.boss && R() < tr.stun[0]) T.stun = tr.stun[1]; } else { p.x += dx / d * s; p.y += dy / d * s; }
  }
  /** 피해 기록: 1초 칸 60개에 용병마다 [기본 공격, 스킬, 돌격, 총공격]. 남은 체력을 넘는 피해는 세지 않는다 */
  log(id, k, v) { const t = Math.floor(this.t), L = this.rec ||= []; let c = L.at(-1); if (c?.t !== t) { L.push(c = { t, d: {} }); while (L[0].t <= t - 60) L.shift(); } (c.d[id] ||= [0, 0, 0, 0])[k] += v; }
  report() { const L = (this.rec || []).filter((c) => c.t > this.t - 60), sec = L.length ? Math.max(1, this.t - L[0].t) : 1, R = this.h.map((h) => { const k = [0, 0, 0, 0]; for (const c of L) c.d[h.id]?.forEach((v, i) => k[i] += v); return { h, k, n: k[0] + k[1] + k[2] + k[3] }; }).sort((a, b) => b.n - a.n), sum = R.reduce((a, r) => a + r.n, 0); return { R, sec, sum, top: R[0]?.n || 1 }; }
  hurt(m, dmg, h, o = {}) {
    if (m.hp <= 0 || (m.boss && this.phase !== 'fight')) return; const M = this.st.m, x = h.own || {}, cr = !o.dot && R() < h.crit ? 1 + (R() < M.sc) : 0; let v = dmg * (.93 + R() * .14) * M.vuln * (m.vul > 0 ? m.vf : 1) * (m.boss || m.elite ? M.boss * (h.c.tr.bossMult || 1) * (1 + (x.boss || 0)) : 1); if (o.skill) v *= M.skill * (1 + (x.skill || 0)); if (cr) v *= M.cdmg + (x.cdmg || 0); if (cr > 1) v *= M.sd; if (m.weak) v *= m.weak; if (m.hp >= m.max) v *= 1 + M.first + (x.first || 0); if (m.hp < m.max * .3) v *= 1 + M.low + (x.low || 0); if (o.kind === 'ram') v *= 1 + M.ramx;
    if (!o.skill && !o.dot && !o.small && h.c.st && o.kind !== 'ram' && o.kind !== 'tap') { const dx = M.dotx + (x.dotx || 0), sp = M.stunp + (x.stunp || 0), db = M.dbl + (x.dbl || 0); if (dx) { m.dot = Math.max(m.dot, 3); if (h.atk * dx > m.df) { m.df = h.atk * dx; m.dh = h; } } if (sp && !m.boss && R() < sp) m.stun = Math.max(m.stun, 1); if (db && !o.dbl && R() < db) this.later(.12, () => this.hurt(m, dmg, h, { kind: o.kind, dbl: 1 })); }
    if (!m.boss && !m.elite && h.c.tr.execute && m.hp / m.max < h.c.tr.execute) v = Math.max(v, m.hp); if (m.shd > 0) { const a = Math.min(m.shd, v); m.shd = o.kind === 'ram' ? 0 : m.shd - a; v -= a * .85; if (m.shd <= 0) this.fx.shield?.(m); } m.hp -= v; m.flash = 1; if (!o.dot && !o.small) this.addCombo(o.kind === 'ram'); if (!m.boss) m.kb = Math.max(m.kb, (cr ? 5 : 2.4) / (m.elite ? 2 : 1)); this.dealt = (this.dealt || 0) + v; if (o.kind !== 'tap') this.log(h.id, o.kind === 'all' ? 3 : o.kind === 'ram' ? 2 : o.skill ? 1 : 0, Math.min(v, m.hp + v)); this.fx.hit?.(m, v, cr, h, o); if (m.hp <= 0) this.kill(m, h);
  }
  kill(m, h) {
    const n = this.rn, rk = this.rk, s = this.st.s, g = STG.gold(n) * rk * m.g * this.st.m.gold * (.9 + R() * .2) * (this.fevT > 0 ? D.FEVER.gold : 1); s.gold += g; this.st.count('kill'); this.st.addExp(STG.exp(n) * rk * m.g); let sto = 0; if (m.boss || m.elite || R() < .16) { sto = Math.max(1, Math.round(STG.stone(n) * rk * (m.boss ? 12 : m.elite ? 2.5 : 1) * this.st.m.stone)); s.stone += sto; } this.fx.die?.(m, g, sto, h); if (!this.md && this.st.gate('forge') && (!Object.keys(s.items).length || R() < D.DROP[m.boss ? 2 : m.elite ? 1 : 0])) this.fx.drop?.(this.st.gain(...D.rollDrop(n), n), m); /* 첫 장비는 바로 나온다 */ for (const q of this.h) { const l = this.st.m.leech + (q.own.leech || 0); if (l) this.heal(q, q.max * l); } if (m.boss) { this.bt = 0; this.pj = []; for (const q of this.m) if (q !== m) q.hp = 0; }
  }
  heal(h, v) { if (h.dead) return; v = Math.min(v, h.max - h.hp); if (v <= 0) return; h.hp += v; this.fx.heal?.(h, v); }
  // ── 몬스터 ──
  mon(m, dt, up) {
    m.born += dt; m.flash = Math.max(0, m.flash - dt * 7); if (m.kb > .05) { if (!m.boss) m.x += m.kb * dt * 14; m.kb *= Math.exp(-dt * 11); } if (m.hp <= 0) return;
    if (m.vul > 0) m.vul -= dt; else m.vf = 1; if (m.dot > 0) { m.dot -= dt; m.dt += dt; if (m.dt > .5) { m.dt = 0; this.hurt(m, m.df * .5, m.dh, { dot: 1 }); if (m.hp <= 0) return; } } else m.df = 0;
    if (this.ram) { const X = this.vw() - 12 - m.w * .5; if (m.x > X) m.x = Math.max(X, m.x - 170 * dt); return; } if (m.stun > 0) { m.stun -= dt; m.wind = 0; return; } if (this.phase !== 'fight') return; const k = m.slow > 0 ? (m.slow -= dt, m.sf) : 1; let T = null, bd = 1e9; for (const h of up) { if (h.dead) continue; const d = m.x - h.x + Math.abs(h.y - m.y) * .4 - (h.S.melee ? 16 : 0); if (d < bd) { bd = d; T = h; } } if (!T) return; m.tg = T;
    if (m.boss) return this.bossAI(m, dt * k, up, T);
    const gap = m.w * .32 + 10, dx = m.x - T.x; if (m.wind > 0) { m.wind -= dt * k; if (m.wind <= SWING[0][1] && !m.done) { m.done = 1; this.wound(T, m.atk, m); } if (m.wind <= 0) { m.wind = 0; m.at = 1.13 + R() * .5; } }
    else if (dx > gap) { m.x -= m.spd * k * dt; if (dx < 46) m.y += cl(T.y - m.y, -1, 1) * dt * 12; m.mv = 1; } else { m.mv = 0; m.at -= dt * k; if (m.at <= 0) { m.wind = SWING[0][0]; m.done = 0; } }
    for (const q of this.m) if (q !== m && !q.boss && Math.abs(q.x - m.x) < 13 && Math.abs(q.y - m.y) < 8) { const s = m.y >= q.y ? 1 : -1; m.y = cl(m.y + s * dt * 14, 0, LANE); }
  }
  bossAI(m, dt, up, T) {
    const X = this.vw() - 14 - m.w * .5; if (m.x > X + 1) { m.x -= m.spd * dt; m.mv = 1; return; } m.mv = 0; m.ch -= dt; const f = m.hp / m.max, small = (k, n) => { for (let i = 0; i < n; i++) this.mob(k, m.x - m.w * .3 - R() * 26, cl(6 + R() * (LANE - 8), 3, LANE), { hp: .8, atk: .6, g: .4 }); this.fx.summon?.(m); };
    if (m.tr === 'b_slime') { if (f < .62 && !m.s1) { m.s1 = 1; small('slime', 3); } if (f < .32 && !m.s2) { m.s2 = 1; small('slime', 4); } } else if (m.tr === 'b_lich') { m.sum -= dt; if (m.sum <= 0 && this.m.length < 7) { m.sum = 7; small('skeleton', 2); } } else if (m.tr === 'b_treant') { m.hp = Math.min(m.max, m.hp + m.max * .011 * dt); if (R() < dt * 5) this.fx.regen?.(m); } else if (m.tr === 'b_abyss' || m.tr === 'b_succubus') { m.sum -= dt; if (m.sum <= 0) { m.sum = 6.5; const h = pick(up); h.cd = Math.max(h.cd, 0) + 5; this.fx.silence?.(h, m); } } else if (m.tr === 'b_lava') { m.sum -= dt; if (m.sum <= 0) { m.sum = 1; for (const h of up) if (h.S.melee) this.wound(h, m.atk * .22, m); this.fx.burn?.(m); } } else if (m.tr === 'b_demon' && f < .4 && !m.rage) { m.rage = 1; m.atk *= 1.7; this.fx.rage?.(m); }
    if (m.charge > 0) { m.charge -= dt; if (m.charge <= 0) { m.charge = 0; this.fx.slam?.(m); for (const h of up) { this.wound(h, m.atk * 2.6, m, 1); if (m.tr === 'b_dragon' && !h.dead) { h.cd = Math.max(0, h.cd) + 3; h.ice = 2.4; } } m.ch = 7.5 + R() * 2; m.at = 1.2; } return; }
    if (m.ch <= 0 && !m.wind) { m.charge = m.cht = 1.35; this.fx.charge?.(m); return; }
    if (m.wind > 0) { m.wind -= dt; if (m.wind <= SWING[1][1] && !m.done) { m.done = 1; this.wound(T, m.atk, m); if (m.tr === 'b_scorpion' || m.tr === 'b_bull') { T.pois = 6; T.bleed = m.tr === 'b_bull'; /* 출혈: 맹독과 세기는 같고 보이는 것만 다르다 */ T.pd = m.atk * .16; } const o = up.find((h) => h !== T && Math.abs(h.y - T.y) < 26 && h.S.melee); if (o) this.wound(o, m.atk * .7, m); } if (m.wind <= 0) { m.wind = 0; m.at = 1.28; } } else { m.at -= dt; if (m.at <= 0) { m.wind = SWING[1][0]; m.done = 0; } }
  }
  wound(h, v, m, heavy) { if (h.dead) return; v *= (.9 + R() * .2) * this.st.m.guard * (1 - (h.own.guard || 0)); h.hp -= v; h.flash = 1; h.kb = heavy ? 8 : 4; this.fx.wound?.(h, v, m, heavy); const M = this.st.m, th = M.thorn + (h.own.thorn || 0), rv = Math.min(1, M.revive + (h.own.revive || 0)); if (th && m && m.hp > 0) this.hurt(m, h.atk * th, h, { kind: 'thorn', small: 1 }); if (h.hp <= 0 && rv && !h.rev) { h.rev = 1; h.hp = h.max * rv; this.fx.heal?.(h, h.hp); } if (h.hp <= 0) { h.hp = 0; h.dead = .001; h.an = 0; h.ball = null; this.fx.fall?.(h); } }

  // ── 스킬·연계 ──
  /** 스킬 버튼을 눌렀을 때. 준비됐는데 지금 못 쓰면(무리 사이, 돌격 중, 곧 준비됨) 예약해 두고 쓸 수 있게 되는 대로 차례로 쓴다 */
  use(i) { const h = this.h[i]; if (this.cast(i, true)) return true; if (!h || h.dead || h.cd > .4) return false; if (!this.wait.includes(h)) this.wait.push(h); return true; }
  cast(i, man) {
    const h = this.h[i]; if (!h || h.dead || h.cd > 0 || h.ball || this.phase !== 'fight') return false; const L = this.alive(); if (!L.length) return false; const M = this.st.m; h.cd = h.cdm; h.hop = 1; this.heat(D.FEVER.skill);
    if (man) { this.chain = this.t - this.chainT < 2.8 ? this.chain + 1 : 1; this.st.count('skill'); this.st.count('chain', this.chain, true); this.fx.chain?.(this.chain); } else if (this.chain) { this.chain = 0; this.fx.chain?.(0); } this.chainT = this.t; const mul = (man ? 1.25 : 1) + Math.max(0, this.chain - 1) * M.chain;
    const sk = h.c.sk, f = sk.fx || {}, A = sk.area, d = h.atk * (1 + this.buff(h, 'dmg')) * mul; const pr = L.slice().sort((a, b) => b.boss - a.boss || b.elite - a.elite || b.hp - a.hp)[0]; let T = [];
    if (A) { if (A.type === 'single') T = [pr]; else if (A.type === 'multi') for (let k = 0; k < A.n; k++) T.push(L[k % L.length]); else if (A.type === 'circle') T = L.filter((m) => Math.hypot(m.x - pr.x, m.y - pr.y) < A.r * .5); else T = L.slice(0, A.max || 15); }
    this.fx.cast?.(h, sk, T, pr, this.chain);
    this.later(D.SKILL_HIT[sk.id] || .34, () => {
      T.forEach((m, k) => this.later(A.type === 'multi' ? k * .06 : 0, () => { if (m.hp <= 0) { if (A.type !== 'multi') return; m = pick(this.alive()); if (!m) return; } if (f.vuln) { m.vul = f.vuln[1]; m.vf = Math.max(m.vf, 1 + f.vuln[0]); } if (f.slow) { m.slow = f.slow[1]; m.sf = 1 - f.slow[0]; } if (f.stun) m.stun = Math.max(m.stun, f.stun * (m.boss ? .5 : 1)); if (f.push && !m.boss) m.kb = f.push / 5; if (f.dot) { m.dot = f.dot[1]; m.df = Math.max(m.df, d * f.dot[0]); m.dh = h; } if (f.dmg) this.hurt(m, d * f.dmg * .62 * (m.boss ? f.bossMult || 1 : 1), h, { skill: 1 }); else if (!f.execute) this.hurt(m, d * 3, h, { skill: 1 }); if (f.execute && m.hp > 0) { if (!m.boss && !m.elite && m.hp / m.max < f.execute[0] + .15) this.hurt(m, m.hp * 1.2, h, { skill: 1 }); else this.hurt(m, d * 30 * f.execute[0] / (A.type === 'multi' ? 5 : 1), h, { skill: 1 }); } }));
      if (sk.buff) for (const q of this.h) if (!q.dead && (sk.buff.scope !== 'self' || q === h)) q.buf.push({ dmg: (sk.buff.dmg || 0) * mul * 1.4, rate: (sk.buff.rate || 0) * mul * 1.2, t: sk.buff.dur });
      if (h.c.cls === 'support') for (const q of this.h) this.heal(q, q.max * .24 + h.max * .1);
    });
    if (man && this.chain >= Math.max(3, this.h.filter((q) => !q.dead).length)) { this.chain = 0; this.chainT = -9; this.later(.85, () => this.allAttack()); } return true;
  }
  /** 때릴 적이 없으면(무리 사이, 스테이지가 넘어갈 때) 들고 있다가 다음 적과 마주치는 순간 터뜨린다 */
  allAttack() { const L = this.alive(); this.due = this.phase !== 'fight' || !L.length; if (this.due) return; this.fx.all?.(L); this.later(.55, () => { const a = this.h.filter((h) => !h.dead); for (const m of this.alive()) for (const h of a) this.hurt(m, h.atk * 13 * this.st.m.all, h, { skill: 1, kind: 'all' }); }); this.st.count('all'); }
  later(t, f) { (this.q ||= []).push([this.t + t, f]); } flush() { if (!this.q?.length) return; const r = this.q.filter((e) => e[0] <= this.t); this.q = this.q.filter((e) => e[0] > this.t); for (const e of r) e[1](); }
  // ── 콤보·피버 ──
  addCombo(ram) { if (ram) this.ram && this.ram.n++; else { this.combo += this.fevT > 0 ? 2 : 1; this.comboT = this.t; } this.heat(ram ? D.FEVER.ram : D.FEVER.hit); }
  get fevD() { return D.FEVER.dur * (1 + this.st.m.fevx); }
  heat(v) { if (this.fevT > 0) return; this.fev += v; if (this.fev >= 1) { this.fev = 1; this.fevT = this.fevD; this.st.count('fever'); this.fx.fever?.(true); } }
  heatStep(dt) { if (this.phase !== 'fight' || this.ram) this.comboT = this.t; else if (this.combo && this.t - this.comboT > D.RAM.keep) this.combo = 0; if (this.fevT > 0 && this.phase === 'fight') { this.fevT = Math.max(0, this.fevT - dt); this.fev = this.fevT / this.fevD; if (!this.fevT) this.fx.fever?.(false); } if (this.ram && ((this.ram.t -= dt) <= 0 || (!this.alive().length && this.wave >= this.waves - this.hasB))) this.ramEnd(); }
  // ── 돌격 ──
  get ramLv() { return D.RAM.need.filter((n) => this.combo >= n).length; }
  charge(man) {
    const lv = this.ramLv, a = this.h.filter((h) => !h.dead && !h.ball); if (!lv || this.ram || this.phase !== 'fight' || !a.length || !this.alive().length) return false;
    this.ram = { lv, man, t: D.RAM.dur[lv - 1] + .3, add: 0, n: 0, ft: -9 }; this.combo = 0; a.forEach((h, i) => { h.an = h.pend = h.kb = 0; h.face = 1; h.mv = 0; h.ball = { z: 0, vx: 0, vz: 0, ty: h.y, w: .28 + i * .05, p: 0, cd: 0 }; }); this.st.count('ram'); this.fx.ram?.(lv, a); return true;
  }
  ramEnd() { const r = this.ram; if (!r) return; this.ram = null; this.ramT = this.t; for (const h of this.h) if (h.ball) h.ball.r = { x: h.x, y: h.y, z: h.ball.z, t: 0 }; this.fx.ramEnd?.(r); }
  aim(h) { const b = h.ball, T = pick(this.alive()); if (!T || !this.ram) return; const a = Math.atan2(T.fly + T.h * .35 - b.z, T.x - h.x) + (R() - .5) * .3; this.fly(b, a); b.ty = cl(T.y + 1, 0, LANE); }
  fly(b, a) { const v = D.RAM.v[this.ram.lv - 1] * (1 + b.p * .12); b.vx = Math.cos(a) * v; b.vz = Math.sin(a) * v; }
  ball(h, dt) {
    const b = h.ball, S = D.RAM; if (b.r) { const r = b.r; r.t = Math.min(1, r.t + dt / .34); h.x = r.x + (h.fx - r.x) * r.t; h.y = r.y + (h.fy - r.y) * r.t; b.z = r.z * (1 - r.t) + Math.sin(Math.PI * r.t) * 16; if (r.t >= 1) h.ball = null; return; }
    if (b.w > 0) { b.w -= dt; if (b.w <= 0) { this.aim(h); this.fx.launch?.(h); } return; } h.x += b.vx * dt; b.z += b.vz * dt; h.y += (b.ty - h.y) * Math.min(1, dt * 9); b.cd -= dt;
    const W = this.vw() - 9, side = h.x < 10 ? 'l' : h.x > W ? 'r' : b.z > S.top ? 't' : b.z < 0 ? 'b' : ''; if (side) { h.x = cl(h.x, 10, W); b.z = cl(b.z, 0, S.top); if (side === 't' && b.vx < 0) b.vz = -Math.abs(b.vz); else if (side === 'b' && b.vx < 0) b.vz = Math.abs(b.vz); else { this.aim(h); if (side === 'l') b.c = 0; } this.fx.bounce?.(h, side); }
    if (b.cd > 0) return; for (const m of this.alive()) if (Math.abs(h.x - m.x) < m.w * .36 + 7 && b.z < m.fly + m.h * .85 && b.z + 16 > m.fly) { const r = this.ram; b.cd = .14; b.c = (b.c || 0) + 1; this.fly(b, b.c < 3 && R() < .55 ? .7 + R() * .8 : 2.6 + R() * .42); this.hurt(m, h.atk * (1 + this.buff(h, 'dmg')) * S.dmg[r.lv - 1] * (r.man ? 1.25 : 1) * (1 + b.p * .5), h, { kind: 'ram' }); break; }
  }
  near() { return this.ram ? this.h.filter((h) => h.ball && !(h.ball.w > 0) && h.x < D.RAM.edge && h.ball.vx < 0) : []; }
  /** 돌격 중 왼쪽 끝으로 돌아온 용병을 때맞춰 누르면 더 세게 되튕긴다 */
  flip() {
    const r = this.ram, S = D.RAM; if (!r || this.t - r.ft < .3) return 0; r.ft = this.t; const a = this.near(); for (const h of a) { h.ball.p = Math.min(3, h.ball.p + 1); this.aim(h); this.heat(D.FEVER.flip); }
    if (a.length && r.add < S.max) { const e = Math.min(S.more, S.max - r.add); r.add += e; r.t += e; } if (a.length) this.st.count('flip', a.length); this.fx.flip?.(a); return a.length;
  }
  // ── 보물 고블린 ──
  goblin(dt) {
    if (!this.gob) { this.gobT -= dt * this.st.m.lucky; if (this.gobT <= 0 && !this.boss && !this.md && this.st.s.top > 2) { this.gob = { x: this.vw() + 20, y: LANE * .5 - 10, hp: 7, max: 7, t: 0, flash: 0, k: 'goblin_gold' }; this.fx.gob?.(1); } return; }
    const g = this.gob; g.t += dt; g.flash = Math.max(0, g.flash - dt * 6); g.x -= dt * (this.sv + (g.x > this.vw() - 20 ? 30 : 12)); g.y = LANE * .5 - 10 + 20 * Math.abs((g.t / 2 + 1) % 2 - 1); /* 땅에 붙어 위아래로 꺾으며 달린다. 행군에 금방 밀려나면 오른쪽에서 다시 나온다 */ if (g.x < -24 && g.t < 12) g.x = this.vw() + 20; else if (g.x < -24) { this.gob = null; this.gobT = 70 + R() * 50; this.fx.gob?.(0); }
  }
  tap(x, y) {
    const g = this.gob; if (g && Math.abs(x - g.x) < 26 && y > g.y - 42 && y < g.y + 16) { g.hp--; g.flash = 1; g.x += 5; const v = STG.gold(this.rn) * this.st.m.gold * 2.5; this.st.s.gold += v; this.fx.gobHit?.(g, v); if (g.hp <= 0) { const b = STG.gold(this.rn) * this.st.m.gold * 30, gem = 40 + Math.floor(R() * 41); this.st.s.gold += b; this.st.s.gem += gem; this.st.count('goblin'); this.fx.gobDie?.(g, b, gem); this.gob = null; this.gobT = 70 + R() * 50; } return; }
    if (this.ram) { this.flip(); return; } if (this.t - this.tapT < .1 || this.phase !== 'fight') return; this.tapT = this.t; const L = this.alive(); let b = null, bd = 48; for (const m of L) { const d = Math.hypot(m.x - x, m.y - m.h * .4 - y); if (d < bd) { bd = d; b = m; } } if (b && this.h[0]) { const a = this.h.reduce((s, h) => s + (h.dead ? 0 : h.atk), 0) * .22; this.hurt(b, a, this.h[0], { kind: 'tap' }); }
  }
  // ── 결과 ──
  clear() {
    if (this.md) return this.won();
    const s = this.st.s, n = s.cur, first = !s.farm && n >= s.best; let rw = null;
    if (first) { this.fails = 0; const sl = this.st.slots(); s.best = s.top = n + 1; if (this.st.slots() > sl) this.fx.slot?.(sl + 1); rw = { gem: STG.boss(n) ? D.BAL.gb : D.BAL.gs, stone: Math.round(STG.stone(n) * (STG.boss(n) ? 14 : 4) * this.st.m.stone) }; s.gem += rw.gem; s.stone += rw.stone; if (STG.boss(n)) this.offer(); s.cur = n + 1; this.st.on.quest?.(); }
    this.fx.clear?.(n, first, rw); this.begin(!first);
  }
  /** 원정에서 이겼을 때. 처음 깬 층이면 다음으로, 되풀이하던 던전 층이면 그 자리에서 다시 */
  won() {
    const m = this.md, st = this.st, s = st.s, rw = {}; let go = true;
    if (m.k === 'dun') {
      const d = s.dun, first = !d.farm && m.f >= d.best; if (first) { d.best = d.cur = m.f + 1; rw.stone = Math.round(STG.stone(this.rn) * 20 * st.m.stone); s.stone += rw.stone; if (m.f > d.top) { d.top = m.f; rw.gem = 30 + (m.f % 5 ? 0 : 120); s.gem += rw.gem; } }
      if (first || R() < .06) rw.item = st.gain(...D.rollItem(m.f), this.rn); m.f = d.cur; go = !first ? 0 : 1;
    } else if (m.k === 'bnt') { s.bnt[m.i] = m.f++; rw.gem = D.BNT.gem; s.gem += rw.gem; st.calc();
    } else if (m.w === s.wk.w) {
      if (m.k === 'col') { rw.gem = D.colGem(m.f); s.gem += rw.gem; s.wk.col = m.f + 1; } else { rw.mat = [D.towPair(m.i, m.w), D.towMat(m.f)]; s.mats[rw.mat[0]] += rw.mat[1]; s.wk.tow[m.i] = m.f + 1; }
      const w = this.rule().weak, same = w && st.party.join() === st.best5({ weak: w }).join(), end = m.f >= (m.k === 'col' ? D.COL_MAX : D.TOW_MAX);
      if (!end) { m.f++; const q = this.rule().weak; if (same && q !== w) { st.mp = st.best5({ weak: q }); st.calc(); } } else go = 2;
    } else go = 2;   // 싸우는 동안 주가 바뀌었다
    st.count(m.k); st.count('trip'); this.fx.won?.({ ...m }, rw, go); if (go === 2) this.leave(); else this.begin(!go);
  }
  offer() { const ks = this.st.relicPool(), o = []; while (o.length < 3) { const k = pick(ks); if (!o.includes(k)) o.push(k); } this.st.s.picks.push(o); this.fx.offer?.(); }
  // 지면 앞 칸으로 물러나(보스 칸은 건너뛴다) 도전 버튼을 누를 때까지 그 칸만 되풀이한다
  lose(time) { if (this.md) return this.lost(time); const s = this.st.s; this.combo = 0; this.fails = (this.fails || 0) + (s.farm ? 0 : 1); this.fx.lose?.(time, STG.boss(s.cur)); s.farm = +(s.best > 1); s.cur = Math.max(1, s.cur - 1); if (STG.boss(s.cur)) s.cur--; this.begin(); }
  /** 원정에서 지면 본편으로 돌아간다. 던전에 다시 들어가면 앞 층부터이고, 도전 버튼으로 진 층에 간다 */
  lost(time) { const m = this.md, d = this.st.s.dun; this.combo = 0; this.fx.lost?.({ ...m }, time); if (m.k === 'dun' && m.f > 1) { d.farm = 1; d.cur = m.f - 1; } this.leave(); }
  /** 이미 깬 칸으로 가서 되풀이한다. 아직 못 깬 칸이면 도전 */
  goto(n) { const s = this.st.s; if (this.md || !(n >= 1 && n <= s.best)) return false; s.farm = +(n < s.best); s.cur = n; this.begin(); return true; }
  challenge() { if (this.md) { const d = this.st.s.dun; d.farm = 0; this.md.f = d.cur = d.best; return this.begin(); } const s = this.st.s; s.farm = 0; s.cur = s.best; this.begin(); }
}
