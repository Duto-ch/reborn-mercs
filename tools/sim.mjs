// 밸런스 시뮬레이션: node tools/sim.mjs [분] [수동 1/0]  TL=30 이면 30분마다 어디까지 갔나만. PAY=1000 은 과금한 셈 치고 처음에 모집 1000회만큼의 다이아
import fs from 'fs'; import { State } from '../site/js/state.js'; import { Battle } from '../site/js/battle.js'; import * as D from '../site/js/data.js';
const art = JSON.parse(fs.readFileSync(new URL('../site/art/art.json', import.meta.url))), MIN = +process.argv[2] || 60, MAN = process.argv[3] !== '0', V = process.argv[4] === 'v';
if (process.env.BAL) { Object.assign(D.BAL, JSON.parse(process.env.BAL)); if (D.BAL.gr) D.BAL.gr.forEach((m, i) => D.GRADES[i + 1].m = m); }
if (process.env.TR) { const t = JSON.parse(process.env.TR); for (const k in t) Object.assign(D.TRAIN[k], t[k]); }
globalThis.localStorage = { getItem() { return null; }, setItem() {} };
const st = new State(art), B = new Battle(st, {}), s = st.s; s.opt.auto = MAN ? 0 : 1; if (!MAN) s.cnt.skill = 3, s.cnt.flip = 1; /* AUTO는 스킬을 세 번 눌러 본 뒤에 나온다 */ if (process.env.PAY) s.gem += process.env.PAY * 270; let T = 0, lastN = 0, lastF = 0, sumDt = 1 / 30, log = [], fails = 0, stuck = 0; B.fx.lose = () => fails++; const ts = {};
const shop = () => {
  for (;;) { const o = Object.keys(D.TRAIN).filter((k) => s.train[k] < D.TRAIN[k].max && !st.locked(k)).map((k) => [k, st.trainCost(k, 1) / ({ atk: 1.25, hp: 1, crit: .8, cdmg: .6, sc: 1, sd: 1, rate: .8, skill: .5, gold: .6 }[k])]).sort((a, b) => a[1] - b[1])[0]; if (!st.train(o[0], 1)) break; }
  if (!s.pulls && s.gem >= 1350) { s.gem -= 1350; st.pull(10, true); } while (s.gem >= 2700) { s.gem -= 2700; st.pull(10); } for (const i in s.mercs) while (st.starUp(i));
  for (let g = 0; g < 40; g++) { const k = Object.keys(D.GEAR).sort((a, b) => (s.gear[a].p + (a === 'weapon' ? -2 : a === 'boots' ? 2 : 0)) - (s.gear[b].p + (b === 'weapon' ? -2 : b === 'boots' ? 2 : 0)))[0]; if (st.forge(k, MAN ? .08 : 0) === null) break; }
  while (s.picks.length) { const o = s.picks.shift(); const k = o.sort((a, b) => ['hero_sword', 'war_drum', 'royal_seal_box', 'hexer_doll', 'golden_grail'].indexOf(b) - ['hero_sword', 'war_drum', 'royal_seal_box', 'hexer_doll', 'golden_grail'].indexOf(a))[0]; s.relics[k] = (s.relics[k] || 0) + 1; }
  const now = T * 1000 + 1; for (const j of [...st.jobs()]) { if (j.t) { if (!st.jobLeft(j, now)) st.jobEnd(j, now); } else if (s.top > D.OPEN.guild) { const p = st.jobPick(j); if (p) st.jobGo(j, p, now); } }
  const q = st.qProg(); if (q.ok) st.qNext(); const b = st.best5(); if (b.join() !== s.party.join()) { s.party = b; st.calc(); B.refresh(); } else { st.calc(); B.refresh(); }
};
let prev = 1, pt = 0, tl = +process.env.TL || 0;
while (T < MIN * 60) {
  B.step(sumDt); B.flush(); T += sumDt; if (T - lastF > 2) { lastF = T; shop(); if (MAN) { if (B.phase === 'fight' && B.h.filter((h) => !h.dead).every((h) => h.cd <= 0)) for (let i = 0; i < B.h.length; i++) B.cast(i, true); } if (MAN && B.boss?.charge > 0 && Math.random() < .6) { } }
  if (MAN && B.gob && Math.random() < .06) B.tap(B.gob.x, B.gob.y);
  if (MAN && B.phase === 'fight') { if (B.ram) { if (Math.random() < .08) B.flip(); } else if (B.ramLv > 1 && Math.random() < .03) B.charge(true); }
  if (s.farm && T - lastN > 25) { lastN = T; B.challenge(); }
  if (s.best !== prev) { if (s.best > prev) { if (V || D.STG.boss(prev)) log.push(`${(T / 60).toFixed(1)}분 ${D.STG.name(prev)} 클리어 Lv${s.lv} atk${s.train.atk} hp${s.train.hp} 무기+${s.gear.weapon.p} 모집${s.pulls} 실패${fails} 전투력${D.fmt(st.power)}`); pt = T; } prev = s.best; }
  if (process.env.TL && T >= tl * 60) { log.push(`${tl}분 ${D.STG.name(s.top)} 뽑${s.pulls} 공${s.train.atk} 치${s.train.crit}/${s.train.cdmg} 초${s.train.sc}/${s.train.sd} 속${s.train.rate} 스${s.train.skill}`); tl += +process.env.TL; }
}
if (process.env.TL) console.log(log.filter((l) => /^\d+분 \d/.test(l)).join(' | ')); else if (!process.env.Q) console.log(log.join('\n')); else console.log(log.filter((l) => /-5 /.test(l)).map((l) => l.replace(/ 클리어 Lv(\d+).*무기(\+\d+) 모집(\d+) 실패(\d+)/, ' Lv$1 $2 뽑$3 패$4')).join(' | ')); { const u = st.party[0], x = st.sky(u), L = { 용병: D.GRADES[art.chars[u].g].m * D.starMul(s.mercs[u].s) * D.rosterMul(s.mercs) * (1 + (x.atk || 0)) * (1 + (x.rate || 0)) * (1 + (x.skill || 0) / 2) * (1 + (x.cdmg || 0) / 2), 훈련: D.trainPow(s.train.atk), 대장간: D.GEAR.weapon.per ** s.gear.weapon.p, 레벨: D.BAL.lv ** (s.lv - 1) }, A = Object.values(L).reduce((a, v) => a + Math.log(v), 0); console.log('공격력 비중', Object.entries(L).map(([k, v]) => `${k} ${Math.round(Math.log(v) / A * 100)}%(×${D.fmt(v, 1)})`).join(' '), '편성의 별', s.party.map((i) => s.mercs[i].s).join()); } console.log('끝', D.STG.name(s.best), '최고', D.STG.name(s.top), 'gem', s.gem, 'stone', s.stone, JSON.stringify(s.train), 'q', s.q, 'mercs', Object.keys(s.mercs).length, s.party.join());
