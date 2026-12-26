#!/usr/bin/env python3
"""V310.324 · Affichage du haut de l'écran réécrit à chaque image (argent, heure, compteurs, objectif, boutons) même quand rien ne change
Mesuré au cloud en roulant sur l'avenue : 12 textes remplacés par image, puis retraduits, donc 1,5 à 3 mises en page par image.
Après : un texte identique au précédent n'est plus réécrit. Rien ne change à l'écran. Témoin : ?ecrit=0
Usage : python3 tools/patch_v310_324_hud.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const ECRIT = {" in s:
    print("déjà posé"); sys.exit(0)
a = "function updateHud(dt) {\n"
assert s.count(a) == 1
s = s.replace(a, """/* V310.324 : un texte d'écran identique au précédent n'est plus réécrit (il était remplacé puis retraduit à chaque image) · témoin ?ecrit=0 */
const ECRIT = { on: !/[?&]ecrit=0/.test(location.search), ok: 0, saut: 0 };
function ecritPose() { ECRIT.ok = 1; if (!ECRIT.on) return; try { const T = Object.getOwnPropertyDescriptor(Node.prototype, "textContent"), H = Object.getOwnPropertyDescriptor(Element.prototype, "innerHTML");
  const garde = (el, nom, D) => { let v0 = null, n0 = null, l0 = null, c0 = 0; Object.defineProperty(el, nom, { configurable: true, get() { return D.get.call(this); }, set(v) { v = v == null ? "" : String(v); if (v === v0 && LANG === l0 && this.firstChild === n0 && this.childNodes.length === c0) { ECRIT.saut++; return; } D.set.call(this, v); v0 = v; l0 = LANG; n0 = this.firstChild; c0 = this.childNodes.length; } }); };
  ["clock", "mult", "vMuscle", "vBiz", "vStatut", "vMind", "vSante", "mainT", "exitBtn", "scopeBtn", "jokerBtn"].forEach(id => { const e = $(id); if (e) garde(e, "textContent", T); }); const m = $("money"); if (m) garde(m, "innerHTML", H); } catch (e) {} }
function updateHud(dt) {
  if (!ECRIT.ok) ecritPose();
""")
open(f, "w", encoding="utf-8").write(s)
print("posé")
