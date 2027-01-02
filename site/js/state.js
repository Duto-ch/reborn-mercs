// 저장 상태와 계산된 능력치
import * as D from './data.js';
const KEY = 'merc-idle-v1', today = () => new Date().toDateString();
export const fresh = () => ({ v: 1, qv: 2, kv: 3, had: {}, bnt: {}, dq: { d: '', b: {}, n: 0, w: 0, p: 0, wn: 0 }, qb: 0, gold: 0, gem: 0, stone: 0, best: 1, cur: 1, slot: 3, farm: 0, lv: 1, exp: 0, train: { atk: 0, hp: 0, crit: 0, cdmg: 0, sc: 0, sd: 0, rate: 0, skill: 0, gold: 0 }, mercs: Object.fromEntries(D.START.map((i) => [i, { s: 1, c: 0 }])), party: [...D.START], gear: Object.fromEntries(Object.keys(D.GEAR).map((k) => [k, { p: 0, f: 0 }])), relics: {}, top: 1, picks: [], q: 0, cnt: {}, pity: 0, pulls: 0, ten: 0, last: Date.now(), quick: { d: '', n: 0 }, day: { d: '', n: 0 }, ad: { d: '' }, noad: 0, opt: { auto: 0, spd: 1 }, tut: {}, t: 0, items: {}, eq: {}, mats: [0, 0, 0], dun: { best: 1, cur: 1, farm: 0, top: 0 }, wk: { w: 0, col: 1, tow: [1, 1, 1] }, teams: {}, guild: { lv: 1, xp: 0, d: '', l: [] } });
export class State {
  constructor(art) { this.art = art; this.s = fresh(); this.on = {}; this.calc(); }
  load(o) {
    const f = fresh(); if (o && o.v === 1) { if (o.slot === undefined) { /* 자리를 보스 보상으로 바꾸기 전 저장: 이미 열린 자리는 두고, 늘어난 임무만큼 번호를 민다 */ o.slot = o.top > 8 ? 5 : o.top > 3 ? 4 : 3; if (o.q > 21) o.q += o.q > 26 ? 2 : 1; } if (o.qv === undefined) o.q = D.QOLD[o.q] ?? o.q; if ((o.qv || 1) < 2) { if (o.q > 2) o.q++; o.qv = 2; } /* 4번째에 되튕기기 임무가 들어오기 전 저장 */ if (o.ten === undefined) o.ten = +(o.pulls >= 10); /* 첫 10회 할인을 썼는지 적기 전 저장 */ if (!o.kv) { /* 환생이 있던 저장: 가 본 데까지 모두 연다. 명성으로 밝힌 별은 한 단계에 다이아 100으로 바꾼다 */ o.best = o.top = Math.max(o.top || 1, o.best); o.farm = +(o.cur < o.best); o.back = Object.values(o.stars || {}).reduce((a, n) => a + n, 0) * 100 + Math.min(3000, Math.floor((o.fame || 0) / 10)); o.gem += o.back; delete o.stars; delete o.fame; delete o.runs; o.kv = 1; } if (o.kv < 2) { /* 치명 훈련 한 단계의 몫을 절반으로 줄이기 전 저장: 단계를 두 배로 쳐서 세기를 지킨다 */ for (const k of ['crit', 'cdmg', 'sc', 'sd']) if (o.train?.[k]) o.train[k] *= 2; o.kv = 2; } if (o.kv < 3) { /* 콜로세움과 탑을 더 늦게 열기 전 저장: 이미 열린 것은 그대로 둔다 */ o.had = (o.top || o.best) > 15 ? { col: 1, tow: 1 } : {}; o.kv = 3; } for (const k in f) if (o[k] === undefined) o[k] = f[k]; for (const k of ['train', 'gear', 'opt']) o[k] = { ...f[k], ...o[k] }; o.party = o.party.filter((i) => this.art.chars[i] && o.mercs[i]); if (!o.party.length) { o.party = [...D.START]; for (const i of D.START) o.mercs[i] ||= { s: 1, c: 0 }; } this.s = o;
      // 직업 전체, 소속 전체를 키우던 유물이 있는 저장: 지금 켜진 시너지의 문장으로 바꾼다(없으면 영웅의 검)
      const on = this.traits().filter((t) => t.e); for (const [r, G] of [['warrior_banner', D.CLS], ['guild_ledger', D.ORG]]) { const n = o.relics[r], t = on.find((x) => G[x.k]), k = t ? 'syn_' + t.k : 'hero_sword'; delete o.relics[r]; if (n) o.relics[k] = (o.relics[k] || 0) + n; }
      o.picks = o.picks.map((p) => { const q = p.filter((k) => D.RELICS[k]); for (const k of this.relicPool()) if (q.length < 3 && !q.includes(k)) q.push(k); return q; }); } else this.s = f; this.calc();
  }
  read() { try { return JSON.parse(localStorage.getItem(KEY)); } catch { return null; } }
  save() { this.s.last = Date.now(); this.s.t++; try { localStorage.setItem(KEY, JSON.stringify(this.s)); } catch { /* 저장 공간 없음 */ } }
  count(k, n = 1, max) { const c = this.s.cnt; c[k] = max ? Math.max(c[k] || 0, n) : (c[k] || 0) + n; this.on.quest?.(); }
  qProg() { const s = this.s, i = s.q - D.QUESTS.length, q = D.QUESTS[s.q] || D.QLOOP[i % D.QLOOP.length], k = q[0]; const v = i >= 0 ? (s.cnt[k] || 0) - s.qb : k === 'stage' ? s.top - 1 : k === 'party' ? s.party.length : k === 'field' ? +s.party.some((i) => !D.START.includes(i)) : k === 'pull' ? s.pulls : k === 'forgelv' ? Math.max(...Object.values(s.gear).map((g) => g.p)) : k === 'starlv' ? Math.max(...Object.values(s.mercs).map((o) => o.s)) : s.cnt[k] || 0; return { v: Math.min(v, q[1]), n: q[1], t: q[2], r: q[3], ok: v >= q[1], k }; }
  /** 임무 보상을 받고 다음 임무로 */
  qNext() { const s = this.s, { r } = this.qProg(); s.gem += r.gem || 0; s.stone += r.stone || 0; s.q++; s.qb = s.cnt[this.qProg().k] || 0; }
  /** 지금 싸우는 편성. 원정 중이면 그 원정의 편성(mp) */
  get party() { return this.mp || this.s.party; }
  slots() { return Math.max(this.s.slot, 3 + D.SLOTS.filter((n) => this.s.top > n).length); }
  traits(p = this.s.party) { const n = {}; for (const i of p) { const c = this.art.chars[i]; n[c.cls] = (n[c.cls] || 0) + 1; n[c.org] = (n[c.org] || 0) + 1; } return Object.entries(n).map(([k, v]) => { const t = D.SYN[k]; let l = -1; t.forEach((x, i) => { if (v >= x[0]) l = i; }); return { k, v, l, next: t[Math.min(l + 1, 1)][0], txt: t[Math.max(0, l)][1], e: l >= 0 ? t[l][2] : null }; }).sort((a, b) => b.l - a.l || b.v - a.v); }
  /** 유물이 키운 시너지 k의 효과 배수, 그만큼 숫자를 고친 설명 */
  synMul(k) { return 1 + (this.s.relics['syn_' + k] || 0); }
  relicPool() { const on = new Set(this.traits().filter((t) => t.e).map((t) => t.k)); return Object.keys(D.RELICS).filter((k) => !D.RELICS[k][3] || on.has(D.RELICS[k][3])); }
  synTxt(k, t) { const m = this.synMul(k); return m === 1 ? t : t.replace(/[\d.]+(?=%)/g, (v) => +(v * m).toFixed(1)); }
  calc() {
    const s = this.s, T = s.train, b = { atk: 0, hp: 0, crit: 0, cdmg: 0, rate: 0, skill: 0, gold: 0, boss: 0, cool: 0, vuln: 0, regen: 0, guard: 0, chain: 0, stone: 0, lucky: 0, all: 0, red: 0, blue: 0, green: 0, cd: 0 };
    const add = (e, m = 1) => { for (const k in e) b[k] = (b[k] || 0) + e[k] * m; };
    const P = this.party, tl = this.traits(P); for (const t of tl) if (t.e) add({ ...t.e, cd: 0 }, this.synMul(t.k)); this.warr = (tl.find((t) => t.k === 'warrior' && t.e)?.e.cd || 0) * this.synMul('warrior');
    for (const k in s.relics) add(D.RELICS[k][2], s.relics[k]); for (const k in s.eq) { const i = s.eq[k], o = s.items[k + i]; if (o) add(D.ITEMS[k][i][1], D.itemMul(o.l)); } for (const i of P) add(D.AURA(this.art.chars[i].tr)); { const v = this.bntSum() * D.BNT.up; add({ atk: v, hp: v }); }
    const g = (k) => D.GEAR[k].per ** s.gear[k].p, lv = D.BAL.lv ** (s.lv - 1) * D.rosterMul(s.mercs);
    this.m = {
      atk: D.trainPow(T.atk) * g('weapon') * (1 + b.atk) * lv, hp: D.trainPow(T.hp) * g('helmet') * g('armor') * (1 + b.hp) * lv,
      crit: Math.min(1, .02 + T.crit * .0025 + b.crit), cdmg: 1.3 + T.cdmg * .005 + b.cdmg + (g('ring') - 1), sc: Math.min(1, T.sc * .0025 + (b.sc || 0)), sd: 1.5 + T.sd * .0075 + (b.sd || 0), rate: (1 + T.rate * .0075) * g('helmet') * (1 + b.rate), skill: (1 + T.skill * .01) * g('neck') * (1 + b.skill),
      gold: (1 + T.gold * .015) * g('boots') * (1 + b.gold), stone: 1 + b.stone, boss: 1 + b.boss, cool: Math.max(.35, 1 - b.cool), vuln: 1 + b.vuln, regen: b.regen, guard: Math.max(.3, 1 - b.guard), chain: .3 * (1 + b.chain), all: 1 + b.all, lucky: 1 + b.lucky, red: 1 + b.red, blue: 1 + b.blue, green: 1 + b.green,
      low: b.low || 0, first: b.first || 0, dotx: b.dotx || 0, stunp: b.stunp || 0, dbl: b.dbl || 0, ramx: b.ramx || 0, revive: b.revive || 0, thorn: b.thorn || 0, leech: b.leech || 0, fevx: b.fevx || 0
    };
    this.power = Math.round(P.reduce((a, i) => a + this.unit(i).cp, 0));
  }
  /** 순수 덱 전투력: 훈련, 장비, 유물, 레벨을 빼고 용병의 등급과 별, 시너지만 잰다. 덱끼리 견주는 값이라 누르지 않는다 */
  deck() { const d = new State(this.art); d.s = { ...fresh(), mercs: this.s.mercs, party: this.s.party }; d.calc(); return Math.round(d.s.party.reduce((n, i) => n + d.unit(i).pw, 0) * 50); }
  /** 용병 i가 연 고유 효과의 합 */
  sky(i) { const e = {}, n = this.s.mercs[i]?.s || 1; for (const [a, k, v] of D.skyOf(i, this.art.chars[i])) if (n >= a) e[k] = (e[k] || 0) + v; return e; }
  unit(i) {
    const c = this.art.chars[i], o = this.s.mercs[i] || { s: 1 }, S = D.STYLES[c.st], m = this.m, k = D.GRADES[c.g].m * D.starMul(o.s), w = c.cls === 'warrior' ? 1 + this.warr : 1, tr = c.tr || {}, own = this.sky(i), X = (k) => 1 + (own[k] || 0);
    const shape = (1 + .35 * Math.max(0, (tr.targets || 1) - 1)) * (1 + .2 * (tr.chain || 0)) * (tr.dmgMul || 1);
    const atk = S.dmg * k * m.atk * m[c.at] * w * shape * X('atk'), rate = S.rate * m.rate * (tr.rateMul || 1) * X('rate'), hp = S.hp * (1 + (k - 1) * .8) * m.hp * X('hp'), crit = Math.min(1, m.crit + (tr.crit || 0) + (own.crit || 0));
    const pw = atk * rate * (1 + crit * ((m.cdmg + (own.cdmg || 0)) * (1 + m.sc * (m.sd - 1)) - 1)) * 30 + hp * 3.5; return { atk, rate, hp, crit, own, pw, cp: 10.4 * pw ** .484 /* 보여 주기와 정렬에만 쓴다. 거듭제곱으로 눌러 뒤로 가도 조 단위가 안 된다 */ };
  }
  goldRate(n = Math.max(1, this.s.best - 1)) { return D.STG.gold(n) * this.m.gold * 24; } // 분당 방치 골드
  shopGold(i) { return Math.floor(this.goldRate() * 60 * D.GOLD_SHOP[i][2]); }
  buyGold(i) { const c = D.GOLD_SHOP[i][3]; if (this.s.gem < c) return 0; const g = this.shopGold(i); this.s.gem -= c; this.s.gold += g; return g; }
  idle(sec) { const h = Math.min(sec, D.IDLE_MAX) / 60, n = Math.max(1, this.s.best - 1); return { sec: Math.min(sec, D.IDLE_MAX), gold: Math.floor(this.goldRate(n) * h), exp: Math.floor(D.STG.exp(n) * 14 * h), stone: Math.floor(D.STG.stone(n) * .5 * h * this.m.stone) }; }
  addExp(e) { const s = this.s; s.exp += e; let up = 0; while (s.exp >= D.lvNeed(s.lv)) { s.exp -= D.lvNeed(s.lv); s.lv++; up++; s.gem += 20; } if (up) { this.calc(); this.on.level?.(up); } }
  trainCost(k, n) { const t = D.TRAIN[k], l = this.s.train[k]; return t.base * t.g ** l * (t.g ** n - 1) / (t.g - 1); }
  trainMax(k) { const t = D.TRAIN[k], l = this.s.train[k]; return Math.max(0, Math.min(t.max - l, Math.floor(Math.log(this.s.gold * (t.g - 1) / (t.base * t.g ** l) + 1) / Math.log(t.g)))); }
  train(k, n) { const t = D.TRAIN[k], c = this.trainCost(k, n); if (this.locked(k) || this.s.train[k] + n > t.max || n < 1 || c > this.s.gold) return false; this.s.gold -= c; this.s.train[k] += n; this.count('train', n); this.calc(); return true; }
  locked(k) { return (D.TRAIN[k].need || 0) > this.s.train.crit; }
  starUp(i) { const o = this.s.mercs[i], n = D.starNeed(o.s); if (o.s >= D.MAX_STAR || o.c < n) return false; o.c -= n; o.s++; this.count('star'); this.calc(); return true; }
  forgeChance(k) { const g = this.s.gear[k]; return Math.min(1, D.forgeRate(g.p) + g.f * D.FORGE_PITY); }
  forge(k, bonus) { const g = this.s.gear[k], c = D.forgeCost(g.p); if (this.s.stone < c) return null; this.s.stone -= c; const ok = Math.random() < this.forgeChance(k) + bonus; this.count('forge'); if (ok) { g.p++; g.f = 0; } else { if (Math.random() < D.forgeDrop(g.p)) g.p--; g.f++; } this.calc(); return ok; }
  hire(i) { const o = this.s.mercs[i], nw = !o; if (nw) this.s.mercs[i] = { s: 1, c: 0, nw: 1 }; /* nw: 아직 들여다보지 않은 새 용병 */ else o.c++; return { i, g: this.art.chars[i].g, nw }; }
  // 천장: 모집한 횟수가 쌓여(유니크가 나와도 줄지 않음) 차면 원하는 유니크를 고른다
  pick4(i) { const s = this.s; if (s.pity < D.GACHA.pity || this.art.chars[i]?.g !== 4) return null; s.pity -= D.GACHA.pity; const r = this.hire(i); this.calc(); return [r]; }
  pull(n, first) {
    const s = this.s, C = this.art.chars, by = { 1: [], 2: [], 3: [], 4: [] }; for (const i in C) by[C[i].g].push(i); const out = [], pu = D.GACHA.u;
    for (let k = 0; k < n; k++) { s.pity++; let r = Math.random(), g = r < pu ? 4 : r < pu + D.GACHA.r ? 3 : Math.random() < .4 ? 2 : 1; if (first && k === n - 1 && !out.some((o) => o.g === 4)) g = 4; if (n >= 10 && k === n - 2 && !out.some((o) => o.g >= 3)) g = Math.max(3, g); const i = by[g][Math.floor(Math.random() * by[g].length)]; out.push(this.hire(i)); }
    s.pulls += n; if (n >= 10) s.ten = 1; this.calc(); return out.sort(() => Math.random() - .5);
  }
  /** 자동 편성. ban 속성은 빼고, weak 시너지가 있으면 세 명까지 먼저 채운다 */
  best5({ ban, weak } = {}) { const C = this.art.chars; const l = Object.keys(this.s.mercs).filter((i) => !this.busy(i) && C[i].at !== ban).sort((a, b) => this.unit(b).cp - this.unit(a).cp); if (weak) { const w = l.filter((i) => C[i].cls === weak || C[i].org === weak).slice(0, 3); if (w.length > 1) return [...w, ...l.filter((i) => !w.includes(i))].slice(0, this.slots()); } return l.slice(0, this.slots()); }

  // ── 출석, 광고 보상 ──
  /** 오늘 출석 다이아를 아직 안 받았나 */
  daily() { return this.s.day.d !== today(); }
  attend() { const s = this.s; if (!this.daily()) return 0; const g = D.DAILY[s.day.n % D.DAILY.length]; const m = this.gift = D.MONTH.find(([d]) => d === s.day.n % 28 + 1); if (m) { s.gem += m[1]; s.pity += m[2]; } /* 누적 출석 선물 */ s.day = { d: today(), n: s.day.n + 1 }; s.gem += g; return g; }
  adLeft(k) { const a = this.s.ad; return D.AD[k] - (a.d === today() && a[k] || 0); }
  adUse(k) { if (this.adLeft(k) < 1) return false; if (this.s.ad.d !== today()) this.s.ad = { d: today() }; this.s.ad[k] = (this.s.ad[k] || 0) + 1; return true; }

  // ── 원정 ──
  /** 처음에 잠가 둔 탭과 버튼이 열렸는지 */
  gate(k) { const s = this.s; return (k === 'opt' ? s.q > 0 : s.top > (D.GATE[k] || 0)); }
  open(k) { return this.s.top > D.OPEN[k] || !!this.s.had[k]; }
  /** 현상수배: 잡은 단계를 모두 더한 것 */
  bntSum() { return Object.values(this.s.bnt).reduce((a, n) => a + n, 0); }
  // ── 오늘의 임무 ── b 는 오늘 처음 켠 때의 횟수, n 은 오늘 연 상자, p 는 이번 주에 연 상자, wn 은 연 주간 상자
  dayq() { const s = this.s, q = s.dq, w = D.weekNo(); if (q.w !== w) { q.w = w; q.p = q.wn = 0; } if (q.d !== today()) { q.d = today(); q.n = 0; q.b = {}; for (const [k] of D.DAYQ) q.b[k] = s.cnt[k] || 0; } const l = D.DAYQ.map(([k, n]) => Math.min(n, (s.cnt[k] || 0) - q.b[k])); return { l, n: Math.min(D.DAYB.length, l.filter((v, i) => v >= D.DAYQ[i][1]).length) }; }
  dayCan() { const { n } = this.dayq(), q = this.s.dq; return n > q.n || D.WEEKB.slice(q.wn).some(([k]) => q.p >= k); }
  /** 열 수 있는 상자를 모두 연다. 받은 다이아를 돌려준다 */
  dayGet() { const { n } = this.dayq(), q = this.s.dq; let g = 0; while (q.n < n) { g += D.DAYB[q.n++]; q.p++; } while (D.WEEKB[q.wn] && q.p >= D.WEEKB[q.wn][0]) g += D.WEEKB[q.wn++][1]; this.s.gem += g; return g; }
  /** 월요일이 지났으면 콜로세움과 탑을 처음으로 돌린다 */
  week() { const w = D.weekNo(), k = this.s.wk; if (k.w === w) return false; const s = this.s, on = k.w > 0, f = (v) => on ? Math.floor((v - 1) * D.WK_KEEP) : 0, r = { gem: 0, mats: [0, 0, 0] }; for (let i = 1; i <= f(k.col); i++) r.gem += D.colGem(i); k.tow.forEach((t, i) => { for (let j = 1; j <= f(t); j++) r.mats[D.towPair(i, w)] += D.towMat(j); }); s.gem += r.gem; r.mats.forEach((v, i) => s.mats[i] += v); if (r.gem || r.mats.some((v) => v)) s.wkr = r; this.s.wk = { w, col: 1 + f(k.col), tow: k.tow.map((t) => 1 + f(t)) }; return true; }
  /** 그 원정에 저장해 둔 편성에서 지금 못 나가는 용병을 뺀 것. 비면 자동 편성 */
  team(k, rule = {}) { const C = this.art.chars, t = (this.s.teams[k] || []).filter((i) => this.s.mercs[i] && !this.busy(i) && C[i].at !== rule.ban).slice(0, this.slots()); return t.length ? t : this.best5(rule); }
  /** 장비를 얻는다. 이미 있으면 강화석으로 바뀐다 */
  gain(k, i, e) { const id = k + i, s = this.s; if (s.items[id]) { const n = Math.round(D.STG.stone(e) * 6 * D.ITEM_G[i]); s.stone += n; return { k, i, dup: n }; } s.items[id] = { l: 0 }; if (s.eq[k] === undefined) { s.eq[k] = i; this.calc(); } return { k, i, dup: 0 }; }
  equip(k, i) { if (!this.s.items[k + i]) return false; if (this.s.eq[k] === i) delete this.s.eq[k]; else this.s.eq[k] = i; this.calc(); return true; }
  itemUp(k, i) { const o = this.s.items[k + i], p = D.pairOf(k); if (!o || o.l >= D.ITEM_MAX || this.s.mats[p] < D.itemCost(o.l)) return false; this.s.mats[p] -= D.itemCost(o.l); o.l++; this.calc(); return true; }
  // ── 길드 의뢰 ──
  busy(i) { return this.s.guild.l.some((j) => j.t && j.p.includes(i)); }
  /** 빈자리를 새 의뢰로 채운다. 날이 바뀌면 떠나지 않은 의뢰는 새것으로 바뀐다 */
  jobs() { const g = this.s.guild, d = new Date().toDateString(); if (g.d !== d) { g.d = d; g.l = g.l.filter((j) => j.t); } while (g.l.length < D.jobSlots(g.lv)) g.l.push(D.rollJob(g.lv)); return g.l; }
  jobOk(j, p) { return p.length === j.n && p.every((i) => this.s.mercs[i] && !this.busy(i) && !this.s.party.includes(i)) && p.reduce((a, i) => a + this.s.mercs[i].s, 0) >= j.st; }
  /** 의뢰에 보낼 가장 약한 조합: 보너스 용병 하나와 별 낮은 용병들, 별 합이 모자라면 큰 별로 바꾼다. 안 되면 null */
  jobPick(j) {
    const C = this.art.chars, M = this.s.mercs, v = (i) => M[i].s * 10 + C[i].g, l = Object.keys(M).filter((i) => !this.busy(i) && !this.s.party.includes(i)).sort((a, b) => v(a) - v(b)), w = l.find((i) => C[i].cls === j.want || C[i].org === j.want), p = w ? [w] : []; for (const i of l) if (p.length < j.n && i !== w) p.push(i);
    for (const i of [...l].reverse()) { if (this.jobOk(j, p) || p.length < j.n) break; if (p.includes(i)) continue; let q = -1; p.forEach((x, k) => { if (x !== w && (q < 0 || M[x].s < M[p[q]].s)) q = k; }); if (q >= 0 && M[i].s > M[p[q]].s) p[q] = i; }
    return this.jobOk(j, p) ? p : null;
  }
  jobGo(j, p, now = Date.now()) { if (j.t || !this.jobOk(j, p)) return false; j.p = [...p]; j.t = now; j.b = +p.some((i) => this.art.chars[i].cls === j.want || this.art.chars[i].org === j.want); return true; }
  jobLeft(j, now = Date.now()) { return Math.max(0, j.t + D.JOBS[j.l][1] * 36e5 - now); }
  jobGem(j, b = j.b) { return Math.round(D.JOBS[j.l][2] * (b ? D.JOB_BONUS : 1)); }
  /** 끝난 의뢰의 보상을 받는다. 오른 의뢰 레벨 수를 함께 준다 */
  jobCost(j, now = Date.now()) { return Math.ceil(D.JOB_RUSH * this.jobGem(j) * Math.min(1, this.jobLeft(j, now) / (D.JOBS[j.l][1] * 36e5))); }
  /** 다이아를 내고 바로 끝낸다. 보상은 jobEnd 로 받는다 */
  jobRush(j, now = Date.now()) { const c = j?.t ? this.jobCost(j, now) : 0; if (!c || this.s.gem < c) return false; this.s.gem -= c; j.t = now - D.JOBS[j.l][1] * 36e5; return true; }
  jobEnd(j, now = Date.now()) { const g = this.s.guild, i = g.l.indexOf(j); if (i < 0 || !j.t || this.jobLeft(j, now)) return null; const gem = this.jobGem(j); this.s.gem += gem; g.xp += j.l; let up = 0; while (g.lv < D.JOB_MAX && g.xp >= D.jobNeed(g.lv)) { g.xp -= D.jobNeed(g.lv); g.lv++; up++; } g.l[i] = D.rollJob(g.lv); this.count('job'); return { gem, up }; }
}
