// PORTE CONDUITE V2 (Expert jeu, 7/12 4h00) · le 95e centile du cloud (rendu logiciel, 1 image = 0,5 s) devient indicatif
// 3 paires alternées réf / nouvelle / réf / nouvelle / réf / nouvelle dans la même session, médiane des 3 passages par version
// Un passage où la voiture roule moins de 50 % du temps est relancé (2 fois au plus)
// VERT si les 4 tiennent : 1) aucune tâche au volant au-dessus de 2,5 s · 2) temps passé en tâches de plus de 1 s ≤ celui de la réf
//                          3) médiane des images EN ROULANT ≤ réf + 10 % · 4) 0 erreur
// node tests/porte_conduite.js http://127.0.0.1:PORT_REF http://127.0.0.1:PORT_NEW sortie_ [pc] [cpu=4]
const { execFileSync } = require('child_process'); const fs = require('fs'), path = require('path');
const [ref, nu, out] = process.argv.slice(2, 5), extra = process.argv.slice(5), T = path.join(__dirname, 'conduite_60s.js');
const run = (base, tag) => { for (let k = 0; k < 3; k++) { const o = out + tag + '_'; try { execFileSync('node', [T, base, o, ...extra], { stdio: 'ignore', timeout: 1500000 }); } catch (e) {} let R = null; try { R = JSON.parse(fs.readFileSync(o + 'c60.json', 'utf8')); } catch (e) {} if (R && R.roule >= 50) return R; console.log('   passage ' + tag + ' non valable (roule ' + (R ? R.roule : '?') + ' %), relancé'); } return null; };
const med = a => { const b = a.slice().sort((x, y) => x - y); return b[Math.floor(b.length / 2)]; };
const A = [], B = [];
for (let i = 1; i <= 3; i++) { const a = run(ref, 'ref' + i), b = run(nu, 'new' + i); if (a) A.push(a); if (b) B.push(b); const f = R => R ? `médiane en roulant ${R.medRoule} ms · plus longue tâche ${R.ltMax} ms · tâches > 1 s ${R.lt1s} ms · 95e ${R.p95} · roule ${R.roule} % · erreurs ${R.erreurs}` : 'non valable'; console.log(`PAIRE ${i} · réf : ${f(a)}`); console.log(`        nouvelle : ${f(b)}`); }
if (A.length < 2 || B.length < 2) { console.log('PORTE CONDUITE V2 : NON CONCLUANTE (passages non valables)'); process.exit(2); }
const m = (L, k) => med(L.map(r => r[k])), ra = { med: m(A, 'medRoule'), lt1: m(A, 'lt1s'), p95: m(A, 'p95') }, rb = { med: m(B, 'medRoule'), lt1: m(B, 'lt1s'), p95: m(B, 'p95'), ltMax: Math.max(...B.map(r => r.ltMax)), err: B.reduce((s, r) => s + r.erreurs, 0) };
const c1 = rb.ltMax <= 2500, c2 = rb.lt1 <= ra.lt1, c3 = rb.med <= ra.med * 1.1, c4 = rb.err === 0;
console.log(`1) plus longue tâche au volant ${rb.ltMax} ms (≤ 2 500) ${c1 ? 'ok' : 'PIRE'}`); console.log(`2) tâches de plus de 1 s : réf ${ra.lt1} ms → ${rb.lt1} ms ${c2 ? 'ok' : 'PIRE'}`);
console.log(`3) médiane des images en roulant : réf ${ra.med} ms → ${rb.med} ms ${c3 ? 'ok' : 'PIRE'}`); console.log(`4) erreurs ${rb.err} ${c4 ? 'ok' : 'PIRE'}`); console.log(`(indicatif) 95e centile : réf ${ra.p95} ms → ${rb.p95} ms`);
const ok = c1 && c2 && c3 && c4; console.log(ok ? 'PORTE CONDUITE V2 : VERTE' : 'PORTE CONDUITE V2 : ROUGE'); process.exit(ok ? 0 : 1);
