# V310.308 · A8 vérifié (char néon : pas d'écran noir) · finitions vue tourelle : « TOURELLE » traduit, flèche violette du 1er jour cachée dans le viseur
import sys, json, os
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('M.chain <= 2))))); /* V310.251a */', 'M.chain <= 2))))) && !(G.fpv && !G.onFoot && G.ride && G.ride.kind === "tank"); /* V310.251a · V310.308 : jamais dans le viseur du char */')
rep('if (lum < 0.45) { const base = new THREE.Color(0x6e4a33);', 'if (lum < 0.45) { const base = new THREE.Color(0x9c6d4e); /* V310.308 (A7) : teinte calculée sur la couleur moyenne réelle de la texture foncée (avant : 0x6e4a33, la 5e teinte sortait claire et la dernière bronzée) */')
rep('function clothFix(c, skin, min) { if (c == null || skin == null || typeof c !== "number" || typeof skin !== "number") return c; if (labDE(c, skin) >= min) return c; const col = new THREE.Color(c), hsl = {}; col.getHSL(hsl);', 'function clothFix(c, skin, min) { if (c == null || skin == null || typeof c !== "number" || typeof skin !== "number") return c; { const h0 = {}; new THREE.Color(c).getHSL(h0); if (h0.s < 0.1) min = Math.min(min, 12); } /* V310.308 (A7) : un blanc, un gris ou un noir se voit toujours comme un vêtement · le t-shirt blanc restait gris avec la peau la plus claire */ if (labDE(c, skin) >= min) return c; const col = new THREE.Color(c), hsl = {}; col.getHSL(hsl);')
open(p, "w", encoding="utf-8").write(s)
T = [("TOURELLE", "TURRET", "TURM", "TORRETA", "TORRE", "БАШНЯ")]
if len(sys.argv) > 2:
    for d in sys.argv[2:]:
        for li, lg in enumerate(["en", "de", "es", "pt", "ru"]):
            f = os.path.join(d, lg + ".json")
            if not os.path.exists(f): continue
            raw = open(f, encoding="utf-8").read(); J = json.loads(raw); n = 0
            for row in T:
                k, v = (row[0], row[1]) if lg == "en" else (row[1], row[1 + li])
                if J.get(k) != v: J[k] = v; n += 1
            out = json.dumps(J, ensure_ascii=False, separators=(",", ":")) if raw.count("\n") < 3 else json.dumps(J, ensure_ascii=False, indent=1, separators=(",", ": "))
            open(f, "w", encoding="utf-8").write(out); print(f, n)
print("ok")
