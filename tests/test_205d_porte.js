// tests/test_205d_porte.js (Expert jeu, 7/12) · teste la porte des zones différées de V310.205d sans navigateur
// node tests/test_205d_porte.js index.html → VERT si les 8 cas passent
const fs = require('fs'); const s = fs.readFileSync(process.argv[2] || 'index.html', 'utf8');
const grab = re => { const m = s.match(re); if (!m) { console.log('MORCEAU ABSENT', re); process.exit(2); } return m[0]; };
const code = [grab(/const ZONE_BB = \{[\s\S]*?const ZONE_NEAR = \{[^}]*\};/), grab(/const STILL = \{ t: 0 \}; function stillMs\(\) \{[\s\S]*?\/\* V310\.205d : temps passé/).replace(/\/\* V310\.205d : temps passé$/, ''), grab(/function deferGateOk\(\) \{[\s\S]*?catch \(e\) \{ return true; \} \}/), grab(/function zoneNearMe\(\) \{[^\n]*?catch \(e\) \{ return false; \} \}/), grab(/function zoneDist\(n, x, z\) \{[^\n]*?return Math\.hypot\(dx, dz\); \}/)].join('\n');
let now = 0; const performance = { now: () => now };
const G = { started: true, mode: 'play', onFoot: false, car: { x: 0, z: 104, v: 0 }, me: { x: 0, z: 0, v: 0 }, joy: null };
const CINE = { on: false }; const els = {}; const document = { getElementById: id => els[id] || null, querySelector: q => els[q] || null, hidden: false };
const DEFER = { q: [['residence'], ['sud'], ['lieux'], ['rideaux']] }; const REG = [0, 0, 0, 0, { cx: 120, cz: 1050, rx: 1000, rz: 420 }];
const JG = { cx: -150, cz: -3010, rx: 300, rz: 300 }, MT = { x: -1400, z: -1500, R: 400 }, CS = { cx: 0, cz: -2000, rx: 500, rz: 500 };
const bwMoving = () => { if (G.mode !== 'play' || document.hidden) return false; return G.onFoot ? (!!G.joy && Math.hypot(G.joy.x, G.joy.y) > 0.15) || Math.abs(G.me.v || 0) > 0.6 : Math.abs(G.car.v || 0) > 1.5; };
eval(code.replace(/const (ZONE_BB|ZONE_NEAR|STILL) =/g, 'var $1 ='));
// un « step » toutes les 500 ms comme runDeferred : si la porte s'ouvre, une zone part (DEFER.used = 1, lastZ)
const run = (sec, fn) => { let n = 0; const out = []; for (let t = 0; t < sec * 1000; t += 500) { now += 500; fn && fn(t / 1000); if (deferGateOk()) { n++; DEFER.used = 1; DEFER.lastZ = now; out.push(t / 1000); } } return { n, out }; };
const reset = () => { now += 1e6; Object.assign(DEFER, { used: 0, st0: 0, sc0: 0, g0: now, lastZ: 0 }); STILL.t = 0; G.mode = 'play'; G.car.v = 0; G.car.x = 0; G.car.z = 104; CINE.on = false; for (const k in els) delete els[k]; };
const R = []; const ok = (nom, c, d) => { R.push(c); console.log((c ? 'OK   ' : 'RATÉ ') + nom + ' · ' + d); };
reset(); G.car.v = 12; let r = run(300); ok('1 · roule 5 min sans arrêt, loin des zones', r.n === 0, r.n + ' zone (204 : départ à 150 s)');
reset(); G.car.v = 0; els.lookCard = {}; r = run(20); ok('2 · arrêté sous « Make it yours »', r.n === 0, r.n + ' zone');
reset(); G.car.v = 0; CINE.on = true; r = run(20); ok('3 · arrêté pendant le message (cinématique)', r.n === 0, r.n + ' zone');
reset(); G.car.v = 0; els['.chestc'] = {}; r = run(20); ok('4 · arrêté sous une carte de coffre', r.n === 0, r.n + ' zone');
reset(); G.car.v = 0; r = run(20); ok('5 · arrêt de 20 s en jeu, sans carte', r.n === 1 && r.out[0] >= 1.4 && r.out[0] <= 2.1, r.n + ' zone à ' + r.out.join(',') + ' s');
reset(); r = run(60, t => { G.car.v = (t % 20) < 10 ? 12 : 0; }); ok('6 · 3 arrêts de 10 s (feux)', r.n === 3, r.n + ' zones à ' + r.out.join(',') + ' s');
reset(); G.mode = 'menu'; r = run(10); ok('7 · écran ouvert 10 s', r.n === 1 && r.out[0] >= 3.9, r.n + ' zone à ' + r.out.join(',') + ' s');
reset(); G.mode = 'menu'; r = run(3); ok('7b · écran fermé avant 4 s', r.n === 0, r.n + ' zone');
reset(); G.car.v = 15; G.car.z = 400; r = run(5); const a = r.n; reset(); G.car.v = 15; G.car.z = 104; r = run(5);
ok('8 · Sud : en roulant à 230 m de la région (part) · au départ, à 526 m (ne part pas)', a > 0 && r.n === 0, a + ' / ' + r.n);
reset(); G.car.v = 4; r = run(600); ok('9 · filet : roule lentement 10 min', r.n > 0 && r.out[0] >= 480, r.n + ' zones, 1re à ' + r.out[0] + ' s');
reset(); G.started = false; r = run(2); ok('10 · avant le départ (chargement) : inchangé', r.n === 4, r.n + ' zones'); G.started = true;
const v = R.every(Boolean); console.log(v ? 'PORTE 205d : VERTE' : 'PORTE 205d : ROUGE'); process.exit(v ? 0 : 1);
