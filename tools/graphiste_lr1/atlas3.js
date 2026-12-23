// • Graphiste · LR3 : planche des passants lointains (8 directions × F images par personnage)
// usage : node w10/atlas3.js sortie.png F largeur hauteur clip directions fichier1.glb fichier2.glb …   (le serveur de fichiers de /home/user/t écoute sur le port 8765)
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const [out, F, cw, ch, clip, dirs, ...files] = process.argv.slice(2);
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 800, height: 600 } }); p.on('pageerror', e => console.log('erreur page', String(e).slice(0, 400))); p.on('console', m => { if (m.type() === 'error') console.log('console', m.text().slice(0, 300)); });
  await p.goto('http://localhost:8765/w10/atlas3.html'); await p.waitForFunction('window.__ready === true', null, { timeout: 60000 });
  const r = await p.evaluate(([files, F, cw, ch, clip, dirs]) => window.__atlas8(files, F, cw, ch, clip, dirs), [files.map(f => '/' + f), +F, +cw, +ch, clip, +dirs]);
  fs.writeFileSync(out, Buffer.from(r.png.split(',')[1], 'base64')); console.log(JSON.stringify(r.info)); await b.close(); })().catch(e => { console.error(String(e).slice(0, 800)); process.exit(1); });
