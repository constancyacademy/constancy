# V310.235a (Thomas, 8/12 17h34, capture : « encore des bonhommes cubes ») · cause : les passants créés AVANT l'arrivée des personnages 3D (HQ) gardaient leur forme de secours (cylindres et boules) toute la partie
# · chaque personnage de secours retient sa description · dès que les personnages 3D sont prêts, il est remplacé sur place par le vrai personnage (même position, même rôle, mêmes poignées d'animation), 12 par demi-seconde, les plus proches de la caméra d'abord
# · stat cubes-remplaces-<n> · window.__HUP pour tests/bonhommes_cubes.js
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "humanUpgrade" not in s
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep('function makeHuman(o) { if (o.player && P && P.equip && P.equip.costume && HQ.ready)', 'function makeHuman(o) { const o0 = o; if (o.player && P && P.equip && P.equip.costume && HQ.ready)')
rep('if (h && !o.player && HUMANS) HUMANS.add(h); return h; }', 'if (h && !HQ.ready && !o.player) { try { h.userData.opt0 = o0; } catch (e) {} } if (h && !o.player && HUMANS) HUMANS.add(h); return h; }')
F = r'''/* V310.235a · plus aucun bonhomme de secours (cylindres) une fois les personnages 3D chargés */
const HUP = { n: 0, st: 0 };
function humanUpgrade() { if (!HQ.ready || !HUMANS || !camera) return; const c = camera.position, L = []; for (const g of HUMANS) { const u = g.userData; if (u.q || u.upg || !u.opt0 || !g.parent) continue; L.push([g.position.distanceToSquared(c), g]); } if (!L.length) return; L.sort((a, b) => a[0] - b[0]);
  for (let i = 0; i < Math.min(12, L.length); i++) { const g = L[i][1], u = g.userData; u.upg = 1; let q = null; try { q = makeHuman(u.opt0); } catch (e) { q = null; } if (!q || !q.userData.q) continue; HUMANS.delete(q);
    g.children.slice().forEach(ch => { ch.visible = false; }); q.position.set(0, 0, 0); q.rotation.set(0, 0, 0); g.add(q); const keep = { manual: u.manual, lod: u.lod, opt0: u.opt0 }; Object.assign(u, q.userData, keep, { upg: 1, q: true, upInner: q });
    const k = HQ.rigged.indexOf(q); if (k >= 0) HQ.rigged[k] = g; else HQ.rigged.push(g); try { if (q.userData.clip) { const cl = q.userData.clip; u.clip = null; setClip(g, cl); } } catch (e) {} HUP.n++; }
  if (HUP.n && !HUP.st && L.length <= 12) { HUP.st = 1; try { stat("cubes-remplaces-" + HUP.n); } catch (e) {} } }
setInterval(() => { try { humanUpgrade(); } catch (e) {} }, 500); window.__HUP = () => { let leg = 0, near = 0; const c = camera && camera.position; HUMANS.forEach(g => { if (g.parent && !g.userData.q) { leg++; if (c && g.position.distanceTo(c) < 120) near++; } }); return { n: HUP.n, legacy: leg, near, ready: !!HQ.ready, total: HUMANS.size }; };
'''
rep('var HUMANS = new Set();', 'var HUMANS = new Set();\n' + F)
open(p, "w", encoding="utf-8").write(s); print("235a ok")
