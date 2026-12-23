// node sheet.js sortie.jpg fichier1.glb fichier2.glb ...   (CELL=300)
const pw = require('/opt/node-tools/node_modules/playwright'); const path = require('path'), fs = require('fs');
(async () => {
  const out = process.argv[2], files = process.argv.slice(3).map(f => 'file://' + encodeURI(path.resolve(f)).replace(/#/g, '%23'));
  const b = await pw.chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const p = await b.newPage(); p.on('pageerror', e => console.log('PAGEERR', e.message.slice(0, 300))); p.on('console', m => { if (m.type() === 'error') console.log('console:', m.text().slice(0, 300)); });
  await p.goto('file://' + path.resolve(__dirname, 'view.html'));
  const url = await p.evaluate(([f, c]) => window.sheet(f, c), [files, +(process.env.CELL || 300)]);
  fs.writeFileSync(out, Buffer.from(url.split(',')[1], 'base64'));
  const info = await p.evaluate(() => window.__info); for (const i of info) console.log(JSON.stringify(i));
  await b.close();
})().catch(e => { console.log('ERREUR', e.message.slice(0, 500)); process.exit(1); });
