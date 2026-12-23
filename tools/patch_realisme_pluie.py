#!/usr/bin/env python3
# V310.324 · PLU (• Développeur · Réalisme, ligne LV4) · après la neige (dès le 7.1), il pleut une nuit sur trois : brume d'eau derrière les roues, pluie sur le toit. Les reflets au sol (LG4) sont au • Graphiste.
# Usage : python3 tools/patch_realisme_pluie.py index.html      (seul ou avec les autres lots, rejouable : « déjà posé »)
# Aucun fichier de plus, aucun dessin de plus (particules déjà dessinées). Témoin : ?pluie=0. Essai : ?noel=0&pluie=1.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const PLU = {" in s:
    print("déjà posé")
    sys.exit(0)

ANCRE = "// ---------- papiers qui s'envolent au passage des voitures\n"
assert s.count(ANCRE) == 1, "ancre introuvable ou en double"
for besoin in ("function wxTarget() {", "function updateWeather(dt) {", "function updateSound() {", "function notify(kind, html, secs = 7) {", "Le soleil revient. Les routes sèchent."):
    assert s.count(besoin) == 1, "attendu absent : " + besoin

BLOC = r"""/* ---------- V310.324 · PLU (LV4) · après la neige, il pleut une nuit sur trois : brume d'eau soulevée par les roues, pluie qui tambourine sur le toit. Témoin : ?pluie=0 · essai : ?pluie=1 (toutes les nuits) */
const PLU = { on: !/[?&]pluie=0/.test(location.search), test: /[?&]pluie=1/.test(location.search), m: new Uint8Array(FX.n), em: 0, et: 0, fx: 0, w: 0, v: [] };
// la nuit n va de 20h30 à 5h30 · heures de jeu depuis le début de la partie, comme wxTarget
PLU.nuit = () => { const gh = (P.nightStart ? (P.day === 1 ? 21 : 32 + (P.day - 2) * 24) : 8 + (P.day - 1) * 24) + P.dayT / (DAY_SECONDS / 24), n = Math.floor((gh - 20.5) / 24), h = gh - 20.5 - n * 24; return h < 9 ? { n, h } : null; };
// force de la pluie cette nuit (0 = nuit sèche) : elle commence entre 20h30 et 22h30 et dure 4 à 6 heures de jeu
PLU.force = q => { const r = mulberry(q.n * 6101 + 31); if (!PLU.test && r() >= 1 / 3) return 0; const d = r() * 2, l = 4 + r() * 2, f = 0.55 + r() * 0.35; return q.h >= d && q.h < d + l ? f : 0; };
PLU.auto = () => { const k = G.ride && G.ride.kind, R = RIDES[k]; return !G.onFoot && !!carMesh && !!k && k !== "none" && !(R && (R.plane || R.boat || R.gyro || !R.car)); };
PLU.route = (x, z) => !onSand(x, z) || onHighway(x, z);
PLU.sol = () => WX.wet > 0.3 && G.started && !G.inside && !!FX.mat && !(SNOW.k > 0.5);
// l'eau que les roues arrachent à la route : fine, basse, blanche dans les phares le jour, teintée de rouge derrière les feux la nuit
PLU.jet = (x, y, z, h, sp, bk, lt, rouge) => { const fx = Math.sin(h), fz = Math.cos(h), sd = Math.random() < 0.5 ? -1 : 1, j = 0.8 + Math.random() * 0.2, n = typeof nightK === "number" ? clamp(nightK, 0, 1) : 0, u = FX.mat.uniforms.col.value;
  u.setRGB((0.88 - (rouge ? 0.02 : 0.3) * n) * j, (0.92 - (rouge ? 0.48 : 0.3) * n) * j, (0.96 - (rouge ? 0.36 : 0.14) * n) * j); PLU.fx = 1;
  emitDust(x - fx * bk + fz * sd * lt, y + 0.1 + Math.random() * 0.12, z - fz * bk - fx * sd * lt, fx * sp * 0.5 + fz * sd * (0.3 + sp * 0.04), fz * sp * 0.5 - fx * sd * (0.3 + sp * 0.04), 0.3 + Math.random() * 0.25 + Math.min(0.25, sp * 0.005)); PLU.fx = 0;
  const i = FX.i; PLU.m[i] = 1; FX.v[i * 3 + 1] = 0.8 + Math.random() * (0.6 + sp * 0.04); if (FX.g) FX.g[i] = 2.2; FX.life[i] = 0.3 + Math.random() * 0.25; };
PLU.roues = dt => { for (let i = 0; i < FX.n; i++) if (PLU.m[i]) { if (FX.life[i] <= 0) PLU.m[i] = 0; else { FX.sz[i] += dt * 1.3; FX.a[i] *= 0.85; } }
  if (!PLU.sol()) return; const c = G.car, k = clamp((WX.wet - 0.3) / 0.4, 0, 1);
  if ((PLU.auto() || !G.onFoot && G.ride && /^(moto|scooter)$/.test(G.ride.kind)) && !(c.alt > 1) && PLU.route(c.x, c.z)) { const sp = Math.abs(c.v), mo = !PLU.auto(), y = c.jy != null ? c.jy : GH(c.x, c.z);
    if (sp > 7) { PLU.em += dt * k * Math.min(95, sp * 3.2); for (let q = 0; PLU.em >= 1 && q < 6; q++) { PLU.em--; PLU.jet(c.x, y, c.z, c.h, c.v, mo ? 0.9 : 1.9, mo ? 0.1 : 0.75, PLU.r = !PLU.r); } if (PLU.em > 1) PLU.em = 0; } }
  // la circulation proche aussi, trois voitures au plus, à tour de rôle
  if ((PLU.tv = (PLU.tv || 0) - dt) <= 0) { PLU.tv = 0.4; const cp = camera.position; PLU.v = traffic.filter(a => a.mesh && a.mesh.visible && Math.abs(a.speed || 0) > 6 && Math.abs(a.mesh.position.x - cp.x) < 45 && Math.abs(a.mesh.position.z - cp.z) < 45).slice(0, 3); }
  PLU.et += dt * k * 28 * PLU.v.length; for (let q = 0; PLU.et >= 1 && q < 6; q++) { PLU.et--; const a = PLU.v[PLU.w = (PLU.w + 1) % PLU.v.length], p = a.mesh.position; PLU.jet(p.x, p.y, p.z, a.mesh.rotation.y, a.speed, 1.9, 0.75, PLU.r = !PLU.r); } if (PLU.et > 1) PLU.et = 0; };
// la pluie sur la tôle : 4 secondes de petits coups sourds, jouées seulement dans un véhicule fermé
PLU.toit = () => { const c = SND.ctx; if (!c || SND.buf.toit) return; const R = c.sampleRate, n = Math.floor(R * 4), b = c.createBuffer(1, n, R), d = b.getChannelData(0);
  for (let q = 0; q < 620; q++) { const a = Math.floor(Math.random() * n), g = 0.05 + Math.pow(Math.random(), 3) * 0.4, w = 6.283 * (170 + Math.random() * 520) / R, l = Math.floor(R * (0.012 + Math.random() * 0.03)), ph = Math.random() * 6.28; for (let i = 0; i < l; i++) { const e = 1 - i / l; d[(a + i) % n] += (Math.sin(ph + w * i) + (Math.random() - 0.5) * 0.5) * g * e * e * e; } }
  SND.buf.toit = b; startLoop("toit"); };
if (PLU.on) {
  const wt0 = wxTarget; wxTarget = function () { if (window.__wx != null || G.wxForce != null) return wt0(); if (!P || !G.started || !G.playT0 || snowOn()) return 0;
    const q = PLU.nuit(); if (!q) return wt0(); /* le jour, la règle d'avant · la nuit, une sur trois · jamais dans les 15 premières minutes du jour 1, ni dans les 3 premières d'une partie */ return performance.now() - G.playT0 < (P.day > 1 ? 3 : 15) * 60000 && !PLU.test ? 0 : PLU.force(q); };
  const uw0 = updateWeather, no0 = notify; updateWeather = function (dt) { PLU.fin = nightK > 0.5 && WX.target === 0; uw0(dt); PLU.fin = false; };
  /* « Le soleil revient » ne se dit pas en pleine nuit */ notify = function (kind, html, secs) { if (PLU.fin && /^Le soleil revient/.test(html)) return; return no0.apply(this, arguments); };
  const ux0 = updateFx; updateFx = function (dt) { PLU.sec = PLU.sol(); ux0(dt); PLU.sec = false; if (FX.pts) try { PLU.roues(dt); } catch (e) {} };
  /* route mouillée : plus de voile de poussière derrière la voiture */ const ed1 = emitDust; emitDust = function (x, y, z, vx, vz, size) { if (PLU.sec && !PLU.fx && FX.mat.uniforms.col.value.getHex() === 0x9a968e) return; if (!PLU.fx) PLU.m[(FX.i + 1) % FX.n] = 0; return ed1(x, y, z, vx, vz, size); };
  const us1 = updateSound; updateSound = function () { us1(); const c = SND.ctx; if (!c) return; const v = G.mode === "play" && SND.on && WX.rain > 0.05 && !G.inside && PLU.auto() && !/^(golfette|tracteur|tank)$/.test(G.ride.kind); if (v && !SND.buf.toit) try { PLU.toit(); } catch (e) {}
    loopVol("toit", v ? WX.rain * (G.fpv ? 0.5 : 0.16) : 0, c.currentTime, 0.6); if (v && G.fpv) loopVol("rain", WX.rain * 0.17, c.currentTime, 0.6); /* à l'intérieur, la pluie du dehors s'étouffe */ };
}
/* PLU:fin */
"""
s = s.replace(ANCRE, BLOC + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("PLU posé : pluie une nuit sur trois après la neige (témoin ?pluie=0)")
