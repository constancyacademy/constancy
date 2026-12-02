# V310.157 (sprint 2/12, idées de Thomas) : des familles dans la rue (un enfant qui trottine à côté d'un parent)
# et des bébés dans une bouée dans les piscines des maisons, à côté des nageurs et des enfants à brassards.
import sys
p = sys.argv[1]; s = open(p).read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a)); s = s.replace(a, b)

# 1) passants : 1 sur 6 a un enfant qui le suit
rep("""    peds.push({ mesh: h, i, j, t: rand(0, 144), speed: rand(1.3, 2.2) * (Math.random() < .5 ? 1 : -1), dodge: 0, nh: k % 5 < 3, cup: k % 5 >= 3 && k % 2 === 0 ? giveDrink(h) : null });
  }
}""", """    peds.push({ mesh: h, i, j, t: rand(0, 144), speed: rand(1.3, 2.2) * (Math.random() < .5 ? 1 : -1), dodge: 0, nh: k % 5 < 3, cup: k % 5 >= 3 && k % 2 === 0 ? giveDrink(h) : null });
    /* V310.157 (Thomas, sprint 2/12) : des passants enfants · un parent sur six marche moins vite, son enfant trottine à côté de lui (côté immeuble) */
    if (k % 6 === 2) { const lead = peds[peds.length - 1]; lead.speed = rand(1.15, 1.45) * Math.sign(lead.speed); lead.cup = null;
      const ko = { skin: Math.random() < 0.8 ? opt.skin : pick(SKINS), shirt: pick([0xffd23f, 0x3fa9ff, 0xff6b6b, 0x7be08a, 0xff9fd0, 0xffffff]), pants: pick(PANTS), hair: pick(HAIRS), lite: true, female: Math.random() < .5, sleeve: 0.3 }, kh = kidify(makeHuman(ko)); scene.add(kh);
      const kl = lodFor(kh, ko); if (kl) kl.scale.copy(kh.scale); peds.push({ mesh: kh, i, j, t: lead.t, speed: lead.speed, dodge: 0, nh: false, cup: null, lead, kid: true }); if (h.userData.mixer && kh.userData.mixer) { h.userData.hold = { other: kh, k: 0.62 }; kh.userData.hold = { other: h, k: 0.38 }; } }
    /* V310.157 : un parent sur six porte son bébé contre lui (porte-bébé), assis face à la rue */
    if (k % 6 === 4) { const pd = peds[peds.length - 1], bb = pedBaby(h); if (bb) { pd.baby = bb; pd.cup = null; pd.speed = rand(1.2, 1.6) * Math.sign(pd.speed); } }
  }
}""")

# le bébé du porte-bébé : posé devant le torse du parent (calcul dans le repère du monde, quel que soit l'axe de l'os)
rep("""function buildPeds() {""", """/* V310.157 (Thomas, sprint 2/12) : « des gens qui tiennent des bébés » · bébé assis contre le torse du parent, il suit l'os du buste pendant la marche */
function pedBaby(h) { try { if (!h.userData.mixer) return null; let ch = null; h.traverse(b => { if (!ch && b.isBone && /spine_?0?3$|chest|spine2$/i.test(b.name)) ch = b; }); if (!ch) return null;
  const bb = kidify(makeHuman({ shirt: pick([0xfff2a8, 0xbfe6ff, 0xffd1e8, 0xffffff, 0xc8f2c2]), pants: pick([0xfff2a8, 0xbfe6ff, 0xffd1e8, 0xffffff]), skin: h.userData.skin || pick(SKINS), hair: pick(HAIRS), lite: true, sleeve: 0.6 }));
  if (!bb.userData.mixer || !setClip(bb, "Sitting_Idle_Loop", 0.6)) return null; bb.userData.manual = true;
  const s0 = h.position.clone(), r0 = h.rotation.y; h.position.set(0, 0, 0); h.rotation.y = 0; h.updateMatrixWorld(true);
  const ws = ch.getWorldScale(new THREE.Vector3()), wq = ch.getWorldQuaternion(new THREE.Quaternion()), hy = h.scale.y || 1, k = 0.3 / (bb.scale.y || 0.58);
  bb.scale.set(bb.scale.x * k / ws.x, bb.scale.y * k / ws.y, bb.scale.z * k / ws.z); bb.position.copy(ch.worldToLocal(new THREE.Vector3(0, 0.98 * hy, 0.2 * (h.scale.z || 1)))); bb.quaternion.copy(wq.invert());
  ch.add(bb); h.position.copy(s0); h.rotation.y = r0; h.updateMatrixWorld(true); h.userData.baby = bb; return bb; } catch (e) { return null; } }
function buildPeds() {""")

# la main dans la main : après l'animation de marche, le bras du parent côté enfant et le bras de l'enfant se rejoignent
rep("""rigScales(g); if (u.clip === "Idle_Talking_Loop" || u.clip === "Sitting_Talking_Loop") talkGesture(g, dt);""", """rigScales(g); if (u.hold) holdHand(g); if (u.clip === "Idle_Talking_Loop" || u.clip === "Sitting_Talking_Loop") talkGesture(g, dt);""")
rep("""function syncAllRigs(dt = 1 / 60) {""", """/* V310.157 (Thomas, sprint 2/12 : « des gens qui tiennent leurs enfants par la main ») · après l'animation de marche, le bras du parent côté enfant et le bras de l'enfant visent le même point entre leurs deux épaules · bras tendu, le reste du corps marche normalement */
const HH = { a: new THREE.Vector3(), b: new THREE.Vector3(), c: new THREE.Vector3(), d: new THREE.Vector3(), q: new THREE.Quaternion() };
function holdHand(g) { const o = g.userData.hold, w = o && o.other; if (!w || !w.visible || !g.visible || g.position.distanceToSquared(camera.position) > 1600) return;
  try { const pick = (h, t) => { const L = h.userData.armL || (h.userData.armL = [h.getObjectByName("upperarm_l"), h.getObjectByName("lowerarm_l")]), R = h.userData.armR || (h.userData.armR = [h.getObjectByName("upperarm_r"), h.getObjectByName("lowerarm_r")]); if (!L[0] || !R[0] || !L[1] || !R[1]) return null; return L[0].getWorldPosition(HH.a).distanceToSquared(t) < R[0].getWorldPosition(HH.b).distanceToSquared(t) ? L : R; };
    g.updateMatrixWorld(true); const mine = pick(g, w.position); if (!mine) return; const ot = pick(w, g.position); if (!ot) return; const up = mine[0], lo = mine[1];
    const S = up.getWorldPosition(HH.a), So = ot[0].getWorldPosition(HH.b), H = HH.c.copy(S).lerp(So, o.k), dir = H.sub(S); if (dir.lengthSq() < 1e-4) return; dir.normalize();
    const pq = up.parent.getWorldQuaternion(HH.q).invert(); dir.applyQuaternion(pq); const ax = HH.d.copy(lo.position).normalize(); up.quaternion.setFromUnitVectors(ax, dir);
    if (o.loRest) lo.quaternion.copy(o.loRest); else { const bd = (g.userData.binds || []).find(z => z[0] === lo); o.loRest = bd ? bd[1].clone() : lo.quaternion.clone(); lo.quaternion.copy(o.loRest); }
    up.updateMatrixWorld(true); } catch (e) { o.other = null; } }
function syncAllRigs(dt = 1 / 60) {""")

# mise à jour : l'enfant suit le parent (un peu derrière, côté immeuble), à petites foulées
rep("""    if (p.photo > 0 && !p.photoDone) { animHuman(p.mesh, 0, dt); return; }
    p.t += p.speed * dt;""", """    if (p.photo > 0 && !p.photoDone) { animHuman(p.mesh, 0, dt); return; }
    if (p.lead) { const L0 = p.lead; p.i = L0.i; p.j = L0.j; p.speed = L0.speed; p.t = L0.t - 0.12 * Math.sign(L0.speed); p.mesh.visible = L0.mesh.visible && nightK < 0.62; if (!p.mesh.visible) { if (p.mesh.userData.lod) p.mesh.userData.lod.visible = false; return; }
      const q = pedPos(p), cx = bC(p.i), cz = bC(p.j), ox = cx - q.x, oz = cz - q.z, on = Math.hypot(ox, oz) || 1, d = Math.hypot(q.x - me.x, q.z - me.z);
      p.mesh.position.set(q.x + ox / on * (0.62 + L0.dodge * 1.6), 0.25, q.z + oz / on * (0.62 + L0.dodge * 1.6)); p.mesh.rotation.y = q.h;
      const ks = Math.min(2.9, Math.abs(p.speed) / 0.62); animHuman(p.mesh, ks, dt); lodSync(p.mesh, d, ks, dt); return; }
    p.t += p.speed * dt;""")

# les enfants ne sont pas pris par le recyclage des passants lointains (ils suivent leur parent)
rep("const far = peds.find(p => !(p.photo > 0) && Math.hypot(", "const far = peds.find(p => !p.lead && !(p.photo > 0) && Math.hypot(")
# visibilité : l'enfant prend celle de son parent (fixée dans la boucle)
rep("peds.forEach(p => { p.mesh.visible = !(p.nh && fewPeds) && Math.hypot(p.mesh.position.x - me.x, p.mesh.position.z - me.z) < 95;", "peds.forEach(p => { if (p.lead) return; p.mesh.visible = !(p.nh && fewPeds) && Math.hypot(p.mesh.position.x - me.x, p.mesh.position.z - me.z) < 95; if (p.baby) p.baby.visible = p.mesh.visible;")

# 2) piscines : deux bébés dans une bouée, à côté des nageurs
rep("""    POOLF.folks.push({ h, kid, fwd, pool: null, u: Math.random() * 6, off: 0, sp: 0 }); }
}""", """    POOLF.folks.push({ h, kid, fwd, pool: null, u: Math.random() * 6, off: 0, sp: 0 }); }
  /* V310.157 (Thomas, sprint 2/12) : des bébés dans les piscines · assis dans une bouée rayée qui flotte doucement, près d'un adulte */
  const RG = [[0xff5fa2, 0xffffff], [0xffd23f, 0x3fa9ff]];
  for (let b = 0; b < 2; b++) { const h = kidify(makeHuman({ female: b === 0, shirt: pick(SW), pants: pick([0xff6b9a, 0x7fd3e8]), skin: pick(SKINS), hair: pick(HAIRS), lite: true, sleeve: 0.2, shorts: true }));
    const s0 = h.scale.x, k2 = 0.36 / (h.scale.y || 0.58); h.scale.multiplyScalar(k2); h.updateMatrixWorld(true); const sc = h.scale.x || s0;
    const ring = new THREE.Group(), rgM = RG[b].map(c => new THREE.MeshLambertMaterial({ color: c })), rgG = new THREE.TorusGeometry(0.3, 0.1, 8, 4, Math.PI / 4 + 0.02); for (let q = 0; q < 8; q++) { const seg = new THREE.Mesh(rgG, rgM[q % 2]); seg.rotation.z = q * Math.PI / 4; ring.add(seg); }
    ring.rotation.x = Math.PI / 2; ring.scale.setScalar(1 / sc); ring.position.y = 0.05 / sc; h.add(ring);
    h.visible = false; scene.add(h); h.userData.manual = true; setClip(h, "Swim_Idle_Loop", 0.5);
    POOLF.folks.push({ h, kid: true, baby: true, fwd: false, pool: null, u: Math.random() * 6, off: 0, sp: 0, ring }); }
}""")

rep("""    POOLF.folks.forEach((f, i) => { const slot = i < 5 ? 0 : 1; const pool = near[i % 5] && (slot === 0 || (i % 5) < 3) ? near[i % 5] : null;""",
    """    POOLF.folks.forEach((f, i) => { if (f.baby) { const pool = near[i - 10] || null; if (pool !== f.pool) { f.pool = pool; f.off = 0.25; f.u = Math.random() * 6; } return; } const slot = i < 5 ? 0 : 1; const pool = near[i % 5] && (slot === 0 || (i % 5) < 3) ? near[i % 5] : null;""")

rep("""    const along = f.fwd ? Math.sin(f.u * 0.35) * 1.3 : Math.sin(f.u * 0.4) * 0.35, x = q[0] + along, z = q[1] + f.off * 0.6;""",
    """    if (f.baby) { const x = q[0] + 1.1 + Math.sin(f.u * 0.22) * 0.35, z = q[1] + Math.sin(f.u * 0.17) * 0.3; f.h.position.set(x, q[2] + 0.02 + Math.sin(T * 1.9 + f.u) * 0.035, z); f.h.rotation.y = f.u * 0.12; f.ring.rotation.y = Math.sin(T * 1.1 + f.u) * 0.08; return; }
    const along = f.fwd ? Math.sin(f.u * 0.35) * 1.3 : Math.sin(f.u * 0.4) * 0.35, x = q[0] + along, z = q[1] + f.off * 0.6;""")

open(p, 'w').write(s); print('OK familles', p)
