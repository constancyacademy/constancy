# V310.173 · tâche 9d de l'expert jeu (MODIFICATION, « couverts sur les terrasses ») : près d'une terrasse de café (moins de 22 m), en plus des tasses,
# des couverts sur les assiettes (tintement court et grave, fourchette ou couteau) et le brouhaha des clients (voix de la ville, venant de la terrasse)
# Jamais à l'intérieur, jamais hors du jeu, volume qui baisse avec la distance · compteur window.__cafeSnd pour les tests (pas d'écoute dans le cloud)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep("os.connect(g); g.connect(c.destination); os.start(t); os.stop(t + 0.15); }); }\nfunction updateFoodTruck() {",
    "os.connect(g); g.connect(c.destination); os.start(t); os.stop(t + 0.15); });\n  /* V310.173 : couverts et brouhaha des clients */ window.__cafeSnd = (window.__cafeSnd || 0) + 1; try { if (Math.random() < 0.55) { const t2 = t + 0.25 + Math.random() * 0.6, f2 = 1500 + Math.random() * 700, os2 = c.createOscillator(), g2 = c.createGain(), bp = c.createBiquadFilter(); os2.type = \"triangle\"; os2.frequency.value = f2; bp.type = \"bandpass\"; bp.frequency.value = f2; bp.Q.value = 6; g2.gain.setValueAtTime(v * 0.8, t2); g2.gain.exponentialRampToValueAtTime(0.0001, t2 + 0.06); os2.connect(bp); bp.connect(g2); g2.connect(c.destination); os2.start(t2); os2.stop(t2 + 0.08); } if (Math.random() < 0.45) voices(0.014 + 0.012 * (1 - bd / 22), panTo(px, pz)); } catch (e) {} }\nfunction updateFoodTruck() {")
open(p, "w", encoding="utf-8").write(s); print("OK terrasses", p)
