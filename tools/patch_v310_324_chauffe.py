#!/usr/bin/env python3
"""V310.324 · Fluidité en ville : les à-coups de la première traversée d'un quartier
Mesuré au cloud sur le trajet du • Testeur (avenues nord-sud à 40 m/s, 3 avenues) :
· 7 à 10 programmes de dessin compilés en roulant, à la première vue d'une matière. Le moteur attend la fin de la compilation dans l'image.
· Le gardien des envois (JAN) passait jusqu'à 2,5 Mo de géométrie par image, dix images de suite, sans ordre de distance.
Après :
· Chaque matière jamais dessinée est compilée en avance, sans attendre : la compilation est lancée, le jeu continue, le résultat est lu quand la carte graphique a fini.
· En jeu, les envois de géométrie du gardien sont étalés (0,7 Mo par image au plus, pause proportionnelle après une grosse pièce) et partent du plus près au plus loin.
· Une pièce n'est envoyée qu'une fois son programme prêt : plus de compilation cachée dans un envoi.
Rien ne change à l'écran : mêmes programmes, mêmes pièces, seul le moment du travail change. Témoin : ?chauffe=0 · rapport : window.__chauffe()
Usage : python3 tools/patch_v310_324_chauffe.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const CHF = {" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)

# 1. le module
rep("function janScan(cb) { const Q = [], TQ = [], CQ = []; JAN.scans++;",
"""/* V310.324 (fluidité en ville) · PRÉCHAUFFE : les programmes de dessin des matières jamais dessinées sont compilés en avance et sans attendre
   Le moteur (three r128) lit le résultat d'une compilation tout de suite après l'avoir lancée : le jeu se fige le temps qu'elle finisse (à-coup à la première vue d'une matière).
   Ici la compilation est lancée par le chemin normal du moteur (renderer.compile sur un seul objet, mêmes lumières que l'image), et la lecture du résultat est remise à plus tard :
   la première demande du nombre d'uniformes d'un programme tout neuf est interrompue (CHF.stop). Le programme reste rangé dans le moteur, la carte graphique le compile pendant que le jeu tourne.
   Quand elle a fini (KHR_parallel_shader_compile, sinon 1,5 s), le même appel est refait : il ne compile plus rien et termine la matière.
   Mêmes programmes qu'avant (même clé), rien ne change à l'écran · témoin ?chauffe=0 */
const CHF = { on: !/[?&]chauffe=0\\b/.test(location.search), cap: 7e5, pas: 3.5e5, bud: 0.5, wait: 0, kq: [], kn: [], k2: [], att: [], enc: undefined, saut: 0, dem: new WeakSet(), ne: 0, sig: new Set(), ms: new WeakMap(), fsrc: new Map(), fn: 0, cpk0: THREE.Material.prototype.customProgramCacheKey, obc0: THREE.Material.prototype.onBeforeCompile, pend: new Set(), pt: new WeakMap(), lights: null, lt: -1e9, wantL: 0, wt: 0, stop: {}, n: 0, nk: 0, ng: 0, err: 0, ext: undefined, hook: 0, vite: false, v: new THREE.Vector3() };
window.__chauffe = () => ({ on: CHF.on, objets: CHF.n, programmes: CHF.nk, enCours: CHF.pend.size, file: CHF.kq.length, sauts: CHF.saut, signatures: CHF.sig.size, pieces: CHF.ng, attente: JAN.q.length, erreur: CHF.err });
/* signature d'une matière sur un objet : les réglages dont dépend son programme (approchée : trop large, une variante se compile comme avant à sa première vue · trop fine, un appel de plus) · une seule compilation demandée par signature, les milliers de matières jumelles de la ville ne passent pas une à une */
function chfSig(o, m) { let c = CHF.ms.get(m); if (!c || c.v !== m.version) { let fi = 0; { const src = m.customProgramCacheKey !== CHF.cpk0 || m.onBeforeCompile !== CHF.obc0 ? String(m.customProgramCacheKey()) : ""; if (src) { fi = CHF.fsrc.get(src); if (!fi) { fi = ++CHF.fn; CHF.fsrc.set(src, fi); } } } /* la clé propre du jeu (customProgramCacheKey), ou à défaut le texte de la retouche du programme */
    const T = t => t ? (t.encoding || 1) + (t.isCubeTexture ? "c" : "") + (t.mapping || "") : 0;
    c = { v: m.version, s: m.isShaderMaterial || m.isRawShaderMaterial ? "S" + m.uuid : [m.type, fi, m.defines ? JSON.stringify(m.defines) : "", m.precision || "", T(m.map), T(m.matcap), T(m.envMap), T(m.lightMap), T(m.emissiveMap), m.aoMap ? 1 : 0, m.bumpMap ? 1 : 0, m.normalMap ? 1 + (m.normalMapType || 0) : 0, m.displacementMap ? 1 : 0, m.roughnessMap ? 1 : 0, m.metalnessMap ? 1 : 0, m.specularMap ? 1 : 0, m.alphaMap ? 1 : 0, m.gradientMap ? 1 : 0, m.clearcoatMap ? 1 : 0, m.clearcoatRoughnessMap ? 1 : 0, m.clearcoatNormalMap ? 1 : 0, m.transmissionMap ? 1 : 0, m.sheen ? 1 : 0, m.combine || 0, m.vertexColors ? 1 : 0, m.vertexTangents ? 1 : 0, m.fog ? 1 : 0, m.flatShading ? 1 : 0, m.sizeAttenuation ? 1 : 0, m.skinning ? 1 : 0, m.morphTargets ? 1 : 0, m.morphNormals ? 1 : 0, m.premultipliedAlpha ? 1 : 0, m.alphaTest || 0, m.side, m.dithering ? 1 : 0, m.toneMapped ? 1 : 0, m.depthPacking || 0, m.clipping ? 1 : 0, m.clippingPlanes ? m.clippingPlanes.length : 0, m.index0AttributeName || ""].join("|") }; CHF.ms.set(m, c); }
  const g = o.geometry, col = g && g.attributes && g.attributes.color; return c.s + "#" + (o.isInstancedMesh ? (o.instanceColor ? 3 : 2) : 0) + (o.isSkinnedMesh ? "k" + (o.skeleton && o.skeleton.bones ? o.skeleton.bones.length : 0) : "") + (m.vertexColors && col && col.itemSize === 4 ? "a" : "") + (o.isPoints ? "p" : o.isLine ? "l" : o.isSprite ? "s" : ""); }
function chfVu1(o, m) { const sg = chfSig(o, m); if (renderer.properties.get(m).currentProgram) { CHF.sig.add(sg); return 0; } return CHF.sig.has(sg) ? 1 : 2; }
/* 2 = variante jamais vue (passe en premier) · 1 = variante connue mais matière jamais préparée : elle passe ensuite, du plus près au plus loin. La signature ne sert donc qu'à l'ordre, c'est le moteur qui dit si le programme existe */
function chfVu(o) { const m = o.material; if (!m || !o.parent) return; let w = 0; if (Array.isArray(m)) { for (let i = 0; i < m.length; i++) if (m[i]) { const x = chfVu1(o, m[i]); if (x > w) w = x; } } else w = chfVu1(o, m); if (w === 2) CHF.kn.push(o); else if (w === 1) CHF.k2.push(o); }
function chfNote(o) { const m = o.material; if (Array.isArray(m)) { for (let i = 0; i < m.length; i++) if (m[i]) CHF.sig.add(chfSig(o, m[i])); } else if (m) CHF.sig.add(chfSig(o, m)); }
function chfFini(o) { const m = o.material, pr = renderer.properties; if (Array.isArray(m)) { for (let i = 0; i < m.length; i++) if (m[i] && !pr.get(m[i]).currentProgram) return false; return true; } return !m || !!pr.get(m).currentProgram; }
function chfPret(o) { const m = o.material, pr = renderer.properties; let ok = true; if (Array.isArray(m)) { for (let i = 0; i < m.length; i++) if (m[i] && !pr.get(m[i]).currentProgram) ok = false; } else if (m && !pr.get(m).currentProgram) ok = false; if (!ok && !CHF.dem.has(o)) { CHF.dem.add(o); CHF.kq.push(o); } return ok; }
function chfOctets(g) { let b = g.index && g.index.array ? g.index.array.byteLength : 0; for (const k in g.attributes) { const a = g.attributes[k]; b += a.array ? a.array.byteLength : a.data && a.data.array ? a.data.array.byteLength : 0; } return b; }
function chfDist(L, c) { const v = CHF.v; for (const o of L) { const sp = o.geometry && o.geometry.boundingSphere, e = o.matrixWorld.elements; let x = e[12], z = e[14]; if (sp && isFinite(sp.radius)) { v.copy(sp.center).applyMatrix4(o.matrixWorld); x = v.x; z = v.z; } o.__chfD = (x - c.x) * (x - c.x) + (z - c.z) * (z - c.z); } L.sort((a, b) => b.__chfD - a.__chfD); }
function chfTri(Q) { const K = CHF.k2, c = camera ? camera.position : null; /* du plus près au plus loin (les files se vident par la fin) */
  if (c && K.length > 1) chfDist(K, c); for (const o of CHF.kn) K.push(o); CHF.kq = K; CHF.kn = []; CHF.k2 = []; CHF.dem = new WeakSet(); CHF.vite = !!(Q.length || K.length); if (c && Q.length > 1) chfDist(Q, c); }
function chfLot(bud) { const r = renderer, gl = r.getContext(), gp = gl.getProgramParameter, cp = gl.createProgram, oG = Object.prototype.hasOwnProperty.call(gl, "getProgramParameter"), oC = Object.prototype.hasOwnProperty.call(gl, "createProgram"), dbg = r.debug.checkShaderErrors, made = [], K = CHF.kq, t0 = performance.now(), oe = r.outputEncoding;
  if (CHF.enc !== undefined) { const rt = r.getRenderTarget(), en = rt ? rt.texture.encoding : oe; if (en !== CHF.enc) { if (rt) { CHF.saut++; return true; } r.outputEncoding = CHF.enc; } } /* même espace de couleur que l'image du jeu, sinon ce serait un autre programme */
  const trav = scene.traverse, travV = scene.traverseVisible, own = k => Object.prototype.hasOwnProperty.call(scene, k), oT = own("traverse"), oV = own("traverseVisible"); let fini = true;
  try { r.debug.checkShaderErrors = false; gl.createProgram = function () { const p = cp.call(gl); made.push(p); return p; };
    gl.getProgramParameter = function (p, q) { if ((q === 35718 || q === 35721) && (made.indexOf(p) >= 0 || CHF.pend.has(p))) throw CHF.stop; return gp.call(gl, p, q); };
    scene.traverse = cb => { while (K.length) { const o = K.pop(); if (o && o.parent && o.material && !chfFini(o)) { try { cb(o); CHF.n++; chfNote(o); } catch (e) { if (e === CHF.stop) CHF.att.push(o); else if (++CHF.ne > 20) CHF.err = 1; } } if (made.length || performance.now() - t0 > bud) break; } }; /* un objet dont le programme est en cours de compilation est mis de côté (CHF.att) : la file continue, il sera terminé quand la carte graphique aura fini · une seule compilation lancée par image */
    scene.traverseVisible = cb => { for (const l of CHF.lights) cb(l); }; r.compile(scene, camera); }
  catch (e) { if (e === CHF.stop) fini = false; else { CHF.err = 1; try { console.warn("chauffe", e); } catch (e2) {} } }
  finally { if (oG) gl.getProgramParameter = gp; else delete gl.getProgramParameter; if (oC) gl.createProgram = cp; else delete gl.createProgram; r.debug.checkShaderErrors = dbg; r.outputEncoding = oe; if (oT) scene.traverse = trav; else delete scene.traverse; if (oV) scene.traverseVisible = travV; else delete scene.traverseVisible; }
  const now = performance.now(); for (const p of made) { CHF.pend.add(p); CHF.pt.set(p, now); CHF.nk++; } return fini; }
function chfTick(now) { if (!CHF.on || CHF.err || !renderer || !camera || !scene) return; const r = renderer, gl = r.getContext();
  if (!CHF.hook) { CHF.hook = 1; try { CHF.ext = gl.getExtension("KHR_parallel_shader_compile") || null; } catch (e) { CHF.ext = null; }
    const pa = scene.onAfterRender; scene.onAfterRender = function (rd, sc, cam) { if (cam === camera) { try { const rt = rd.getRenderTarget(); CHF.enc = rt ? rt.texture.encoding : rd.outputEncoding; } catch (e) {} } if (CHF.wantL && cam === camera) { CHF.wantL = 0; try { const L = []; scene.traverseVisible(q => { if (q.isLight) L.push(q); }); CHF.lights = L; CHF.lt = performance.now(); } catch (e) {} } return pa.apply(this, arguments); }; } /* les lumières de l'image, lues pendant son rendu : exactement celles que le moteur a comptées */
  let fin = 0; for (const p of CHF.pend) { const t = now - (CHF.pt.get(p) || 0); let ok = t > 8000; if (!ok) try { ok = CHF.ext ? gl.getProgramParameter(p, CHF.ext.COMPLETION_STATUS_KHR) !== false : t > 1500; } catch (e) { ok = true; } if (ok) { CHF.pend.delete(p); fin = 1; } }
  if (fin && CHF.att.length) { for (const o of CHF.att) CHF.kq.push(o); CHF.att.length = 0; } /* un programme est prêt : ceux qui l'attendaient passent en premier */
  if (!CHF.kq.length) return;
  if (!CHF.lights || now - CHF.lt > 1000) { if (!CHF.wantL) { CHF.wantL = 1; CHF.wt = now; return; } if (now - CHF.wt < 2000) return; CHF.wantL = 0; try { const L = []; scene.traverseVisible(q => { if (q.isLight) L.push(q); }); CHF.lights = L; CHF.lt = now; } catch (e) { return; } } /* aucune image dessinée depuis 2 s (menu, onglet caché) : lues ici */
  chfLot(G.mode === "play" ? CHF.bud : 3); }
function janScan(cb) { const Q = [], TQ = [], CQ = []; JAN.scans++; CHF.kn = []; CHF.k2 = [];""")

# 2. le parcours du gardien relève aussi les matières jamais compilées
rep("const vis = (o => { if (o.isMesh && !o.isSkinnedMesh && !o.isInstancedMesh && o.geometry && !sG.has(o.geometry)) { const g = o.geometry; sG.add(g);",
    "const vis = (o => { if (CHF.on) chfVu(o); if (o.isMesh && !o.isSkinnedMesh && !o.isInstancedMesh && o.geometry && !sG.has(o.geometry)) { const g = o.geometry; sG.add(g);")
rep("const fin = () => { JAN.bz = 0; JAN.q = Q; JAN.tq = TQ; JAN.cq = CQ; if (cb) cb(); };",
    "const fin = () => { JAN.bz = 0; if (CHF.on) { try { chfTri(Q); } catch (e) {} } JAN.q = Q; JAN.tq = TQ; JAN.cq = CQ; if (cb) cb(); };")

# 3. en jeu, un nouveau parcours 5 s après un parcours qui a trouvé du travail (15 s avant)
rep("if (now - JAN.scanT > (JAN.scans < 3 ? 4000 : 15000) && !JAN.bz)",
    "if (now - JAN.scanT > (JAN.scans < 3 ? 4000 : CHF.on && CHF.vite && G.mode === \"play\" ? 5000 : 15000) && !JAN.bz)")

# 4. envois de géométrie : étalés en jeu, programme prêt d'abord
rep("""  let bytes = 0; const cap = busy ? 0 : 2.5e6; while (JAN.q.length && bytes < cap) { const o = JAN.q.pop(), g = o.geometry, P = g.attributes.position; if (!P || !P.array || !P.array.length) continue; bytes += P.array.byteLength * 2;
    const m = new THREE.Mesh(g, o.material);""",
"""  let bytes = 0, tard = null; const roule = CHF.on && G.mode === "play" && !!G.started, cap = busy ? 0 : roule && CHF.wait > 0 ? (CHF.wait--, 0) : roule ? CHF.cap : 2.5e6; /* V310.324 : en jeu, 0,7 Mo par image au plus, puis une pause à la mesure de la pièce envoyée */
  while (JAN.q.length && bytes < cap) { const o = JAN.q.pop(), g = o.geometry, P = g.attributes.position; if (!P || !P.array || !P.array.length) continue; if (CHF.on && !CHF.err && !chfPret(o)) { (tard || (tard = [])).push(o); continue; } /* son programme d'abord, sans attendre */ bytes += roule ? chfOctets(g) : P.array.byteLength * 2; CHF.ng++;
    const m = new THREE.Mesh(g, o.material);""")
rep("""scene.add(m); m.updateMatrixWorld(true); JAN.live.push(m); }
  JAN.upGeo += bytes; }""",
"""scene.add(m); m.updateMatrixWorld(true); JAN.live.push(m); }
  if (tard) for (let i = tard.length - 1; i >= 0; i--) JAN.q.push(tard[i]); if (roule && bytes > 0) CHF.wait = Math.min(12, Math.floor(bytes / CHF.pas)); if (!busy) { try { chfTick(now); } catch (e) { CHF.err = 1; } }
  JAN.upGeo += bytes; }""")

open(f, "w", encoding="utf-8").write(s)
print("posé")
