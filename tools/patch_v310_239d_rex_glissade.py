# V310.239d (Thomas, 9/12 10h15, vidéo du parc : « Le Rex bouge dans tous les sens, il sort de l'enclos ») · cause mesurée : l'animation de marche Tripo fait descendre le bassin de 1,2 unité sur chaque boucle puis le remet d'un coup (dérive du bassin) · à l'échelle du Rex (× 50) le corps glissait de plusieurs dizaines de mètres et sautait à chaque boucle
# · le bassin (BoneRoot, Hip, Pelvis) garde la position de la pose debout pendant la marche : les pattes, la queue et la tête bougent, le corps reste dans l'enclos
import sys
f = sys.argv[1]; s = open(f, encoding="utf-8").read()
if "V310.239d" in s: print("déjà appliqué"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('const an = (g.animations || []).map(a => { a.name = /jaw|roar|stand/i.test(a.name) ? "Roar" : "Walk"; return a; }); if (!an.length) return;',
    'const an = (g.animations || []).map(a => { a.name = /jaw|roar|stand/i.test(a.name) ? "Roar" : "Walk"; return a; }); if (!an.length) return; try { const st = an.find(a => a.name === "Roar"), wk = an.find(a => a.name === "Walk"); if (st && wk) wk.tracks.forEach(t => { if (!/^(BoneRoot|Hip|Pelvis)\\.position$/.test(t.name)) return; const r = st.tracks.find(u => u.name === t.name); if (!r) return; for (let i = 0; i < t.values.length; i += 3) { t.values[i] = r.values[0]; t.values[i + 1] = r.values[1]; t.values[i + 2] = r.values[2]; } }); } catch (e) {} /* V310.239d : plus de dérive du bassin pendant la marche */')
open(f, "w", encoding="utf-8").write(s); print("V310.239d appliqué", f)
