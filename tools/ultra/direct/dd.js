// dd.js dossier port largeur hauteur "options" : ouvre la page conduisible au cloud, exécute les .js déposés dans le dossier
const { chromium } = require('playwright'); const fs = require('fs'), http = require('http'), path = require('path');
const ROOT = '/home/user/constancy', TH = '/home/user/npm/node_modules/three/', [JD, PORT, W, H, OPT] = [process.argv[2], +process.argv[3], +process.argv[4], +process.argv[5], process.argv[6] || ''];
const T = { '.html': 'text/html', '.js': 'application/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.mp3': 'audio/mpeg', '.glb': 'model/gltf-binary', '.css': 'text/css' };
http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, b) => { if (e) { console.log('404', q.url.slice(0, 120)); r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': T[path.extname(f)] || 'application/octet-stream' }); r.end(b); }); }).listen(PORT, '127.0.0.1');
(async () => { fs.mkdirSync(JD, { recursive: true }); const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: W, height: H } }), p = await ctx.newPage(), ext = {};
  await ctx.route(/^https?:/, r => { const u = r.request().url(); if (u.startsWith('http://127.0.0.1:' + PORT)) return r.continue(); let m;
    if (/three\.js\/r128\/three\.min\.js/.test(u)) return r.fulfill({ path: TH + 'build/three.min.js', contentType: 'application/javascript' }); if ((m = /three@0\.128\.0\/(.+?)(\?|$)/.exec(u))) return r.fulfill({ path: TH + m[1], contentType: 'application/javascript' }); const h = new URL(u).hostname; if (!ext[h]) { ext[h] = 1; console.log('externe', u.slice(0, 120)); } return r.abort(); });
  const t0 = Date.now(), S = () => ((Date.now() - t0) / 1000).toFixed(0); p.on('pageerror', e => console.log(S(), 'PAGEERR', e.message)); p.on('console', m => { const t = m.text(); if (m.type() === 'error' || /LOG/.test(t)) console.log(S(), t.slice(0, 900)); });
  await p.goto(`http://127.0.0.1:${PORT}/ultra-essai.html?${OPT}`, { timeout: 300000 }); fs.writeFileSync(JD + '/READY', '1');
  const save = (f, u) => { fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, Buffer.from(u.split(',')[1], 'base64')); }, AF = Object.getPrototypeOf(async function () { }).constructor;
  while (true) { const L = fs.readdirSync(JD).filter(f => f.endsWith('.js')).sort(); if (!L.length) { await new Promise(r => setTimeout(r, 300)); continue; }
    const f = JD + '/' + L[0], src = fs.readFileSync(f, 'utf8'); fs.renameSync(f, f + '.run'); const t = Date.now(); let o; try { o = await new AF('p', 'save', 'fs', src)(p, save, fs); } catch (e) { o = 'ERR ' + e.stack; }
    fs.writeFileSync(f + '.done', JSON.stringify(o === undefined ? null : o) + '\n' + ((Date.now() - t) / 1000) + ' s'); } })();
