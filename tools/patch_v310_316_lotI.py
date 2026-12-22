# V310.316 · lot I (base V310.315) · rien d'autre du validé ne change, GAME_V inchangé
#   · I1 : le jour affiché par les cartes du retour et du coffre suit P.day (comme le HUD, le téléphone et le menu)
#   · I2 : fumée des dégâts : les bouffées s'effacent près de la caméra, plus claires de jour sur la neige (l'effet reste)
#   · I3 : la caméra extérieure ne rentre plus dans la carrosserie (la sienne et celle des véhicules proches) : collée à un mur ou pendant un tête-à-queue, elle passe au-dessus du toit et regarde la voiture (fini l'intérieur noir de la carrosserie)
#   · I4 : en avion, regard à la souris (clic droit ou glisser en haut de l'écran) comme en voiture, en vue extérieure et en cabine · commandes de vol inchangées
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# ---------- I1 ----------
rep('d.innerHTML = `<div class="ck">Coffre du Jour ${Math.max(2, P.day || 2)}</div>',
    'd.innerHTML = `<div class="ck">Coffre du Jour ${P.day || 1}</div>')
rep('`<div class="ck">Jour ${day} · Ton coffre</div>', '`<div class="ck">Jour ${P.day || 1} · Ton coffre</div>')
rep('`<div class="ck">Jour ${day}</div><div class="ct">Ta série continue</div>', '`<div class="ck">Jour ${P.day || 1}</div><div class="ct">Ta série continue</div>')
rep('return `<div class="chestw"><div class="ck">Coffre du Jour 2</div>', 'return `<div class="chestw"><div class="ck">Coffre du Jour ${P.day || 1}</div>')
rep('t = due ? "Ton cadeau du Jour 2 t\'attend." :', 't = due ? `Ton cadeau du Jour ${P.day || 1} t\'attend.` :')

# ---------- I2 ----------
rep('const c0 = dark ? 0.3 : 0.88; sp.c = c0 * (1 - 0.4 * nk); sp.a = dark ? 0.8 : 0.6;',
    'const sk = (typeof SNOW !== "undefined" && SNOW.k) || 0, c0 = dark ? 0.3 + 0.25 * (1 - nk) * sk : 0.88; sp.c = c0 * (1 - 0.4 * nk); sp.a = dark ? 0.8 - 0.22 * (1 - nk) * sk : 0.6; /* V310.316 · I2 : de jour sur la neige, fumée grise plus claire */')
rep('p.s.material.opacity = Math.max(0, p.a * Math.min(1, u * 6) * (1 - u)); if (p.t >= p.life) p.s.visible = false; } }',
    'const fA = G.fpv ? 0.8 : 2.2, fB = G.fpv ? 2.6 : 6.5, fq = clamp((p.s.position.distanceTo(camera.position) - fA) / (fB - fA), 0, 1); p.s.material.opacity = Math.max(0, p.a * Math.min(1, u * 6) * (1 - u) * fq * fq * (3 - 2 * fq)); if (p.t >= p.life) p.s.visible = false; } } /* V310.316 · I2 (Thomas 21.12, panneaux B et C : grosses taches rondes sombres sur la neige) : les bouffées laissées derrière la voiture passaient à moins de 2 m de la caméra · elles s\'effacent en approchant de la caméra */')

# ---------- I3 ----------
rep('function camClip(o, tx, tz, cy, gy) {',
    '/* V310.316 · I3 (Thomas 21.12, 2:30 : « la caméra passe dans la carrosserie », vue intérieure noire au contact) : chaque véhicule est une gélule (longueur, largeur, toit) prise une fois sur ses pièces, dans son repère */\n'
    'function vehCap(m) { const u = m.userData; if (u._hl == null) { let hw = 1, hl = 2.3, top = 1.5; try { m.updateMatrixWorld(true); const inv = new THREE.Matrix4().copy(m.matrixWorld).invert(), M = new THREE.Matrix4(), b = new THREE.Box3(), e = new THREE.Box3(); m.traverse(o => { if (!o.isMesh || o.isSprite || !o.geometry) return; const mt = o.material; if (mt && !Array.isArray(mt) && mt.transparent && !mt.depthWrite) return; if (!o.geometry.boundingBox) o.geometry.computeBoundingBox(); M.multiplyMatrices(inv, o.matrixWorld); e.copy(o.geometry.boundingBox).applyMatrix4(M); b.union(e); }); if (!b.isEmpty()) { const sx = Math.abs(m.scale.x) || 1, sy = Math.abs(m.scale.y) || 1, sz = Math.abs(m.scale.z) || 1; hw = Math.max(-b.min.x, b.max.x) * sx; hl = Math.max(-b.min.z, b.max.z) * sz; top = b.max.y * sy; } } catch (e) {} u._hw = clamp(hw, 0.3, 1.6); u._hl = clamp(hl, 0.5, 9); u._ct = clamp(top, 0.6, 6); } return u; }\n'
    'function vehIn(m, x, y, z, pad) { const u = vehCap(m), p = m.position, dx = x - p.x, dz = z - p.z, R = u._hl + u._hw + pad; if (Math.abs(dx) > R || Math.abs(dz) > R) return -1; const top = p.y + u._ct; if (y > top + pad) return -1; const h = m.rotation.y, fx = Math.sin(h), fz = Math.cos(h), w = u._hw + pad, L = Math.max(0, u._hl - u._hw), t = clamp(dx * fx + dz * fz, -L, L), ex = dx - fx * t, ez = dz - fz * t; return ex * ex + ez * ez < w * w ? top : -1; }\n'
    'function vehNear(x, z, r) { const L = []; for (const a of traffic) { const m = a.mesh; if (m && m.visible && m !== carMesh && Math.abs(m.position.x - x) < r && Math.abs(m.position.z - z) < r) L.push(m); } for (const q of rentals) { const m = q.mesh; if (m && m.visible && m.parent && m !== carMesh && Math.abs(m.position.x - x) < r && Math.abs(m.position.z - z) < r) L.push(m); } return L; }\n'
    'function camClip(o, tx, tz, cy, gy) {')
rep('  const fc = camClip(o, tx, tz, cy, gy); G.camF = (G.camF || 1) + (fc - (G.camF || 1)) * Math.min(1, dt * (fc < (G.camF || 1) ? 14 : 2.5)); // contre un mur : la caméra se rapproche vite, puis recule en douceur\n'
    '  if (G.camF < 0.999) { tx = o.x + (tx - o.x) * G.camF; tz = o.z + (tz - o.z) * G.camF; cy = gy + 1.6 + (cy - gy - 1.6) * Math.max(G.camF, 0.55); }\n',
    '  const fc = camClip(o, tx, tz, cy, gy); G.camF = (G.camF || 1) + (fc - (G.camF || 1)) * Math.min(1, dt * (fc < (G.camF || 1) ? 14 : 2.5)); // contre un mur : la caméra se rapproche vite, puis recule en douceur\n'
    '  if (G.camF < 0.999) { tx = o.x + (tx - o.x) * G.camF; tz = o.z + (tz - o.z) * G.camF; cy = gy + 1.6 + (cy - gy - 1.6) * Math.max(G.camF, 0.55); }\n'
    '  const vNr = !G.inside ? vehNear(o.x, o.z, back + 6) : [], cy0 = cy; if (!foot && carMesh && !G.inside && !onBoat) { const u = vehCap(carMesh), need = u._hl + 0.9, dh = Math.hypot(tx - o.x, tz - o.z); if (dh < need) cy = Math.max(cy, carMesh.position.y + u._ct + 0.55 + (1 - dh / need) * 1.1); } for (const m of vNr) { const t = vehIn(m, tx, cy, tz, 0.45); if (t >= 0) cy = Math.max(cy, t + 0.6); } G.camLS = (G.camLS || 0) + ((cy - cy0) - (G.camLS || 0)) * Math.min(1, dt * 6); if (G.camLS < 1e-3) G.camLS = 0; /* V310.316 · I3 : collée à un mur, la caméra passe au-dessus du toit au lieu d\'entrer dans la carrosserie · pareil au-dessus d\'un véhicule proche */\n')
rep('  cy = Math.max(cy, gy + 0.55); if (camera.position.y < gy + 0.5) camera.position.y = gy + 0.5;\n',
    '  cy = Math.max(cy, gy + 0.55); if (camera.position.y < gy + 0.5) camera.position.y = gy + 0.5;\n'
    '  { const cp = camera.position; if (!foot && carMesh && !G.inside && !onBoat) { const t = vehIn(carMesh, cp.x, cp.y, cp.z, 0.3); if (t >= 0) cp.y = t + 0.3; } for (const m of vNr) { const t = vehIn(m, cp.x, cp.y, cp.z, 0.3); if (t >= 0) cp.y = t + 0.3; } } /* V310.316 · I3 : pendant le rattrapage (choc, tête-à-queue), la caméra ne traverse plus une carrosserie */\n')
rep('(foot ? VF[2] : VC[2]) + gy + Math.tan(', '(foot ? VF[2] : VC[2]) + gy - (G.camLS || 0) * 2.5 + Math.tan(') # V310.316 · I3 : montée au-dessus du toit, elle regarde la voiture

# ---------- I4 ----------
rep('tx = c.x - Math.sin(c.h) * back, tz = c.z - Math.cos(c.h) * back, ty = Math.max(c.alt + up - Math.sin(c.pitch) * back * 0.6, GH(tx, tz) + 2);',
    'lY = G.lookYaw || 0, lP = G.lookPitch || 0, lh = c.h + lY, tx = c.x - Math.sin(lh) * back, tz = c.z - Math.cos(lh) * back, ty = Math.max(c.alt + up - Math.sin(c.pitch) * back * 0.6 + lP * back * 0.6, GH(tx, tz) + 2); /* V310.316 · I4 (Thomas 21.12, 7:17 : « on peut pas regarder autour de soi en avion ») : le regard à la souris tourne la caméra autour de l\'avion, comme en voiture */')
rep('camera.lookAt(c.x + Math.sin(c.h) * 14, c.alt + 2 + Math.sin(c.pitch) * 10, c.z + Math.cos(c.h) * 14);',
    '{ const fw = 14 * Math.max(0, Math.cos(lY)); camera.lookAt(c.x + Math.sin(c.h) * fw, c.alt + 2 + Math.sin(c.pitch) * 10 * fw / 14 + Math.max(0, -lP) * 12, c.z + Math.cos(c.h) * fw); }')
rep('camera.rotateX(-0.06);', 'camera.rotateX(-0.06); if (G.lookYaw || G.lookPitch) { camera.rotateY(G.lookYaw || 0); camera.rotateX(-(G.lookPitch || 0) * 0.7); } /* V310.316 · I4 : en cabine aussi */')

open(p, "w", encoding="utf-8").write(s); print("ok lot I")
