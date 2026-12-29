#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · Chauffe et fluidité : ne renvoyer que ce qui change (Thomas, 27.12 à 17h53 : « mon ordi chauffe à mort », « ça lag à mort »).
Mesuré en ville : 14 400 réglages de matière envoyés par image pour 550 dessins, dont plus de la moitié identiques (lumières, neige, étalonnage des couleurs, renvoyés à chaque changement de matière alors qu'ils valent pour toute l'image), et 49 ordres de son par image, dont 34 identiques.
1. Réglages communs : Envoyés une fois par programme et par rendu, plus à chaque matière. Même image au point près. Témoin ?renvoi=0
2. Son : Un ordre identique au précédent (même volume, même durée) ne part plus. La courbe entendue est la même. Témoin ?son1=0
Usage : python3 tools/patch_v310_325_renvoi.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "function rnvPose(" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("/* lots de géométries fusionnées : peu d'appels de dessin = fluide sur téléphone */\nconst batches = new Map();", """/* V310.325 · RÉGLAGES COMMUNS : lumières, neige et étalonnage valent pour toute l'image, three.js les renvoyait à chaque changement de matière (plus de la moitié des 14 400 réglages par image) · ici, une fois par programme et par rendu · une matière dont un réglage commun est remplacé par un autre objet est relue · ?renvoi=0 */
const RNV = { on: !/[?&]renvoi=0\\b/.test(location.search), v: 1, n: 0, ids: /^(uGfx[A-Z]|uSnow[A-Z]?|ambientLightColor|lightProbe|hemisphereLights|directionalLights|directionalLightShadows|directionalShadowMatrix|pointLights|pointLightShadows|pointShadowMatrix|spotLights|spotLightShadows|spotShadowMatrix|rectAreaLights)$/ };
function rnvMat(mp) { const L = mp.uniformsList, U = mp.uniforms, pr = mp.currentProgram; mp.__rl = mp.__ro = L; if (!pr || !U) return; const own = [], sh = [], ob = [];
  for (const u of L) { const o = U[u.id]; if (RNV.ids.test(u.id) && o && o.value !== null && o.value !== undefined && !o.value.isTexture) { sh.push(u); ob.push(u.id.charCodeAt(0) === 117 /* u… : l'objet partagé, sinon le tableau de lumières du rendu */ ? o : o.value); } else own.push(u); }
  if (sh.length < 3) return; const K = pr.__rk || (pr.__rk = []); let k = K.find(q => q.length === ob.length && q.every((x, i) => x === ob[i])); if (!k) K.push(k = ob);
  sh.forEach((u, i) => { if (u.id.charCodeAt(0) !== 117) return; let v = U[u.id]; const d = Object.getOwnPropertyDescriptor(U, u.id); if (d && d.set) return; Object.defineProperty(U, u.id, { configurable: true, enumerable: true, get: () => v, set(x) { if (x !== v) { v = x; mp.uniformsList = mp.__ro; mp.__rl = null; } } }); });
  const val = k.map((x, i) => sh[i].id.charCodeAt(0) === 117 ? x : { value: x }), n = sh.length;
  own.push({ id: "__rnv", setValue: (gl, w, tx) => { if (pr.__rv === RNV.v && pr.__rq === k && !RNV.tout) return; pr.__rv = RNV.v; pr.__rq = k; for (let i = 0; i < n; i++) sh[i].setValue(gl, val[i].value, tx); } });
  if (!U.__rnv) Object.defineProperty(U, "__rnv", { value: { value: 0 }, enumerable: false }); mp.uniformsList = mp.__rl = own; RNV.n++; }
function rnvPose(r) { if (!RNV.on || !r) return; const R0 = r.render, B0 = r.renderBufferDirect, PR = r.properties; r.render = function (a, b) { RNV.v++; try { return R0.call(this, a, b); } finally { RNV.v++; } }; /* un rendu dans un rendu (miroir, eau) : tout est renvoyé après lui */
  r.renderBufferDirect = function (c, fg, g, m, o, gr) { const mp = m.isShaderMaterial ? undefined : PR.get(m); if (mp !== undefined && mp.uniformsList !== undefined && mp.__rl !== mp.uniformsList) try { rnvMat(mp); } catch (e) { RNV.err = String(e); } B0.call(this, c, fg, g, m, o, gr); }; }
rnvPose(renderer);
/* V310.325 · SON : la même consigne de volume ou de hauteur, redonnée à chaque image, ne change rien à la courbe entendue · elle ne part plus · toute autre commande sur ce réglage remet le compteur à zéro · ?son1=0 */
if (!/[?&]son1=0\\b/.test(location.search) && typeof AudioParam !== "undefined") try { const AP = AudioParam.prototype, s0 = AP.setTargetAtTime, vd = Object.getOwnPropertyDescriptor(AP, "value");
  AP.setTargetAtTime = function (v, t, c) { const q = this.__cs; if (q !== undefined) { if (q[1] === c && q[2] <= t && (q[0] === v || (v !== 0 && Math.abs(v - q[0]) < Math.abs(v) * 0.001))) return this; q[0] = v; q[1] = c; q[2] = t; } else this.__cs = [v, c, t]; return s0.call(this, v, t, c); };
  for (const k of ["setValueAtTime", "linearRampToValueAtTime", "exponentialRampToValueAtTime", "setValueCurveAtTime", "cancelScheduledValues", "cancelAndHoldAtTime"]) { const f0 = AP[k]; if (f0) AP[k] = function () { if (this.__cs !== undefined) this.__cs = undefined; return f0.apply(this, arguments); }; }
  if (vd && vd.set && vd.configurable) Object.defineProperty(AP, "value", { configurable: true, enumerable: vd.enumerable, get: vd.get, set(x) { if (this.__cs !== undefined) this.__cs = undefined; vd.set.call(this, x); } }); } catch (e) { console.warn("son", e); }

/* lots de géométries fusionnées : peu d'appels de dessin = fluide sur téléphone */
const batches = new Map();""")
open(f, "w", encoding="utf-8").write(s); print("posé")
