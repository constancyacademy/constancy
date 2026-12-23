# V310.315 · lot « devantures regroupées » (60 i/s, moins de dessins par image, image identique) · base main-315 4668ddc
#   · Mesuré de jour au départ (−6, −413), cap 0 : 184 dessins sur 1 198 venaient des décors fabriqués après l'entrée en jeu (terres, devantures, détails).
#     flushLater coupait chaque lot (un matériau × une case de terrain) en tranches de 120 géométries ou 40 000 sommets pour ne pas saccader,
#     et chaque tranche devenait un maillage : un seul lot de la ville donnait 97 maillages, donc 97 dessins.
#   · Maintenant : les tranches sont fusionnées comme avant (même coût par image), mais elles ne partent plus une à une dans la scène.
#     Les tranches voisines d'un même lot sont recopiées bout à bout, par petites étapes, dans un seul maillage (120 000 sommets au plus, pour que l'envoi à la carte graphique reste court).
#     Mêmes triangles, dans le même ordre, même matériau : l'image ne change pas, seuls les dessins baissent.
#   · Ordre de dessin gardé : le maillage d'un groupe est réservé dès sa première tranche (il prend sa place dans l'ordre de création, comme l'ancienne tranche),
#     et un groupe s'arrête dès qu'un autre décor du même matériau (ou transparent, pour un lot transparent) est créé entre deux de ses tranches.
#   · Téléphone (TOUCH_DEV) : chemin d'avant, inchangé. ?fl=0 : chemin d'avant partout (témoin). ?flv=N : plafond de sommets (essais).
#   · ?flab=1 (essai seulement) : garde aussi les anciennes tranches, hors de la scène, pour comparer les deux versions dans la même page.
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

OLD = ('async function flushLater() { const all = [...batches.entries()]; batches.clear(); for (const [k, B] of all) { const L = B.list; for (let i = 0; i < L.length;) { let j = i + 1; '
       'if (bwPlay() && !TOUCH_DEV()) { let nv = 0; for (; j < Math.min(L.length, i + 120); j++) { const P = L[j - 1] && L[j - 1].attributes && L[j - 1].attributes.position; nv += P ? P.count : 0; if (nv >= 40000) break; } } else j = i + 120; '
       'batches.set(k, { mat: B.mat, list: L.slice(i, j) }); i = j; flushBatches(); await bwSlice(); } } } /* V310.309.7 */')
NEW = r'''/* V310.315 · décors fabriqués après l'entrée en jeu (terres, devantures, détails) : mesuré de jour au départ, 184 dessins sur 1 198 venaient d'eux, parce que chaque tranche de 120 géométries (ou 40 000 sommets) devenait un maillage · un seul lot de la ville (un matériau, une case de terrain) donnait 97 maillages
   · les tranches sont fusionnées comme avant, au même rythme, puis les tranches voisines d'un même lot sont recopiées bout à bout dans un seul maillage (FLG.max sommets au plus, pour que l'envoi à la carte graphique reste court) · mêmes triangles, même ordre, même matériau : l'image ne change pas
   · tr = tranches fusionnées, gr = maillages créés · ?fl=0 : chemin d'avant (témoin) · ?flv=N : plafond de sommets · ?flab=1 (essai) : les anciennes tranches sont gardées hors de la scène (old) à côté des nouveaux maillages (neu) pour comparer dans la même page · téléphone : chemin d'avant
   · ordre de dessin gardé (three.js dessine les maillages d'un même matériau, et tous les transparents posés au même point, dans leur ordre de création) : le maillage d'un groupe est réservé dès sa première tranche, et le groupe s'arrête dès qu'un autre décor du même matériau, ou transparent pour un lot transparent, est créé entre deux de ses tranches (fx) · fb = lots arrivés pendant une pause */
const FLG = { on: !/[?&]fl=0/.test(location.search), ab: /[?&]flab=1/.test(location.search), max: +((/[?&]flv=(\d+)/.exec(location.search) || [])[1] || 120000), tr: 0, gr: 0, fb: 0, fx: 0, g0: null, old: [], neu: [] };
/* attributs d'une tranche, sans les coordonnées de texture (réglées par groupe, comme unifyGeos) · null : tranche à laisser seule */
function flSig(g) { try { if (!g || !g.attributes || !g.attributes.position || (g.morphAttributes && Object.keys(g.morphAttributes).length)) return null; const A = g.attributes; let sg = g.index ? "i" : "n"; for (const k of Object.keys(A).sort()) { const a = A[k]; if (!a || a.isInterleavedBufferAttribute || !a.array || !a.array.length) return null; if (k === "uv") continue; if (k === "normal") { if (a.itemSize !== 3 || !(a.array instanceof Float32Array || (a.array instanceof Int8Array && a.normalized))) return null; sg += "|normal"; continue; } sg += "|" + k + ":" + a.array.constructor.name + a.itemSize + (a.normalized ? "n" : ""); } return sg; } catch (e) { return null; } }
function flUv(g) { const u = g.attributes.uv; return u ? u.array.constructor.name + u.itemSize + (u.normalized ? "n" : "") : ""; }
/* une tranche seule : exactement le traitement de flushBatches */
function flOne(mat, g, me) { g.computeBoundingSphere(); packNormals(g); freeOnUpload(g, null, mat); if (me) me.geometry = g; else me = new THREE.Mesh(g, mat); scene.add(me); CHUNKS.push(me); FLG.gr++; return me; }
/* tranches voisines et compatibles d'un même lot → un seul maillage · copie tranche par tranche dans des tampons alloués une fois, dans le budget de bwSlice · normales compactées comme packNormals, sphère comme computeBoundingSphere (centre de la boîte, plus grand écart) */
async function flJoin(mat, S, me, O) { if (S.length === 1) return flOne(mat, S[0], me);
  try { let nv = 0, ni = 0, uvN = 0; const idx = !!S[0].index; for (const g of S) { nv += g.attributes.position.count; if (idx) ni += g.index.count; if (g.attributes.uv) uvN++; }
    const A0 = S[0].attributes, names = Object.keys(A0).filter(k => k !== "uv"), meta = {}, out = {}; for (const k of names) { const a = A0[k]; meta[k] = k === "normal" ? [3, true] : [a.itemSize, a.normalized]; out[k] = k === "normal" ? new Int8Array(nv * 3) : new a.array.constructor(nv * a.itemSize); }
    const uvOn = uvN === S.length || (uvN > 0 && !!(mat && mat.map)), uv0 = uvOn ? S.find(g => g.attributes.uv).attributes.uv : null; /* comme unifyGeos : avec une texture, les tranches sans coordonnées reçoivent des zéros, sinon les coordonnées inutiles partent */ if (uvOn) { meta.uv = [uv0.itemSize, uv0.normalized]; out.uv = new uv0.array.constructor(nv * uv0.itemSize); }
    const I = idx ? new (nv > 65535 ? Uint32Array : Uint16Array)(ni) : null; let x0 = Infinity, y0 = Infinity, z0 = Infinity, x1 = -Infinity, y1 = -Infinity, z1 = -Infinity; for (const g of S) { const b = g.boundingBox; if (b.min.x < x0) x0 = b.min.x; if (b.min.y < y0) y0 = b.min.y; if (b.min.z < z0) z0 = b.min.z; if (b.max.x > x1) x1 = b.max.x; if (b.max.y > y1) y1 = b.max.y; if (b.max.z > z1) z1 = b.max.z; }
    const cx = (x0 + x1) * 0.5, cy = (y0 + y1) * 0.5, cz = (z0 + z1) * 0.5; let r2 = 0, vo = 0, io = 0;
    for (let q = 0; q < S.length; q++) { const g = S[q], A = g.attributes, n = A.position.count;
      for (const k of names) { const a = A[k].array, o = out[k], it = meta[k][0]; if (k === "normal" && a instanceof Float32Array) { for (let i = 0, e = n * 3, d = vo * 3; i < e; i++) { const v = a[i] * 127; o[d + i] = v >= 127 ? 127 : v <= -127 ? -127 : (v + (v < 0 ? -0.5 : 0.5)) | 0; } } else o.set(a.length === n * it ? a : a.subarray(0, n * it), vo * it); }
      if (uvOn && A.uv) out.uv.set(A.uv.array.length === n * meta.uv[0] ? A.uv.array : A.uv.array.subarray(0, n * meta.uv[0]), vo * meta.uv[0]);
      { const P = A.position.array; for (let i = 0, e = n * 3; i < e; i += 3) { const dx = cx - P[i], dy = cy - P[i + 1], dz = cz - P[i + 2], d2 = dx * dx + dy * dy + dz * dz; if (d2 > r2) r2 = d2; } }
      if (idx) { const a = g.index.array, e = g.index.count; for (let i = 0; i < e; i++) I[io + i] = a[i] + vo; io += e; }
      vo += n; await bwSlice(); }
    const G2 = new THREE.BufferGeometry(); for (const k of names) G2.setAttribute(k, new THREE.BufferAttribute(out[k], meta[k][0], !!meta[k][1])); if (uvOn) G2.setAttribute("uv", new THREE.BufferAttribute(out.uv, meta.uv[0], !!meta.uv[1])); if (I) G2.setIndex(new THREE.BufferAttribute(I, 1));
    G2.boundingBox = new THREE.Box3(new THREE.Vector3(x0, y0, z0), new THREE.Vector3(x1, y1, z1)); G2.boundingSphere = new THREE.Sphere(new THREE.Vector3(cx, cy, cz), Math.sqrt(r2));
    if (FLG.ab) { try { const T = G2.clone(); T.boundingSphere = null; T.computeBoundingSphere(); const a = T.boundingSphere, b = G2.boundingSphere; if (a.radius !== b.radius || !a.center.equals(b.center)) FLG.sph = (FLG.sph || 0) + 1; } catch (e) {} }
    freeOnUpload(G2, null, mat); if (me) me.geometry = G2; else me = new THREE.Mesh(G2, mat); scene.add(me); CHUNKS.push(me); FLG.gr++;
    if (FLG.ab) { FLG.neu.push(me); for (let q = 0; q < S.length; q++) { const g = S[q]; g.userData.farw = 1; g.computeBoundingSphere(); packNormals(g); freeOnUpload(g, null, mat); const o = (O && O[q]) || new THREE.Mesh(g, mat); CHUNKS.push(o); FLG.old.push(o); } } /* essai : les anciennes tranches, prêtes mais hors de la scène */
    return me; } catch (e) { console.warn("regroupement", e); if (me && CHUNKS.indexOf(me) >= 0) return me; let last = null; for (const g of S) { try { if (g && !FREED.has(g)) last = flOne(mat, g); } catch (e2) {} } return last; } /* en cas d'échec : chaque tranche part seule, comme avant */ }
async function flushLater() { const all = [...batches.entries()]; batches.clear(); const grp = FLG.on && !TOUCH_DEV(); for (const [k, B] of all) { const L = B.list, mine = new Set(); let cur = [], cv = 0, cs = null, cu = "", cn = 0, rm = null, ro = null; try { for (let i = 0; i < L.length;) { let j = i + 1; if (bwPlay() && !TOUCH_DEV()) { let nv = 0; for (; j < Math.min(L.length, i + 120); j++) { const P = L[j - 1] && L[j - 1].attributes && L[j - 1].attributes.position; nv += P ? P.count : 0; if (nv >= 40000) break; } } else j = i + 120;
      if (!grp) { batches.set(k, { mat: B.mat, list: L.slice(i, j) }); i = j; flushBatches(); await bwSlice(); continue; } /* chemin d'avant (téléphone, ?fl=0) */
      const sl = L.slice(i, j); unifyGeos(sl, B.mat); const mg = THREE.BufferGeometryUtils.mergeBufferGeometries(sl); for (let q = i; q < Math.min(L.length, j); q++) L[q] = null; i = j; FLG.tr++; if (batches.size) { FLG.fb++; flushBatches(); } /* un lot arrivé pendant une pause part tout de suite, comme avant */
      if (mg) { mg.computeBoundingBox(); const sg = flSig(mg), n = mg.attributes.position.count, u = sg === null ? "" : flUv(mg); let S = null, M = null, O = null;
        if (cur.length) { let fx = CHUNKS.length < cn; for (let q = cn; q < CHUNKS.length && !fx; q++) { const c = CHUNKS[q], fm = c && c.material; if (!mine.has(c)) fx = fm === B.mat || !!(B.mat.transparent && fm && fm.transparent); } if (fx) FLG.fx++; /* un autre décor du même matériau (ou transparent) est né depuis la tranche précédente : le groupe s'arrête là, pour garder l'ordre de dessin */
          if (fx || sg === null || sg !== cs || cv + n > FLG.max || (u && cu && u !== cu)) { S = cur; M = rm; O = ro; cur = []; cv = 0; cu = ""; rm = ro = null; } }
        if (sg === null) flOne(B.mat, mg); else { if (!cur.length) { rm = new THREE.Mesh(FLG.g0 || (FLG.g0 = new THREE.BufferGeometry()), B.mat); mine.add(rm); ro = FLG.ab ? [] : null; } /* maillage réservé dès la première tranche : il garde la place de l'ancienne tranche dans l'ordre de création */ if (ro) { const o = new THREE.Mesh(mg, B.mat); mine.add(o); ro.push(o); } cur.push(mg); cs = sg; cv += n; if (u) cu = u; cn = CHUNKS.length; }
        if (S) await flJoin(B.mat, S, M, O); }
      await bwSlice(); }
    if (cur.length) { const S = cur, M = rm, O = ro; cur = []; rm = ro = null; await flJoin(B.mat, S, M, O); } } finally { for (const g of cur) { try { flOne(B.mat, g); } catch (e) {} } } } window.__fl = { tranches: FLG.tr, maillages: FLG.gr }; } /* V310.309.7 · V310.315 */'''
rep(OLD, NEW)
open(p, "w", encoding="utf-8").write(s); print("ok")
