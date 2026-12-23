#!/usr/bin/env python3
"""V310.323 · Réalisateur · un bruit de choc propre à chaque élément cogné (Thomas, 23.12.2026 17h36)
Usage : python3 tools/patch_realisateur_chocs.py index.html · rejouable · témoin ?chocs=0"""
import sys

ANCRE = "/* V310.322 · FWSON : même son des feux d'artifice"
BLOC = r'''/* V310.323 (Thomas, 23.12 17h36 : « Il doit y avoir le bruit des chocs en fonction des éléments cognés ») · CHOCS : arbre (bois et feuillage), poteau (métal qui sonne), mur (masse et gravats), barrière (tôle qui claque et frotte), objet (creux), la voiture garde le choc de RSON · sons calculés par le code, aucun fichier, aucun dessin · G.hitEl peut être posé avant crash(k), sinon l'élément est trouvé d'après ce qui touche la voiture · témoin ?chocs=0 */
const CHOCS = { buf: {}, q: [], t: 0, el: null, force: null, car: false, log: null };
function chocMatter(el, sr, rnd) {
  const T = 6.2832 / sr, n = Math.floor(sr * ({ arbre: 1.25, poteau: 1.5, mur: 1.05, barriere: 1.25, objet: 0.6 }[el] || 1)), d = new Float32Array(n);
  const mode = (s, f, a, dec) => { const i0 = Math.floor(s * sr), w = f * T, k = Math.exp(-dec / sr), c2 = 2 * Math.cos(w) * k, k2 = k * k; let y1 = Math.sin(w) * a, y2 = 0; for (let i = i0; i < n; i++) { const y = c2 * y1 - k2 * y2; d[i] += y1; y2 = y1; y1 = y; } };
  const burst = (s, len, amp, lo, hi, slow) => { const i0 = Math.floor(s * sr), L = Math.floor(len * sr), A = Math.min(1, hi * T), B = Math.min(1, lo * T), at = (slow || 0.0012) * sr; let l = 0, h = 0; for (let i = 0; i < L && i0 + i < n; i++) { const x = rnd() * 2 - 1; l += (x - l) * A; h += (l - h) * B; d[i0 + i] += (l - h) * Math.min(1, i / at) * Math.exp(-5 * i / L) * amp; } };
  const thud = (f0, f1, amp, dec) => { let p = 0; const m = Math.min(n, Math.floor(0.4 * sr)); for (let i = 0; i < m; i++) { const u = i / sr; p += (f1 + (f0 - f1) * Math.exp(-u * 22)) * T; d[i] += Math.sin(p) * Math.exp(-u * dec) * Math.min(1, i / (0.001 * sr)) * amp; } };
  const tole = a => { const e = chocBuild(sr, rnd); for (let i = 0; i < n && i < e.length; i++) d[i] += e[i] * a; }; /* la carrosserie encaisse aussi */
  if (el === "arbre") {
    thud(190, 82, 0.85, 19); burst(0, 0.07, 2.2, 250, 1700);
    for (const [f, a] of [[205, 0.28], [348, 0.22], [560, 0.16], [905, 0.1], [1380, 0.06]]) mode(0, f * (0.95 + rnd() * 0.1), a, 26 + f * 0.022);
    for (let q = 0; q < 6; q++) burst(0.015 + rnd() * 0.16, 0.012 + rnd() * 0.022, 1.5 + rnd() * 1.3, 700, 2600 + rnd() * 1200);
    tole(0.32); burst(0.05, 1.1, 0.75, 2600, 7500, 0.09); for (let q = 0; q < 26; q++) burst(0.1 + rnd() * 0.85, 0.02 + rnd() * 0.05, 0.25 + rnd() * 0.4, 3000, 8000, 0.006);
  } else if (el === "poteau") {
    thud(150, 88, 0.5, 26); burst(0, 0.035, 2.4, 500, 5200);
    const b = 268 * (0.95 + rnd() * 0.1); for (const [r, a, k] of [[1, 0.3, 6], [2.76, 0.34, 6.5], [5.4, 0.24, 8], [8.93, 0.15, 11], [13.3, 0.08, 15]]) { mode(0, b * r, a, k); mode(0, b * r * 1.006, a * 0.6, k * 1.1); }
    burst(0.01, 0.2, 1.4, 300, 2600); tole(0.4);
  } else if (el === "mur") {
    thud(150, 52, 1.5, 11); burst(0, 0.11, 3.2, 120, 2400); burst(0.012, 0.28, 1.5, 180, 1500);
    for (let m = 0; m < 9; m++) mode(rnd() * 0.02, 240 * Math.pow(1.31, m) * (0.94 + rnd() * 0.12), 0.16 * (0.5 + rnd()), 30 + m * 5);
    tole(0.5); for (let q = 0; q < 30; q++) burst(0.09 + Math.pow(rnd(), 1.4) * 0.8, 0.006 + rnd() * 0.02, (0.4 + rnd() * 0.8) * (1 - q / 60), 900 + rnd() * 700, 3200 + rnd() * 2200);
  } else if (el === "barriere") {
    let s = 0; for (let h = 0; h < 6; h++) { const g = Math.pow(0.68, h); burst(s, 0.07, 2.6 * g, 350, 4800); for (let m = 0; m < 9; m++) mode(s, 310 * Math.pow(1.31, m) * (0.8 + rnd() * 0.4), 0.13 * g * (0.4 + rnd()), 26 + m * 5); s += 0.05 + rnd() * 0.06; }
    tole(0.5); thud(140, 90, 0.5, 24); const i1 = Math.floor(0.95 * sr); let l = 0, h = 0; for (let i = 0; i < i1 && i < n; i++) { const u = i / sr, x = rnd() * 2 - 1; l += (x - l) * Math.min(1, 4600 * T); h += (l - h) * Math.min(1, 1500 * T); d[i] += (l - h) * 1.5 * Math.min(1, u / 0.05) * Math.exp(-u * 3.6) * (0.55 + 0.45 * Math.sin(u * 6.2832 * 31 + 2 * Math.sin(u * 23))); }
  } else {
    thud(210, 130, 0.7, 24); burst(0, 0.05, 1.9, 300, 3600); for (const [f, a] of [[238, 0.45], [412, 0.4], [668, 0.32], [1120, 0.2], [1790, 0.12]]) mode(0, f * (0.93 + rnd() * 0.14), a * 0.6, 26 + f * 0.02); tole(0.25);
    for (let q = 0; q < 4; q++) burst(0.12 + rnd() * 0.3, 0.03, 0.5 + rnd() * 0.5, 400, 3000);
  }
  let mx = 0; for (let i = 0; i < n; i++) { d[i] = Math.tanh(d[i] * 0.9); mx = Math.max(mx, Math.abs(d[i])); } const f0 = Math.floor(0.12 * sr); for (let i = 0; i < n; i++) d[i] *= 0.95 / mx * (i > n - f0 ? (n - i) / f0 : 1); return d;
}
/* ce qui touche la voiture : objets ronds (arbre, poteau, objet), puis boîtes (voiture garée, mur), puis montagne · null = rivage ou bord de carte, sans bruit neuf */
function chocElement(c, rad) {
  const fx = Math.sin(c.h), fz = Math.cos(c.h), r0 = rad * 0.55, pts = [rad * 0.68, 0, -rad * 0.68].map(k => ({ x: c.x + fx * k, z: c.z + fz * k })); let best = null, bd = 0.2;
  for (const p of pts) { const gx = Math.floor(p.x / 16), gz = Math.floor(p.z / 16); for (let a = gx - 1; a <= gx + 1; a++) for (let b = gz - 1; b <= gz + 1; b++) for (const e of PROPC.get(a + "," + b) || []) { const m = Math.hypot(p.x - e[0], p.z - e[1]) - e[2] - (rad < 1.6 ? rad : r0); if (m < bd) { bd = m; best = e; } } }
  if (best) return best[3] != null ? "poteau" : best[2] < 1.6 && treeNear(best[0], best[1], 0.8) ? "arbre" : best[2] <= 0.26 ? "poteau" : best[2] < 0.6 ? "arbre" : best[2] < 1.3 ? "objet" : "mur";
  const L = SUDB.map.get(Math.floor(c.x / SUDB.cell) + "," + Math.floor(c.z / SUDB.cell)) || []; for (const S of [L, CS_BOX || []]) for (const b of S) { const dx = c.x - b[0], dz = c.z - b[1], C = Math.cos(b[4]), s = Math.sin(b[4]); if (Math.abs(dx * C - dz * s) > b[2] + 1.9 || Math.abs(dx * s + dz * C) > b[3] + 1.9) continue; const lo = Math.min(b[2], b[3]), hi = Math.max(b[2], b[3]); return lo > 0.75 && lo < 1.25 && hi > 1.7 && hi < 2.9 ? "voiture" : lo < 0.3 && hi > 1.2 ? "barriere" : "mur"; }
  for (const p of pts) if (collideBlocks({ x: p.x, z: p.z }, (rad < 1.6 ? rad : r0) + 0.15)) return "mur";
  return Math.hypot(c.x - MT.x, c.z - MT.z) < MT.R * 1.2 ? "rocher" : null;
}
function chocPlay(el, k) {
  const c = SND.ctx; if (!c || !SND.on || (!G.started && !DREAM.on)) return; const now = performance.now(); if (now - (SND.lastCrash || 0) < 320) return; SND.lastCrash = now; k = clamp(k, 0.08, 1);
  const b = CHOCS.buf[el === "rocher" ? "mur" : el]; if (!b || !b.length) return; if (CHOCS.log) CHOCS.log.push([el, +k.toFixed(2), Math.round(now)]);
  const s = c.createBufferSource(), g = c.createGain(), f = c.createBiquadFilter(); s.buffer = b[Math.random() * b.length | 0]; s.playbackRate.value = (el === "rocher" ? 0.98 : 1.14) - 0.2 * k + (Math.random() - 0.5) * 0.08; f.type = "lowpass"; f.frequency.value = 2200 + 6800 * k; g.gain.value = 0.28 + 0.62 * Math.pow(k, 0.8); s.connect(f); f.connect(g); g.connect(c.destination); s.start();
}
if (!/[?&]chocs=0/.test(location.search)) {
  const cr = crash; crash = function (k) { const el = G.hitEl || CHOCS.force || (CHOCS.car ? "voiture" : performance.now() - CHOCS.t < 400 ? CHOCS.el : null); G.hitEl = null; const b = el && el !== "voiture" && CHOCS.buf[el === "rocher" ? "mur" : el]; if (!b || !b.length) { const n0 = SND.lastCrash; cr(k); if (CHOCS.log && SND.lastCrash !== n0) CHOCS.log.push(["voiture", +k.toFixed(2), Math.round(SND.lastCrash)]); return; } chocPlay(el, k); };
  const cl = clang; clang = function (k) { if (!G.started || G.onFoot || k <= 0.12) { cl(k); return; } if (performance.now() - (SND.lastCrash || 0) < 420) return; const el = CHOCS.force || (DK.decks.some(D => D.pil.some(p => Math.hypot(p[0] - G.car.x, p[1] - G.car.z) < p[2] + 2.2)) ? "mur" : "barriere"); if (CHOCS.buf[el]) chocPlay(el, k); else cl(k); };
  const wrap = (fn, el) => function () { const f = CHOCS.force; CHOCS.force = el; try { return fn.apply(this, arguments); } finally { CHOCS.force = f; } };
  railSlide = wrap(railSlide, "barriere"); breakLamp = wrap(breakLamp, "poteau");
  const cb = carBump; carBump = function (x, z, h, hw, hl, rad) { CHOCS.car = true; try { return cb(x, z, h, hw, hl, rad); } finally { CHOCS.car = false; } };
  const hp = hitPosts; hitPosts = function (o, v, h, rad) { const m = POSTS.moving || 0; hp(o, v, h, rad); if ((POSTS.moving || 0) > m) chocPlay("objet", Math.abs(v) / 34); };
  const hw = hitWoodPoles; hitWoodPoles = function (c) { const m = WPOLE.falling.length, av = Math.abs(c.v); hw(c); if (WPOLE.falling.length > m) chocPlay("arbre", av / 28); };
  /* premier contact : un son dès 2,2 m/s (avant, rien sous 10 m/s), un seul tant que la voiture reste collée */
  const contact = (c, rad) => { const now = performance.now(), av = Math.abs(c.v || 0), neuf = now - CHOCS.t > 400; CHOCS.t = now; if (!neuf) return; CHOCS.el = av > 2.2 ? chocElement(c, rad) : null; if (CHOCS.el && av > 2.2) crash(clamp(av / 28, 0.1, 1)); };
  const cc = collideCar; collideCar = function (c, rad) { const h = cc(c, rad); if (h && c === G.car && G.started && !G.onFoot) contact(c, rad); return h; };
  const co = collide; collide = function (o, rad, swim) { const h = co(o, rad, swim); if (h && o === G.car && G.started && !G.onFoot) contact(o, rad); return h; };
  const us = updateSound; updateSound = function () { us(); const c = SND.ctx; if (!c || !G.started || CHOCS.fini) return; if (!CHOCS.q.length) CHOCS.q = ["arbre", "poteau", "mur", "barriere", "objet", "arbre", "poteau", "mur", "barriere"]; CHOCS.n = (CHOCS.n || 0) + 1; if (CHOCS.n % 12) return; /* un son calculé toutes les 12 images : aucun à-coup */
    const el = CHOCS.q.shift(), d = chocMatter(el, c.sampleRate, Math.random), b = c.createBuffer(1, d.length, c.sampleRate); b.getChannelData(0).set(d); (CHOCS.buf[el] || (CHOCS.buf[el] = [])).push(b); if (!CHOCS.q.length) CHOCS.fini = true; };
}
'''

def main(p):
    s = open(p, encoding="utf-8").read()
    if "const CHOCS = {" in s:
        print("déjà posé"); return
    assert s.count(ANCRE) == 1, "ancre FWSON introuvable"
    for a in ("function chocBuild(sr, rnd)", "function railSlide(c, tx, tz)", "function hitWoodPoles(c)", "function hitPosts(o, v, h, rad)", "function collideCar(c, rad)", "function breakLamp(i, v, h)", "function clang(k)"):
        assert s.count(a) == 1, a
    s = s.replace(ANCRE, BLOC + ANCRE)
    open(p, "w", encoding="utf-8").write(s); print("posé")

main(sys.argv[1])
