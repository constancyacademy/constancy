# V310.206f (Thomas 07/12 17h22 : « on peut toujours pas prendre des tracteurs ») : les tracteurs et moissonneuses
# qui labourent les champs (COUNTRY.tr) se prennent comme une voiture de la circulation : le paysan descend, on conduit.
import sys
p = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(p).read()
a = "    if (DK.near) lane(DK.cars, \"dk\"); if (RDX.ready) lane(RDX.cars, \"rdx\");"
assert s.count(a) == 1
s = s.replace(a, a + "\n    /* V310.206f : tracteurs et moissonneuses des champs */ if (typeof COUNTRY !== \"undefined\" && COUNTRY.tr) COUNTRY.tr.forEach(t => { const g = t.g; if (!g || !g.visible || t.bad) return; const p = g.position, d = Math.hypot(me.x - p.x, me.z - p.z); if (d < (t.combine ? 6 : 4.8) && d < bd) { bd = d; best = { own: false, kind: \"tracteur\", r: { x: p.x, z: p.z, h: g.rotation.y, mesh: g, offroad: true }, tractor: t }; } });")
b = "    if (n.q) n.q.frozen = true;"
assert s.count(b) == 1
s = s.replace(b, b + "\n    if (n.tractor) { const t = n.tractor, i = COUNTRY.tr.indexOf(t); if (i >= 0) COUNTRY.tr.splice(i, 1); if (t.dust) t.dust.visible = false; t.g.rotation.z = 0; [...t.g.children].forEach(ch => { if (ch.userData && ch.userData.mixer) t.g.remove(ch); }); try { stat(\"tracteur-champ-pris\"); } catch (e) {} } /* V310.206f : le paysan descend du tracteur */")
open(p, 'w').write(s); print('206f ok')
