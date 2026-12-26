#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · Moins de calcul par image, même image (chauffe et fluidité au téléphone).
Demande de Thomas, 26.12.2026 à 22h57 : « la priorité […] c'est la fluidité, qui, malheureusement, n'est pas là, en tout cas sur téléphone […] Le mien, qui est un 17 Pro Max, il chauffe aussi pas mal ».
Rien de visible ne change : seuls des calculs répétés pour rien sont évités.
  1. Positions (?pos1=0) : 86 à 88 % des objets de la ville ne bougent pas, leur position était pourtant recalculée à chaque image.
  2. Squelettes (?os1=0) : le tri des objets à dessiner ne descend plus dans les os, qui ne se dessinent pas.
  3. Carte graphique (?gl1=0) : les objets en série ne redonnent plus à chaque dessin des réglages déjà connus.
  4. Fiches de three.js (?fiche1=0) : lues directement sur l'objet, sans passer par une table.
  ?calcul=0 coupe les quatre.
Usage : python3 tools/patch_v310_325_calcul.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const CAL1" in s:
    print("déjà posé"); sys.exit(0)
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)
# 1 et 2 : juste après la règle des objets cachés (V310.48), qui reste telle quelle quand les témoins sont coupés
r('if (this.__mwStale) { this.__mwStale = false; force = true; } return umw0.call(this, force); }; } catch (e) {}\n',
  'if (this.__mwStale) { this.__mwStale = false; force = true; } return umw0.call(this, force); }; } catch (e) {}\n' + r'''/* V310.325 (Thomas, 26.12.2026 22h57 : fluidité et chauffe au téléphone) · POSITIONS : pendant le calcul de la scène, un objet dont la position, l'orientation, la taille et le parent n'ont pas changé garde sa matrice (mesuré : 7 200 objets sur 8 400) · tout calcul demandé en dehors de l'image (mesure d'un objet déplacé un instant, par exemple) le fait reprendre en entier à l'image suivante, comme avant
   SQUELETTES : une chaîne d'os sans rien d'accroché n'est plus parcourue par le tri des dessins (les os ne se dessinent pas, leurs positions sont déjà calculées à ce moment-là) · ?pos1=0, ?os1=0, ?calcul=0 */
const CAL1 = { pos: !/[?&](pos1|calcul)=0(&|$)/.test(location.search), os: !/[?&](os1|calcul)=0(&|$)/.test(location.search), L: [], hid: [], hook: false, fr: 0 };
try { const OP = THREE.Object3D.prototype, um1 = OP.updateMatrixWorld, sc1 = THREE.Scene.prototype.updateMatrixWorld, uw1 = OP.updateWorldMatrix, ad1 = OP.add;
  const osShow = () => { for (const o of CAL1.hid) o.visible = true; CAL1.hid.length = 0; };
  const nu = o => { if (o.isMesh || o.isLine || o.isPoints || o.isSprite || o.isLight || o.isLOD || o.isImmediateRenderObject) return false; for (const c of o.children) if (!nu(c)) return false; return true; };
  const nus = (o, A) => { if (nu(o)) { A.push(o); return; } for (const c of o.children) if (c.isBone && c.children.length) nus(c, A); }; /* les plus hautes chaînes d'os sans rien d'accroché (doigts, jambes, bras) */
  if (CAL1.os) { OP.add = function () { for (let p = this; p; p = p.parent) if (p.__osT !== undefined) p.__osT = -1e9; return ad1.apply(this, arguments); }; }
  THREE.Scene.prototype.updateMatrixWorld = function (force) { if (CAL1.hid.length) osShow(); if (this !== scene) return sc1.call(this, force); CAL1.L.length = 0; CAL1.fr++;
    if (CAL1.os && !CAL1.hook && G.mode === "play") { CAL1.hook = true; const pb = this.onBeforeRender, pa = this.onAfterRender;
      this.onBeforeRender = function () { const out = pb.apply(this, arguments); const L = CAL1.L; for (let i = 0; i < L.length; i++) { const o = L[i]; if (!o.visible) continue; if (o.__osT === undefined || o.__osT < CAL1.fr - 240) { o.__osT = CAL1.fr + (i & 63); nus(o, o.__osN = []); } for (const b of o.__osN) if (b.visible) { b.visible = false; CAL1.hid.push(b); } } return out; };
      this.onAfterRender = function () { osShow(); return pa.apply(this, arguments); }; }
    if (!CAL1.pos) return sc1.call(this, force); UMW_SKIP = true; try { OP.updateMatrixWorld.call(this, force); } finally { UMW_SKIP = false; } }; /* avant : la scène elle-même recalculait sa matrice, et tout ce qu'elle contient suivait */
  OP.updateMatrixWorld = function (force) {
    if (!UMW_SKIP) { this.__mcD = true; return um1.call(this, force); }
    if (this.visible === false && this.parent !== null && this.__mwOnce) { if (force || this.matrixAutoUpdate || this.matrixWorldNeedsUpdate) this.__mwStale = true; return; }
    this.__mwOnce = true; if (this.__mwStale) { this.__mwStale = false; force = true; }
    if (CAL1.os && this.isBone === true && this.parent !== null && this.parent.isBone !== true) CAL1.L.push(this);
    if (!CAL1.pos) { if (this.matrixAutoUpdate) this.updateMatrix(); }
    else { const pa = this.parent; if (this.matrixAutoUpdate) { const p = this.position, q = this.quaternion, k = this.scale, te = this.matrix.elements; let c = this.__mc;
        if (c === undefined || this.__mcP !== pa || te[12] !== p.x || te[13] !== p.y || te[14] !== p.z || c[0] !== q._x || c[1] !== q._y || c[2] !== q._z || c[3] !== q._w || c[4] !== k.x || c[5] !== k.y || c[6] !== k.z || c[7] !== p.x || c[8] !== p.y || c[9] !== p.z) {
          this.updateMatrix(); if (c === undefined) this.__mc = [q._x, q._y, q._z, q._w, k.x, k.y, k.z, p.x, p.y, p.z]; else { c[0] = q._x; c[1] = q._y; c[2] = q._z; c[3] = q._w; c[4] = k.x; c[5] = k.y; c[6] = k.z; c[7] = p.x; c[8] = p.y; c[9] = p.z; } this.__mcP = pa; }
        else if ((this.__mcD || this.matrixWorldNeedsUpdate) && !force) { /* repris en dehors de l'image (mesure, position lue dans le monde) mais au même endroit : lui seul est refait, pas ses enfants */ this.updateMatrix(); if (pa === null) this.matrixWorld.copy(this.matrix); else this.matrixWorld.multiplyMatrices(pa.matrixWorld, this.matrix); this.matrixWorldNeedsUpdate = false; } }
      else this.__mc = undefined; if (this.__mcD) this.__mcD = false; }
    if (this.matrixWorldNeedsUpdate || force) { if (this.parent === null) this.matrixWorld.copy(this.matrix); else this.matrixWorld.multiplyMatrices(this.parent.matrixWorld, this.matrix); this.matrixWorldNeedsUpdate = false; force = true; }
    const ch = this.children; for (let i = 0, n = ch.length; i < n; i++) ch[i].updateMatrixWorld(force); };
  OP.updateWorldMatrix = function (up, down) { this.__mcD = true; return uw1.call(this, up, down); };
} catch (e) { console.warn("calcul", e); }
''')
# 3 et 4 : à la création du moteur de rendu
A = 'try { renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: !TOUCH_DEV() && !TOI.on, powerPreference: "high-performance" });'
r(A, 'const wm0 = fiche1(); try { renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: !TOUCH_DEV() && !TOI.on, powerPreference: "high-performance" }); gl1(renderer.getContext());')
i = s.index('gl1(renderer.getContext());'); j = s.index('catch (e) { renderer = null; }', i)
s = s[:j] + 'catch (e) { renderer = null; } finally { window.WeakMap = wm0; }' + s[j + len('catch (e) { renderer = null; }'):]
K = 'const SKYP = {}; let renderer = null, scene, camera,'
r(K, r'''/* V310.325 · FICHES DE THREE.JS : three.js retrouve les données de chaque objet dessiné dans des tables (WeakMap), des milliers de fois par image · le temps de créer le moteur de rendu, ces tables sont remplacées par une case posée sur l'objet lui-même (invisible aux copies) · ?fiche1=0 */
function fiche1() { const W = window.WeakMap; if (/[?&](fiche1|calcul)=0(&|$)/.test(location.search)) return W; window.WeakMap = class { constructor() { this.k = Symbol("fiche"); } get(o) { return o === null || o === undefined ? undefined : o[this.k]; } has(o) { return o !== null && o !== undefined && o[this.k] !== undefined; } set(o, v) { if (o[this.k] !== undefined) o[this.k] = v; else Object.defineProperty(o, this.k, { value: v, writable: true, configurable: true, enumerable: false }); return this; } delete(o) { if (o === null || o === undefined || o[this.k] === undefined) return false; o[this.k] = undefined; return true; } }; return W; }
/* V310.325 · CARTE GRAPHIQUE : three.js redonne à chaque dessin d'une série (arbres, fenêtres, foule) l'emplacement de ses données, déjà gardé par la carte graphique · les demandes identiques ne partent plus (un millier par image) · ?gl1=0 */
function gl1(gl) { if (/[?&](gl1|calcul)=0(&|$)/.test(location.search) || !gl || !gl.bindVertexArray) return; const AB = gl.ARRAY_BUFFER, vp = gl.vertexAttribPointer, vi = gl.vertexAttribIPointer, bb = gl.bindBuffer, bv = gl.bindVertexArray, bd = gl.bufferData, bs = gl.bufferSubData, db = gl.deleteBuffer; let vao = null, want = null, real = null; const put = () => { if (real !== want) { bb.call(gl, AB, want); real = want; } };
  gl.addEventListener; const c = gl.canvas; if (c && c.addEventListener) c.addEventListener("webglcontextrestored", () => { vao = want = real = null; }, true);
  gl.bindVertexArray = function (v) { vao = v; bv.call(gl, v); };
  gl.bindBuffer = function (t, b) { if (t === AB) want = b; else bb.call(gl, t, b); };
  gl.bufferData = function (t) { if (t === AB) put(); return bd.apply(gl, arguments); };
  gl.bufferSubData = function (t) { if (t === AB) put(); return bs.apply(gl, arguments); };
  gl.deleteBuffer = function (b) { if (b) { if (want === b) want = null; if (real === b) real = null; } db.call(gl, b); };
  gl.vertexAttribPointer = function (i, n, t, z, st, o) { if (vao) { const A = vao.__a || (vao.__a = []), a = A[i]; if (a !== undefined && a !== null) { if (a.b === want && a.n === n && a.t === t && a.z === z && a.s === st && a.o === o) return; a.b = want; a.n = n; a.t = t; a.z = z; a.s = st; a.o = o; } else A[i] = { b: want, n, t, z, s: st, o }; } put(); vp.call(gl, i, n, t, z, st, o); };
  gl.vertexAttribIPointer = function (i) { if (vao && vao.__a) vao.__a[i] = null; put(); vi.apply(gl, arguments); };
  /* lumière d'ambiance : 27 valeurs renvoyées à chaque objet, presque toujours les mêmes */ const u3 = gl.uniform3fv; gl.uniform3fv = function (l, v) { if (l && v && v.length <= 27 && arguments.length === 2) { const n = v.length; let c = l.__c; if (c !== undefined && c.length === n) { let i = 0; while (i < n && c[i] === v[i]) i++; if (i === n) return; } else c = l.__c = new Array(n); for (let i = 0; i < n; i++) c[i] = v[i]; } return u3.apply(gl, arguments); };
  const gp = gl.getParameter; gl.getParameter = function (q) { if (q === gl.ARRAY_BUFFER_BINDING) return want; return gp.call(gl, q); }; }
''' + K)
r("  gl.addEventListener; const c = gl.canvas;", "  const c = gl.canvas;")
open(f, "w", encoding="utf-8").write(s); print("posé")
