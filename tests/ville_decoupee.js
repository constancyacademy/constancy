// V310.157 (sprint 2/12, ville découpée) : départ CrazyGames mesuré AVANT / APRÈS sur la même machine
// node tests/ville_decoupee.js <dossier build_cg AVANT> <dossier build_cg APRÈS> [sortie_] [passes=2] [vues=390x844,1280x720]
// (dossiers faits par : OUT=/tmp/zA python3 tools/mkportail.py <copie index.html> cg V310.xxx)
// · SDK CrazyGames simulé (gameplayStart horodaté), tout le reste d'Internet coupé, nouveau joueur
// · longues tâches (PerformanceObserver longtask) entre la fin des fichiers (début de buildWorld) et gameplayStart
// · moment de gameplayStart et de la stat « partie-lancee », appels de dessin des premières images en jeu
// · captures au point de départ en 1280×720 et 390×844 (téléphone), erreurs de page
// Les copies mesurées reçoivent seulement des repères de test (jamais publiées) : début de buildWorld et accès au moteur.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const [, , dA, dB, out = '/tmp/vd_', passes = '2', vues = '390x844,1280x720'] = process.argv; const VP = vues.split(',').map(v => { const [w, h] = v.split('x').map(Number); return { width: w, height: h }; });
if (!dA || !dB) { console.log('usage : node tests/ville_decoupee.js <build_cg avant> <build_cg après> [sortie_] [passes]'); process.exit(2); }
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.glb': 'model/gltf-binary', '.mp3': 'audio/mpeg', '.ogg': 'audio/ogg', '.m4a': 'audio/mp4', '.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.css': 'text/css', '.mp4': 'video/mp4', '.webm': 'video/webm' };
function prep(dir) { // copie de test de index.html avec repères (t.html), jamais publiée
  let s = fs.readFileSync(path.join(dir, 'index.html'), 'utf8');
  const a = 'async function buildWorld() {', w = 'window.__W = () => ({';
  if (s.split(a).length !== 2 || s.split(w).length !== 2) throw new Error('repères introuvables dans ' + dir);
  s = s.replace(a, a + ' if (!window.__tFiles) window.__tFiles = performance.now();');
  const st = 'function stat(name) { try {'; if (s.split(st).length !== 2) throw new Error('stat introuvable');
  s = s.replace(st, st + ' const __st = window.__statT = window.__statT || {}; if (!__st[name]) __st[name] = performance.now();');
  const bt = 'built.then(() => { bootReady = true;'; if (s.split(bt).length !== 2) throw new Error('built introuvable');
  s = s.replace(bt, 'built.then(() => { window.__tBuilt = performance.now(); bootReady = true;');
  s = s.replace(w, 'window.__VD = () => ({ renderer, scene, camera, G, DEFER, get P() { return P; } });\n' + w);
  fs.writeFileSync(path.join(dir, 't.html'), s); }
function serve(dir) { return new Promise(ok => { const sv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]); const f = path.join(dir, u === '/' ? 'index.html' : u); if (!f.startsWith(dir) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }); sv.listen(0, '127.0.0.1', () => ok(sv)); }); }
const SDK = `window.CrazyGames = { SDK: { environment: 'crazygames', init: () => Promise.resolve(), ad: { requestAd() {} }, user: { systemInfo: { device: { type: window.innerWidth < 600 ? 'mobile' : 'desktop' } } },
  game: { loadingStart() { window.__cgLoadStart = performance.now(); }, loadingStop() { window.__cgLoadStop = performance.now(); }, gameplayStart() { if (!window.__gps) window.__gps = performance.now(); }, gameplayStop() {}, getInviteParam() { return null; } } } };`;
async function run(b, url, vp, tag) {
  const mob = vp.width < 600;
  const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 1, isMobile: mob, hasTouch: mob, userAgent: mob ? 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' : undefined });
  await ctx.route('https://sdk.crazygames.com/**', r => r.fulfill({ status: 200, contentType: 'text/javascript', body: SDK }));
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1|sdk\.crazygames\.com)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false });
    let sd = 1911; Math.random = () => { sd = (sd * 16807) % 2147483647; return (sd - 1) / 2147483646; }; // même tirage avant/après (captures comparables)
    window.__lt = []; try { new PerformanceObserver(l => l.getEntries().forEach(e => window.__lt.push([e.startTime, e.duration]))).observe({ type: 'longtask', buffered: true }); } catch (e) {} });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(url + '?nostat=1');
  await p.waitForFunction(() => window.__gps && (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000 });
  // appels de dessin des 5 premières images après gameplayStart
  // appels de dessin par image (toutes les passes de l'image additionnées : rendu à effets compris), 5 images juste après gameplayStart
  const calls = await p.evaluate(() => new Promise(ok => { const R = window.__VD().renderer, r0 = R.render, c = []; let acc = 0; R.render = function (sc, cam) { r0.call(this, sc, cam); acc += this.info.render.calls; };
    const f = () => { c.push(acc); acc = 0; if (c.length < 7) requestAnimationFrame(f); else { R.render = r0; ok(c.slice(2)); } }; requestAnimationFrame(f); }));
  const r = await p.evaluate(() => { const lt = window.__lt, a = window.__tFiles, z = window.__gps, inn = lt.filter(([s, d]) => s + d > a && s < z);
    const pl = (window.__statT || {})['partie-lancee']; return { files: Math.round(a), gps: Math.round(z), pl: pl ? Math.round(pl) : null, n500: inn.filter(x => x[1] > 500).length, max: Math.round(Math.max(0, ...inn.map(x => x[1]))), sum500: Math.round(inn.filter(x => x[1] > 500).reduce((t, x) => t + x[1], 0)), top: inn.map(x => Math.round(x[1])).sort((x, y) => y - x).slice(0, 8), lt500: inn.filter(x => x[1] > 500).map(x => '+' + ((x[0] - a) / 1000).toFixed(1) + 's:' + Math.round(x[1])), built: Math.round(window.__tBuilt) }; });
  // point de départ : même moment du jeu avant/après (5 s de temps de jeu après gameplayStart : le rendu logiciel du cloud fait peu d'images par seconde et le temps du jeu avance par image), puis capture
  const d0 = await p.evaluate(() => window.__VD().P.dayT);
  await p.waitForFunction(d0 => window.__VD().P.dayT >= d0 + 5, d0, { timeout: 300000, polling: 50 }).catch(() => {}); await p.screenshot({ path: out + tag + '.png' });
  const d = await p.evaluate(() => { const X = window.__VD(); return { defer: X.DEFER.q.length, done: !!X.DEFER.done, mode: X.G.mode }; });
  await ctx.close(); return Object.assign(r, { calls, errs: errs.slice(0, 3), nerr: errs.length }, d); }
(async () => { prep(path.resolve(dA)); prep(path.resolve(dB)); const sA = await serve(path.resolve(dA)), sB = await serve(path.resolve(dB));
  const uA = 'http://127.0.0.1:' + sA.address().port + '/t.html', uB = 'http://127.0.0.1:' + sB.address().port + '/t.html';
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const res = { avant: [], apres: [] }; let bad = 0;
  for (let k = 0; k < +passes; k++) for (const vp of VP) for (const [nm, u] of [['avant', uA], ['apres', uB]]) { // un seul test lourd à la fois
    const tag = nm + '_' + vp.width + 'x' + vp.height + '_p' + (k + 1); const r = await run(b, u, vp, tag); res[nm].push(r);
    console.log(tag.padEnd(24), 'fichiers', (r.files / 1000).toFixed(1) + ' s', '· gameplayStart', (r.gps / 1000).toFixed(1) + ' s', '(+' + ((r.gps - r.files) / 1000).toFixed(1) + ' s)', '· partie-lancee', r.pl == null ? '?' : (r.pl / 1000).toFixed(1) + ' s',
      '· tâches > 500 ms', r.n500, '(' + (r.sum500 / 1000).toFixed(1) + ' s, max ' + r.max + ' ms)', '· ville prête +' + ((r.built - r.files) / 1000).toFixed(1) + ' s', '· dessin', r.calls.join('/'), '· reste', r.defer, r.done ? 'fini' : '', '· erreurs', r.nerr, r.errs.join(' | '));
    console.log(''.padEnd(24), 'tâches > 500 ms (début après les fichiers : durée ms)', r.lt500.join(' ') || 'aucune');
    if (r.nerr) bad++; }
  const moy = (L, f) => (L.reduce((t, x) => t + f(x), 0) / L.length / 1000).toFixed(1);
  for (const nm of ['avant', 'apres']) console.log('MOYENNE', nm.padEnd(6), 'gameplayStart après les fichiers', moy(res[nm], x => x.gps - x.files) + ' s', '· longues tâches > 500 ms', moy(res[nm], x => x.n500 * 1000), 'par départ, cumul', moy(res[nm], x => x.sum500) + ' s', '· plus longue', moy(res[nm], x => x.max) + ' s');
  console.log('CAPTURES', out + '*.png', '· ERREURS', bad ? bad + ' départ(s) avec erreur' : '0'); await b.close(); sA.close(); sB.close(); process.exit(bad ? 1 : 0); })();
