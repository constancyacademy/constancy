# V310.250 · DÉBUT DE JEU PROPRE (Expert jeu 11/12 23h40 et 12/12 13h40 · règles de Thomas « Plus aucun cube », « Aucun bug en début de jeu »)
# 250a · MUR VIOLET PLAT : le Dépôt (D, 1re rue des zips) et la Salle étaient une boîte de plâtre unie, violette la nuit · maintenant vraie façade :
#        étages en façade photo art déco à fenêtres (allumées la nuit, même matière que la ville) + rez-de-chaussée en vitrines éclairées (DM.shopRow) · même coût (2 boîtes au lieu d'1, matières déjà chargées)
# 250b · CAMÉRA DE « BRAVO » : pendant la cinématique (CINE.on), toute voiture (la sienne garée, circulation) ou passant entre la caméra et le joueur / Thomas,
#        ou à moins de 2 m de la caméra, n'est pas dessiné pour l'image (la 249b ne cachait que si la caméra était DEDANS)
# 250c · CARRÉS ROSES : les « papiers qui s'envolent » étaient des rectangles unis 28 × 21 cm (roses sous les néons) · vraie forme : papier froissé
#        découpé (contour irrégulier, plis, ombre) en texture avec alphaTest, plus petit (18 × 14 cm) · même nombre, même coût
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
# 250a
rep('if (key === "shop") buildShowroom(cx, cz, F, h); else if (key === "market") buildMarket(cx, cz, F, h); else addGeo(deco[key === "home" ? 2 : 3], boxUV(F, h, F), cx, h / 2 + 0.25, cz);',
    'if (key === "shop") buildShowroom(cx, cz, F, h); else if (key === "market") buildMarket(cx, cz, F, h); else if ((key === "depot" || key === "gym") && winMats[8] && DM.shopRow) { /* V310.250a : vraie façade (plus de mur uni) */ addGeo(key === "gym" ? winMats[5] : winMats[8], boxUV(F, h - 5, F), cx, 5.25 + (h - 5) / 2, cz); addGeo(DM.shopRow, shopBox(F + 0.1, 5, F + 0.1), cx, 2.75, cz); } else addGeo(deco[key === "home" ? 2 : 3], boxUV(F, h, F), cx, h / 2 + 0.25, cz);')
# 250b
rep('  for (const q of peds) if (q && q.mesh) test(q.mesh, 2); for (const W of WALKERS) if (W && W.h) test(W.h, 2); } catch (e) {} }',
    '''  for (const q of peds) if (q && q.mesh) test(q.mesh, 2); for (const W of WALKERS) if (W && W.h) test(W.h, 2);
  /* V310.250b · cinématique (« Bravo ») : rien entre la caméra et les personnages, rien collé à la caméra */
  if (CINE.on) { const tg = []; if (meMesh) tg.push(meMesh.position); if (CINE.th) tg.push(CINE.th.position); const cand = []; if (carMesh) cand.push(carMesh); if (G.parked && G.parked.mesh) cand.push(G.parked.mesh);
    for (const a of traffic) if (a && a.mesh && Math.abs(a.mesh.position.x - cp.x) < 30 && Math.abs(a.mesh.position.z - cp.z) < 30) cand.push(a.mesh);
    for (const q of peds) if (q && q.mesh && Math.abs(q.mesh.position.x - cp.x) < 20 && Math.abs(q.mesh.position.z - cp.z) < 20) cand.push(q.mesh);
    for (const W of WALKERS) if (W && W.h && Math.abs(W.h.position.x - cp.x) < 20 && Math.abs(W.h.position.z - cp.z) < 20) cand.push(W.h);
    const a = CSH.a || (CSH.a = new THREE.Vector3()), t2 = CSH.t2 || (CSH.t2 = new THREE.Vector3());
    for (const m of cand) { if (!m || !m.visible || (CINE.th && m === CINE.th) || m === meMesh) continue; m.updateMatrixWorld(); const b = csBox(m), sc = Math.max(0.2, m.scale.x || 1), e = 0.3 / sc; m.worldToLocal(a.copy(cp));
      const dx = Math.max(b.min.x - a.x, 0, a.x - b.max.x), dy = Math.max(b.min.y - a.y, 0, a.y - b.max.y), dz = Math.max(b.min.z - a.z, 0, a.z - b.max.z); let hide = Math.hypot(dx, dy, dz) * sc < 2;
      if (!hide) for (const t of tg) { m.worldToLocal(t2.set(t.x, t.y + 1.2, t.z)); let t0 = 0, t1 = 1, ok = true; for (const k of ["x", "y", "z"]) { const d = t2[k] - a[k], lo = b.min[k] - e, hi = b.max[k] + e; if (Math.abs(d) < 1e-6) { if (a[k] < lo || a[k] > hi) { ok = false; break; } } else { let u = (lo - a[k]) / d, v = (hi - a[k]) / d; if (u > v) { const w = u; u = v; v = w; } t0 = Math.max(t0, u); t1 = Math.min(t1, v); if (t0 > t1) { ok = false; break; } } } if (ok) { hide = true; break; } }
      if (hide) { m.visible = false; CSH.hid.push(m); if (!CSH.cn) { CSH.cn = 1; stat("camera-cine-cache"); } } } }
  } catch (e) {} }''')
# 250c
rep('if (!LITTER.inst) { const g = new THREE.PlaneGeometry(0.28, 0.21); g.rotateX(-Math.PI / 2); LITTER.inst = new THREE.InstancedMesh(g, new THREE.MeshLambertMaterial({ color: 0xe9e4d8, side: THREE.DoubleSide }), LITTER.n);',
    '''if (!LITTER.inst) { const g = new THREE.PlaneGeometry(0.18, 0.14); g.rotateX(-Math.PI / 2);
    /* V310.250c : papier froissé découpé (plus de rectangle uni) */ const cv = document.createElement("canvas"); cv.width = cv.height = 64; const x = cv.getContext("2d"); x.translate(32, 32); x.beginPath(); const N = 11; for (let k = 0; k < N; k++) { const a = k / N * Math.PI * 2, r = 20 + ((k * 37) % 9) - (k % 3) * 3; x.lineTo(Math.cos(a) * r * 1.2, Math.sin(a) * r * 0.9); } x.closePath(); const gr = x.createLinearGradient(-24, -20, 24, 20); gr.addColorStop(0, "#d9d3c6"); gr.addColorStop(0.5, "#b9b2a4"); gr.addColorStop(1, "#8f897d"); x.fillStyle = gr; x.fill(); x.strokeStyle = "rgba(70,64,56,.55)"; x.lineWidth = 1.2; [[-18, -6, 10, 14], [-4, -16, 14, 6], [6, -10, -10, 16]].forEach(([a, b, c, d]) => { x.beginPath(); x.moveTo(a, b); x.lineTo(c, d); x.stroke(); }); x.fillStyle = "rgba(60,90,140,.35)"; for (let k = 0; k < 4; k++) x.fillRect(-14, -8 + k * 5, 18 - k * 3, 1.2);
    const tx = new THREE.CanvasTexture(cv); LITTER.inst = new THREE.InstancedMesh(g, new THREE.MeshLambertMaterial({ color: 0xffffff, map: tx, alphaTest: 0.5, side: THREE.DoubleSide }), LITTER.n);''')
open(p, "w", encoding="utf-8").write(s); print("250 ok")
