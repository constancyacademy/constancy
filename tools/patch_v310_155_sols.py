# V310.155 · LES BRUITAGES SELON LE SOL (idée de Thomas, sprint 2/12 : « marcher sur le trottoir = bruit de bitume, graviers, sable… Il faut que tout soit réalisé d'un point de vue auditif » · tâche 10 de l'expert jeu)
# Avant : en ville, un seul bruit de pas partout (dalle), dehors herbe ou « plage » (tout ce qui n'est pas la campagne), jamais de gravier.
# Maintenant surfAt(x, z) lit vraiment le sol sous le joueur : chaussée (bitume), trottoir (dalle), herbe (parcs, jardins, campagne), sable (plages), gravier (chantier, chemins, montagne), bois (ponton, quai),
# et chaque sol a son pas synthétisé (Web Audio, aucun fichier) · jamais deux pas identiques (hauteur et filtre tirés au hasard) · window.__surf pour le test automatique
import os
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if s.count(a) != 1: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
a_start = "// pas synthétisés : un grain de bruit filtré différemment selon le sol, jamais deux fois tout à fait le même\nfunction footstep() {"
i = s.index(a_start); j = s.index("\n}\n", i) + 3; old = s[i:j]
new = r'''// pas synthétisés : un grain de bruit filtré différemment selon le sol, jamais deux fois tout à fait le même
/* V310.155 (Thomas, sprint 2/12) : le vrai sol sous le joueur · chaussée, trottoir, herbe, sable, gravier, bois */
function surfAt(x, z, lvl) { try {
  if (lvl != null) return isWater(x, z) ? "bois" : "dalle";
  if (onPier(x, z)) return "bois";
  if (Math.abs(x) <= HALF && Math.abs(z) <= HALF) { const u = ((x + HALF) % STEP + STEP) % STEP, v = ((z + HALF) % STEP + STEP) % STEP; if (u < ROAD || v < ROAD) return "bitume";
    const a = u - ROAD, b = v - ROAD; if (a < WALK || a > BLOCK - WALK || b < WALK || b > BLOCK - WALK) return "dalle";
    const zn = ZONES.get(Math.floor((x + HALF) / STEP) + "," + Math.floor((z + HALF) / STEP)); return zn === "park" || zn === "houses" ? "herbe" : zn === "parking" ? "bitume" : zn === "construction" ? "gravier" : "dalle"; }
  if (onHighway(x, z) || (typeof roadAt === "function" && roadAt(x, z))) return "bitume";
  if (z < -470) { if (nearPath(x, z) < 2.5) return "gravier"; if (grassKind(x, z) > 0) return "herbe"; const m = mtnH(x, z); if (m > 8) return "gravier"; return "herbe"; }
  return "sable"; } catch (e) { return "dalle"; } }
window.__surf = (x, z, l) => surfAt(x, z, l);
function footstep() {
  const c = SND.ctx; if (!c || !SND.on || G.mode !== "play" || G.inside || CINE.on) return; const me = G.me, t = c.currentTime, k = surfAt(me.x, me.z, me.lvl), sp = G.sprint ? 1.25 : 1; G.surf = k;
  if (!SND.stepB) SND.stepB = { grav: [0, 1, 2].map(() => noiseBuf(0.17, q => Math.pow(1 - q, 1.4) * (Math.random() < 0.3 ? 1 : 0.22))), pave: [0, 1].map(() => noiseBuf(0.06, q => Math.pow(1 - q, 5))) };
  if (!SND.stepB.grass) SND.stepB.grass = [0, 1, 2].map(() => noiseBuf(0.2, q => Math.sin(Math.min(1, q * 6) * Math.PI / 2) * Math.pow(1 - q, 2.2)));
  if (!SND.stepB.sand) SND.stepB.sand = [0, 1, 2].map(() => noiseBuf(0.24, q => Math.sin(Math.min(1, q * 3) * Math.PI / 2) * Math.pow(1 - q, 1.6) * (0.6 + Math.random() * 0.4)));
  const grain = (buf, type, f, Q, vol) => { const s = c.createBufferSource(), fl = c.createBiquadFilter(), g = c.createGain(); s.buffer = buf; s.playbackRate.value = 0.86 + Math.random() * 0.28; fl.type = type; fl.frequency.value = f; fl.Q.value = Q; g.gain.value = vol * sp; s.connect(fl); fl.connect(g); g.connect(c.destination); s.start(t); };
  const thump = (f0, f1, dur, vol) => { const o = c.createOscillator(), og = c.createGain(); o.type = "sine"; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + dur); og.gain.setValueAtTime(vol, t); og.gain.exponentialRampToValueAtTime(0.0001, t + dur + 0.01); o.connect(og); og.connect(c.destination); o.start(t); o.stop(t + dur + 0.02); };
  const r3 = a => a[Math.floor(Math.random() * a.length)];
  if (k === "herbe") { grain(r3(SND.stepB.grass), "lowpass", 1500 + Math.random() * 400, 0.5, 0.11); thump(80, 45, 0.08, 0.045); return; }
  if (k === "sable") { grain(r3(SND.stepB.sand), "lowpass", 650 + Math.random() * 200, 0.4, 0.13); thump(70, 40, 0.1, 0.03); return; }
  if (k === "gravier") { grain(r3(SND.stepB.grav), "bandpass", 2300 + Math.random() * 900, 0.8, 0.2); thump(95, 50, 0.07, 0.04); return; }
  if (k === "bois") { grain(r3(SND.stepB.pave), "lowpass", 1300 + Math.random() * 300, 0.9, 0.12); thump(190, 120, 0.13, 0.09); return; }
  if (k === "bitume") { grain(r3(SND.stepB.pave), "lowpass", 900 + Math.random() * 250, 0.7, 0.14); thump(100, 52, 0.07, 0.07); return; }
  grain(r3(SND.stepB.pave), "bandpass", 1900 + Math.random() * 500, 1.1, 0.12); thump(140, 70, 0.05, 0.06); /* dalle du trottoir : plus claire, plus sèche */
}
'''
s = s[:i] + new + s[j:]; n += 1
open(p, "w", encoding="utf-8").write(s); print("OK", n)
