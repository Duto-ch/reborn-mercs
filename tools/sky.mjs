// 용병의 별자리와 환생이 있던 저장 옮기기: node tools/sky.mjs
import fs from 'fs';import assert from 'assert';import {State,fresh} from '../site/js/state.js';import * as D from '../site/js/data.js';import {Battle} from '../site/js/battle.js';
globalThis.localStorage={getItem(){return null},setItem(){}};const art=JSON.parse(fs.readFileSync(new URL('../site/art/art.json', import.meta.url)));
const o=fresh();delete o.kv;Object.assign(o,{runs:3,fame:5000,stars:{atk:12,gold:9,'1a':4},top:61,best:18,cur:18,gem:10,q:21});
const s=new State(art);s.load(o);assert(s.s.best===61&&s.s.top===61&&s.s.farm===1&&s.s.cur===18);assert.equal(s.s.back,2500+500);assert.equal(s.s.gem,3010);assert(!('fame' in s.s)&&!('stars' in s.s)&&!('runs' in s.s));
const again=JSON.parse(JSON.stringify(s.s));s.load(again);assert.equal(s.s.gem,3010);assert(Number.isFinite(s.power));
// 효과 열여덟 가지가 전투에서 오류 없이 돈다
for(const i in art.chars){const t=new State(art);t.s.mercs[i]={s:10,c:0};t.s.party=[i];t.s.opt.auto=1;t.s.cnt.skill=9;t.s.top=t.s.best=t.s.cur=20;t.calc();const u=t.unit(i);assert(Object.keys(u.own).length===4&&Number.isFinite(u.atk*u.hp*u.cp));const B=new Battle(t,{});B.begin();for(let k=0;k<900;k++){B.step(1/30);B.flush();}assert(Number.isFinite(B.h[0].hp)&&Number.isFinite(t.s.gold),i);}
// 고유 효과 넷은 서로 다르고, 똑같은 용병이 없다
const seen = {}; for (const i in art.chars) { const k = D.skyOf(i, art.chars[i]).map((e) => e[1]); assert(new Set(k).size === 4, i); const j = k.join(); assert(!seen[j], `${i} 와 ${seen[j]} 가 같음`); seen[j] = i; }
for (const k in D.SKY_MAP) for (const l of D.SKY_LINE[k]) assert(D.SKY_MAP[k].length === 10 && l.every((q) => D.SKY_MAP[k][q]), k);
console.log('OK   sky');
