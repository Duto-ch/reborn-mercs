// 한 달 시뮬레이션: node tools/month.mjs [날수=30]. 첫날 60분, 그 뒤로 하루 세 번 들어와 모두 MIN(기본 24)분을 하고 나머지는 모닥불에 맡긴다.
// PAY=날마다 쓰는 다이아(소과금 월 3만 원쯤이면 200), AD=0 이면 광고를 안 본다. 날마다 [어디 · 모집 · 던전 · 그날 번 다이아 · 막힌 횟수]
import fs from 'fs'; import * as D from '../site/js/data.js'; import { State } from '../site/js/state.js'; import { Battle } from '../site/js/battle.js';
const DAYS = +process.argv[2] || 30, MIN = +process.env.MIN || 24, PAY = +process.env.PAY || 0, AD = process.env.AD !== '0';
if (process.env.BAL) Object.assign(D.BAL, JSON.parse(process.env.BAL));
const Real = Date; let NOW = Real.UTC(2027, 0, 4, 9); globalThis.Date = class extends Real { constructor(...a) { a.length ? super(...a) : super(NOW); } static now() { return NOW; } };
globalThis.localStorage = { getItem() { return null; }, setItem() {} };
const st = new State(JSON.parse(fs.readFileSync(new URL('../site/art/art.json', import.meta.url)))), B = new Battle(st, {}), s = st.s, W = { atk: 1.25, hp: 1, crit: .8, cdmg: .6, sc: 1, sd: 1, rate: .8, skill: .5, gold: .6 }; let lose = 0, spent = 0; B.fx.lose = () => lose++;
const pay = (n) => { s.gem -= n; spent += n; };
function shop() {
  for (;;) { const k = Object.keys(D.TRAIN).filter((k) => s.train[k] < D.TRAIN[k].max && !st.locked(k)).sort((a, b) => st.trainCost(a, 1) / W[a] - st.trainCost(b, 1) / W[b])[0]; if (!st.train(k, 1)) break; }
  if (!s.ten && s.gem >= D.GACHA.first) { pay(D.GACHA.first); st.pull(10, true); } while (s.ten && s.gem >= D.GACHA.ten) { pay(D.GACHA.ten); st.pull(10); }
  while (s.pity >= D.GACHA.pity) st.pick4(st.party.find((i) => st.art.chars[i].g === 4) || 'arthur'); for (const i in s.mercs) while (st.starUp(i));
  const lag = (k) => s.gear[k].p + (k === 'weapon' ? -2 : k === 'boots' ? 2 : 0); for (let g = 0; g < 60; g++) if (st.forge(Object.keys(D.GEAR).sort((a, b) => lag(a) - lag(b))[0], .08) === null) break;
  const L = ['hero_sword', 'war_drum', 'royal_seal_box', 'hexer_doll', 'golden_grail', 'hawk_eye']; while (s.picks.length) { const k = s.picks.shift().sort((a, b) => (L.indexOf(a) + 99) % 99 - (L.indexOf(b) + 99) % 99)[0]; s.relics[k] = (s.relics[k] || 0) + 1; }
  for (const k in s.eq) while (st.itemUp(k, s.eq[k])); for (const j of [...st.jobs()]) if (j.t) { if (!st.jobLeft(j)) st.jobEnd(j); } else if (s.top > D.OPEN.guild) { const p = st.jobPick(j); if (p) st.jobGo(j, p); }
  while (st.qProg().ok) { const q = s.q; st.qNext(); if (s.q === q) break; } s.party = st.best5(); st.calc(); B.refresh();
}
function fight(sec) {
  const dt = 1 / 20; let a = 0; for (let t = 0; t < sec; t += dt) {
    B.step(dt); B.flush(); NOW += dt * 1e3; if ((a += dt) > 2) { a = 0; if (!B.md) shop(); if (B.phase === 'fight' && B.h.filter((h) => !h.dead).every((h) => h.cd <= 0)) B.h.forEach((_, i) => B.cast(i, true)); }
    if (B.phase === 'fight') { if (B.ram) { if (Math.random() < .12) B.flip(); } else if (B.ramLv > 1 && Math.random() < .045) B.charge(true); }
  }
}
const away = (h) => { NOW += h * 36e5; const r = st.idle(h * 3600); s.gold += r.gold; s.stone += r.stone; st.addExp(r.exp); if (AD && st.adUse('idle')) { s.gold += r.gold; s.stone += r.stone; st.addExp(r.exp); } shop(); };
const quick = () => { st.count('quick'); const r = st.idle(7200); s.gold += r.gold; s.stone += r.stone; st.addExp(r.exp); };
const out = (k, i) => { const n = () => k === 'dun' ? s.dun.best : k === 'col' ? s.wk.col : k === 'bnt' ? 0 : s.wk.tow[i]; if (!st.open(k) || !B.enter(k, i)) return; if (k === 'dun') B.challenge(); let T = 0; while (B.md && T < 240) { fight(4); T += 4; } B.leave(); return n(); };
const row = []; let dry = 0, flat = 0; for (let d = 1; d <= DAYS; d++) {
  const g0 = s.gem + spent, l0 = lose, b0 = s.top, e0 = [s.dun.best, st.bntSum()].join(); s.gem += PAY; st.attend?.(); quick(); if (AD) { while (st.adUse('quick')) quick(); while (st.adUse('gem')) s.gem += D.AD_GEM; }
  for (let k = 0; k < 3; k++) { if (s.farm && !B.md) B.challenge(); shop(); fight((d === 1 ? 60 : MIN) * 20); if (k === 1) { out('dun'); out('bnt'); if (d % 7 === 1 || d % 7 === 4) { out('col'); for (const i of [0, 1, 2]) out('tow', i); } } st.dayGet(); away(k < 2 ? 5 : 12); }
  row.push(`${d}일 ${D.STG.name(s.top)}(+${s.top - b0}) 뽑${s.pulls} 던${s.dun.best} 콜${s.wk.col} 탑${s.wk.tow.join('/')} 수배${st.bntSum()} 다이아${s.gem + spent - g0 - PAY} 막힘${lose - l0} Lv${s.lv} 무기+${s.gear.weapon.p} 별${s.party.map((i) => s.mercs[i].s).join('')}`); NOW += 36e5; if (s.top === b0) { flat++; if (e0 === [s.dun.best, st.bntSum()].join()) dry++; }
}
console.log(row.filter((_, i) => i < 7 || i % 3 === 2 || i === DAYS - 1).join('\n'));
console.log(`스테이지가 안 오른 날 ${flat}, 던전과 현상수배까지 아무것도 안 오른 날 ${dry}`);
