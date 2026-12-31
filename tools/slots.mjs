// 편성 자리 검사: node tools/slots.mjs  보스를 잡으면 열리고, 예전 저장은 자리와 임무를 잃지 않는다
import fs from 'fs'; import assert from 'assert'; import { State, fresh } from '../site/js/state.js'; import { Battle } from '../site/js/battle.js'; import * as D from '../site/js/data.js';
const art = JSON.parse(fs.readFileSync(new URL('../site/art/art.json', import.meta.url))); globalThis.localStorage = { getItem() { return null; }, setItem() {} };
const at = (top, o = {}) => { const st = new State(art); st.load({ ...fresh(), top, ...o }); return st; };
for (const [top, n] of [[1, 3], [10, 3], [11, 4], [25, 4], [26, 5], [40, 5], [41, 6], [60, 6]]) assert.equal(at(top).slots(), n, `top ${top}`);
for (const [top, n] of [[3, 3], [4, 4], [9, 5], [30, 5], [41, 6]]) assert.equal(at(top, { slot: undefined }).slots(), n, `예전 저장 top ${top}`);
for (const [a, b] of [[0, 0], [2, 5], [3, 6], [7, 10], [10, 12], [13, 15], [14, 15], [20, 21], [21, 22], [22, 24], [26, 28], [27, 30]]) assert.equal(at(1, { slot: undefined, qv: undefined, q: a }).s.q, b, `임무 ${a}`);
assert.equal(D.QUESTS.length, 30); assert.equal(at(1, { q: 7 }).s.q, 7); for (const [a, b] of [[2, 2], [3, 4], [29, 30]]) { const st = at(1, { qv: 1, q: a }); assert.equal(st.s.q, b); st.load(st.s); assert.equal(st.s.q, b); }
// 길잡이 임무를 마치면 되풀이 임무가 받은 때부터 센다
{ const st = at(60, { q: 29, cnt: { kill: 9000, all: 4 } }), n = D.QLOOP.length; st.qNext(); assert.deepEqual([st.qProg().k, st.qProg().v], ['kill', 0]); st.s.cnt.kill += 500; assert(st.qProg().ok); st.qNext(); assert.deepEqual([st.qProg().k, st.qProg().v], ['all', 0]); st.s.q = 30 + n; assert.equal(st.qProg().k, 'kill'); }
// 편성 임무와 CHAIN 임무는 그 자리가 열린 뒤에 나온다
{ let top = 1; for (const [k, n, t] of D.QUESTS) { if (k === 'stage') top = n + 1; if (k === 'party' || k === 'chain') assert(n <= 3 + D.SLOTS.filter((q) => top > q).length, t); } }
// 여섯 명이 이으면 6 CHAIN에서 총공격
const st = at(41); for (const i of Object.keys(art.chars).slice(0, 9)) st.s.mercs[i] = { s: 1, c: 0 }; st.s.party = st.best5(); assert.equal(st.s.party.length, 6); st.s.train.hp = 900; st.s.cur = st.s.best = 41; st.s.farm = 1; st.calc();
const top = []; let all = 0; const B = new Battle(st, { chain: (n) => top.push(n), all: () => all++ }); for (let i = 0; i < 400 && B.phase !== 'fight'; i++) B.step(1 / 30);
for (const h of B.h) h.cd = 0; for (let k = 0; k < 6; k++) { let ok = 0; for (let i = 0; i < 60 && !ok; i++) { ok = B.cast(k, true); B.step(1 / 60); B.flush(); } assert(ok, `${k + 1}번 스킬이 안 나감`); assert.equal(all, 0); }
const run = (n) => { for (let i = 0; i < n; i++) { B.step(1 / 60); B.flush(); } };
run(600); assert.equal(Math.max(...top), 6); assert.equal(all, 1);
// 잇자마자 적이 다 죽어도 총공격은 사라지지 않고 다음 적에게 한 번 나간다
for (let k = 0; k < 9 && !(B.phase === 'fight' && B.alive().length); k++) run(60);
for (const m of B.m) m.hp = 0; B.allAttack(); assert.equal(all, 1); let w = 0; while (all < 2 && w++ < 900) run(1); assert.equal(all, 2); assert.equal(B.phase, 'fight'); assert(B.alive().length); run(300); assert.equal(all, 2); console.log('OK   slots');
// 무리 사이에 누른 스킬은 씹히지 않고, 그동안 연계도 끊기지 않는다
B.chain = 0; B.due = 0; for (const h of B.h) { h.cd = 0; h.dead = 0; h.hp = h.max; } for (let k = 0; k < 20 && !(B.phase === 'fight' && B.alive().length); k++) run(30);
assert(B.use(0) && B.use(1)); assert.equal(B.chain, 2); for (const m of B.m) m.hp = 0; B.boss = null; B.step(1 / 60); assert.equal(B.alive().length, 0); assert(B.use(2) && B.use(3) && B.use(3)); assert.equal(B.chain, 2);
w = 0; while (B.wait.length && w++ < 900) run(1); assert.equal(B.wait.length, 0); assert.equal(B.chain, 4, '연계가 끊김'); B.h[0].cd = 5; assert(!B.use(0)); console.log('OK   예약');
