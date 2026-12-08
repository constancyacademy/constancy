# V310.228 (file de l'Expert jeu 8/12 14h15, tâches 1 et 2 · Build 006 de Y8)
# 228a départ propre : aucune bulle « Info » (feu d'artifice, réseau social, conseils) avant la fin de la 1re livraison de la session ET 60 s de jeu (3 min au plus), elles attendent puis passent une par une (2 au plus) · « Grab the cash » retiré (le bandeau de la mission suffit) · auto-avance à 6 s sur téléphone (8 s sur ordinateur)
# 228b 3e livraison en moins de 2 min 30 : au Jour 1, 1re livraison suivante à 110-170 m, 2e à 150-230 m, puis 220-340 m, toujours devant la voiture · stats livraison-2-<s> et livraison-3-<s> (secondes de jeu, par 10 s)
import sys, re
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "startQuiet" not in s
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep('function notify(kind, html, secs = 7) {\n  try { if (dpNoteWait(kind, html, secs)) return; } catch (e) {}',
    '''function startQuiet() { try { if (CREATOR || G.mode !== "play" || !G.playT0) return false; const t = performance.now() - G.playT0; if (t > 180000) return false; return !(G.sessDel > 0) || t < 60000; } catch (e) { return false; } } /* V310.228a */
setInterval(() => { try { if (G.sqQ && G.sqQ.length && !startQuiet()) { const q = G.sqQ.slice(-2); G.sqQ = []; q.forEach((a, i) => setTimeout(() => notify(a[0], a[1], a[2]), 1500 + i * 2600)); } } catch (e) {} }, 1000);
function notify(kind, html, secs = 7) {
  try { if (dpNoteWait(kind, html, secs)) return; } catch (e) {}
  try { if (startQuiet()) { const Q = G.sqQ = G.sqQ || []; if (!Q.some(a => a[1] === html)) Q.push([kind, html, secs]); return; } } catch (e) {} /* V310.228a (expert) : départ propre, une seule chose à l'écran : la commande */''')
rep('setTimeout(() => { try { help("<b>Grab the cash.</b> Your first delivery pays for a better car.", 7); } catch (e) {} }, 1600);', '/* V310.228a : plus de « Grab the cash » par-dessus le bandeau de la commande */')
rep('if (n - AIDC.t0 > 8000 && !AIDC.creep', 'if (n - AIDC.t0 > (TOUCH_DEV() ? 6000 : 8000) && !AIDC.creep')
rep('if (ok && M.type === "livraison") try { serieHit(); } catch (e) {} /* V310.220b */',
    'if (ok && M.type === "livraison") try { serieHit(); } catch (e) {} /* V310.220b */ if (ok && M.type === "livraison") { try { G.sessDel = (G.sessDel || 0) + 1; const nD = (P && P.deliveries || 0) + 1; if ((nD === 2 || nD === 3) && G.playT0) stat("livraison-" + nD + "-" + Math.min(600, Math.round((performance.now() - G.playT0) / 10000) * 10) + "s"); } catch (e) {} } /* V310.228 */')
rep('if (!G.onFoot && j1Front(G.car, 220, 340)) { x = G.j1F[0]; z = G.j1F[1]; d = G.j1F[2]; } /* V310.72 (expert jeu) : la livraison suivante est toujours devant la voiture */ else do { x = rc(Math.floor(rand(1, NB))); z = rc(Math.floor(rand(1, NB))); d = Math.hypot(x - c.x, z - c.z); k++; } while ((d < 220 || d > 340) && k < 80);',
    'const nn = (G.j1N || 0) + 1, D0 = (P.day || 1) === 1 ? (nn === 1 ? 110 : nn === 2 ? 150 : 220) : 220, D1 = (P.day || 1) === 1 ? (nn === 1 ? 170 : nn === 2 ? 230 : 340) : 340; /* V310.228b (expert) : la 3e livraison avant 2 min 30 */ if (!G.onFoot && (j1Front(G.car, D0, D1) || j1Front(G.car, D0 * 0.8, D1 * 1.25))) { x = G.j1F[0]; z = G.j1F[1]; d = G.j1F[2]; } /* V310.72 (expert jeu) : la livraison suivante est toujours devant la voiture */ else do { x = rc(Math.floor(rand(1, NB))); z = rc(Math.floor(rand(1, NB))); d = Math.hypot(x - c.x, z - c.z); k++; } while ((d < D0 || d > D1) && k < 80);')
s, n = re.subn(r'GAME_V = "310\.227"', 'GAME_V = "310.228"', s); assert n >= 1
open(p, "w", encoding="utf-8").write(s); print("228 ok")
