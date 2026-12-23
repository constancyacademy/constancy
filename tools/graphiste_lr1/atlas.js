// usage : node w10/atlas.js sortie.png F largeur hauteur clip azimut fichier1.glb fichier2.glb …
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const [out, F, cw, ch, clip, az, ...files] = process.argv.slice(2);
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 800, height: 600 } }); p.on('pageerror', e => console.log('erreur page', String(e).slice(0, 400))); p.on('console', m => { if (m.type() === 'error') console.log('console', m.text().slice(0, 300)); });
  await p.goto('http://localhost:8765/w10/atlas.html'); await p.waitForFunction('window.__ready === true', null, { timeout: 60000 });
  const r = await p.evaluate(([files, F, cw, ch, clip, az]) => window.__atlas(files, F, cw, ch, clip, az), [files.map(f => '/' + f), +F, +cw, +ch, clip, +az]);
  fs.writeFileSync(out, Buffer.from(r.png.split(',')[1], 'base64')); console.log(JSON.stringify(r.info)); await b.close(); })().catch(e => { console.error(String(e).slice(0, 800)); process.exit(1); });
