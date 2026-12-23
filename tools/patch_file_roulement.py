#!/usr/bin/env python3
# V310.323 · R16 : bruit des roues hors de la route (herbe, sable, gravier, neige) · python3 tools/patch_file_roulement.py index.html
# Une seule boucle de souffle filtré, coupée à l'arrêt, en l'air, sur la route, à pied et quand le son est coupé. Aucun dessin, aucun fichier en plus. Témoin : ?roul=0
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const ROUL = " in s: print("R16 : déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep("window.__surf = (x, z, l) => surfAt(x, z, l);", r'''window.__surf = (x, z, l) => surfAt(x, z, l);
/* V310.323 · R16 : on entend l'herbe, le sable, le gravier ou la neige sous les roues, plus fort avec la vitesse · témoin ?roul=0 */
const ROUL = { on: !/[?&]roul=0\b/.test(location.search), n: null, k: "", S: { herbe: ["lowpass", 1500, 0.5, 0.1], sable: ["lowpass", 700, 0.5, 0.13], gravier: ["bandpass", 2300, 0.7, 0.075], neige: ["lowpass", 950, 0.7, 0.12] } };
function roulTick() { const c = SND.ctx, R = ROUL; if (!R.on || !c) return; let k = "", v = 0;
  if (SND.on && !document.hidden && G.mode === "play" && !G.inside && !G.onFoot && !CINE.on && !PKG.in && carMesh && G.car.offRoad && !(G.car.air > 0.05)) { const D = RIDES[G.ride.kind]; if (!(D && (D.plane || D.boat))) { v = Math.abs(G.car.v); k = v > 1.5 ? surfAt(G.car.x, G.car.z) : ""; if (k && SNOW.k > 0.5) k = "neige"; if (!R.S[k]) k = ""; } }
  if (!k) { if (R.n && R.k) { R.k = ""; R.n.g.gain.setTargetAtTime(0, c.currentTime, 0.12); } return; }
  if (!R.n) { const L = Math.floor(c.sampleRate * 2.4), b = c.createBuffer(1, L, c.sampleRate), d = b.getChannelData(0); let q = 0.5; for (let i = 0; i < L; i++) { if (i % 900 === 0) q = 0.35 + Math.random() * 0.65; d[i] = (Math.random() * 2 - 1) * (Math.random() < 0.06 ? 1 : 0.42) * q; } for (let i = 0; i < 2000; i++) { const f = i / 2000; d[i] = d[i] * f + d[L - 2000 + i] * (1 - f); } /* boucle sans claquement */
    const n = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain(); n.buffer = b; n.loop = true; n.loopEnd = (L - 2000) / c.sampleRate; g.gain.value = 0; n.connect(f); f.connect(g); g.connect(c.destination); n.start(); R.n = { n, f, g }; }
  const S = R.S[k], u = clamp(v / 22, 0, 1), t = c.currentTime; if (R.k !== k) { R.k = k; R.n.f.type = S[0]; R.n.f.Q.value = S[2]; } R.n.f.frequency.setTargetAtTime(S[1] * (0.75 + 0.5 * u), t, 0.1); R.n.n.playbackRate.setTargetAtTime(0.7 + 0.6 * u, t, 0.1); R.n.g.gain.setTargetAtTime(S[3] * Math.sqrt(u), t, 0.12); }
setInterval(() => { try { roulTick(); } catch (e) { ROUL.on = false; console.warn("roulement", e); } }, 120);''')
open(p, "w", encoding="utf-8").write(s); print("R16 : posé (1 remplacement) · témoin ?roul=0")
