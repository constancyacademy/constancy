# Zip GameMonetize léger (< 17 Mo, leur serveur ne publie pas au-delà de ~18 Mo, Directeur 14/12) :
# index.html seul, bibliothèques lib/*.js recopiées dedans, et <base href> vers constancy.fr pour tout le reste (assets, sons, vidéos, modèles) · GitHub Pages répond avec Access-Control-Allow-Origin: *
# usage : python3 mk_gm_light.py <dossier build_gm> <sortie.zip> [base]
import sys, os, re, zipfile
src, out = sys.argv[1], sys.argv[2]; base = sys.argv[3] if len(sys.argv) > 3 else "https://constancy.fr/"
h = open(os.path.join(src, "index.html"), encoding="utf-8").read()
def inl(m):
    p = os.path.join(src, m.group(1)); js = open(p, encoding="utf-8").read().replace("</script", "<\\/script")
    return "<script>/* " + m.group(1) + " */\n" + js + "\n</script>"
h, n = re.subn(r'<script src="(lib/[^"]+\.js)"></script>', inl, h)
assert n >= 5, n
assert '<base ' not in h
h = h.replace("<head>", '<head><base href="' + base + '">', 1); assert '<base href' in h
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z: z.writestr("index.html", h)
print("lib inline", n, "· index", len(h), "· zip", os.path.getsize(out))
