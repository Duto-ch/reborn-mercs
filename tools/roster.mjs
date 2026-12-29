// RTD의 용병 명단과 스킬 이펙트 표를 build/roster.json 으로 옮긴다: node tools/roster.mjs
import fs from 'fs';
const at = (p) => new URL(`../.sources/RTD/src/data/${p}`, import.meta.url);
const { ROSTER, STYLES } = await import(at('roster.js'));
const { FX_SIG } = await import(at('fxSig.js'));
const { FX_SETS } = await import(at('fxSets.js'));
fs.mkdirSync(new URL('../build/', import.meta.url), { recursive: true });
fs.writeFileSync(new URL('../build/roster.json', import.meta.url), JSON.stringify({ ROSTER, FX_SIG, FX_SETS, STYLES }));
console.log('용병', ROSTER.length);
