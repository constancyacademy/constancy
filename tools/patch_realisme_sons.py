#!/usr/bin/env python3
# V310.324 · SONR (• Développeur · Réalisme, lignes R10, R11 et R66) · un moteur à soi pour chaque voiture de luxe, trafic qu'on entend passer, klaxons, sirène de la police qui approche.
# Usage : python3 tools/patch_realisme_sons.py index.html      (seul ou avec les autres lots, rejouable : « déjà posé »)
# Aucun fichier de plus (tout est calculé ou repris des sons du jeu), aucun dessin de plus. Témoin : ?sons=0.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const SONR = {" in s:
    print("déjà posé")
    sys.exit(0)

ANCRE = "// ---------- papiers qui s'envolent au passage des voitures\n"
assert s.count(ANCRE) == 1, "ancre des papiers introuvable ou en double"
for besoin in ("function updateSound() {", "function horn(vol) {", "function trafficSounds(pos) {", "function carSndFamily(mesh) {", "function panTo(x, z) {", "const ENG_SAMPLE = {", "const GEARS = {"):
    assert s.count(besoin) == 1, "attendu absent : " + besoin

BLOC = r"""/* ---------- V310.324 · SONR (R10, R11, R66) · chaque voiture de luxe a son moteur, le trafic s'entend passer d'une oreille à l'autre, klaxons selon la voiture, sirène de la police qui approche. Témoin : ?sons=0 */
const SONR = { on: !/[?&]sons=0/.test(location.search), voix: [], n: PHONE ? 2 : 3, ch: null, kl: 0,
  /* f0 : note du moteur au ralenti et à fond (Hz) · h : voix [rapport, justesse, force] · sat : grain · f1, f2, q, db : couleur de l'échappement · v : volume · tb : sifflet de turbo · s, ech : le vrai moteur enregistré dessous et sa force */
  lux: {
    gt:     { f0: [38, 205],  h: [[1, 0, 0.6], [1.5, 6, 0.3], [2, -5, 0.35], [4, 3, 0.14]], sat: 4.2, f1: 420,  f2: 1500, q: 0.8, db: 7,  v: 0.12,  tb: 0,     ech: 0.8,  s: ["v8", 0.98, 40, 1.15, 1.2] },
    hyper:  { f0: [82, 560],  h: [[1, 0, 0.45], [2, 5, 0.4], [3, -4, 0.28], [0.5, 2, 0.2]], sat: 2.4, f1: 900,  f2: 3100, q: 1.2, db: 9,  v: 0.1,   tb: 0,     ech: 0.62, s: ["race", 1.04, 46, 1.4, 1.1] },
    minuit: { f0: [30, 128],  h: [[1, 0, 0.55], [2, 3, 0.4], [3, -3, 0.18], [0.5, 0, 0.35]], sat: 1.6, f1: 240,  f2: 760,  q: 0.7, db: 6,  v: 0.15,  tb: 0.013, ech: 0.5,  s: ["v8", 0.5, 52, 0.6, 1.1] },
    or:     { f0: [60, 390],  h: [[1, 0, 0.5], [2.5, 4, 0.34], [5, -4, 0.16], [0.5, 2, 0.3]], sat: 3.4, f1: 640,  f2: 2300, q: 1.6, db: 10, v: 0.11,  tb: 0,     ech: 0.7,  s: ["race", 0.68, 54, 0.95, 1.1] },
    givre:  { f0: [110, 690], h: [[1, 0, 0.5], [2, 7, 0.24], [1, -6, 0.3], [0.5, 3, 0.2]], sat: 2.0, f1: 1200, f2: 2900, q: 1.0, db: 7,  v: 0.075, tb: 0.006, ech: 0.6,  s: ["race", 0.86, 50, 1.15, 0.95] } },
  /* une seule chaîne pour toutes : on change ses réglages quand on change de voiture */
  chaine(c, sortie) { const L = { o: [], id: null, g: c.createGain(), pre: c.createGain(), ws: c.createWaveShaper(), hp: c.createBiquadFilter(), bp: c.createBiquadFilter(), lp: c.createBiquadFilter(), tb: c.createOscillator(), tg: c.createGain() };
    const cur = new Float32Array(1024); for (let i = 0; i < 1024; i++) cur[i] = Math.tanh((i / 511.5 - 1) * 3); L.ws.curve = cur; L.ws.oversample = "2x";
    for (let i = 0; i < 4; i++) { const o = c.createOscillator(), g = c.createGain(); o.type = "sawtooth"; g.gain.value = 0; o.connect(g); g.connect(L.pre); o.start(); L.o.push([o, g]); }
    L.g.gain.value = 0; L.tg.gain.value = 0; L.hp.type = "highpass"; L.hp.frequency.value = 45; L.bp.type = "peaking"; L.lp.type = "lowpass"; L.lp.Q.value = 0.5; L.tb.type = "sine"; L.tb.start();
    L.pre.connect(L.ws); L.ws.connect(L.hp); L.hp.connect(L.bp); L.bp.connect(L.lp); L.lp.connect(L.g); L.g.connect(sortie); L.tb.connect(L.tg); L.tg.connect(sortie); return L; },
  regle(L, id, rpm, thr, on, t) { const p = this.lux[id]; if (!on || !p) { L.g.gain.setTargetAtTime(0, t, 0.12); L.tg.gain.setTargetAtTime(0, t, 0.12); return; }
    if (L.id !== id) { L.id = id; p.h.forEach((h, i) => { L.o[i][0].detune.setTargetAtTime(h[1], t, 0.02); L.o[i][1].gain.setTargetAtTime(h[2], t, 0.03); }); L.pre.gain.setTargetAtTime(p.sat / 3, t, 0.03); L.bp.Q.setTargetAtTime(p.q, t, 0.03); L.bp.gain.setTargetAtTime(p.db, t, 0.03); }
    const r = Math.max(0, Math.min(1.1, rpm)), f = p.f0[0] * Math.pow(p.f0[1] / p.f0[0], r); p.h.forEach((h, i) => L.o[i][0].frequency.setTargetAtTime(f * h[0], t, 0.035));
    L.bp.frequency.setTargetAtTime(p.f1 + (p.f2 - p.f1) * r, t, 0.05); L.lp.frequency.setTargetAtTime((p.f1 + (p.f2 - p.f1) * r) * (1.5 + thr * 1.1), t, 0.06);
    L.g.gain.setTargetAtTime(p.v * (0.42 + r * 0.5 + thr * 0.3), t, 0.07); L.tb.frequency.setTargetAtTime(1500 + r * 2900, t, 0.18); L.tg.gain.setTargetAtTime(p.tb * r * (0.35 + thr * 0.65), t, 0.16); },
  /* une voiture du trafic : le vrai moteur de sa famille, l'oreille d'où elle vient, plus aigu quand elle arrive et plus grave quand elle s'éloigne */
  fam(o, m) { if (o.__sf) return o.__sf; let s; if (o.model) { const k = o.model; s = k === "bus" || k === "firetruck" ? { f: "camion", k: 0.95 } : carSndFamily({ traverse: fn => fn({ userData: { key: k } }) }); } else s = carSndFamily(m); return o.__sf = s; },
  voie(c) { const V = { s: null, key: null, a: null, f: c.createBiquadFilter(), g: c.createGain(), p: c.createStereoPanner ? c.createStereoPanner() : null }; V.f.type = "lowpass"; V.f.frequency.value = 1400; V.g.gain.value = 0; V.f.connect(V.g); if (V.p) { V.g.connect(V.p); V.p.connect(c.destination); } else V.g.connect(c.destination); return V; },
  prise(c, V, a, key) { if (V.s && V.key !== key) { try { V.s.stop(); } catch (e) {} V.s = null; } if (!V.s && SND.buf[key]) { V.s = c.createBufferSource(); V.s.buffer = SND.buf[key]; V.s.loop = true; V.s.connect(V.f); V.s.start(0, Math.random() * SND.buf[key].duration); V.key = key; } V.a = a; },
  trafic(c, t, pos, joue) { while (this.voix.length < this.n) this.voix.push(this.voie(c)); const R = 42, L = this.liste || (this.liste = []); L.length = 0;
    if (joue && pos) { const vu = (o, m, x, z, v) => { const dx = x - pos.x, dz = z - pos.z, d2 = dx * dx + dz * dz; if (d2 < R * R) L.push({ o, m, x, z, v, d: Math.sqrt(d2) }); };
      for (const a of traffic) if (a.mesh && a.mesh.visible !== false && !a.gone) vu(a, a.mesh, a.x, a.z, Math.abs(a.speed || 0)); for (const q of RDX.cars || []) if (q.m && q.m.visible) vu(q, q.m, q.m.position.x, q.m.position.z, q.hold ? 0 : q.sp || 0); L.sort((a, b) => a.d - b.d); if (L.length > this.n) L.length = this.n; }
    for (const V of this.voix) if (V.a && !L.some(q => q.o === V.a)) { V.g.gain.setTargetAtTime(0, t, 0.12); V.a = null; V.lib = t + 0.35; }
    for (const q of L) { let V = this.voix.find(v => v.a === q.o); const F = this.fam(q.o, q.m), E = ENG_SAMPLE[F.f] || ENG_SAMPLE.voiture; if (!V) { V = this.voix.find(v => !v.a && !(v.lib > t)); if (!V) continue; this.prise(c, V, q.o, E[0]); V.d = q.d; V.t = t; V.w = 0; }
      const dt = Math.max(0.001, t - V.t); if (dt > 0.04) { const w = Math.max(-45, Math.min(45, (V.d - q.d) / dt)); V.w += (w - V.w) * Math.min(1, dt * 6); V.d = q.d; V.t = t; }
      const k = 1 - q.d / R, r = E[1] * F.k * (0.92 + Math.min(1, q.v / 26) * 0.42) * (343 / (343 - 1.6 * V.w)); if (V.s) V.s.playbackRate.setTargetAtTime(r, t, 0.08);
      V.f.frequency.setTargetAtTime(420 + 3600 * k * k, t, 0.1); V.g.gain.setTargetAtTime((G.onFoot ? 0.3 : 0.2) * k * k * (0.45 + Math.min(1, q.v / 14) * 0.55) * (E[4] || 1), t, 0.1); if (V.p) V.p.pan.setTargetAtTime(panTo(q.x, q.z), t, 0.08);
      /* une voiture coincée derrière toi finit par klaxonner */
      const m = q.m.rotation.y, dev = (pos.x - q.x) * Math.sin(m) + (pos.z - q.z) * Math.cos(m); if (q.v < 0.8 && q.d < 10 && dev > q.d * 0.8 && !G.onFoot && !G.mission && Math.abs(G.car.v) < 1 && !G.police) { V.at = (V.at || 0) + dt; if (V.at > 4 && t > this.kl) { V.at = 0; this.kl = t + 9 + Math.random() * 8; horn(0.075, q.x, q.z, F.f); } } else V.at = 0; } },
  /* klaxon : deux notes tenues ensemble, plus graves pour un camion, un accord pour une voiture de luxe */
  klaxon(c, vol, pan, f, sortie) { const t = c.currentTime + 0.01, N = f === "camion" || f === "ambu" ? [185, 233, 277] : /^(gt|sport|hyper|minuit|or|nacre)$/.test(f) ? [370, 440, 554] : f === "vieux" ? [294] : f === "citadine" ? [466, 554] : [392, 494], j = 0.97 + Math.random() * 0.06, coups = Math.random() < 0.4 ? [[0, 0.13], [0.21, 0.3 + Math.random() * 0.25]] : [[0, 0.22 + Math.random() * 0.5]], fin = coups[coups.length - 1];
    const bus = c.createGain(), lp = c.createBiquadFilter(), pk = c.createBiquadFilter(), p = c.createStereoPanner ? c.createStereoPanner() : null; bus.gain.value = 0; lp.type = "lowpass"; lp.frequency.value = 3400; pk.type = "peaking"; pk.frequency.value = 1500; pk.Q.value = 0.9; pk.gain.value = 8;
    N.forEach((n, i) => [["sawtooth", 1, 0.5], ["square", 1, 0.22]].forEach(([ty, m, a]) => { const o = c.createOscillator(), g = c.createGain(); o.type = ty; o.frequency.value = n * j * m; o.detune.value = i * 4 - 3; g.gain.value = a / N.length; o.connect(g); g.connect(pk); o.start(t); o.stop(t + fin[0] + fin[1] + 0.12); }));
    coups.forEach(([a, d]) => { bus.gain.setValueAtTime(0, t + a); bus.gain.linearRampToValueAtTime(vol, t + a + 0.018); bus.gain.setValueAtTime(vol * 0.92, t + a + d); bus.gain.linearRampToValueAtTime(0, t + a + d + 0.05); }); pk.connect(lp); lp.connect(bus); if (p) { p.pan.value = pan || 0; bus.connect(p); p.connect(sortie || c.destination); } else bus.connect(sortie || c.destination); } };
if (SONR.on) Object.keys(SONR.lux).forEach(k => { ENG_SAMPLE[k] = SONR.lux[k].s; });
if (SONR.on) { ENGINE.givre = ENGINE.givre || ENGINE.hyper; GEARS.givre = GEARS.givre || 7; GEARS.minuit = GEARS.minuit || 7; GEARS.or = GEARS.or || 7; }
if (SONR.on) {
  const us = updateSound; updateSound = function () { us(); const c = SND.ctx; if (!c) return; try { const t = c.currentTime, joue = G.mode === "play" && SND.on !== false && G.started !== false, kind = !P || G.onFoot || !G.ride ? null : G.ride.kind === "own" ? P.car : G.ride.kind === "voiture" ? G.ride.snd : null, id = kind === "sport" ? "gt" : kind;
      const lx = joue && !G.inside && SONR.lux[id]; if (lx && !SONR.ch) SONR.ch = SONR.chaine(c, c.destination); if (SONR.ch) SONR.regle(SONR.ch, id, (G.eng && G.eng.rpm) || 0.12, Math.max(0, input().fwd) || (G.tbOn ? 1 : 0), !!lx, t);
      if (lx && SND.engSG && SND.engS) { const E = ENG_SAMPLE[kind] || [], r = (G.eng && G.eng.rpm) || 0.12, th = Math.max(0, input().fwd) || (G.tbOn ? 1 : 0); SND.engSG.gain.setTargetAtTime((0.26 + r * 0.3 + th * 0.12) * (E[4] || 1.15) * lx.ech, t, 0.08); }
      const quiet = CINE.on || (typeof DREAM !== "undefined" && DREAM.on) || (typeof MIR !== "undefined" && MIR.on); SONR.trafic(c, t, G.onFoot ? G.me : G.car, joue && !G.inside && !quiet);
      /* sirène : celle de la police de l'inertie vient d'où elle est, plus forte quand elle approche · la tienne reste à fond */
      const S = SND.loops.siren; if (S && joue && G.police && !(G.fireSir > 0) && !(G.siren && G.ride && G.ride.amb && !G.onFoot)) { const o = G.onFoot ? G.me : G.car, d = Math.hypot(G.police.x - o.x, G.police.z - o.z), k = Math.max(0, 1 - d / 260); if (!S.pan && c.createStereoPanner) { S.pan = c.createStereoPanner(); S.g.disconnect(); S.g.connect(S.pan); S.pan.connect(c.destination); }
          S.g.gain.setTargetAtTime(G.inside ? 0.02 : 0.03 + 0.3 * k * k, t, 0.25); if (S.pan) S.pan.pan.setTargetAtTime(panTo(G.police.x, G.police.z), t, 0.12); const dt = t - (S.t || t - 1); if (dt > 0.1) { const w = S.d != null && dt < 0.6 ? Math.max(-40, Math.min(40, (S.d - d) / dt)) : 0; S.d = d; S.t = t; S.s.playbackRate.setTargetAtTime(343 / (343 - 1.4 * w), t, 0.35); } }
      else if (S && S.pan) { S.pan.pan.setTargetAtTime(0, t, 0.1); S.s.playbackRate.setTargetAtTime(1, t, 0.2); S.d = null; }
    } catch (e) { if (!SONR.err) { SONR.err = String(e); try { stat("sons-err"); } catch (_) {} } } };
  horn = function (vol, x, z, f) { const c = SND.ctx; if (!c || !SND.on || vol < 0.01 || G.inside) return; let pan = 0; if (x == null) { const o = G.onFoot ? G.me : G.car; let b = null, bd = 90; for (const a of traffic) { if (!a.mesh || a.gone) continue; const d = Math.hypot(a.x - o.x, a.z - o.z); if (d < bd) { bd = d; b = a; } } if (b) { x = b.x; z = b.z; f = SONR.fam(b, b.mesh).f; } } if (x != null) pan = panTo(x, z); SONR.klaxon(c, Math.min(0.12, vol), pan, f); };
}
"""
s = s.replace(ANCRE, BLOC + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("SONR posé : moteurs de luxe, trafic, klaxons, sirène (témoin ?sons=0)")
