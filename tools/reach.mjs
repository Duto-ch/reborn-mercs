// 후열이 모든 화면 폭에서 공격하는지: node tools/reach.mjs (화면 폭은 기기에 따라 150~299도트)
import fs from 'fs'; import assert from 'assert'; import { State } from '../site/js/state.js'; import { Battle } from '../site/js/battle.js';
const art = JSON.parse(fs.readFileSync(new URL('../site/art/art.json', import.meta.url))), P = ['thorsten', 'serena', 'solveig', 'ragnar', 'elva'];
globalThis.localStorage = { getItem() { return null; }, setItem() {} };
for (const cur of [1, 34, 35]) for (const vw of [150, 180, 195, 216, 233, 250, 299]) {
  const st = new State(art), s = st.s; s.top = 60; s.party = P; for (const i of P) s.mercs[i] = { s: 1, c: 0 }; s.train.atk = 5; s.train.hp = 900; s.cur = s.best = cur; s.farm = cur % 5 ? 1 : 0; st.calc();
  const B = new Battle(st, {}, () => vw), was = {}; let shots = 0, t = 0;
  for (let i = 0; i < 3600; i++) { for (const m of B.m) if (cur > 1) m.hp = m.max; B.step(1 / 60); B.flush?.(); if (B.phase !== 'fight' || B.ram) continue; for (const h of B.h) if (!h.S.melee && !h.dead) { t += 1 / 60; if (h.an > 0 && !was[h.id]) shots++; was[h.id] = h.an > 0; } }
  assert(shots / t > .6, `${cur}칸 폭 ${vw}: 후열 초당 공격 ${(shots / t).toFixed(2)}`);
}
console.log('OK   reach');
