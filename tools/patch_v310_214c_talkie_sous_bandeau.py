# V310.214c · Expert jeu (7/12 23h46, tâche 2) : la carte du talkie (« THOMS · CHANNEL 1 ») cachait la 2e ligne du bandeau de mission sur téléphone,
# et la carte de l'objectif (« NEON COUPE · $3,480 of $10,500 ») cachait la même ligne à droite (capture 8/12 3h50, 390 × 844)
# Les deux cartes se placent toujours 8 px sous le bandeau de mission quand elles le chevauchent (mesuré 4 fois par seconde), téléphone et ordinateur
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = "function vpReg(o) {"
assert s.count(a) == 1
s = s.replace(a, """setInterval(() => { try { const m = document.getElementById("mission"), r = m && m.offsetParent && getComputedStyle(m).visibility !== "hidden" ? m.getBoundingClientRect() : null;
  ["talkie", "mainGoal"].forEach(id => { const t = document.getElementById(id); if (!t) return; const fx = id === "talkie", P_ = fx ? "top" : "margin-top", clr = () => { if (t.__mv) { t.__mv = 0; t.style.removeProperty(P_); } };
    const vis = !!(r && r.height > 4 && t.getClientRects().length && getComputedStyle(t).visibility !== "hidden" && +getComputedStyle(t).opacity > 0.05); if (!vis) { clr(); return; }
    const a = t.getBoundingClientRect(), base = a.top - (t.__mv || 0), over = a.left < r.right && a.right > r.left && base < r.bottom + 6; if (!over) { clr(); return; }
    const dlt = Math.round(r.bottom + 8 - base); if (t.__mv !== dlt) { t.__mv = dlt; if (fx) t.style.setProperty("top", Math.round(r.bottom + 8) + "px", "important"); else t.style.setProperty("margin-top", dlt + "px", "important"); } }); } catch (e) {} }, 250); /* V310.214c : talkie et objectif sous le bandeau de mission */
""" + a)
open(p, "w", encoding="utf-8").write(s); print("214c ok")
