#!/usr/bin/env python3
"""V310.324 · Mémoire du téléphone allégée (Thomas, 24.12.2026 : au téléphone, à l'horizontale, dans une voiture de sport,
« la page s'est rechargée toute seule »). Sur téléphone seulement, image et sons inchangés :
1. Couleurs des décors fixes sur 4 octets par sommet au lieu de 12, normales alignées sur 4 octets (l'iPhone n'a plus à les recopier).
2. Enseignes de plus de 512 px jamais encore vues : envoyées à la carte graphique une par une, puis leur dessin d'origine est libéré.
3. Un modèle chargé deux fois partage ses images.
4. Grands modèles (bâtiments, stands, animaux) : même allègement des couleurs, un quart de moins.
5. Musique de l'accueil, ambiance de la salle de sport et stations de radio : décodées seulement quand on les entend.
Témoin : ?mem=0. Usage : python3 tools/patch_v310_324_memoire.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "MEMO" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

rep("function freeOnUpload(g, o, mt) {", '''/* V310.324 · MÉMOIRE DU TÉLÉPHONE */
const MEMO = { on: TOUCH_DEV() && !/[?&]mem=0/.test(location.search), oct: 0, cv: 0, cvT: 0, tx: new Map(), txN: 0 };
/* tableau de 3 octets utiles sur 4, lu par le reste du code comme avant (valeurs de 0 à 1, ou de -1 à 1) */
function memAttr(b, d) { const A = new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(b, 4), 3, 0, true), q = (i, k) => A.data.array[i * 4 + k] / d; A.getX = i => q(i, 0); A.getY = i => q(i, 1); A.getZ = i => q(i, 2);
  A.clone = () => { const n = A.count, f = new Float32Array(n * 3); for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) f[i * 3 + k] = q(i, k); return new THREE.BufferAttribute(f, 3); }; A.memPk = 1;
  let f = null; Object.defineProperty(A, "array", { get() { if (!A.data.array.length) return A.data.array; if (!f) { f = A.clone().array; setTimeout(() => { f = null; }, 1000); } return f; } }); return A; }
/* un tel tableau redevient flottant avant une fusion de formes */
if (MEMO.on && THREE.BufferGeometryUtils) { const M0 = THREE.BufferGeometryUtils.mergeBufferGeometries; THREE.BufferGeometryUtils.mergeBufferGeometries = function (L, u) { if (L && L.some(g => g && Object.values(g.attributes).some(a => a.memPk))) L = L.map(g => { if (!Object.values(g.attributes).some(a => a.memPk)) return g; const q = new THREE.BufferGeometry(); for (const n in g.attributes) q.setAttribute(n, g.attributes[n].memPk ? g.attributes[n].clone() : g.attributes[n]); if (g.index) q.setIndex(g.index); q.morphAttributes = g.morphAttributes; q.morphTargetsRelative = g.morphTargetsRelative; q.userData = g.userData; return q; }); return M0.call(this, L, u); }; }
/* bâtiments, stands, animaux : le modèle gardé en mémoire et sur la carte graphique perd un quart de son poids · voitures inchangées */
function memModel(key) { const M = MODELS[key]; if (!MEMO.on || !M || M.skinned || WHEELED.test(key) || !M.proto) return; M.proto.traverse(o => { if (o.isMesh && !o.isSkinnedMesh && o.geometry && o.geometry.attributes.color && o.geometry.attributes.position.count > 5000) memPack(o.geometry); }); }
function memPack(g) { const at = g.attributes, C = at.color, N = at.normal, ok = a => a && !a.isInterleavedBufferAttribute && !a.isInstancedBufferAttribute && a.itemSize === 3 && a.array && a.array.length === a.count * 3 && a.count > 0;
  if (ok(C) && C.array instanceof Float32Array) { const a = C.array, n = C.count, b = new Uint8Array(n * 4); let i = 0, j = 0; for (; i < n; i++, j += 3) { const x = a[j], y = a[j + 1], z = a[j + 2]; if (!(x >= 0 && x <= 1.001 && y >= 0 && y <= 1.001 && z >= 0 && z <= 1.001)) break; const o = i * 4; b[o] = x * 255 + 0.5; b[o + 1] = y * 255 + 0.5; b[o + 2] = z * 255 + 0.5; } if (i === n) { g.setAttribute("color", memAttr(b, 255)); MEMO.oct += n * 8; } /* une couleur plus forte que 1 (néon) garde ses flottants */ }
  if (ok(N) && !g.userData.dkN && (N.array instanceof Float32Array || N.array instanceof Int8Array && N.normalized)) { const a = N.array, n = N.count, F = a instanceof Float32Array, b = new Int8Array(n * 4); let K = 127; if (F) for (let i = 0; i < a.length; i++) if (a[i] > 1.01 || a[i] < -1.01) { K = 1; break; } /* certaines carrosseries gardent des normales de -127 à 127 en flottants */ for (let i = 0, j = 0; i < n; i++, j += 3) for (let k = 0; k < 3; k++) { const v = F ? a[j + k] * K : a[j + k]; b[i * 4 + k] = v >= 127 ? 127 : v <= -127 ? -127 : (v + (v < 0 ? -0.5 : 0.5)) | 0; } g.setAttribute("normal", memAttr(b, 127)); if (F) MEMO.oct += n * 8; } }
/* une enseigne jamais encore vue : 1 par 120 ms, seulement si son dessin est plus grand que ce que la carte graphique garde */
function memCanvas(t, now) { const im = t.image; if (!MEMO.on || Math.max(im.width, im.height) <= 512) return 0; if (now - MEMO.cvT < 120) { JAN.cq.unshift(t); return 0; } MEMO.cvT = now; try { renderer.initTexture(t); MEMO.cv++; } catch (e) { return 0; } return 1; }
/* même fichier, même matière, même emplacement : une seule image */
function memShare(url, gl) { let i = 0; const R = gl && gl.scene; if (!R || /^(data|blob):/.test(url)) return; R.traverse(o => { for (const m of [].concat(o.material || [])) { i++; for (const k of ["map", "normalMap", "roughnessMap", "metalnessMap", "aoMap", "emissiveMap"]) { const t = m[k]; if (!t || !t.isTexture) continue; const q = url + "|" + i + "|" + k + "|" + t.encoding + "|" + t.flipY, r = MEMO.tx.get(q), v = r && r.deref(); if (v && v !== t) { m[k] = v; MEMO.txN++; } else if (!v) MEMO.tx.set(q, new WeakRef(t)); } } }); }
if (MEMO.on && typeof WeakRef !== "undefined" && THREE.GLTFLoader) { const L0 = THREE.GLTFLoader.prototype.load; THREE.GLTFLoader.prototype.load = function (u, ok, p, ko) { return L0.call(this, u, gl => { try { memShare(String(u), gl); } catch (e) {} if (ok) ok(gl); }, p, ko); }; }
function memTheme(title) { if (!MEMO.on || !SND.buf) return; if (title) { MEMO.th = 0; if (!SND.buf.theme && SNDRAW.theme) decodeSnd("theme"); return; } if (!SND.buf.theme || SND.th || G.mode !== "play") { MEMO.th = 0; return; } const n = performance.now(); if (!MEMO.th) MEMO.th = n; else if (n - MEMO.th > 20000) { MEMO.th = 0; SND.buf.theme = null; if (SND.decoding) SND.decoding.theme = 0; } }
function freeOnUpload(g, o, mt) {''')
rep("FREED.add(g); if (!g.boundingSphere) g.computeBoundingSphere(); if (!g.boundingBox) g.computeBoundingBox();\n  const fr = FREE_E.fr;\n  Object.values(g.attributes).forEach(a => { if (a.isInterleavedBufferAttribute) return; a.onUpload(fr); });",
    "FREED.add(g); if (!g.boundingSphere) g.computeBoundingSphere(); if (!g.boundingBox) g.computeBoundingBox();\n  const fr = FREE_E.fr; if (MEMO.on) try { memPack(g); } catch (e) {}\n  Object.values(g.attributes).forEach(a => { if (a.memPk) { a.data.onUpload(fr); return; } if (a.isInterleavedBufferAttribute) return; a.onUpload(fr); });")
rep("wheelR: wrap.userData.wr ? wrap.userData.wr * k : 0 };", "wheelR: wrap.userData.wr ? wrap.userData.wr * k : 0 }; try { memModel(key); } catch (e) {}")
rep('const pr = renderer.properties.get(t); if (!pr.__webglInit || pr.__version !== t.version) continue; /* jamais envoyée (pas encore vue) : on la garde */',
    'const pr = renderer.properties.get(t); if ((!pr.__webglInit || pr.__version !== t.version) && !memCanvas(t, now)) continue; /* jamais envoyée (pas encore vue) : on la garde · V310.324 : sauf sur téléphone (memCanvas) */')
rep('function unpackNormals(g) { const N = g && g.attributes && g.attributes.normal;', 'function unpackNormals(g) { const N = g && g.attributes && g.attributes.normal; if (N && N.memPk) { g.setAttribute("normal", N.clone()); return; }')
rep('  if (SND.buf && SND.buf.theme) { const want = title && SND.on;', '  memTheme(title && SND.on); if (SND.buf && SND.buf.theme) { const want = title && SND.on;')
rep('  const c = SND.ctx, b = SNDRAW[k]; if (!c || !b || SND.buf[k]', '  if (k === "gymamb" && MEMO.on && !MEMO.gym) return; /* V310.324 : décodée en entrant dans la salle */\n  const c = SND.ctx, b = SNDRAW[k]; if (!c || !b || SND.buf[k]')
rep('  loopVol("gymamb", playing && G.inside', '  if (MEMO.on && !MEMO.gym && G.inside && G.inside !== "home" && G.inside !== "club") { MEMO.gym = 1; decodeSnd("gymamb"); }\n  loopVol("gymamb", playing && G.inside')
rep('radioStop(); const st = RADIO.list[RADIO.i], c = SND.ctx; if (!st || !c) return; const b = RADIO.buf[st.k];', 'radioStop(); const st = RADIO.list[RADIO.i], c = SND.ctx; if (!st || !c) return; if (MEMO.on) for (const q of RADIO.list) if (q && q !== st && RADIO.buf[q.k]) { RADIO.buf[q.k] = null; q.loading = false; } const b = RADIO.buf[st.k];')
open(f, "w", encoding="utf-8").write(s)
print("posé")
