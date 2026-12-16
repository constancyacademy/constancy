# V310.274 · lot 2 · silhouettes de voitures garées en vrai profil de voiture · moteur de la citadine plus doux, qui suit les rapports
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

# 1) silhouette : profil latéral extrudé (capot, pare-brise incliné, toit, lunette, coffre) + vitres teintées + 4 roues
rep('''const g1 = new THREE.BoxGeometry(1.9, 0.62, 4.3); g1.translate(0, 0.62, 0); const g1b = new THREE.BoxGeometry(1.86, 0.2, 4.4); g1b.translate(0, 0.98, 0.1); const g2 = new THREE.BoxGeometry(1.62, 0.5, 2.1); g2.translate(0, 1.33, -0.25); const wins = new THREE.BoxGeometry(1.66, 0.36, 2.16); wins.translate(0, 1.32, -0.25);''',
'''/* V310.274 (lot 2 · « plus aucune voiture en cubes ») : la silhouette lointaine a un vrai profil de voiture (capot, pare-brise couché, toit, lunette, coffre) au lieu de deux boîtes, même coût */
  const prof = (pts, w) => { const sh = new THREE.Shape(); pts.forEach(([a, b], i) => i ? sh.lineTo(a, b) : sh.moveTo(a, b)); const e = new THREE.ExtrudeGeometry(sh, { depth: w, bevelEnabled: false, steps: 1, curveSegments: 1 }); e.translate(0, 0, -w / 2); e.rotateY(-Math.PI / 2); return e; };
  const g1 = prof([[-2.18, 0.3], [-2.2, 0.82], [-1.95, 0.98], [-1.3, 1.02], [-0.88, 1.43], [0.42, 1.47], [1.12, 1.02], [2.02, 0.9], [2.2, 0.62], [2.12, 0.3]], 1.84);
  const g1b = new THREE.BoxGeometry(1.7, 0.08, 4.0); g1b.translate(0, 0.3, 0); const g2 = prof([[-2.24, 0.62], [-2.24, 0.74], [2.24, 0.74], [2.24, 0.62]], 1.9); const wins = prof([[-1.22, 1.04], [-0.85, 1.39], [0.4, 1.42], [1.04, 1.04]], 1.88);''')
rep('''whl.push(vc(w, 0.06)); });
  const g = THREE.BufferGeometryUtils ? THREE.BufferGeometryUtils.mergeBufferGeometries([vc(g1, 1), vc(g1b, 1), vc(g2, 1), vc(wins, 0.12), ...whl]) : g1;''',
'''whl.push(vc(w, 0.06)); });
  const g = THREE.BufferGeometryUtils ? THREE.BufferGeometryUtils.mergeBufferGeometries([vc(g1, 1), vc(g1b, 0.05), vc(g2, 0.78), vc(wins, 0.1), ...whl].map(q => { q = q.index ? q.toNonIndexed() : q; ["uv", "uv2"].forEach(a => q.deleteAttribute(a)); return q; })) : g1;''')

# 2) citadine : moteur 4 cylindres doux · plus grave, la voix de synthèse suit le régime et les rapports au lieu de monter en continu avec la vitesse
rep('ENG_SAMPLE.citadine.push(0.45, 0.75);', 'ENG_SAMPLE.citadine.push(0.34, 0.62); ENG_SAMPLE.citadine[1] = 0.56; /* V310.274 (lot 2 · « bruit trop gros et trop aigu ») : régime de base plus bas, plage plus courte, plus discret */')
rep('''* (smp ? (sport ? 0.45 : kind === "citadine" ? 0.55 : 0.15) : 1) : 0, t, 0.1);''', '''* (smp ? (sport ? 0.45 : kind === "citadine" ? 0.3 : 0.15) : 1) : 0, t, 0.1);''')
rep('''    if (sport && prof) { SND.eng.frequency.setTargetAtTime(''', '''    if (kind === "citadine" && prof) { SND.eng.frequency.setTargetAtTime(30 + rpm * 70, t, 0.05); SND.filt.frequency.setTargetAtTime(260 + rpm * 520 + thr * 160, t, 0.08); } /* V310.274 : 4 cylindres doux (30 à 100 Hz, filtré bas), le régime retombe à chaque rapport */
    if (sport && prof) { SND.eng.frequency.setTargetAtTime(''')
open(dst, "w", encoding="utf-8").write(s)
print("ok")

# 3) roues dans le trottoir : en ville, la bande de trottoir (4 m autour de chaque pâté, dalle de 0,25 m) porte la voiture · avant, le sol était lu à 0 et les roues s'enfonçaient dans la bordure
s = open(dst, encoding="utf-8").read()
rep('if (h > -0.3) return Math.max(0, h); } return 0; }', 'if (h > -0.3) return Math.max(0, h); } if (Math.abs(x) < HALF && Math.abs(z) < HALF) { const u = x + HALF, v = z + HALF, i = Math.floor(u / STEP), j = Math.floor(v / STEP), a = u - i * STEP - ROAD, b = v - j * STEP - ROAD; if (j !== RIVER_J && a >= 0 && b >= 0 && a <= BLOCK && b <= BLOCK && (a < WALK || a > BLOCK - WALK || b < WALK || b > BLOCK - WALK)) return 0.25; } return 0; } /* V310.274 (lot 2) : trottoirs à leur vraie hauteur */')
open(dst, "w", encoding="utf-8").write(s)
print("ok trottoir")

# 4) phares qui roulent : la nuit, chaque voiture du trafic (ville, ponts, routes) pose devant elle un faisceau de lumière sur la route, qui roule avec elle · vu de haut (avion, drone, carte), les rues sont parcourues de traînées de phares · 1 seul objet dessiné en série
s = open(dst, encoding="utf-8").read()
rep('CARL.head = mk(0xfffaf0, 2.6); CARL.tail = mk(0xff2418, 1.4); CARL.blink = mk(0xffa21a, 1.1); CARL.blink.material.opacity = 0.95; }',
'''CARL.head = mk(0xfffaf0, 2.6); CARL.tail = mk(0xff2418, 1.4); CARL.blink = mk(0xffa21a, 1.1); CARL.blink.material.opacity = 0.95;
    try { const cv = document.createElement("canvas"); cv.width = 64; cv.height = 128; const x = cv.getContext("2d"); const gr = x.createLinearGradient(0, 0, 0, 128); gr.addColorStop(0, "rgba(255,246,220,1)"); gr.addColorStop(0.35, "rgba(255,240,205,0.55)"); gr.addColorStop(1, "rgba(255,235,200,0)"); x.fillStyle = gr; x.beginPath(); x.moveTo(24, 0); x.lineTo(40, 0); x.lineTo(64, 128); x.lineTo(0, 128); x.closePath(); x.fill(); const tx = new THREE.CanvasTexture(cv);
      const g = new THREE.PlaneGeometry(1, 1); g.rotateX(-Math.PI / 2); g.translate(0, 0, 0.5); const bm = new THREE.InstancedMesh(g, new THREE.MeshBasicMaterial({ map: tx, color: 0xffe7b8, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, opacity: 0, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 }), traffic.length + 162); bm.userData.noSnow = true; bm.material.userData.noSnow = true; bm.count = 0; bm.frustumCulled = false; bm.renderOrder = 1; scene.add(bm); CARL.beam = bm; CARL.bm4 = new THREE.Matrix4(); CARL.bq = new THREE.Quaternion(); CARL.bs = new THREE.Vector3(4.2, 1, 17); CARL.bv = new THREE.Vector3(); CARL.by = new THREE.Vector3(0, 1, 0); } catch (e) {} }''')
rep('''  const H = CARL.head.geometry.attributes.position, T = CARL.tail.geometry.attributes.position, o = target(); let n = 0;''',
'''  if (CARL.beam) CARL.beam.visible = false;
  const H = CARL.head.geometry.attributes.position, T = CARL.tail.geometry.attributes.position, o = target(); let n = 0, nb = 0; const BM = CARL.beam, bmS = (x, y, z, h) => { if (!BM || nb >= BM.count0) return; CARL.bq.setFromAxisAngle(CARL.by, h); CARL.bv.set(x, y, z); CARL.bm4.compose(CARL.bv, CARL.bq, CARL.bs); BM.setMatrixAt(nb++, CARL.bm4); }; if (BM && BM.count0 == null) BM.count0 = traffic.length + 162;''')
rep('''    H.setXYZ(n, a.x + fx * L - sx, 0.72, a.z + fz * L - sz); T.setXYZ(n, a.x - fx * L - sx, 0.85, a.z - fz * L - sz); n++; });''',
'''    H.setXYZ(n, a.x + fx * L - sx, 0.72, a.z + fz * L - sz); T.setXYZ(n, a.x - fx * L - sx, 0.85, a.z - fz * L - sz); n++; if (a.mesh.visible || d > 60) bmS(a.x + fx * (L - 0.3), (a.mesh.visible ? a.mesh.position.y : 0) + 0.08, a.z + fz * (L - 0.3), a.h); });''')
rep('''H.setXYZ(n, p.x + fx * L - sx, y + 0.72, p.z + fz * L - sz); T.setXYZ(n, p.x - fx * L - sx, y + 0.85, p.z - fz * L - sz); n++; });''',
'''H.setXYZ(n, p.x + fx * L - sx, y + 0.72, p.z + fz * L - sz); T.setXYZ(n, p.x - fx * L - sx, y + 0.85, p.z - fz * L - sz); n++; bmS(p.x + fx * (L - 0.3), y + 0.08, p.z + fz * (L - 0.3), hy); });''')
rep('''  CARL.head.geometry.setDrawRange(0, n); CARL.tail.geometry.setDrawRange(0, n); H.needsUpdate = T.needsUpdate = true;
}''', '''  CARL.head.geometry.setDrawRange(0, n); CARL.tail.geometry.setDrawRange(0, n); H.needsUpdate = T.needsUpdate = true;
  if (BM) { BM.count = nb; BM.instanceMatrix.needsUpdate = true; BM.visible = nb > 0; BM.material.opacity = k * 0.8; }
}''')
open(dst, "w", encoding="utf-8").write(s)
print("ok phares")
