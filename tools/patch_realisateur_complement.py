# • Réalisateur · V310.322 · Complément : feux d'artifice avec 3 sources sonores au lieu de 16, consigne du rêve hors de la voiture
# À poser après patch_realisateur_sons.py. Deux insertions, aucune ligne existante modifiée.
# Témoins : ?fwson=0 (sons des feux comme avant), ?msgl=0 (consigne du rêve comme avant, avec les autres messages de conduite)
# Usage : python3 tools/patch_realisateur_complement.py index.html
import sys

p = sys.argv[1]
s = open(p, encoding="utf8").read()
assert "FWSON" not in s, "déjà posé"
assert "const RSON = {" in s, "poser patch_realisateur_sons.py avant"

A = "function updateSound() {"
H = '<div id="screen"></div>'
assert s.count(A) == 1 and s.count(H) == 1

CSS = """<style id="msglDh">/* V310.322 (Thomas, 23.12 15h27 : « les écritures, ça se met souvent devant la voiture ») : la consigne du rêve à gauche de la voiture, téléphone à l'horizontale */
@media (orientation:landscape) and (max-height:540px){body.msgl #dreamUI .dh{left:max(16px,env(safe-area-inset-left,0px));right:auto;width:calc(50vw - 170px);text-align:left;line-height:1.5;letter-spacing:.14em}}</style>
"""

JS = r'''/* V310.322 · FWSON : même son des feux d'artifice (détonation, grondement, crépitement), 3 sources au lieu de 16 · le crépitement (14 éclats de 30 ms) est écrit une fois dans 3 tampons, deux détonations à moins de 0,2 s n'en font qu'une · témoin ?fwson=0 */
const FWSON = { t: -9, v: 0, cr: null };
function fwCrackle(c) { const n = Math.round(c.sampleRate * 1.2), l = Math.round(c.sampleRate * 0.03), b = c.createBuffer(1, n, c.sampleRate), d = b.getChannelData(0); for (let q = 0; q < 14; q++) { const a = Math.floor(Math.random() * (n - l)), g = Math.random(); for (let i = 0; i < l; i++) d[a + i] += (Math.random() * 2 - 1) * g; } return b; }
if (!/[?&]fwson=0/.test(RSON.q)) boomFW = function (vol, d) {
  if (G.inside && !/[?&]dedans=0/.test(RSON.q)) { vol *= 0.12; d = Math.max(d, 460); }
  const c = SND.ctx; if (!c || !SND.on || G.mode !== "play" || vol < 0.01) return; const t = c.currentTime + d / 343;
  if (Math.abs(t - FWSON.t) < 0.2 && vol <= FWSON.v * 1.3) return; FWSON.t = t; FWSON.v = vol;
  const s = c.createBufferSource(); s.buffer = SND.popB || (SND.popB = noiseBuf(1.6, k => Math.exp(-k * 7)));
  const lp = c.createBiquadFilter(); lp.type = "lowpass"; lp.frequency.value = 250 + 2600 * vol;
  const g = c.createGain(); g.gain.value = vol * 0.8; s.connect(lp); lp.connect(g); g.connect(c.destination); s.start(t);
  const o = c.createOscillator(), og = c.createGain(); o.type = "sine"; o.frequency.setValueAtTime(90, t); o.frequency.exponentialRampToValueAtTime(38, t + 0.5); og.gain.setValueAtTime(vol * 0.7, t); og.gain.exponentialRampToValueAtTime(0.0001, t + 0.7); o.connect(og); og.connect(c.destination); o.start(t); o.stop(t + 0.8);
  if (d < 450) { const K = FWSON.cr || (FWSON.cr = [0, 1, 2].map(() => fwCrackle(c))), r = c.createBufferSource(), hp = c.createBiquadFilter(), cg = c.createGain(); r.buffer = K[Math.floor(Math.random() * 3)]; r.playbackRate.value = 0.9 + Math.random() * 0.2; hp.type = "highpass"; hp.frequency.value = 2500; cg.gain.value = vol * 0.25; r.connect(hp); hp.connect(cg); cg.connect(c.destination); r.start(t + 0.35); }
};
'''
s = s.replace(A, JS + A).replace(H, CSS + H)
open(p, "w", encoding="utf8").write(s)
print("complément posé : sons des feux d'artifice, consigne du rêve")
