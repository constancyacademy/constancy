# V310.323 · • Développeur · Monde · Plus aucune route qui finit en rond-point (demande de Thomas du 23.12.2026 à 17h36 : « Tout chemin et toute route doit se finir de façon logique »)
#   RACCORDS : boulevard de l'Est → autoroute du Sud · allée des Mimosas → boulevard · F10 est → autoroute du Sud · autoroute du Sud → avenue de l'Aéroport · périphérique ouest → avenue de l'Aéroport
#     route des Pins : part de la nationale, passe devant le portail du parc et rejoint l'autoroute de l'Est · rue des Lilas traversante jusqu'à la route du Désert · chemin des champs → autoroute de l'Est
#     autoroute de l'Est et boulevard de l'Est reliés aux rues de la ville par deux ponts (elles s'arrêtaient sur la plage)
#   ARRIVÉES : F10 ouest → parking et phare · piste du Canyon → belvédère · vieille route des Collines → cour de la maison hantée. Un seul dessin par lieu, masqué au-delà de 900 m
#   NE TOUCHE PAS : le tracé des routes au milieu, les ponts, le parc, GAME_V · Coupure : ?routes=0 rend tout comme avant (ronds-points compris)
# usage : python3 tools/patch_monde_routes.py index.html [assets/i18n]
import sys, json
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)

def textes(d):
    for lg, k, v in [("en", "Rue des Lilas", "Lilac Street"), ("de", "Lilac Street", "Fliederstraße"), ("es", "Lilac Street", "Calle de las Lilas"), ("pt", "Lilac Street", "Rua dos Lilases"), ("ru", "Lilac Street", "Сиреневая улица")]:
        f = d + "/" + lg + ".json"; T = open(f, encoding="utf-8").read()
        if k in json.loads(T): continue
        i = T.rstrip().rindex("}")
        T = T[:i].rstrip() + (',\n ' + json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(v, ensure_ascii=False) + '\n' if T.startswith("{\n") else ',' + json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False)) + T[i:]
        json.loads(T); open(f, "w", encoding="utf-8").write(T)

for d in sys.argv[2:]: textes(d)
if "const RTE = {" in s: print("déjà posé"); sys.exit(0)

# 1 · les nouveaux tracés, avant tout ce qui lit les routes et les chemins
rep('const PATHS = [[[95, -830], [220, -790], [330, -700], [420, -720]],', r'''/* ===== • Monde, 23.12.2026 (Thomas : « Les routes qui se terminent avec un rond-point, ça, c'est juste pas possible… Tout chemin et toute route doit se finir de façon logique ») · FINS DE ROUTES
   Chaque route en rejoint une autre ou arrive quelque part (phare, belvédère, maison). ?routes=0 rend les ronds-points */
const RTE = { on: !/[?&]routes=0/.test(location.search), g: [], pads: [[1262, -1066, 17], [-1484, -1240, 15], [-988, 790, 25]],
  K: { A1: K => [[502, -339], ...K.slice(1, 10), [868, -2380], [838, -2496]],
    A3: K => [...K.slice(0, 5), [880, -20], [970, 30], [1015, 110], [1010, 200], [990, 300]],
    D9: K => [...K.slice(0, 2), [880, 150], [940, 200], [1010, 200]],
    C1: K => [...K, [1258, -1066]],
    D10: K => [...K.slice(0, 5), [-1450, -1248], [-1482, -1240]],
    D2: K => [[-35, -1040], [-180, -985], [-330, -960], [-480, -965], [-640, -930], [-800, -910], [-900, -930], [-975, -990], ...K.slice(3, 13), [-600, -2600], [-450, -2575], [-300, -2580], [-150, -2578], [-58, -2595], [30, -2600], [150, -2592], [330, -2590], [480, -2600], [620, -2620], [720, -2606], [796, -2562], [838, -2496]],
    A5: K => [...K, [680, 1010], [630, 1090], [560, 1140], [500, 1190], [430, 1215], [330, 1222], [200, 1222], [140, 1190], [100, 1145], [60, 1112], [22, 1095]] },
  add: [{ id: "A7", name: "Autoroute du Sud", w: 12, lamps: true, sud: true, cars: 2, K: [[985, 785], [1015, 772], [1028, 735], [1010, 680], [960, 620], [900, 575], [850, 558]] },
    { id: "A8", name: "Avenue de l'Aéroport", w: 12, lamps: true, sud: true, cars: 2, K: [[-410, 724], [-330, 722], [-200, 735], [-80, 740], [12, 735]] },
    { id: "D12", name: "Freeway F10 · Constancy", w: 9, lamps: true, sud: true, cars: 0, K: [[-905, 800], [-925, 804], [-945, 803], [-965, 796], [-982, 790]] }],
  apply() { if (!this.on || this.ok) return; this.ok = true; RDS_DEF.forEach(D => { const f = this.K[D.id]; if (f) { D.K = f(D.K); D.nolab = false; } if (D.id === "D2") D.dry = true; }); this.add.forEach(D => RDS_DEF.push(Object.assign({ nolab: true }, D))); },
  rizOff(x, z) { if (!this.on) return false; const q = this.pads[2]; if (Math.hypot(x - q[0], z - q[1]) < q[2] + 5) return true; const K = this.add[2].K; for (let i = 1; i < K.length; i++) { const [ax, az] = K[i - 1], vx = K[i][0] - ax, vz = K[i][1] - az, t = Math.max(0, Math.min(1, ((x - ax) * vx + (z - az) * vz) / (vx * vx + vz * vz))); if (Math.hypot(ax + vx * t - x, az + vz * t - z) < 12) return true; } return false; },
  pad(x, z) { return this.on && this.pads.some(q => (x - q[0]) * (x - q[0]) + (z - q[1]) * (z - q[1]) < q[2] * q[2]); } };
const PATHS = [[[95, -830], [220, -790], [330, -700], [420, -720], ...(RTE.on ? [[520, -700], [620, -660], [735, -592]] : [])],''')

# 2 · routes : nouveaux points, Rue des Lilas traversante, plaine basse sans faux pont, un seul panneau par nom
rep('''RDS_DEF.push({ id: "D11", name: "Impasse des Lilas", w: 7, lamps: true, K: [[795, -40], [795, -70], [795, -100], [795, -125], [795, -146]] });''',
    '''RDS_DEF.push(RTE.on ? { id: "D11", name: "Rue des Lilas", w: 7, lamps: true, K: [[795, -40], [795, -70], [795, -100], [795, -125], [795, -146], [795, -175], [798, -204], [822, -224], [860, -224], [913, -212]] } : { id: "D11", name: "Impasse des Lilas", w: 7, lamps: true, K: [[795, -40], [795, -70], [795, -100], [795, -125], [795, -146]] }); RTE.apply();''')
rep('wet = g.map(v => v < 0.9);\n', 'low = D.dry ? 0.5 : 0.9, wet = g.map(v => v < low);\n')
rep('a += Math.max(P[j][1] > -470 ? 0.25 : 1.3, g[j]); c++;', 'a += Math.max(P[j][1] > -470 || D.dry ? 0.25 : 1.3, g[j]); c++;')
rep('p[1] > -470 ? 0.25 : 1.3, 8 * (1 - sstep(0, 60, dw[i]))', 'p[1] > -470 || D.dry ? 0.25 : 1.3, 8 * (1 - sstep(0, 60, dw[i]))')
# la montée à l'est du parc (falaise de 18 m) : pente de 22 % au plus, sur un petit viaduc
rep('    const R = { D, P, h, g, w: D.w, deck: h.map((v, i) => g[i] < 0.9 || (dw[i] < 60 && v > g[i] + 1.2)) }; RDX.list.push(R);',
    '    const nv = i => D.dry && P[i][0] > -700 && P[i][1] < -2300; if (D.dry) { for (let i = n - 2; i >= 0; i--) if (nv(i)) h[i] = Math.max(h[i], h[i + 1] - 0.22 * Math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1])); for (let i = 1; i < n; i++) if (nv(i)) h[i] = Math.max(h[i], h[i - 1] - 0.22 * Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1])); }\n    const R = { D, P, h, g, w: D.w, deck: h.map((v, i) => g[i] < low || (nv(i) && v > g[i] + 1.6) || (dw[i] < 60 && v > g[i] + 1.2)) }; RDX.list.push(R);')
rep('const mid = P[Math.floor(P.length * 0.35)], l = label(Q.D.name, "#ffd54a");', 'if (Q.D.nolab) return; const mid = P[Math.floor(P.length * 0.35)], l = label(Q.D.name, "#ffd54a");')

# 3 · les deux autoroutes de l'Est partent des rues de la ville
rep('''DECK_DEFS.push(...SUD_DECKS);''', '''DECK_DEFS.push(...SUD_DECKS);
if (RTE.on) { DECK_DEFS[0].K.splice(0, 2, [402, 99, 0], [409, 99.2, 0.66], [430, 99.7, 0.9], [462, 100, 1.6], [500, 107, 4.6], [540, 124, 8]);
  DECK_DEFS.push({ name: "Boulevard de l'Est", w: 12, cars: 0, span: 24, K: [[402, 75, 0], [409, 75, 0.66], [434, 74, 1], [464, 68, 2.2], [494, 61, 2.7], [522, 55.5, 0]] }, { name: "Autoroute de l'Est", w: 13, cars: 0, span: 24, K: [[402, -290, 0], [409, -289, 0.66], [428, -286, 1.1], [454, -300, 2.6], [478, -320, 5], [503, -339.7, 0]] }); }''')

# 4 · plus de ronds-points : les lieux d'arrivée à la place
rep('try { deckRoundabouts(); } catch (e) { DK.rb = []; }', 'try { if (RTE.on) rteUpd(); else deckRoundabouts(); } catch (e) { DK.rb = []; }')
rep('function deckRoundabouts() {', r'''function rteSite(cx, cz, f) { const parts = [], col = new THREE.Color(), gh = (x, z) => Math.max(GH(x, z), landH(x, z)), y0 = gh(cx, cz);
  const paint = (g, c) => { g = g.index ? g.toNonIndexed() : g; if (g.attributes.uv) g.deleteAttribute("uv"); col.setHex(c); const n = g.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) { a[i * 3] = col.r; a[i * 3 + 1] = col.g; a[i * 3 + 2] = col.b; } g.setAttribute("color", new THREE.BufferAttribute(a, 3)); return g; };
  const S = { cx, cz, y0, gh, put(g, c, x, y, z, ry = 0, rx = 0, rz = 0) { g = paint(g, c); if (rz) g.rotateZ(rz); if (rx) g.rotateX(rx); if (ry) g.rotateY(ry); g.translate(x, y, z); parts.push(g); }, box(w, h, d, c, x, y, z, ry, rx, rz) { S.put(new THREE.BoxGeometry(w, h, d), c, x, y, z, ry, rx, rz); },
    /* sol posé sur le relief : bord irrégulier, dessus toujours vers le ciel */
    ground(R, c, dy, wob = 0.1, sx = 1, sz = 1, ry = 0) { const N = 40, M = 6, P = [], I = [], cs = Math.cos(ry), sn = Math.sin(ry); for (let j = 0; j <= M; j++) for (let i = 0; i < N; i++) { const a = i / N * Math.PI * 2, rr = R * j / M * (1 + (j === M ? wob * (Math.sin(a * 3 + 1) * 0.5 + Math.sin(a * 7 + 2) * 0.3 + Math.sin(a * 13) * 0.2) : 0)), u = Math.cos(a) * rr * sx, v = Math.sin(a) * rr * sz, x = cx + u * cs + v * sn, z = cz - u * sn + v * cs; P.push(x, gh(x, z) + (j === M && wob ? -0.05 : dy), z); }
      for (let j = 0; j < M; j++) for (let i = 0; i < N; i++) { const a = j * N + i, b = j * N + (i + 1) % N, d = a + N, e = b + N; I.push(a, b, d, b, e, d); } const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); let ny = 0; const A = g.attributes.normal.array; for (let q = 1; q < A.length; q += 3) ny += A[q]; if (ny < 0) { for (let q = 0; q < I.length; q += 3) { const t = I[q + 1]; I[q + 1] = I[q + 2]; I[q + 2] = t; } g.setIndex(I); g.computeVertexNormals(); } S.put(g, c, 0, 0, 0); },
    /* garde-corps en bois le long d'une suite de points */
    rail(L, c = 0x7a5537, solid = true) { for (let i = 0; i < L.length; i++) { const [x, z] = L[i], y = gh(x, z); S.put(new THREE.CylinderGeometry(0.09, 0.11, 1.35, 7), c, x, y + 0.5, z); S.put(new THREE.SphereGeometry(0.12, 7, 5), c, x, y + 1.19, z); if (!i) continue; const [px, pz] = L[i - 1], py = gh(px, pz), d = Math.hypot(x - px, z - pz), ry = Math.atan2(x - px, z - pz), rx = -Math.atan2(y - py, d); [0.5, 1.0].forEach(h => S.box(0.09, 0.13, d, c, (x + px) / 2, (y + py) / 2 + h, (z + pz) / 2, ry, rx)); if (solid) sudBox((x + px) / 2, (z + pz) / 2, 0.3, d, ry); } },
    bench(x, z, ry) { const y = gh(x, z), c = Math.cos(ry), s = Math.sin(ry); [-0.2, 0, 0.2].forEach(o => S.box(1.9, 0.05, 0.16, 0x8a5f3c, x + o * s, y + 0.46, z + o * c, ry)); [0.62, 0.84].forEach(h => S.box(1.9, 0.14, 0.05, 0x8a5f3c, x - 0.32 * s, y + h, z - 0.32 * c, ry)); [-0.8, 0.8].forEach(o => { S.box(0.08, 0.46, 0.5, 0x2f3236, x + o * c, y + 0.23, z - o * s, ry); S.box(0.08, 0.5, 0.07, 0x2f3236, x + o * c - 0.33 * s, y + 0.68, z - o * s - 0.33 * c, ry); }); sudBox(x, z, 1.9, 0.6, ry); },
    rock(x, z, r, c, k) { const g = new THREE.IcosahedronGeometry(r, 1), A = g.attributes.position; for (let i = 0; i < A.count; i++) { const f = 0.78 + 0.4 * vhash(Math.round(A.getX(i) * 9 + k), Math.round(A.getZ(i) * 9 + A.getY(i) * 5)); A.setXYZ(i, A.getX(i) * f, A.getY(i) * f * 0.7, A.getZ(i) * f); } g.computeVertexNormals(); S.put(g, c, x, gh(x, z) + r * 0.15, z, k); if (r > 0.6) sudBox(x, z, r * 1.3, r * 1.3, 0); },
    car(x, z, ry, i) { if (!PHONE) park3DAdd(x, gh(x, z), z, ry, vhash(Math.round(x), i), "rte" + RTE.g.length); } };
  f(S); const m = new THREE.Mesh(THREE.BufferGeometryUtils.mergeBufferGeometries(parts), new THREE.MeshLambertMaterial({ vertexColors: true })); m.matrixAutoUpdate = false; m.updateMatrix(); scene.add(m); RTE.g.push({ m, x: cx, z: cz }); return S; }
function rteUpd() { if (DK.rb) { const c = camera.position; for (const q of RTE.g) q.m.visible = Math.hypot(c.x - q.x, c.z - q.z) < 900; if (RTE.lite) { RTE.lite.visible = nightK > 0.3 && Math.hypot(c.x - RTE.lite.position.x, c.z - RTE.lite.position.z) < 1600; RTE.lite.material.opacity = nightK * (0.72 + 0.28 * Math.sin(performance.now() / 900)); } return; } if (!RDX.ready) return; DK.rb = [];
  const arc = (S, r, a0, a1, n) => Array.from({ length: n + 1 }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [S.cx + Math.cos(a) * r, S.cz + Math.sin(a) * r]; });
  /* belvédère du canyon, au bout de la piste */
  rteSite(1264, -1066, S => { S.ground(14, 0xb58a5e, 0.1, 0.16); S.rail(arc(S, 11.5, -1.75, 1.45, 11)); [-0.95, -0.1, 0.75].forEach(a => S.bench(S.cx + Math.cos(a) * 8.6, S.cz + Math.sin(a) * 8.6, Math.PI / 2 - a));
    { const a = -0.52, x = S.cx + Math.cos(a) * 10.2, z = S.cz + Math.sin(a) * 10.2, y = S.gh(x, z); S.put(new THREE.CylinderGeometry(0.07, 0.12, 1.25, 8), 0x3b4450, x, y + 0.6, z); S.put(new THREE.CylinderGeometry(0.17, 0.12, 0.62, 10).rotateX(Math.PI / 2), 0x3b4450, x, y + 1.38, z, Math.PI / 2 - a); sudBox(x, z, 0.4, 0.4, 0); }
    { const a = 0.33, x = S.cx + Math.cos(a) * 10, z = S.cz + Math.sin(a) * 10, y = S.gh(x, z), ry = -Math.PI / 2 - a; [-0.8, 0.8].forEach(o => S.box(0.1, 1, 0.1, 0x7a5537, x + o * Math.cos(ry), y + 0.5, z - o * Math.sin(ry), ry)); S.box(1.9, 0.06, 0.9, 0xe9dcc0, x, y + 1.05, z, ry, 0.5); }
    S.car(1258, -1076, 0.35, 1); S.car(1262, -1077, 0.35, 2); [[1252, -1078, 1.1], [1251, -1056, 0.8], [1268, -1080, 0.7], [1249, -1057.6, 0.5]].forEach(([x, z, r], i) => S.rock(x, z, r, 0xa8693f, i)); [[1254, -1075], [1256.5, -1080]].forEach(([x, z]) => S.put(new THREE.CylinderGeometry(0.16, 0.18, 0.9, 7), 0x7a5537, x, S.gh(x, z) + 0.4, z)); });
  /* cour de la maison hantée : portail rouillé, clôture qui penche, arbres morts */
  rteSite(-1484, -1240, S => { S.ground(11, 0x6d6353, 0.1, 0.18); const H = typeof EGGS !== "undefined" && EGGS.house || { x: -1506, z: -1244 };
    const gate = [-1472, -1243], ry = Math.atan2(-1482 + 1450, -1240 + 1248); [-1, 1].forEach(sd => { const x = gate[0] + Math.cos(ry) * sd * 4.8, z = gate[1] - Math.sin(ry) * sd * 4.8, y = S.gh(x, z); S.box(0.9, 2.7, 0.9, 0x5c5750, x, y + 1.2, z, ry, 0, sd * 0.03); S.box(1.15, 0.22, 1.15, 0x4a463f, x, y + 2.62, z, ry); S.put(new THREE.IcosahedronGeometry(0.32, 1), 0x4a463f, x, y + 2.98, z); sudBox(x, z, 0.9, 0.9, ry);
      const oy = ry + sd * 1.25; for (let k = 0; k < 9; k++) { const t = 0.35 + k * 0.42, bx = x - sd * Math.cos(oy) * t, bz = z + sd * Math.sin(oy) * t; S.box(0.05, 1.9 + 0.25 * Math.sin(k / 8 * Math.PI), 0.05, 0x4d3527, bx, S.gh(bx, bz) + 1.05, bz, oy, 0, sd * 0.05); } [0.45, 1.75].forEach(h => S.box(3.7, 0.07, 0.07, 0x4d3527, x - sd * Math.cos(oy) * 2.05, y + h, z + sd * Math.sin(oy) * 2.05, oy));
      for (let k = 0; k < 7; k++) { const t = 1.6 + k * 1.7, bx = x + Math.cos(ry) * sd * t, bz = z - Math.sin(ry) * sd * t; if (roadDist(bx, bz) < 1) continue; const l = (vhash(k, sd + 5) - 0.5) * 0.4; S.box(0.14, 1.5, 0.14, 0x51463a, bx, S.gh(bx, bz) + 0.6, bz, ry, l * 0.6, l); if (vhash(k + 3, sd) > 0.25) S.box(1.75, 0.13, 0.05, 0x5d5143, bx + Math.cos(ry) * sd * 0.8, S.gh(bx, bz) + 0.95, bz - Math.sin(ry) * sd * 0.8, ry, 0, l * 0.3); } });
    [[-1489, -1228, 1], [-1478, -1253, 0.8], [-1496, -1254, 1.15]].forEach(([x, z, k], i) => { const y = S.gh(x, z); S.put(new THREE.CylinderGeometry(0.16 * k, 0.42 * k, 5 * k, 7), 0x3a2f28, x, y + 2.3 * k, z, 0, 0, 0.06); for (let b = 0; b < 7; b++) { const a = b * 2.4 + i, l = (2.6 - b * 0.22) * k, h = (2.6 + b * 0.42) * k, el = 0.7; S.put(new THREE.CylinderGeometry(0.03 * k, 0.11 * k, l, 5).translate(0, l / 2, 0), 0x3a2f28, x, y + h, z, a, 0, el); } sudBox(x, z, 0.7, 0.7, 0); });
    S.car(-1480, -1233.5, 1.9, 3); void H; });
  /* pointe du phare, au bout de la F10 : parking, phare et table de pique-nique face à la mer */
  rteSite(-990, 789, S => { S.ground(19, 0x55575c, 0.1, 0.04, 1, 0.82); const y = S.gh(-1003, 789); const L = (a, b) => new THREE.CylinderGeometry(a, b, 1, 28);
    S.put(new THREE.CylinderGeometry(4.6, 5, 1.6, 28), 0xc9c2b4, -1003, y + 0.4, 789); for (let k = 0; k < 6; k++) { const r0 = 3.1 - k * 0.24, r1 = r0 - 0.24, g = new THREE.CylinderGeometry(r1, r0, 3.1, 28); S.put(g, k % 2 ? 0xc8322f : 0xf6f3ec, -1003, y + 1.2 + 3.1 * (k + 0.5), 789); }
    S.put(new THREE.CylinderGeometry(2.6, 2.1, 0.45, 28), 0x3b3f46, -1003, y + 20, 789); for (let k = 0; k < 16; k++) { const a = k / 16 * 6.2832; S.box(0.06, 1, 0.06, 0x3b3f46, -1003 + Math.cos(a) * 2.45, y + 20.7, 789 + Math.sin(a) * 2.45); } S.put(new THREE.TorusGeometry(2.45, 0.05, 6, 32).rotateX(Math.PI / 2), 0x3b3f46, -1003, y + 21.2, 789);
    S.put(new THREE.CylinderGeometry(1.25, 1.25, 2.3, 12), 0xffe9a8, -1003, y + 21.4, 789); for (let k = 0; k < 8; k++) { const a = k / 8 * 6.2832; S.box(0.09, 2.3, 0.09, 0x3b3f46, -1003 + Math.cos(a) * 1.3, y + 21.4, 789 + Math.sin(a) * 1.3); } S.put(new THREE.ConeGeometry(1.75, 1.5, 20), 0xc8322f, -1003, y + 23.3, 789); S.put(new THREE.SphereGeometry(0.2, 8, 6), 0x3b3f46, -1003, y + 24.1, 789);
    S.box(0.12, 2.1, 1.15, 0x3a4a63, -999.95, y + 2.2, 789); [[-999.4, 0.55, 1.1], [-998.6, 0.2, 0.7]].forEach(([x, h]) => S.box(0.9, h * 2, 1.7, 0xb8b1a3, x, y + h, 789)); [6, 11, 15.5].forEach((h, i) => S.box(0.12, 0.9, 0.5, 0x3a4a63, -1003 + (3.1 - h * 0.077) + 0.02, y + h, 789)); sudBox(-1003, 789, 8, 8, 0.4);
    for (const [z0, sd] of [[777.5, 1], [800.5, -1]]) for (let k = 0; k <= 5; k++) { const x = -996 + k * 3; S.box(0.12, 0.03, 4.8, 0xf2efe6, x, S.gh(x, z0) + 0.125, z0); if (k < 5) S.box(1.8, 0.14, 0.2, 0xbdb7aa, x + 1.5, S.gh(x + 1.5, z0) + 0.16, z0 - sd * 2.1); } [[-994.5, 777.5, 0, 4], [-988.5, 777.5, 0, 5], [-985.5, 777.5, 0, 9], [-991.5, 800.5, Math.PI, 6], [-985.5, 800.5, Math.PI, 7]].forEach(q => S.car(...q));
    S.rail(Array.from({ length: 9 }, (_, i) => { const a = 2.2 + i / 8 * 1.95; return [-990 + Math.cos(a) * 21.5, 789 + Math.sin(a) * 18.5]; }), 0xe8e2d4); [[-1004, 799, 2.4], [-1005, 779, 0.8]].forEach(([x, z, a]) => S.bench(x, z, a + Math.PI));
    const lt = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexture(), color: 0xffe2a0, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false })); lt.position.set(-1003, y + 21.4, 789); lt.scale.set(17, 17, 1); lt.visible = false; scene.add(lt); RTE.lite = lt; void L; }); }
function deckRoundabouts() {''')

# 5 · la maison hantée reste où elle est, au bout de sa route
rep('let hp = null; for (let t = 0; t < 300 && !hp; t++) { const a = t * 0.61, d = 40 + t * 2.2, x = -1420', 'let hp = RTE.on ? [-1506, -1244] : null; for (let t = 0; t < 300 && !hp; t++) { const a = t * 0.61, d = 40 + t * 2.2, x = -1420')

# 6 · ni arbre ni herbe sur les arrivées
rep('/* V310.301 : Impasse des Lilas */ [-175, 985, 150]', '/* V310.301 : Impasse des Lilas */ ...(RTE.on ? RTE.pads.map(q => [q[0], q[1], q[2] + 2]) : []), [-175, 985, 150]')
rep('function lilasHide(x, z) { return ', 'function lilasHide(x, z) { if (RTE.pad(x, z)) return true; if (RTE.on) return x > 748 && x < 842 && z < -44 && z > -200; return ')

# 6 bis · les rizières s'écartent de la route du phare et de son parking (avant : la F10 finissait dans les rizières)
rep('V.some(q => Math.hypot(q.x - x, q.z - z) < 15)) continue;\n      const g = new THREE.BoxGeometry(10.2', 'V.some(q => Math.hypot(q.x - x, q.z - z) < 15) || RTE.rizOff(x, z)) continue;\n      const g = new THREE.BoxGeometry(10.2')

# 7 · la rue des Lilas : les 6 maisons du rond-point s'alignent le long de la rue
rep('for (let k = 0; k < 6; k++) { const a = (135 + k * 54) * Math.PI / 180; lots.push(', 'if (RTE.on) [-136, -160, -184].forEach(z => [-1, 1].forEach(sd => lots.push({ x: X0 + sd * 12.5, z, ry: -sd * Math.PI / 2, bulb: false, k: lots.length }))); else for (let k = 0; k < 6; k++) { const a = (135 + k * 54) * Math.PI / 180; lots.push(')
rep('drape((u, v) => [X0 + sd * (3.6 + 1.8 * u), -46 - v * 95.5], 1, 24, 0xd6d2c8, 0.2)', 'drape((u, v) => [X0 + sd * (3.6 + 1.8 * u), -46 - v * (RTE.on ? 150 : 95.5)], 1, RTE.on ? 38 : 24, 0xd6d2c8, 0.2)')
rep('  drape((u, v) => { const a = (90 + 14 + v * 332) * Math.PI / 180', '  if (!RTE.on) drape((u, v) => { const a = (90 + 14 + v * 332) * Math.PI / 180')
rep('if (q[1] > -150 && Math.abs(q[0] - X0) < 5.5)', 'if ((RTE.on || q[1] > -150) && Math.abs(q[0] - X0) < 5.5)')

# 8 · les champs des fermes ne recouvrent plus la route
rep('nearPath(cx, cz) > 10 && !isWater(cx, cz); } if (!ok) return;', 'nearPath(cx, cz) > 10 && (!RTE.on || roadDist(cx, cz) > 34) && !isWater(cx, cz); } if (!ok) return;')
rep('if (nearNat(x, z) < 12 || nearPath(x, z) < 5) continue; const h = csH(x, z)', 'if (nearNat(x, z) < 12 || nearPath(x, z) < 5 || (RTE.on && roadDist(x, z) < 4)) continue; const h = csH(x, z)')
open(p, "w", encoding="utf-8").write(s)
print("ok")
