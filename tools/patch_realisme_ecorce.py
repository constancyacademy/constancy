#!/usr/bin/env python3
# V310.323 · RECO (• Développeur · Réalisme) · la voiture cogne un arbre : éclats d'écorce, couronne qui lâche ses feuilles ou sa neige, secousse.
# Demande de Thomas (fichier MODIFICATION, choc contre un palmier) : « il est censé avoir des bouts d'écorce, il est censé avoir des dégâts sur la voiture ».
# Les dégâts existent déjà (dmgHit, V310.294). Ici, seulement ce qu'on voit sur l'arbre.
# Usage : python3 tools/patch_realisme_ecorce.py index.html      (rejouable : « déjà posé »)
# Témoin : ?ecorce=0 remet l'ancien comportement (rien ne se passe sur l'arbre).
# 0 dessin de plus : tout sort du groupe de particules FX déjà dessiné (260 points partagés), téléphone compris.
# Ne touche ni aux collisions (collideCar et collideProps sont seulement enveloppées), ni aux sons, ni aux dégâts.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const RECO = {" in s:
    print("déjà posé")
    sys.exit(0)

ANCRE = "const onSand = (x, z) => (Math.abs(x) > HALF || Math.abs(z) > HALF) && !isWater(x, z);"
assert s.count(ANCRE) == 1, "ancre onSand introuvable ou en double"
for besoin in ("function collideCar(c, rad) {", "function updateFx(dt) {", "function emitDust(x, y, z, vx, vz, size) {", "function shakeAdd(k) {"):
    assert s.count(besoin) == 1, "fonction attendue absente : " + besoin
assert "collideProps.wood = true" in s, "drapeau du bois absent de collideProps"

BLOC = r'''/* V310.323 · RECO (• Développeur · Réalisme · Thomas, fichier MODIFICATION : « il est censé avoir des bouts d'écorce ») : la voiture cogne un arbre de la ville (palmier, flamboyant, palmier royal) → éclats d'écorce qui partent du tronc, retombent et rebondissent, la couronne lâche ses feuilles, ses pétales ou ses paquets de neige, secousse courte · tout sort du groupe de particules FX déjà dessiné (0 dessin de plus, téléphone compris) · collisions, sons et dégâts inchangés · témoin ?ecorce=0 */
const RECO = { on: !/[?&]ecorce=0/.test(location.search), t: -9999, n: 0, y: 0, s: null };
function recoHit(c, v0) { const now = performance.now(); if (now - RECO.t < 600 || !FX.pts || !FX.g) return; const sg = Math.sign(v0) || 1, fx = Math.sin(c.h) * sg, fz = Math.cos(c.h) * sg; let T = null, K = 0, bd = 3.4;
  [PALM_SPOTS, VEG.flam.spots, VEG.royal.spots].forEach((A, a) => { for (const q of A) { const dx = q[0] - c.x, dz = q[1] - c.z; if (Math.abs(dx) > bd || Math.abs(dz) > bd) continue; const d = Math.hypot(dx, dz); if (d < bd && dx * fx + dz * fz > 0) { bd = d; T = q; K = a; } } });
  if (!T) return; RECO.t = now; RECO.n++;
  const k = clamp(Math.abs(v0) / 24, 0.2, 1), dx = c.x - T[0], dz = c.z - T[1], d = Math.hypot(dx, dz) || 1, nx = dx / d, nz = dz / d, gy = GH(T[0], T[1]), u = FX.mat.uniforms.col.value, c0 = u.getHex(), S = RECO.s || (RECO.s = new Float32Array(FX.n)), a0 = Math.atan2(nx, nz), px = T[0] + nx * 0.42, pz = T[1] + nz * 0.42; RECO.y = gy;
  const sn = SNOW.k > 0.5 && !G.inside; for (let q = 0; q < 3; q++) { u.setHex(sn && q ? 0xf4f8ff : 0xcbb089); emitDust(px + (Math.random() - 0.5) * 0.5, gy + 0.5 + q * 0.3, pz + (Math.random() - 0.5) * 0.5, nx * 1.6, nz * 1.6, 0.45 + 0.3 * k); } /* bouffée de sciure, et de neige quand le tronc en porte */
  for (let q = 0, n = Math.round(16 + 18 * k); q < n; q++) { const a = a0 + (Math.random() - 0.5) * 2.6, sp = 1.2 + Math.random() * 4.2 * k, m = q % 5; u.setHex(m < 2 ? 0xe6c591 : m < 4 ? 0x9a7a55 : 0x5a4030); emitDust(px, gy + 0.45 + Math.random() * 0.7, pz, Math.sin(a) * sp, Math.cos(a) * sp, 0.2); const i = FX.i; FX.v[i * 3 + 1] = 2 + Math.random() * 4.6 * k; FX.g[i] = 8.5; FX.life[i] = 1.35; S[i] = 0.18 + Math.random() * 0.18; } /* écorce : 20 à 34 éclats, bois clair, écorce, écorce sombre */
  const H = T[3] || 9; for (let q = 0, n = Math.round(10 + 14 * k); q < n; q++) { const a = Math.random() * 6.283, r = 0.3 + Math.random() * (K === 1 ? 2.6 : 1.6); u.setHex(sn ? (q % 3 ? 0xffffff : 0xdfeaff) : K === 1 ? (q % 2 ? 0xff5a36 : 0xe2412d) : (q % 2 ? 0x3c8a45 : 0x6fae4f)); emitDust(T[0] + nx * 0.9 + Math.cos(a) * r, gy + H * (K === 1 ? 0.72 : 0.9) - Math.random() * 1.2, T[1] + nz * 0.9 + Math.sin(a) * r, 0, 0, sn ? 0.7 : 0.22); const i = FX.i; FX.v[i * 3 + 1] = -1.5 - Math.random() * 2.5; FX.g[i] = 4.5; FX.life[i] = 1.9; S[i] = sn ? 0.7 + Math.random() * 0.6 : 0.22 + Math.random() * 0.16; } /* couronne : neige quand la ville est blanche, sinon feuilles (palmiers) ou pétales rouges (flamboyant) */
  u.setHex(c0); shakeAdd(0.2 + 0.45 * k); }
if (RECO.on) { const cc0 = collideCar; collideCar = function (c, rad) { const v0 = c.v || 0; collideProps.wood = false; const hit = cc0(c, rad); if (hit && collideProps.wood && Math.abs(v0) > 4 && c === G.car) { try { recoHit(c, v0); } catch (e) {} } return hit; };
  const uf0 = updateFx; updateFx = function (dt) { uf0(dt); const S = RECO.s; if (!S || !FX.pts || performance.now() - RECO.t > 2600) return; for (let i = 0; i < FX.n; i++) { const g = FX.g[i]; if (FX.life[i] <= 0 || (g !== 8.5 && g !== 4.5)) continue; FX.sz[i] = S[i]; /* un éclat ne gonfle pas comme une poussière */ if (g === 8.5) { FX.a[i] = Math.min(1, FX.life[i] * 2.5); if (FX.pos[i * 3 + 1] < RECO.y + 0.06 && FX.v[i * 3 + 1] < 0) { FX.pos[i * 3 + 1] = RECO.y + 0.06; FX.v[i * 3 + 1] *= -0.32; FX.v[i * 3] *= 0.55; FX.v[i * 3 + 2] *= 0.55; } } else FX.a[i] = Math.min(0.95, FX.life[i] * 1.6); } }; }
'''
s = s.replace(ANCRE, BLOC + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("RECO posé : éclats d'écorce et couronne qui lâche (témoin ?ecorce=0)")
