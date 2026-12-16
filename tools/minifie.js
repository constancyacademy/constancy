// Minifie les blocs <script> en ligne d'un index.html construit (mkportail.py, MINI=1) : node tools/minifie.js entree.html sortie.html
const fs = require('fs'); const { minify } = require('terser');
(async () => { const [src, dst] = process.argv.slice(2); let s = fs.readFileSync(src, 'utf8'); const re = /<script>([\s\S]*?)<\/script>/g; let out = '', last = 0, m, n = 0, before = s.length;
  while ((m = re.exec(s))) { out += s.slice(last, m.index); const js = m[1]; let r = js;
    if (js.trim().length) { const o = await minify(js, { compress: false, mangle: true, format: { comments: false } }); if (o.code) { r = o.code.replace(/<\/script/g, '<\\/script'); n++; } }
    out += '<script>' + r + '</script>'; last = m.index + m[0].length; }
  out += s.slice(last); fs.writeFileSync(dst, out); console.log('minifié', n, 'blocs', before, '→', out.length); })().catch(e => { console.error(e.message); process.exit(1); });
