# V310.302.1 (Testeur 19.12 12h31) : le conducteur ne descend plus jamais sous le bas de la voiture · siège posé sur le sol de la voiture (pas sur des rayons), bassin et pieds au moins 15 cm au-dessus · si le toit est trop bas (Minuit, Or), le conducteur est réduit au lieu d'être enfoncé
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)
# 1 · seatFit garde le toit mesuré et la hauteur des cheveux · l'ancien relevage par rayons (302) est retiré
i = s.index(' /* V310.302 (Thomas 19.12 : « le perso dépasse sous la voiture ») : les jambes restent au-dessus du plancher')
j = s.index('function carHalf(m)', i)
old = s[i:j]; assert old.endswith('} catch (e) {} }\n'), old[-40:]
s = s[:i] + ' pr.roofY = best[1]; pr.hTop = clamp(top - v.y, 0.1, 0.35); }\n' + s[j:]
# 2 · le siège final : sol de la voiture + 15 cm pour le bassin et les pieds, conducteur réduit si le toit manque
rep('function carHalf(m) {',
    'const SEATK = { foot: 0.665, pel: 0.705, head: 1.555, cap: { minuit: 0.8 } }; /* V310.302.1 : pose « Driving_Loop » mesurée (au-dessus de l\'origine du perso) */\n'
    'function seatFloor(car, pr, gh, meas) { if (!meMesh || !car) return; let fo = SEATK.foot, po = SEATK.pel, ho = SEATK.head;\n'
    '  if (meas) { try { meMesh.updateMatrixWorld(true); const W = new THREE.Vector3(), y0 = meMesh.position.y, m = {}; meMesh.traverse(o => { if (!o.isBone) return; const n = o.name.toLowerCase(); if (!m.f && /(foot_l|leftfoot)$/.test(n)) { o.getWorldPosition(W); m.f = W.y - y0; } else if (!m.p && /(pelvis|hips)$/.test(n)) { o.getWorldPosition(W); m.p = W.y - y0; } else if (!m.h && /head$/.test(n)) { o.getWorldPosition(W); m.h = W.y - y0; } });\n'
    '    if (m.f > 0.4 && m.f < 0.9) fo = m.f; if (m.p > 0.45 && m.p < 0.95) po = m.p; if (m.h > 1.2 && m.h < 1.9) ho = m.h; } catch (e) {} }\n'
    '  const lo = Math.min(fo, po), hi = ho + (pr.hTop || 0.16), F = gh + 0.17, roof = Math.min(pr.roofY != null ? pr.roofY : 1e9, gh + (pr.hgt || 1.4) * 0.97) - 0.04;\n'
    '  let k = 1; if (F + (hi - lo) > roof) k = clamp((roof - F) / (hi - lo), 0.62, 1); const cp = (!G.ride || G.ride.kind === "own") && SEATK.cap[P.car]; if (cp && cp < k) k = cp; /* la verrière de la Minuit est plus basse que sa boîte */\n'
    '  const yMin = F - gh - lo * k; if (k < 1) pr.seatY = yMin; else if (pr.seatY < yMin) pr.seatY = Math.min(yMin, roof - gh - hi); if (pr.seatY < yMin) pr.seatY = yMin; pr.seatS = k; }\n'
    'function carHalf(m) {')
# 3 · appliqué dès la montée (valeurs de la pose), puis avec la mesure réelle · taille du conducteur rendue dès qu'il descend
rep('pr.seatY = low ? -1.04 : clamp(hgt - 1.97, -0.55, 0.1); pr.seatChk = 12; pr.seatDz = 0; ',
    'pr.seatY = low ? -1.04 : clamp(hgt - 1.97, -0.55, 0.1); pr.seatChk = 12; pr.seatDz = 0; pr.hgt = hgt; ')
rep('/* V310.302 (Thomas 19.12 : « le perso de la citadine est assis trop bas ») : place avant, plus haut */ }\n      if (pr.seatChk > 0 && --pr.seatChk === 0) { try { seatFit(carMesh, pr, c.h); } catch (e) {} }',
    '/* V310.302 (Thomas 19.12 : « le perso de la citadine est assis trop bas ») : place avant, plus haut */ try { seatFloor(carMesh, pr, gh, false); } catch (e) {} }\n      if (pr.seatChk > 0 && --pr.seatChk === 0) { try { seatFit(carMesh, pr, c.h); } catch (e) {} try { seatFloor(carMesh, pr, gh, true); } catch (e) {} } { const u = meMesh.userData; if (u.s0 == null) u.s0 = meMesh.scale.y || 1; meMesh.scale.setScalar(u.s0 * (pr.seatS || 1)); u.seatT = performance.now(); } /* V310.302.1 */')
rep('try { veh2rShow(); } catch (e) {} /* V310.302 */',
    'try { veh2rShow(); } catch (e) {} /* V310.302 */ if (meMesh && meMesh.userData.s0 != null && meMesh.scale.y !== meMesh.userData.s0 && performance.now() - (meMesh.userData.seatT || 0) > 150) meMesh.scale.setScalar(meMesh.userData.s0); /* V310.302.1 : taille normale hors de la voiture */')
open(p, "w", encoding="utf-8").write(s)
print("ok")
