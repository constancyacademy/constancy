/* V310.301 · NOUVELLES ZONES (liste E de Thomas, « Desperate Housewives ») : l'Impasse des Lilas, au Port-Est, au sud du boulevard de l'Est
   Rue en impasse de 12 pavillons pastel (bardage lilas, menthe, beurre, bleu dragée, pêche, rose) autour d'un rond-point planté · pelouses tondues, trottoirs, allées, clôtures blanches à piquets, boîtes aux lettres à drapeau rouge, massifs de fleurs, lilas en fleurs · arroseurs qui balaient les pelouses le jour · fenêtres allumées le soir
   Maisons, vérandas, garages et troncs solides (on les contourne à pied comme en voiture), rien d'invisible ne bloque · 2 appels de dessin + les gouttes, cachés au-delà de 900 m */
const LILAS = { g: null, win: null, pts: null, sp: [], clr: false };
function lilasHide(x, z) { return (x > 748 && x < 842 && z < -44 && z > -150) || (x - 795) * (x - 795) + (z + 158) * (z + 158) < 2401; } /* jardins, trottoirs et rond-point : ni arbre semé ni touffe d'herbe sauvage */
function lilasClear() { if (typeof RGN === "undefined" || !RGN.cells) return; const m = new THREE.Matrix4(), z0 = new THREE.Matrix4().makeScale(0, 0, 0); RGN.cells.forEach(c => { if (c.__lil || !c.im || c.cx == null || Math.abs(c.cx - 795) > 420 || Math.abs(c.cz + 110) > 420) return; c.__lil = 1; let n = 0; for (let i = 0; i < c.im.count; i++) { c.im.getMatrixAt(i, m); const e = m.elements; if (e[0] === 0 && e[5] === 0) continue; if (lilasHide(e[12], e[14])) { c.im.setMatrixAt(i, z0); n++; } } if (n) c.im.instanceMatrix.needsUpdate = true; }); }
function buildLilas() { if (LILAS.g || !RDX.ready || !RDX.list.some(q => q.D.id === "D11")) return;
  const parts = [], wparts = [], col = new THREE.Color(), PAST = [0xdcc8f0, 0xc6ead7, 0xf9e7ae, 0xc6dcf4, 0xf8d2bf, 0xf4c6d5], MAILC = [0x2f4a6b, 0x1f2326, 0x8a2f2a, 0x2f5a3a], FLW = [0xc8a2e8, 0xff8fb7, 0xffffff, 0xffd166, 0xb07ad8, 0xff6f91];
  const paint = (g, c) => { g = g.index ? g.toNonIndexed() : g; if (g.attributes.uv) g.deleteAttribute("uv"); col.setHex(c); const n = g.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) { a[i * 3] = col.r; a[i * 3 + 1] = col.g; a[i * 3 + 2] = col.b; } g.setAttribute("color", new THREE.BufferAttribute(a, 3)); return g; };
  const put = (L, g, c, ry = 0) => { g = paint(g, c); if (ry) g.rotateY(ry); g.translate(...L); parts.push(g); };
  const gh = (x, z) => Math.max(GH(x, z), landH(x, z));
  // un sol drapé (pelouse, trottoir, allée) : quadrillage dont chaque sommet suit le relief
  const drape = (pts, nu, nv, c, dy) => { let g = new THREE.BufferGeometry(); const P = [], I = []; for (let v = 0; v <= nv; v++) for (let u = 0; u <= nu; u++) { const [x, z] = pts(u / nu, v / nv); P.push(x, gh(x, z) + dy, z); } for (let v = 0; v < nv; v++) for (let u = 0; u < nu; u++) { const a = v * (nu + 1) + u, b = a + 1, c2 = a + nu + 1, d = c2 + 1; I.push(a, c2, b, b, c2, d); } g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g = g.toNonIndexed(); { const A = g.attributes.position.array; for (let i = 0; i < A.length; i += 9) { const ux = A[i + 3] - A[i], uz = A[i + 5] - A[i + 2], vx = A[i + 6] - A[i], vz = A[i + 8] - A[i + 2]; if (uz * vx - ux * vz < 0) for (let k = 0; k < 3; k++) { const t = A[i + 3 + k]; A[i + 3 + k] = A[i + 6 + k]; A[i + 6 + k] = t; } } } g.computeVertexNormals(); /* V310.301.1 (Testeur : trottoir est sombre) : un triangle qui regarde vers le bas est remis à l'endroit (2 sommets échangés), plus seulement sa normale */ parts.push(paint(g, c)); };
  // repère d'une parcelle : façade en (x, z), regard vers la rue (ry), local x = largeur, local z = vers la rue
  const lots = [], X0 = 795, CX = 795, CZ = -158;
  [-64, -88, -112].forEach((z, k) => [-1, 1].forEach(sd => lots.push({ x: X0 + sd * 12.5, z, ry: -sd * Math.PI / 2, bulb: false, k: lots.length })));
  for (let k = 0; k < 6; k++) { const a = (135 + k * 54) * Math.PI / 180; lots.push({ x: CX + Math.cos(a) * 29, z: CZ + Math.sin(a) * 29, ry: Math.atan2(-Math.cos(a), -Math.sin(a)), bulb: true, k: lots.length }); }
  // trottoirs : deux bandes le long de la rue, un anneau autour du rond-point (ouvert là où la rue arrive)
  [-1, 1].forEach(sd => drape((u, v) => [X0 + sd * (3.6 + 1.8 * u), -46 - v * 95.5], 1, 24, 0xd6d2c8, 0.2));
  drape((u, v) => { const a = (90 + 14 + v * 332) * Math.PI / 180, r = 17.1 + 1.8 * u; return [CX + Math.cos(a) * r, CZ + Math.sin(a) * r]; }, 1, 48, 0xd6d2c8, 0.2);
  const H = [0, 1, 2].map(v => dhHouse(v));
  lots.forEach((L, i) => { const v = i % 3, W = [11, 12.5, 10][v], c = Math.cos(L.ry), s = Math.sin(L.ry), wl = (lx, lz) => [L.x + lx * c + lz * s, L.z - lx * s + lz * c];
    const wl0 = wl; const wlc = (lx, lz) => { const q = wl0(lx, lz); if (q[1] > -150 && Math.abs(q[0] - X0) < 5.5) q[0] = X0 + (q[0] < X0 ? -5.5 : 5.5); return q; };
    const pt = (lx, ly, lz) => { const [x, z] = wl(lx, lz); return [x, gh(x, z) + ly, z]; };
    const front = lx => L.bulb ? 29 - Math.sqrt(Math.max(0, 18.6 * 18.6 - lx * lx)) : 9.0; /* bord du trottoir, côté rue */
    const xR = W / 2 + (v < 2 ? 6.2 : 2.5), xL = -W / 2 - 4.2;
    // pelouse de toute la parcelle (devant, côtés, jardin de derrière)
    drape((u, w) => { const lx = -12 + 24 * u, lz = -15 + (front(lx) - 0.05 + 15) * w; return wlc(lx, lz); }, 8, 10, 0x55913a, 0.1);
    // la maison au bardage pastel (les blancs du modèle prennent la couleur, les bandeaux restent blancs)
    { let y = 1e9; for (const [lx, lz] of [[-W / 2, -9], [xR - 1, -9], [-W / 2, 3], [xR - 1, 3], [0, -4.5]]) { const [x, z] = wl(lx, lz); y = Math.min(y, gh(x, z)); }
      const g = H[v].clone(), C = g.attributes.color; col.setHex(PAST[i % PAST.length]); for (let q = 0; q < C.count; q++) if (C.getX(q) > 0.999 && C.getY(q) > 0.999 && C.getZ(q) > 0.999) C.setXYZ(q, col.r, col.g, col.b);
      g.rotateY(L.ry); g.translate(L.x, y - 0.06, L.z); parts.push(g);
      // fenêtres du soir (une sur trois éteinte)
      const win = (lx, ly, lz, ry) => { if (vhash(i * 7 + Math.round(lx * 3), Math.round(ly * 5)) < 0.3) return; const g2 = new THREE.PlaneGeometry(0.98, 1.28); if (ry) g2.rotateY(ry); g2.translate(lx, ly, lz); g2.rotateY(L.ry); g2.translate(L.x, y - 0.06, L.z); wparts.push(g2); };
      [[-W * 0.32, 4.7], [W * 0.05, 4.7], [W * 0.32, 4.7], [W * 0.32, 1.7]].forEach(([lx, ly]) => win(lx, ly, 0.1, 0)); [-1, 1].forEach(sd => [1.7, 4.7].forEach(ly => win(sd * (W / 2 + 0.1), ly, -4.5, sd * Math.PI / 2)));
      // solides : corps et garage
      const sb = (lx, lz, w, d) => { const [x, z] = wl(lx, lz); sudBox(x, z, w, d, L.ry); }; sb(0, -4.5, W, 9); if (v < 2) sb(W / 2 + 2.4, -3.4, 5.4, 6.5); /* garage qui mord un peu sur le corps : jamais coincé entre deux boîtes · la véranda reste ouverte (on y monte) */ }
    // allée du garage et allée piétonne jusqu'au trottoir
    { const gx = v < 2 ? W / 2 + 2.6 : W / 2 + 1.0, gw = v < 2 ? 3.6 : 2.6; drape((u, w) => { const lx = gx - gw / 2 + gw * u; return wlc(lx, (v < 2 ? -0.2 : -8) + (front(lx) + 0.3 - (v < 2 ? -0.2 : -8)) * w); }, 2, 8, 0xcbc6bb, 0.17); }
    { const px = -W * 0.12; drape((u, w) => { const lx = px - 0.65 + 1.3 * u; return wlc(lx, 3.05 + (front(lx) + 0.3 - 3.05) * w); }, 1, 6, 0xe2ddd2, 0.175); }
    // clôture blanche à piquets devant la maison (ouverte sur les deux allées)
    { const fz = L.bulb ? 6.2 : front(0) - 0.9, gx = v < 2 ? W / 2 + 2.6 : W / 2 + 1.0, gw = (v < 2 ? 3.6 : 2.6) / 2 + 0.5, px = -W * 0.12, x0 = L.bulb ? -9.4 : xL, x1 = L.bulb ? Math.min(9.4, xR) : xR;
      for (let lx = x0; lx <= x1 + 0.01; lx += 0.24) { if (Math.abs(lx - gx) < gw || Math.abs(lx - px) < 1.0) continue; put(pt(lx, 0.48, fz), new THREE.BoxGeometry(0.075, 0.96, 0.035), 0xfbfaf6, L.ry); put(pt(lx, 0.99, fz), new THREE.ConeGeometry(0.06, 0.1, 4), 0xfbfaf6, L.ry + Math.PI / 4); }
      for (let lx = x0; lx < x1 - 0.1; lx += 1.2) { const m = lx + 0.6; if (Math.abs(m - gx) < gw + 0.6 || Math.abs(m - px) < 1.6) continue; [0.32, 0.74].forEach(h => put(pt(m, h, fz - 0.03), new THREE.BoxGeometry(1.2, 0.07, 0.03), 0xf1efe8, L.ry)); } }
    // boîte aux lettres à drapeau rouge, au bord du trottoir
    { const lx = (v < 2 ? W / 2 + 2.6 : W / 2 + 1.0) + 2.6, lz = front(lx) - 0.6, mc = MAILC[i % MAILC.length]; put(pt(lx, 0.55, lz), new THREE.BoxGeometry(0.1, 1.1, 0.1), 0xf3f1ea, L.ry); put(pt(lx, 1.25, lz), new THREE.BoxGeometry(0.4, 0.36, 0.62), mc, L.ry); put(pt(lx, 1.43, lz), new THREE.CylinderGeometry(0.2, 0.2, 0.62, 10).rotateX(Math.PI / 2), mc, L.ry); put(pt(lx + 0.24, 1.5, lz - 0.1), new THREE.BoxGeometry(0.03, 0.34, 0.12), 0xd8262c, L.ry); }
    // massifs de fleurs au pied de la façade + deux buissons taillés
    { const r = mulberry(301 + i * 17); [[W * 0.2 + 0.3, W / 2 - 0.3], [-W / 2 + 0.2, -W * 0.45]].forEach(([a, b]) => { if (b - a < 0.4) return; put(pt((a + b) / 2, 0.05, 0.75), new THREE.BoxGeometry(b - a, 0.12, 1.1), 0x5b3d2a, L.ry); for (let lx = a + 0.2; lx < b - 0.1; lx += 0.34) for (const lz of [0.45, 1.0]) put(pt(lx + (r() - 0.5) * 0.12, 0.2 + r() * 0.12, lz), new THREE.IcosahedronGeometry(0.16 + r() * 0.07, 0), FLW[Math.floor(r() * FLW.length)]); });
      [-W / 2 - 0.9, W / 2 + (v < 2 ? 5.6 : 0.9)].forEach(lx => put(pt(lx, 0.62, 0.6), new THREE.IcosahedronGeometry(0.75, 1), 0x3f7a36)); }
    // un lilas en fleurs par jardin
    { const lx = xL + 1.4, lz = L.bulb ? 1.8 : 3.2, [x, z] = wl(lx, lz), y = gh(x, z), r = mulberry(77 + i);
      put([x, y + 1.2, z], new THREE.CylinderGeometry(0.13, 0.22, 2.4, 6), 0x6a4b35); put([x, y + 2.5, z], new THREE.IcosahedronGeometry(1.2, 1), 0x4f7a3a);
      for (let q = 0; q < 5; q++) { const a = q * 1.26 + r(), d = 0.55 + r() * 0.35; put([x + Math.cos(a) * d, y + 2.6 + r() * 0.9, z + Math.sin(a) * d], new THREE.IcosahedronGeometry(0.62 + r() * 0.25, 1), [0xb98fe0, 0xcaa6ec, 0xa77cd2, 0xd9b8f2][q % 4]); }
      sudBox(x, z, 0.6, 0.6, 0); }
    // arroseur sur la pelouse de devant
    { const lx = -W / 2 + 1.3, lz = L.bulb ? 4.6 : 4.4, [x, z] = wl(lx, lz), y = gh(x, z); put([x, y + 0.12, z], new THREE.CylinderGeometry(0.05, 0.08, 0.24, 6), 0x2f3a33); LILAS.sp.push({ x, y: y + 0.26, z, b: L.ry + Math.PI / 2, ph: i * 0.83 }); /* balaie la pelouse de devant */ }
  });
  const g = THREE.BufferGeometryUtils.mergeBufferGeometries(parts); const mesh = new THREE.Mesh(g, new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide })); /* comme la résidence : le modèle de maison a des faces dans les deux sens */ mesh.matrixAutoUpdate = false; mesh.updateMatrix(); scene.add(mesh); LILAS.g = mesh;
  const wg = THREE.BufferGeometryUtils.mergeBufferGeometries(wparts), wm = new THREE.Mesh(wg, new THREE.MeshBasicMaterial({ color: 0xffc977 })); wm.matrixAutoUpdate = false; wm.updateMatrix(); wm.visible = false; scene.add(wm); LILAS.win = wm;
  const N = 30, pg = new THREE.BufferGeometry(); pg.setAttribute("position", new THREE.BufferAttribute(new Float32Array(LILAS.sp.length * N * 3), 3)); const pts = new THREE.Points(pg, new THREE.PointsMaterial({ color: 0xd9f0ff, size: 0.11, transparent: true, opacity: 0.85, depthWrite: false })); pts.frustumCulled = false; pts.visible = false; scene.add(pts); LILAS.pts = pts; LILAS.N = N;
  lilasClear(); }
function updateLilas() { if (!LILAS.g) return; const c = camera.position, d = Math.hypot(c.x - 795, c.z + 105); LILAS.g.visible = d < 900; LILAS.win.visible = d < 900 && nightK > 0.35;
  if (!LILAS.clr && typeof RGNL !== "undefined" && RGNL.done) { LILAS.clr = true; lilasClear(); }
  const on = d < 150 && nightK < 0.5; LILAS.pts.visible = on; if (!on) return; const t = performance.now() / 1000, A = LILAS.pts.geometry.attributes.position, N = LILAS.N; let k = 0;
  LILAS.sp.forEach(S => { for (let q = 0; q < N; q++) { const s = ((t * 0.9 + q / N + S.ph) % 1), t0 = t - s / 0.9, a = S.b + 1.2 * Math.sin(t0 * 0.7 + S.ph), r = s * 4.6; A.setXYZ(k++, S.x + Math.sin(a) * r, S.y + 4.8 * s * (1 - s), S.z + Math.cos(a) * r); } }); A.needsUpdate = true; }
