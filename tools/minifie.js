// V310.200 : minifie les <script> en ligne d’un index.html de plateforme (commentaires, espaces, noms locaux ; noms globaux gardés, pas de réécriture du code) · node tools/minifie.js entrée.html sortie.html (terser 5)
const { minify } = require('terser'); const fs = require('fs');
(async () => { const s = fs.readFileSync(process.argv[2], 'utf8'); const re = /<script>([\s\S]*?)<\/script>/g; let out = '', last = 0, m, n = 0;
  while ((m = re.exec(s))) { const r = await minify(m[1], { compress: false, mangle: { toplevel: false }, format: { comments: false, ascii_only: false }, ecma: 2020 }); out += s.slice(last, m.index) + '<script>' + r.code + '</script>'; last = m.index + m[0].length; n++; }
  out += s.slice(last); fs.writeFileSync(process.argv[3], out); console.log('scripts', n, (s.length / 1e6).toFixed(2), '→', (out.length / 1e6).toFixed(2), 'Mo'); })().catch(e => { console.error('ERREUR', e.message); process.exit(1); });
