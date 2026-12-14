# V310.266 · Retours boutique de Thomas (14/12 22h07)
# · Klaxon : « on n'a qu'une seule mélodie, t'en proposes trois » → chaque coup de klaxon passe à la mélodie suivante (Néon, Fanfare, Sirène douce), son nom s'affiche
# · Givre : « il faut que le givre revienne dès qu'on se remet dans la voiture… systématique » → à chaque retour en vue intérieure (avant : seulement après 4 s hors de la vue)
# · Jantes chromées : « un peu plus étincelantes » → chrome plus brillant + éclats en étoile qui scintillent sur chaque jante
# · Traînée lumineuse : « plus beau, plus rapproché de la voiture » → deux traînées qui partent des feux arrière, toujours face à la caméra (avant : un ruban vertical vu de profil), plus fines, plus courtes, plus lumineuses au départ
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
# klaxon
rep('$("hornBtn").addEventListener("click", () => { if (G.mode === "play") shopHorn(); });',
    '$("hornBtn").addEventListener("click", () => { if (G.mode === "play") hornNext(); });')
rep('&& gHas("g08")) shopHorn(); });', '&& gHas("g08")) hornNext(); });')
rep('function shopHorn(i) {',
    'function hornNext() { const n = HORN_TUNES.length; GSHOP.hornI = GSHOP.hornI == null ? ((P && P.gadCol && P.gadCol.g08) || 0) : (GSHOP.hornI + 1) % n; shopHorn(GSHOP.hornI); try { help("🎺 " + (LANG === "en" ? HORN_N.en : HORN_N.fr)[GSHOP.hornI], 1.2); } catch (e) {} } /* V310.266 : les 3 mélodies à tour de rôle */\nfunction shopHorn(i) {')
# givre
rep('if (performance.now() - (XWS.last || 0) > 4000) XWS.on = false;', 'if (performance.now() - (XWS.last || 0) > 350) XWS.on = false; /* V310.266 : le givre revient à chaque retour en vue intérieure */')
# jantes
rep('new THREE.MeshPhongMaterial({ color: 0xe9eef5, shininess: 160, specular: 0xffffff, emissive: 0x2a2e36 }), hub = neon ? addM(0xff2d95, 1) : new THREE.MeshPhongMaterial({ color: 0xffffff, shininess: 200, specular: 0xffffff, emissive: 0x3a3f48 });',
    'new THREE.MeshPhongMaterial({ color: 0xe9eef5, shininess: 320, specular: 0xffffff, emissive: 0x2a2e36 }), hub = neon ? addM(0xff2d95, 1) : new THREE.MeshPhongMaterial({ color: 0xffffff, shininess: 400, specular: 0xffffff, emissive: 0x3a3f48 }), glints = []; /* V310.266 : chrome plus étincelant */')
rep('const cap = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.16, R * 0.16, 0.05, 16), hub); cap.rotation.x = Math.PI / 2; g.add(cap); }',
    'const cap = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.16, R * 0.16, 0.05, 16), hub); cap.rotation.x = Math.PI / 2; g.add(cap);\n        for (let k = 0; k < 3; k++) { const a = k * 2.094 + 0.5, gm = new THREE.SpriteMaterial({ map: gTex().glow, color: 0xffffff, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending }); [[R * 0.95, R * 0.07], [R * 0.07, R * 0.95]].forEach(([sx, sy]) => { const sp = new THREE.Sprite(gm); sp.scale.set(sx, sy, 1); sp.position.set(Math.cos(a) * R * 0.74, Math.sin(a) * R * 0.74, 0.05); sp.userData.gShop = id; g.add(sp); }); glints.push([gm, k * 1.7 + sd]); } }')
rep('if (neon) { const k = clamp(Math.abs(v || 0) / 12, 0, 1); mat.opacity = 0.35 + 0.65 * k; hub.opacity = 0.3 + 0.7 * k; } }); }',
    'if (neon) { const k = clamp(Math.abs(v || 0) / 12, 0, 1); mat.opacity = 0.35 + 0.65 * k; hub.opacity = 0.3 + 0.7 * k; } else glints.forEach(([gm, ph]) => { gm.opacity = Math.pow(Math.max(0, Math.sin(t * 2.3 + ph)), 6) * 0.95; gm.rotation = t * 0.8 + ph; }); }); }')
# traînée
a = s.find('  if (id === "g04" && live) {'); b = s.find('  if (id === "g09" && live)')
assert a > 0 and b > a and s.count('  if (id === "g04" && live) {') == 1
new = '''  if (id === "g04" && live) { /* V310.266 (Thomas : « plus beau, plus rapproché de la voiture ») : deux traînées depuis les feux arrière, toujours face à la caméra · posées dans la scène, elles gardent les positions passées */ const N = 20, xs = [-(Wx / 2 - Math.min(0.32, Wx * 0.18)), Wx / 2 - Math.min(0.32, Wx * 0.18)], T = xs.map(x => { const geo = new THREE.BufferGeometry(), pos = new Float32Array(N * 2 * 3), col = new Float32Array(N * 2 * 3), idx = []; for (let i = 0; i < N - 1; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
      geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("color", new THREE.BufferAttribute(col, 3)); geo.setIndex(idx); const rib = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide })); rib.frustumCulled = false; rib.userData.gShop = id; scene.add(rib); objs.push(rib); return { rib, geo, pos, col, H: [], lp: new THREE.Vector3(x, B.min.y + Hy * 0.36, B.min.z + 0.02) }; });
    let acc = 0; const wp = new THREE.Vector3(), tg = new THREE.Vector3(), vw = new THREE.Vector3(), sd = new THREE.Vector3(), c1 = new THREE.Color();
    tk.push((t, dt, v) => { car.updateMatrixWorld(); acc += dt; const push = acc > 0.028; if (push) acc = 0; const moving = Math.abs(v || 0) > 2;
      T.forEach(R => { wp.copy(R.lp).applyMatrix4(car.matrixWorld); const H = R.H; if (push || !H.length) { H.unshift([wp.x, wp.y, wp.z]); if (H.length > N) H.pop(); } else H[0] = [wp.x, wp.y, wp.z]; if (!moving) { H.length = 0; R.rib.visible = false; return; }
        for (let i = 0; i < N; i++) { const p = H[Math.min(i, H.length - 1)], pa = H[Math.max(0, Math.min(i - 1, H.length - 1))], pb = H[Math.min(i + 1, H.length - 1)], f = 1 - i / (N - 1), w = 0.025 + 0.11 * f * f, k = i * 6;
          tg.set(pa[0] - pb[0], pa[1] - pb[1], pa[2] - pb[2]); if (tg.lengthSq() < 1e-6) tg.set(0, 0, 1); vw.set(camera.position.x - p[0], camera.position.y - p[1], camera.position.z - p[2]); sd.crossVectors(tg, vw); if (sd.lengthSq() < 1e-8) sd.set(0, 1, 0); sd.normalize().multiplyScalar(w);
          R.pos[k] = p[0] - sd.x; R.pos[k + 1] = p[1] - sd.y; R.pos[k + 2] = p[2] - sd.z; R.pos[k + 3] = p[0] + sd.x; R.pos[k + 4] = p[1] + sd.y; R.pos[k + 5] = p[2] + sd.z;
          c1.setHSL((0.83 + i * 0.01 + t * 0.05) % 1, 1, 0.5 + 0.35 * f * f).multiplyScalar(0.25 + 0.95 * f); R.col.set([c1.r, c1.g, c1.b, c1.r, c1.g, c1.b], k); }
        R.geo.attributes.position.needsUpdate = true; R.geo.attributes.color.needsUpdate = true; R.rib.visible = car.visible && !!car.parent; }); }); }
'''
s = s[:a] + new + s[b:]
open(dst, "w", encoding="utf-8").write(s); print("ok")
# --- 2e passe (même fichier de sortie) : néons sous caisse et feux arrière en cœur
s = open(dst, encoding="utf-8").read()
# néons : nappe de lumière rectangulaire aux bords doux (avant : une tache ronde) + 4 tubes LED autour du bas de caisse avec halo, qui respirent
rep('const pl = put(new THREE.Mesh(new THREE.PlaneGeometry(Wx * 1.45, Lz * 1.15), m));',
    'm.map = underTex(); const pl = put(new THREE.Mesh(new THREE.PlaneGeometry(Wx * 1.9, Lz * 1.4), m)); /* V310.266 (Thomas : « faut vraiment faire quelque chose de mieux ») */')
rep('const bar = addM(UNDER_COLS[ci] < 0 ? 0xff2d95 : UNDER_COLS[ci], 1); [-1, 1].forEach(sd => { const b = put(new THREE.Mesh(new THREE.BoxGeometry(0.035, 0.025, Lz * 0.62), bar)); b.position.set(sd * (Wx / 2 - 0.12), B.min.y + Hy * 0.12, (B.min.z + B.max.z) / 2); });',
    'const bar = addM(UNDER_COLS[ci] < 0 ? 0xff2d95 : UNDER_COLS[ci], 1), halo = Object.assign(addM(UNDER_COLS[ci] < 0 ? 0xff2d95 : UNDER_COLS[ci], 0.55), { map: underTex(true) }), yb = B.min.y + Math.min(0.14, Hy * 0.1), cz = (B.min.z + B.max.z) / 2, cxx = (B.min.x + B.max.x) / 2; [[-1, 0], [1, 0], [0, -1], [0, 1]].forEach(([sx, sz]) => { const L = sx ? Lz * 0.78 : Wx * 0.72, b = put(new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.022, L, 6), bar)); b.rotation.set(sx ? Math.PI / 2 : 0, 0, sx ? 0 : Math.PI / 2); b.position.set(cxx + sx * (Wx / 2 - 0.1), yb, cz + sz * (Lz / 2 - 0.22)); const h = put(new THREE.Mesh(new THREE.PlaneGeometry(sx ? 0.5 : L * 1.1, sx ? L * 1.1 : 0.5), halo)); h.rotation.x = -Math.PI / 2; h.position.set(cxx + sx * (Wx / 2 + 0.1), B.min.y + 0.05, cz + sz * (Lz / 2 + 0.05)); h.renderOrder = 2; }); /* V310.266 : 4 tubes LED et leur lumière au sol */')
rep('else tk.push(t => { m.opacity = 0.8 + Math.sin(t * 3) * 0.15; }); }',
    'else tk.push(t => { m.opacity = 0.82 + Math.sin(t * 2.2) * 0.13; halo.opacity = 0.45 + Math.sin(t * 2.2) * 0.12; }); }')
rep('if (UNDER_COLS[ci] < 0) tk.push(t => { m.color.setHSL((t * 0.18) % 1, 1, 0.55); bar.color.copy(m.color); });',
    'if (UNDER_COLS[ci] < 0) tk.push(t => { m.color.setHSL((t * 0.18) % 1, 1, 0.55); bar.color.copy(m.color); halo.color.copy(m.color); });')
rep('function gTex() {', 'let UTEX = null; function underTex(strip) { UTEX = UTEX || {}; const k = strip ? "s" : "r"; if (UTEX[k]) return UTEX[k]; const c = document.createElement("canvas"); c.width = c.height = 128; const g = c.getContext("2d"); g.filter = "blur(" + (strip ? 14 : 12) + "px)"; g.fillStyle = "#fff"; if (strip) g.fillRect(44, 8, 40, 112); else { g.beginPath(); const x = 26, y = 22, w = 76, h = 84, r = 22; g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.fill(); } g.filter = "none"; if (!strip) { const r2 = g.createRadialGradient(64, 64, 6, 64, 64, 60); r2.addColorStop(0, "rgba(0,0,0,.35)"); r2.addColorStop(1, "rgba(0,0,0,0)"); g.globalCompositeOperation = "destination-out"; g.fillStyle = r2; g.fillRect(0, 0, 128, 128); g.globalCompositeOperation = "source-over"; } return (UTEX[k] = new THREE.CanvasTexture(c)); } /* V310.266 : nappe de néon aux bords doux (le centre, sous la voiture, un peu moins fort) */\nfunction gTex() {')
# feux cœur : tube néon en forme de cœur (ou d'éclair) + cœur plein plus doux + halo, à la hauteur des feux, plus grand
a = s.find('  if (id === "g10") {'); b = s.find('  if (id === "g04" && live)'); assert a > 0 and b > a
new10 = '''  if (id === "g10") { const bolt = ((P && P.gadCol && P.gadCol.g10) || 0) === 1, sh = heartShape(bolt), m = addM(0xff2340, 0.55), tube = addM(0xff4a66, 1), hm = Object.assign(addM(0xff2340, 0.45), { map: gTex().glow }), geo = new THREE.ShapeGeometry(sh), pts = sh.getPoints(bolt ? 4 : 18).map(p => new THREE.Vector3(p.x, p.y, 0)), tg = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, true, "catmullrom", bolt ? 0.05 : 0.4), bolt ? 40 : 64, 0.007, 6, true), sc = clamp(Hy * 1.9, 1.7, 2.6); /* V310.266 (Thomas : « pas top, trouve autre chose ou fais-le mieux ») : un vrai néon en forme de cœur, plein léger à l'intérieur, halo */
    [-1, 1].forEach(sd => { const grp = new THREE.Group(); grp.position.set(sd * (Wx / 2 - 0.24), B.min.y + Hy * 0.56, B.min.z - 0.035); grp.rotation.y = Math.PI; grp.scale.setScalar(sc); grp.add(new THREE.Mesh(geo, m)); grp.add(new THREE.Mesh(tg, tube)); put(grp); const h = put(new THREE.Mesh(new THREE.PlaneGeometry(0.62, 0.62), hm)); h.position.copy(grp.position); h.position.z -= 0.012; h.rotation.y = Math.PI; });
    tk.push((t, dt, v, brk) => { const k = brk ? 1 : 0.62 + Math.sin(t * 4) * 0.08; tube.color.setRGB(1, brk ? 0.35 : 0.2, brk ? 0.45 : 0.32); tube.opacity = k; m.opacity = brk ? 0.85 : 0.4; hm.opacity = brk ? 0.75 : 0.35; }); }
'''
s = s[:a] + new10 + s[b:]
open(dst, "w", encoding="utf-8").write(s); print("ok 2")
