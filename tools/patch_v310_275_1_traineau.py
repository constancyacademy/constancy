# V310.275.1 · LOT 3 c · MISSION « LE TRAÎNEAU LÂCHE SES CADEAUX » (Expert jeu 15/12, file épongée du 16/12)
# Le soir, en décembre, le traîneau passe au-dessus de l'avenue (on ne le voit pas : pas de modèle, jamais de cubes) et lâche 5 cadeaux
# qui tombent du ciel sur la route devant le joueur · 60 s pour les ramasser en roulant · somme vraie affichée (450 $ le cadeau, +450 $ les 5, total divisible par la prime ×3)
# Jour 1 des plateformes : à la place de la 4e mission (après la 3e livraison), jamais avant, sans prendre la main · ?mission=traineau pour les tests
import sys, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('location.search.match(/[?&]mission=(fourgon|rouge|crew|cascade|escadrille)/)', 'location.search.match(/[?&]mission=(fourgon|rouge|crew|cascade|escadrille|traineau)/)')
START = r'''else if (k === "traineau") { const h = c.h || 0; let dest = null; try { if (j1Front(c, 180, 320)) dest = [G.j1F[0], G.j1F[1]]; } catch (e) {} if (!dest) { const n = actNode(c, 3); dest = [rc(n[0]), rc(n[1])]; } actGps(dest[0], dest[1]);
    let pts = null; try { const r = gpsRoute(); if (r && r.pts && r.pts.length > 1) pts = r.pts; } catch (e) {} if (!pts) pts = [[c.x, c.z], [c.x + Math.sin(h) * 200, c.z + Math.cos(h) * 200]];
    const spots = []; let d = 0, want = 35; for (let i = 1; i < pts.length && spots.length < 5; i++) { const [x0, z0] = pts[i - 1], [x1, z1] = pts[i], sl = Math.hypot(x1 - x0, z1 - z0); if (sl < 0.01) continue; while (spots.length < 5 && want <= d + sl) { const f = (want - d) / sl, nx = -(z1 - z0) / sl, nz = (x1 - x0) / sl, o = (spots.length % 2 ? 1.6 : -1.6); spots.push([x0 + (x1 - x0) * f + nx * o, z0 + (z1 - z0) * f + nz * o]); want += 32; } d += sl; }
    while (spots.length < 5) { const k2 = spots.length, q = 35 + k2 * 32; spots.push([c.x + Math.sin(h) * q, c.z + Math.cos(h) * q]); }
    const COL = [[0xd7263d, 0xf6c945], [0x1f8a4c, 0xf4f2ee], [0x2f6bff, 0xf6c945], [0xff3fa4, 0xffffff], [0xf6c945, 0xd7263d]], bx = new THREE.BoxGeometry(0.95, 0.8, 0.95), rb1 = new THREE.BoxGeometry(0.99, 0.84, 0.2), rb2 = new THREE.BoxGeometry(0.2, 0.84, 0.99), bw = new THREE.TorusGeometry(0.17, 0.06, 6, 12);
    try { dreamBillAssets(); } catch (e) {}
    ACT.gifts = spots.map(([x, z], i) => { const g = new THREE.Group(), m1 = new THREE.MeshLambertMaterial({ color: COL[i][0], emissive: COL[i][0], emissiveIntensity: 0.25 }), m2 = new THREE.MeshLambertMaterial({ color: COL[i][1], emissive: COL[i][1], emissiveIntensity: 0.3 }); m1.userData.noSnow = m2.userData.noSnow = true;
      g.add(new THREE.Mesh(bx, m1)); g.add(new THREE.Mesh(rb1, m2)); g.add(new THREE.Mesh(rb2, m2)); const b1 = new THREE.Mesh(bw, m2); b1.position.y = 0.5; b1.rotation.y = 0.8; g.add(b1); const b2 = b1.clone(); b2.rotation.y = -0.8; g.add(b2);
      const hl = new THREE.Sprite(DBILL && DBILL.halo ? DBILL.halo : new THREE.SpriteMaterial({ color: 0xffe08a, transparent: true, opacity: 0.5 })); hl.scale.set(3.6, 3.6, 1); hl.position.y = 0.3; g.add(hl); g.scale.setScalar(1.9);
      const gy = GH(x, z) + 0.75; g.position.set(x, gy + 32, z); g.frustumCulled = false; scene.add(g); ACT.objs.push(g); let bm = null; try { bm = lightBeam(45, 1.1, 2.2, COL[i][0]); bm.position.set(x, GH(x, z), z); bm.frustumCulled = false; bm.visible = false; scene.add(bm); ACT.objs.push(bm); } catch (e) {} return { g, bm, x, z, gy, t: -i * 0.35, got: false, ph: i * 1.3 }; });
    ACT.got = 0; ACT.t = 60; actFlash("CADEAUX !"); actBar("LE TRAÎNEAU", "Ramasse les cadeaux en roulant."); help("<b>Le traîneau du Père Noël passe au-dessus de l'avenue.</b> Il lâche 5 cadeaux sur la route : ramasse-les en roulant, 60 secondes.", 6); try { shakeAdd(0.25); } catch (e) {} }
  '''
rep('else if (k === "cascade") { ACT.t = 60; ACT.pts = 0;', START + 'else if (k === "cascade") { ACT.t = 60; ACT.pts = 0;')
UPD = r'''if (ACT.k === "traineau") { const L = ACT.gifts || []; let left = 0;
    L.forEach(q => { if (q.got) return; left++; q.t += dt; const f = clamp(q.t / 1.4, 0, 1), y = q.t < 0 ? q.gy + 32 : q.gy + 32 * (1 - f * f) + (f >= 1 ? Math.sin(T * 2.4 + q.ph) * 0.15 : 0); q.g.position.y = y; q.g.rotation.y += dt * (f >= 1 ? 1.2 : 4); q.g.visible = q.t >= 0; if (q.bm) { q.bm.visible = f >= 1; if (q.bm.material.uniforms && q.bm.material.uniforms.k) q.bm.material.uniforms.k.value = 0.55 + 0.25 * Math.sin(T * 4 + q.ph); }
      if (q.t >= 0 && y - q.gy < 4 && Math.hypot(q.x - me.x, q.z - me.z) < 4.6) { q.got = true; q.g.visible = false; if (q.bm) q.bm.visible = false; ACT.got++; left--; try { sfx.coin ? sfx.coin() : sfx.ping(); } catch (e) {} try { cashFly(450); } catch (e) {} stat("act-traineau-cadeau-" + ACT.got); } });
    const nx = L.find(q => !q.got); if (nx) actGps(nx.x, nx.z); actUI(ACT.got / 5, ACT.t, ACT.got + "/5 cadeaux", "LE TRAÎNEAU");
    if (!left) actEnd(true); else if (ACT.t <= 0) { if (ACT.got > 0) actEnd(true); else actEnd(false, "temps"); } }
  else '''
rep('if (ACT.k === "rouge") { if (ACT.beam)', UPD + 'if (ACT.k === "rouge") { if (ACT.beam)')
rep('else if (k === "escadrille") { const n = ACT.got || 0, all = n >= 8;', 'else if (k === "traineau") { const n = ACT.got || 0, all = n >= 5; stat("act-traineau-" + n); pay(n * 450 + (all ? 450 : 0)); help(all ? "<b>5 cadeaux sur 5.</b> Le Père Noël te doit une fière chandelle. +2 700 $" : "<b>" + n + " cadeaux sur 5.</b> Joyeux Noël, Constancy City. +" + fmtSp(n * 450) + " $", 6); try { feedPost("ville", "Des cadeaux tombés du ciel sur l\'avenue… et un livreur qui les ramasse tous. 🎁🛷", { toast: false }); } catch (e) {} }\n    else if (k === "escadrille") { const n = ACT.got || 0, all = n >= 8;')
# Jour 1 des plateformes : la 4e mission, le soir, en décembre
rep('  return false; }\n/* V310.220b · TOUJOURS UNE COMMANDE', '  if (n === 3 && !G.j1TrDone && (() => { try { const d = xmasDay(), hh = hourNow(); return d >= 1 && d <= 31 && (hh >= 17 || hh < 6); } catch (e) { return false; } })()) { G.j1TrDone = 1; let ok = false; try { ok = actStart("traineau"); } catch (e) {} if (ok && ACT.on) { stat("j1-traineau"); return true; } } /* V310.275.1 : le traîneau à la place de la 4e mission */\n  return false; }\n/* V310.220b · TOUJOURS UNE COMMANDE')
# les missions d'action (fourgon, code rouge, crew, cascadeur, escadrille, traîneau) n'étaient pas protégées : la commande automatique
# des plateformes (sbTick, 2,5 à 5 s sans commande) ou la chaîne du Jour 1 (j1Tick) en créait une pendant l'action, ce qui l'annulait aussitôt
rep('function sbBusy() { return pgHold() || ', 'function sbBusy() { return actOn() || pgHold() || ')
rep('function j1Tick() { if (G.proloWait', 'function j1Tick() { if (actOn()) return; if (G.proloWait')
open(dst, "w", encoding="utf-8").write(s)
T = {"LE TRAÎNEAU": "THE SLEIGH", "Ramasse les cadeaux en roulant.": "Grab the gifts as you drive.", "Cadeaux !": "Gifts!", "CADEAUX !": "GIFTS!",
     "Le traîneau du Père Noël passe au-dessus de l'avenue.": "Santa's sleigh is flying over the avenue.", "Il lâche # cadeaux sur la route : ramasse-les en roulant, # secondes.": "It's dropping # gifts on the road: grab them as you drive, # seconds.",
     "Le traîneau du Père Noël passe au-dessus de l'avenue. Il lâche # cadeaux sur la route : ramasse-les en roulant, # secondes.": "Santa's sleigh is flying over the avenue. It's dropping # gifts on the road: grab them as you drive, # seconds.",
     "#/# cadeaux": "#/# gifts", "# cadeaux sur #.": "# gifts out of #.", "Le Père Noël te doit une fière chandelle.": "Santa owes you one.", "Le Père Noël te doit une fière chandelle. +# $": "Santa owes you one. +$#",
     "Joyeux Noël, Constancy City.": "Merry Christmas, Constancy City.", "Joyeux Noël, Constancy City. +# $": "Merry Christmas, Constancy City. +$#",
     "Des cadeaux tombés du ciel sur l'avenue… et un livreur qui les ramasse tous. 🎁🛷": "Gifts falling from the sky onto the avenue… and a courier grabbing every one. 🎁🛷"}
for p in sys.argv[3:]:
    d = json.load(open(p, encoding="utf-8")); d.update(T); json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("ok")
