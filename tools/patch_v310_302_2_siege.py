# V310.302.2 (Testeur 19.12 13h04) : Minuit et Or, le conducteur avance sur les vrais sièges · les cheveux comptent dans la hauteur (haut des cheveux au plus au toit − 0,05 m), conducteur un peu réduit plutôt que de traverser le toit
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)
rep('const SEATK = { foot: 0.665, pel: 0.705, head: 1.555, cap: { minuit: 0.8 } };',
    'const SEATK = { foot: 0.665, pel: 0.705, head: 1.555, hair: 0.33, car: { minuit: { fw: 0.77, pel: 0.25, roof: 1.09 }, or: { fw: 0.5, pel: 0.4, roof: 1.285 }, hyper: { roof: 1.25 }, nacre: { roof: 1.27 }, givre: { roof: 1.27 } } }; /* V310.302.2 : sièges et toits mesurés par le Testeur (repère de la voiture) */')
rep('  const lo = Math.min(fo, po), hi = ho + (pr.hTop || 0.16), F = gh + 0.17, roof = Math.min(pr.roofY != null ? pr.roofY : 1e9, gh + (pr.hgt || 1.4) * 0.97) - 0.04;\n'
    '  let k = 1; if (F + (hi - lo) > roof) k = clamp((roof - F) / (hi - lo), 0.62, 1); const cp = (!G.ride || G.ride.kind === "own") && SEATK.cap[P.car]; if (cp && cp < k) k = cp; /* la verrière de la Minuit est plus basse que sa boîte */\n'
    '  const yMin = F - gh - lo * k; if (k < 1) pr.seatY = yMin; else if (pr.seatY < yMin) pr.seatY = Math.min(yMin, roof - gh - hi); if (pr.seatY < yMin) pr.seatY = yMin; pr.seatS = k; }',
    '  const C = ((!G.ride || G.ride.kind === "own") && SEATK.car[P.car]) || {}; if (C.fw) { pr.seatFw = C.fw; pr.seatDz = 0; }\n'
    '  const lo = Math.min(fo, po), hi = ho + Math.max(pr.hTop || 0, SEATK.hair), F = gh + 0.17, PL = C.pel != null ? gh + C.pel : -1e9, roof = (C.roof != null ? (C.fw ? gh + C.roof : Math.min(gh + C.roof, pr.roofY != null ? pr.roofY : 1e9)) : Math.min(pr.roofY != null ? pr.roofY : 1e9, gh + (pr.hgt || 1.4) * 0.97)) - 0.06;\n'
    '  let k = Math.min(1, (roof - F) / (hi - lo), C.pel != null ? (roof - PL) / (hi - po) : 1); k = clamp(k, 0.6, 1);\n'
    '  const yMin = Math.max(F - lo * k, PL - po * k) - gh, yMax = roof - gh - hi * k; pr.seatY = clamp(pr.seatY, yMin, Math.max(yMin, yMax)); if (C.pel != null || k < 1) pr.seatY = yMin; pr.seatS = k; }')
rep("    if (m.f > 0.4 && m.f < 0.9) fo = m.f; if (m.p > 0.45 && m.p < 0.95) po = m.p; if (m.h > 1.2 && m.h < 1.9) ho = m.h; } catch (e) {} }",
    "    const q = (meMesh.userData.s0 || 1) / (meMesh.scale.y || 1); ['f', 'p', 'h'].forEach(k => { if (m[k] != null) m[k] *= q; }); /* V310.302.2 : mesures ramenées à la taille normale du perso */\n"
    "    if (m.f > 0.4 && m.f < 0.9) fo = m.f; if (m.p > 0.45 && m.p < 0.95) po = m.p; if (m.h > 1.2 && m.h < 1.9) ho = m.h;\n"
    "    let hb = null; meMesh.traverse(o => { if (!hb && o.isBone && /head/i.test(o.name) && !/top|end/i.test(o.name)) hb = o; }); if (hb) { hb.getWorldPosition(W); let ht = W.y; const bb = new THREE.Box3(); hb.traverse(o => { if (o.isMesh && o.visible && o.geometry) { bb.setFromObject(o); if (!bb.isEmpty() && bb.max.y < W.y + 1) ht = Math.max(ht, bb.max.y); } }); const hm = (ht - W.y) * q; if (hm > 0.05 && hm < 0.6) pr.hairM = hm; } } catch (e) {} }")
rep("hi = ho + Math.max(pr.hTop || 0, SEATK.hair)", "hi = ho + Math.max(pr.hairM || 0, SEATK.hair)")
open(p, "w", encoding="utf-8").write(s)
print("ok")
