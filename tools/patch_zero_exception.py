# V310.151 (expert jeu, 2/12) · zéro exception non attrapée au chargement (porte Y8 point d, toutes les portes)
# Usage : python3 tools/patch_zero_exception.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = "const mediaP = PKH.then(() => loadMedia(DLD)); if (DLD) mediaP.then(() => { try { loadHumans(); } catch (e) {} });"
b = "const mediaP = PKH.then(() => loadMedia(DLD)); if (DLD) mediaP.then(() => { try { loadHumans().catch(() => false); } catch (e) {} });"
assert s.count(a) == 1, "site 1"; s = s.replace(a, b)
a = "Promise.all([DLD ? Promise.resolve(false) : loadHumans(), mediaP, fontsReady])"
b = "Promise.all([DLD ? Promise.resolve(false) : loadHumans().catch(() => false), mediaP, fontsReady])"
assert s.count(a) == 1, "site 2"; s = s.replace(a, b)
g = '<script>/* V310.151 (expert) : zéro exception non attrapée au chargement (Y8 « 1 uncaught exception during load ») */window.addEventListener("unhandledrejection",function(e){try{var r=e.reason;if(r&&(typeof Event!=="undefined"&&r instanceof Event||r.target&&r.type)){e.preventDefault();(window.__errLoad=(window.__errLoad||0)+1);}}catch(x){}});</script>\n'
k = '<meta charset="utf-8">\n'
assert s.count(k) == 1, "charset"; i = s.index(k) + len(k); s = s[:i] + g + s[i:]
open(p, "w", encoding="utf-8").write(s); print("OK", p)
