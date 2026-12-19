# V310.306 : lot B Noël (4e partie) · B4 marché de Noël du port : vraies guirlandes (fil + ampoules de couleur visibles de jour, halo la nuit), deux arches lumineuses, visiteurs en tenue d'hiver, annonce une fois par jour
import sys, json, os
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)

# 1 · l'ancienne guirlande (5 points lumineux flottants entre deux chalets) laisse place aux vraies guirlandes
rep('''      if (i < slots.length - 1 && slots[i + 1] - z < 11) for (let k = 1; k < 6; k++) { const t = k / 6, b = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexture(), color: [0xff2d95, 0x3fe0ff, 0xffd36e][k % 3], transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); b.scale.set(0.55, 0.55, 1); b.position.set(x - 1.6, GH(x, z) + 3.5 - Math.sin(t * Math.PI) * 0.7, z + t * 10.2); scene.add(b); MKN.glow.push(b); } }
    try { stat("marche-noel-vu"); } catch (e) {} };''',
'''    }
    try { mknDeco(slots); } catch (e) { console.warn("marche", e); } /* V310.306 */
    try { stat("marche-noel-vu"); } catch (e) {} };''')

DECO = r'''
/* V310.306 (Thomas, idée de Noël n° 9) : le marché de Noël du port prend vie · guirlandes sur fil (ampoules de couleur visibles de jour, halo la nuit), arches lumineuses aux deux entrées, visiteurs en tenue d'hiver, annonce une fois par jour */
function mknDeco(slots) { if (!MKN.list.length) return; const ph = typeof PHONE !== "undefined" && PHONE, V = (x, y, z) => new THREE.Vector3(x, y, z);
  const bb = new THREE.Box3().setFromObject(MKN.list[0]), H = bb.max.y - bb.min.y, dz = (bb.max.z - bb.min.z) / 2, fr = bb.min.x - MKN.list[0].position.x; /* fr < 0 : façade côté ville */
  const front = i => MKN.list[i].position.x + fr - 0.15, gy = i => MKN.list[i].position.y, spans = [];
  for (let i = 0; i < MKN.list.length; i++) { const g = MKN.list[i], x = front(i), y = gy(i), z = g.position.z;
    spans.push({ a: V(x, y + H * 0.66, z - dz * 0.92), b: V(x, y + H * 0.66, z + dz * 0.92), sag: 0.28, n: 9 }); /* le long de l'auvent */
    if (i < MKN.list.length - 1) { const g2 = MKN.list[i + 1]; if (g2.position.z - z < 11) spans.push({ a: V(x + 0.05, y + H * 0.86, z + dz * 0.8), b: V(front(i + 1) + 0.05, gy(i + 1) + H * 0.86, g2.position.z - dz * 0.8), sag: 0.75, n: 9 }); } }
  const zs = MKN.list.map(g => g.position.z), xa = Math.min(...MKN.list.map((g, i) => front(i))), y0 = gy(0), arches = [];
  [Math.min(...zs) - dz - 3.2, Math.max(...zs) + dz + 3.2].forEach(z => { const x1 = xa - 5.2, x2 = xa + 0.4, yb = GH((x1 + x2) / 2, z); arches.push({ x1, x2, z, y: yb });
    const pts = []; for (let k = 0; k <= 16; k++) { const t = k / 16; pts.push(V(x1 + (x2 - x1) * t, yb + 3.2 + Math.sin(t * Math.PI) * 1.6, z)); } spans.push({ pts, n: 17, arch: 1 }); });
  const wires = [], bulbs = [], pal = [0xff3b3b, 0xffd36e, 0x3fe0ff, 0x6dff7a, 0xff4fb0];
  spans.forEach(S => { let pts = S.pts; if (!pts) { pts = []; for (let k = 0; k <= 12; k++) { const t = k / 12; pts.push(S.a.clone().lerp(S.b, t).add(V(0, -S.sag * 4 * t * (1 - t), 0))); } }
    const cu = new THREE.CatmullRomCurve3(pts); wires.push(new THREE.TubeGeometry(cu, S.arch ? 24 : 14, S.arch ? 0.05 : 0.018, 4, false));
    for (let k = 0; k < S.n; k++) { const t = (k + 0.5) / S.n, q = cu.getPoint(t); q.y -= S.arch ? 0 : 0.07; bulbs.push(q); } });
  const wm = new THREE.Mesh(THREE.BufferGeometryUtils.mergeBufferGeometries(wires), new THREE.MeshLambertMaterial({ color: 0x1d3524 })); wires.forEach(g => g.dispose()); scene.add(wm); MKN.deco = [wm];
  /* montants des arches : sucres d'orge rayés rouge et blanc, boule dorée au sommet */
  const cv = document.createElement("canvas"); cv.width = 64; cv.height = 64; { const c = cv.getContext("2d"); c.fillStyle = "#f4f1ea"; c.fillRect(0, 0, 64, 64); c.fillStyle = "#d3182c"; for (let k = -2; k < 4; k++) { c.beginPath(); c.moveTo(k * 32, 64); c.lineTo(k * 32 + 16, 64); c.lineTo(k * 32 + 80, 0); c.lineTo(k * 32 + 64, 0); c.fill(); } }
  const tx = new THREE.CanvasTexture(cv); tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.set(1, 6);
  const poleG = new THREE.CylinderGeometry(0.13, 0.15, 3.4, 10), pm = new THREE.MeshLambertMaterial({ map: tx }), topG = new THREE.SphereGeometry(0.2, 10, 8), tm = new THREE.MeshLambertMaterial({ color: 0xffd36e, emissive: 0x5a3a00 }), poles = [];
  arches.forEach(A => [A.x1, A.x2].forEach(x => { const p = new THREE.Mesh(poleG, pm); p.position.set(x, A.y + 1.7, A.z); poles.push(p); const c = new THREE.Mesh(topG, tm); c.position.set(x, A.y + 3.45, A.z); poles.push(c); try { addProp(x, A.z, 0.4); } catch (e) {} }));
  poles.forEach(p => { scene.add(p); MKN.deco.push(p); });
  const bm = new THREE.InstancedMesh(new THREE.SphereGeometry(0.075, 6, 4), new THREE.MeshBasicMaterial({ color: 0xffffff }), bulbs.length), mt = new THREE.Matrix4(), col = new THREE.Color();
  const gp = new Float32Array(bulbs.length * 3), gc = new Float32Array(bulbs.length * 3);
  bulbs.forEach((q, k) => { mt.makeTranslation(q.x, q.y, q.z); bm.setMatrixAt(k, mt); col.setHex(pal[k % pal.length]); bm.setColorAt(k, col); gp.set([q.x, q.y, q.z], k * 3); gc.set([col.r, col.g, col.b], k * 3); }); /* couleurs posées à la création : three r128 */
  bm.instanceMatrix.needsUpdate = true; if (bm.instanceColor) bm.instanceColor.needsUpdate = true; bm.frustumCulled = false; scene.add(bm); MKN.deco.push(bm);
  const pg = new THREE.BufferGeometry(); pg.setAttribute("position", new THREE.BufferAttribute(gp, 3)); pg.setAttribute("color", new THREE.BufferAttribute(gc, 3));
  const halo = new THREE.Points(pg, new THREE.PointsMaterial({ map: glowTexture(), size: 0.95, sizeAttenuation: true, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); halo.frustumCulled = false; halo.visible = false; scene.add(halo); MKN.glow.push(halo); MKN.halo = halo;
  /* visiteurs : devant les comptoirs (ils discutent) et deux promeneurs le long des chalets */
  MKN.folk = []; if (!HQ.ready) return; const nS = ph ? 4 : 6, nW = ph ? 1 : 2, used = {};
  const mk = (k, kid) => makeHuman(winterLook({ shirt: pick(SHIRTS), pants: pick(PANTS), skin: pick(SKINS), hair: pick(HAIRS), lite: true, female: k % 2 === 0 }, kid));
  for (let k = 0; k < nS; k++) { let i = Math.floor(Math.random() * MKN.list.length), t = 0; while (used[i] && t++ < 20) i = Math.floor(Math.random() * MKN.list.length); used[i] = 1;
    const h = mk(k); if (!h) continue; const x = front(i) - 1.1, z = zs[i] + (Math.random() - 0.5) * dz; h.position.set(x, GH(x, z), z); h.rotation.y = Math.PI / 2 + (Math.random() - 0.5) * 0.5; scene.add(h); setClip(h, k % 3 === 2 ? "Idle_Loop" : "Idle_Talking_Loop", 0.8 + Math.random() * 0.3); h.userData.manual = true; MKN.folk.push({ h }); }
  for (let k = 0; k < nW; k++) { const h = mk(k + 1); if (!h) continue; scene.add(h); setClip(h, "Walk_Loop", 0.75); h.userData.manual = true; MKN.folk.push({ h, x: xa - 3.1 + k * 0.9, z0: Math.min(...zs) - 2, z1: Math.max(...zs) + 2, u: k ? 0.7 : 0.15, dir: k ? -1 : 1, sp: 1.05 / (Math.max(...zs) - Math.min(...zs) + 4) }); }
  mknWalk(0); }
function mknWalk(dt) { if (!MKN.folk || !MKN.folk.length) return; for (const q of MKN.folk) { if (q.z0 == null || !q.h.visible) continue; q.u += q.sp * dt * q.dir; if (q.u > 1) { q.u = 1; q.dir = -1; } if (q.u < 0) { q.u = 0; q.dir = 1; }
    let z = q.z0 + (q.z1 - q.z0) * q.u; if (Math.abs(z - bC(5)) < 9) { /* l'entrée de la marina : ils font demi-tour avant la route */ q.dir = -q.dir; q.u += q.sp * dt * q.dir * 2; z = q.z0 + (q.z1 - q.z0) * q.u; }
    q.h.position.set(q.x, GH(q.x, z), z); q.h.rotation.y = q.dir > 0 ? 0 : Math.PI; } }
function mknNear(o) { const d = Math.hypot(o.x - (HALF + 17), o.z - bC(5)); if (MKN.folk) { const v = d < 230; MKN.folk.forEach(q => { if (q.h.visible !== v) q.h.visible = v; }); }
  if (d < 70 && P && !CREATOR && P.mknH !== todayStr() && !G.mission && !CINE.on && !G.inside && !(typeof actOn === "function" && actOn())) { P.mknH = todayStr(); try { saveNow(); } catch (e) {} try { stat("marche-noel-annonce"); } catch (e) {} help("🎄 <b>Marché de Noël du port</b><br>Chalets ouverts à tous jusqu'au 6 janvier.", 6); } }
function mknTick() {'''
rep('\nfunction mknTick() {', DECO)
rep('''const h = hourNow(), on = h >= 17 || h < 7; MKN.glow.forEach(g => { if (g.visible !== on) g.visible = on; }); }''',
    '''const h = hourNow(), on = h >= 17 || h < 7; MKN.glow.forEach(g => { if (g.visible !== on) g.visible = on; }); try { mknNear(o); } catch (e) {} }''')
# marche des promeneurs à chaque image (à côté des bonshommes de neige)
rep('try { sncTick(dt); } catch (e) {} /* V310.304 */', 'try { sncTick(dt); } catch (e) {} /* V310.304 */ try { mknWalk(dt); } catch (e) {} /* V310.306 */')

# 2 · barre de chargement de constancy.fr (Thomas 19.12 15h49 : « remplissage beaucoup plus fluide ») · plus de sauts : la barre glisse en continu, animée par le compositeur (scaleX), donc elle avance même quand la ville se construit et bloque la page
rep("""em.style.cssText = "animation:none;transform:none;left:0;width:2%;background:linear-gradient(90deg,#ff6fb8,#3ff0ff);transition:width .35s linear"; let pd = 2; const tk = setInterval(() => { try { if (!bootP.isConnected || bootP.classList.contains("ready")) { em.style.width = "100%"; clearInterval(tk); return; } const real = PLOAD.t ? PLOAD.n / PLOAD.t : 0, bw = window.__bwF || 0, tgt = Math.min(99, 4 + 30 * real + 65 * bwBar(bw)); pd = Math.max(pd, tgt, Math.min(tgt + 8, 99, pd + 0.25)); em.style.width = pd.toFixed(1) + "%"; window.__sitePct = Math.floor(pd); } catch (e) { clearInterval(tk); } }, 200); }""",
"""em.style.cssText = "animation:none;left:0;width:100%;transform-origin:0 50%;transform:scaleX(.02);background:linear-gradient(90deg,#ff6fb8,#3ff0ff);transition:transform 1.2s linear;will-change:transform"; let pd = 2, lt = performance.now(), sp = 2; /* V310.306 : pd glisse vers la cible (jamais de saut), la barre affichée vise où pd sera dans 1,2 s */
          const tk = setInterval(() => { try { if (!bootP.isConnected || bootP.classList.contains("ready")) { em.style.transition = "transform .45s ease-out"; em.style.transform = "scaleX(1)"; clearInterval(tk); return; } const now = performance.now(), dt = Math.min(2, Math.max(0.01, (now - lt) / 1000)); lt = now;
            const real = PLOAD.t ? PLOAD.n / PLOAD.t : 0, bw = window.__bwF || 0, tgt = Math.min(99, 4 + 30 * real + 65 * bwBar(bw)), cap = Math.min(99, tgt + 8), gap = tgt - pd, want = Math.max(gap > 0 ? gap / 1.0 : 0, pd < cap ? 0.7 * (cap - pd) / 8 + 0.15 : 0); sp += (want - sp) * Math.min(1, dt * 1.5); pd = Math.min(cap, Math.max(pd, pd + sp * dt)); if (pd < tgt - 25) pd = tgt - 25; /* jamais plus de 25 points de retard */
            const head = Math.min(99, pd + Math.max(0, sp) * 1.2); em.style.transform = "scaleX(" + (head / 100).toFixed(4) + ")"; window.__sitePct = Math.floor(pd); } catch (e) { clearInterval(tk); } }, 150); }""")

open(p, "w", encoding="utf-8").write(s)

T = [
 ("Marché de Noël du port", "Harbour Christmas market", "Weihnachtsmarkt am Hafen", "Mercado navideño del puerto", "Mercado de Natal do porto", "Рождественская ярмарка в порту"),
 ("Chalets ouverts à tous jusqu'au # janvier.", "Stalls open to everyone until January #.", "Die Buden haben bis zum #. Januar für alle geöffnet.", "Casetas abiertas a todos hasta el # de enero.", "Barracas abertas a todos até # de janeiro.", "Домики открыты для всех до # января."),
]
if len(sys.argv) > 2:
    for d in sys.argv[2:]:
        for li, lg in enumerate(["en", "de", "es", "pt", "ru"]):
            f = os.path.join(d, lg + ".json")
            if not os.path.exists(f): continue
            raw = open(f, encoding="utf-8").read(); J = json.loads(raw); n = 0
            for row in T:
                k, v = (row[0], row[1]) if lg == "en" else (row[1], row[1 + li])
                if J.get(k) != v: J[k] = v; n += 1
            out = json.dumps(J, ensure_ascii=False, separators=(",", ":")) if raw.count("\n") < 3 else json.dumps(J, ensure_ascii=False, indent=1, separators=(",", ": "))
            open(f, "w", encoding="utf-8").write(out)
            print(f, n)
print("ok")
