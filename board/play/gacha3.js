// 모집 연출 3차 시안: 2차의 계약서(a)를 책상 그림 셋으로. k가 책상 이름이다
import load from './gacha2.js';
export default async () => { const m = await load(); return { make: (k, uni) => m.make('a', uni, k) }; };
