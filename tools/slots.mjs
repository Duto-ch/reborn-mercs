// 편성 자리 검사: node tools/slots.mjs  보스를 잡으면 열리고, 예전 저장은 자리와 임무를 잃지 않는다
import fs from 'fs'; import assert from 'assert'; import { State, fresh } from '../site/js/state.js'; import { Battle } from '../site/js/battle.js'; import * as D from '../site/js/data.js';
const art = JSON.parse(fs.readFileSync(new URL('../site/art/art.json', import.meta.url))); globalThis.localStorage = { getItem() { return null; }, setItem() {} };
const at = (top, o = {}) => { const st = new State(art); st.load({ ...fresh(), top, ...o }); return st; };
for (const [top, n] of [[1, 3], [10, 3], [11, 4], [25, 4], [26, 5], [40, 5], [41, 6], [60, 6]]) assert.equal(at(top).slots(), n, `top ${top}`);
for (const [top, n] of [[3, 3], [4, 4], [9, 5], [30, 5], [41, 6]]) assert.equal(at(top, { slot: undefined }).slots(), n, `예전 저장 top ${top}`);
for (const [a, b] of [[3, 3], [10, 10], [20, 20], [21, 21], [22, 23], [26, 27], [27, 29]]) assert.equal(at(1, { slot: undefined, q: a }).s.q, b, `임무 ${a}`);
assert.equal(D.QUESTS.length, 29);
// 여섯 명이 이으면 6 CHAIN에서 총공격
const st = at(41); for (const i of Object.keys(art.chars).slice(0, 9)) st.s.mercs[i] = { s: 1, c: 0 }; st.s.party = st.best5(); assert.equal(st.s.party.length, 6); st.s.train.hp = 900; st.s.cur = st.s.best = 41; st.s.farm = 1; st.calc();
const top = []; let all = 0; const B = new Battle(st, { chain: (n) => top.push(n) }); const ao = B.allAttack.bind(B); B.allAttack = () => { all++; ao(); }; for (let i = 0; i < 400 && B.phase !== 'fight'; i++) B.step(1 / 30);
for (const h of B.h) h.cd = 0; for (let k = 0; k < 6; k++) { let ok = 0; for (let i = 0; i < 60 && !ok; i++) { ok = B.cast(k, true); B.step(1 / 60); B.flush(); } assert(ok, `${k + 1}번 스킬이 안 나감`); assert.equal(all, 0); }
for (let i = 0; i < 90; i++) { B.step(1 / 60); B.flush(); } assert.equal(Math.max(...top), 6); assert.equal(all, 1); console.log('OK   slots');
