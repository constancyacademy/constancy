#!/usr/bin/env python3
# V310.324 · COND (• Développeur · Réalisme, ligne D11, R91) · les conducteurs de la circulation ne sont plus des cubes : vrai buste, visage, bras pliés, mains sur le volant qui tourne.
# Usage : python3 tools/patch_realisme_conducteurs.py index.html      (seul ou avec les autres lots, rejouable : « déjà posé »)
# Aucun fichier, aucun dessin de plus (une pièce par conducteur, comme avant). Témoin : ?conducteurs=0.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const COND = {" in s:
    print("déjà posé")
    sys.exit(0)

ANCRE = "// ---------- papiers qui s'envolent au passage des voitures\n"
assert s.count(ANCRE) == 1, "ancre introuvable ou en double"
for besoin in ("let DRIVER_M = null;", "function makeDriver() {", "function updateWeather(dt) {", "const skin = pick(SKINS), shirt = pick(SHIRTS), hair = pick(HAIRS);\n  const t = new THREE.BoxGeometry(0.46, 0.6, 0.28);"):
    assert s.count(besoin) == 1, "attendu absent : " + besoin

BLOC = r"""/* ---------- V310.324 · COND (D11, R91 « conducteurs visibles qui bougent les bras » · « aucun personnage en cubes ») · les conducteurs de la circulation : épaules, visage, cheveux ou casquette, bras pliés et mains sur un vrai volant qu'ils tournent, tête qui surveille la route. Témoin : ?conducteurs=0 */
const COND = { on: !/[?&]conducteurs=0/.test(location.search), n: 0, t: { value: 0 } };
// un conducteur = une seule pièce, comme avant · aC : x = part de mouvement des bras (0 à 1), y = part de la tête, z = rythme propre
COND.fait = (peau, haut, poil) => { const n = COND.n++, V = n * 7 % 5, F = n * 5 % 3 === 1, ph = (n * 2.399) % 6.283, parts = [], noir = 0x15151a;
  const add = (g, c, bras, tete) => { g = g.index ? g.toNonIndexed() : g; const k = g.attributes.position.count, cc = new THREE.Color(c), a = new Float32Array(k * 3), m = new Float32Array(k * 3); for (let i = 0; i < k; i++) { a[i * 3] = cc.r; a[i * 3 + 1] = cc.g; a[i * 3 + 2] = cc.b; m[i * 3] = typeof bras === "function" ? bras(g.attributes.position.getX(i), g.attributes.position.getY(i), g.attributes.position.getZ(i)) : bras || 0; m[i * 3 + 1] = tete || 0; m[i * 3 + 2] = ph; } g.setAttribute("color", new THREE.BufferAttribute(a, 3)); g.setAttribute("aC", new THREE.BufferAttribute(m, 3)); g.deleteAttribute("uv"); parts.push(g); };
  const boule = (sx, sy, sz, x, y, z, a, b) => { const g = new THREE.SphereGeometry(1, a || 8, b || 6); g.scale(sx, sy, sz); g.translate(x, y, z); return g; };
  const os = (A, B, r1, r2) => { const p = new THREE.Vector3(...A), q = new THREE.Vector3(...B), d = q.clone().sub(p), L = d.length(), g = new THREE.CylinderGeometry(r2, r1, L, 6, 1, true); g.translate(0, L / 2, 0); g.applyMatrix4(new THREE.Matrix4().makeRotationFromQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()))); g.translate(p.x, p.y, p.z); return g; };
  const l = F ? 0.88 : 1; { const g = new THREE.CylinderGeometry(0.2 * l, 0.165 * l, 0.5, 10, 1, true); g.scale(1, 1, 0.62); g.translate(0, 0.53, -0.04); add(g, haut); } add(boule(0.225 * l, 0.085, 0.13, 0, 0.785, -0.04), haut); add(os([0, 0.82, -0.03], [0, 0.94, 0], 0.052, 0.048), peau);
  add(boule(0.1, 0.128, 0.115, 0, 1.0, 0.01, 10, 7), peau, 0, 1); { const g = new THREE.ConeGeometry(0.018, 0.034, 4); g.rotateX(1.25); g.translate(0, 0.985, 0.13); add(g, peau, 0, 1); }
  /* yeux, ou lunettes de soleil */ [-1, 1].forEach(s => { const g = new THREE.BoxGeometry(V === 2 ? 0.075 : 0.028, V === 2 ? 0.036 : 0.016, 0.012); g.translate(s * 0.04, 1.015, 0.115); add(g, noir, 0, 1); });
  if (V === 3 && !F) { /* casquette */ const g = new THREE.SphereGeometry(0.12, 9, 4, 0, 6.2832, 0, 1.5); g.translate(0, 1.035, 0); add(g, haut, 0, 1); const v = new THREE.CylinderGeometry(0.1, 0.1, 0.012, 9); v.translate(0, 1.045, 0.1); add(v, haut, 0, 1); }
  else { const g = new THREE.SphereGeometry(0.122, 9, 5, 0, 6.2832, 0, 1.62); g.scale(0.94, 1.02, 1); g.rotateX(-0.42); g.translate(0, 1.025, -0.008); add(g, poil, 0, 1); if (F) add(boule(0.108, 0.17, 0.062, 0, 0.93, -0.085), poil, 0, 1); }
  /* bras : l'épaule tient, la main suit le volant */ [-1, 1].forEach(s => { const E = [s * 0.215 * l, 0.775, -0.02], C = [s * 0.27, 0.585, 0.13], M = [s * 0.15, 0.715, 0.345], z = (x, y, q) => clamp((q - 0.05) / 0.28, 0, 1); add(os(E, C, 0.06, 0.047), haut, z); add(os(C, M, 0.043, 0.033), V % 2 ? peau : haut, z); add(boule(0.04, 0.045, 0.04, M[0], M[1], M[2], 6, 4), peau, 1); });
  { const g = new THREE.TorusGeometry(0.165, 0.015, 4, 14); g.rotateX(-0.45); g.translate(0, 0.7, 0.36); add(g, noir, 1); const b = new THREE.BoxGeometry(0.31, 0.03, 0.02); b.rotateX(-0.45); b.translate(0, 0.7, 0.36); add(b, noir, 1); }
  return THREE.BufferGeometryUtils.mergeBufferGeometries(parts); };
COND.mat = () => { const m = new THREE.MeshLambertMaterial({ vertexColors: true }); m.userData.noSnow = true; /* pas de neige sur la tête dans l'habitacle */ m.onBeforeCompile = sh => { sh.uniforms.uCo = COND.t; sh.vertexShader = "attribute vec3 aC;\nuniform float uCo;\n" + sh.vertexShader.replace("#include <begin_vertex>", `#include <begin_vertex>
    { float cv = (sin(uCo * 0.7 + aC.z) * 0.24 + sin(uCo * 1.9 + aC.z * 2.0) * 0.08 + sin(uCo * 0.23 + aC.z) * 0.2) * aC.x, cs = sin(cv), cc = cos(cv); vec2 cp = transformed.xy - vec2(0.0, 0.7); if (aC.x > 0.0) transformed.xy = vec2(0.0, 0.7) + vec2(cp.x * cc - cp.y * cs, cp.x * cs + cp.y * cc);
      if (aC.y > 0.5) { float tv = sin(uCo * 0.41 + aC.z * 1.7); tv = tv * tv * tv * 0.75; float ts = sin(tv), tc = cos(tv); transformed.xz = vec2(transformed.x * tc + transformed.z * ts, transformed.z * tc - transformed.x * ts); } }`); }; m.customProgramCacheKey = () => "conducteur"; return m; };
if (COND.on) { makeDriver = function () { if (!DRIVER_M) DRIVER_M = COND.mat(); /* mêmes tirages que l'ancien conducteur : la ville ne change pas */ const peau = pick(SKINS), haut = pick(SHIRTS), poil = pick(HAIRS); return new THREE.Mesh(COND.fait(peau, haut, poil), DRIVER_M); };
  const uw1 = updateWeather; updateWeather = function (dt) { COND.t.value = (COND.t.value + dt) % 6283.2; uw1(dt); }; }
/* COND:fin */
"""
s = s.replace(ANCRE, BLOC + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("COND posé : vrais conducteurs dans la circulation (témoin ?conducteurs=0)")
