# V310.206d (gameplay de Thomas du 7/12 16h49 : « on passe à travers les voitures ») :
# 1) à pied, on ne traverse plus les voitures de la circulation ni les véhicules à louer (boîte orientée de chaque véhicule, on glisse le long de la carrosserie)
# 2) les boîtes des voitures garées (park3DAdd → sudBox) comptent aussi en ville (pushSudBoxes s'appliquait seulement hors de la ville)
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
rep("for (const p of peds) test(p.mesh); if (typeof CROSS !== \"undefined\") for (const c of CROSS.list) test(c.h);",
    "for (const p of peds) test(p.mesh); if (typeof CROSS !== \"undefined\") for (const c of CROSS.list) test(c.h);"
    " /* V310.206d : véhicules solides à pied */ const box = (x, z, h, hl, hw) => { const dx = me.x - x, dz = me.z - z; if (dx * dx + dz * dz > 100) return; const fx = Math.sin(h), fz = Math.cos(h), rx = fz, rz = -fx, M = 0.42; let lf = dx * fx + dz * fz, lr = dx * rx + dz * rz; const pf = hl + M - Math.abs(lf), pr = hw + M - Math.abs(lr); if (pf <= 0 || pr <= 0) return; if (pf < pr) lf = Math.sign(lf || 1) * (hl + M); else lr = Math.sign(lr || 1) * (hw + M); me.x = x + fx * lf + rx * lr; me.z = z + fz * lf + rz * lr; pushSudBoxes.zone = true; };"
    " try { for (const a of traffic) { if (a.gone || !a.mesh || !a.mesh.visible) continue; carDims(a); box(a.x, a.z, a.h, a.hl, a.hw + 0.1); } } catch (e) {}"
    " try { for (const r of rentals) { if (!r || !r.mesh || !r.mesh.visible || r === G.ride) continue; const k = r.kind || \"\", moto = /moto|scoot|velo|cross|bike/.test(k), avion = /plane|avion|jet|heli/.test(k); if (avion) continue; const x = r.mesh.position.x, z = r.mesh.position.z, h = r.mesh.rotation.y; box(x, z, h, moto ? 0.95 : 2.2, moto ? 0.35 : 0.95); } } catch (e) {}")
rep("function pushSudBoxes(o) { if ((Math.abs(o.x) < HALF + 20 && Math.abs(o.z) < HALF + 20) || !SUDB.map.size) return false;",
    "function pushSudBoxes(o) { if (!SUDB.map.size) return false; /* V310.206d : partout, ville comprise (voitures garées) */")
open(p, "w", encoding="utf-8").write(s); print("206d OK")
