# V310.232a (Thomas, 8/12 16h44, référence fr.y8.com/games/funky_animal_rush) : flou de vitesse sur les côtés quand on accélère, le centre reste net
# · ordinateur : vrai flou (backdrop-filter) masqué au centre + traits de vitesse · téléphone : traits de vitesse seulement (aucun flou plein écran, budget de dessin)
# · monte à partir de ≈ 70 km/h, plein vers 150 km/h, plus fort quand on accélère, retombe en douceur · jamais à pied, sur la carte 3D ni pendant une cinématique
# · tout en CSS composité (opacité, rotation) : aucun coût dans la scène 3D · stat flou-vitesse-<pc|tel> une fois · ?flou=0 pour couper
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "spdFx" not in s
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep('#adapt{position:fixed;inset:0;pointer-events:none;opacity:0;transition:opacity .25s linear}',
    '#adapt{position:fixed;inset:0;pointer-events:none;opacity:0;transition:opacity .25s linear}\n'
    '#spdFx{position:fixed;inset:0;pointer-events:none;visibility:hidden;overflow:hidden}#spdFx>i{position:absolute;inset:0;display:block}'
    '#spdFx .b{-webkit-backdrop-filter:blur(11px);backdrop-filter:blur(11px);-webkit-mask-image:radial-gradient(ellipse 60% 56% at 50% 55%,transparent 42%,#000 88%);mask-image:radial-gradient(ellipse 60% 56% at 50% 55%,transparent 42%,#000 88%)}'
    '#spdFx .l{left:-25%;top:-25%;width:150%;height:150%;inset:auto;background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(255,255,255,0) 0deg 2.6deg,rgba(255,255,255,.3) 2.8deg 3.2deg,rgba(255,255,255,0) 3.3deg 6.1deg);'
    '-webkit-mask-image:radial-gradient(ellipse 40% 38% at 50% 50%,transparent 50%,rgba(0,0,0,.9) 80%,#000 100%);mask-image:radial-gradient(ellipse 40% 38% at 50% 50%,transparent 50%,rgba(0,0,0,.9) 80%,#000 100%);will-change:transform}')
F = r'''/* V310.232a · flou de vitesse sur les côtés (référence funky_animal_rush) */
const SPD = { el: null, b: null, l: null, k: 0, o: -1, rot: 0, t: 0, st: 0, off: /[?&]flou=0\b/.test(location.search), pc: (() => { try { return !matchMedia("(pointer:coarse)").matches; } catch (e) { return true; } })() };
function spdInit() { if (SPD.el || SPD.off) return; const a = document.getElementById("adapt"); if (!a) return; const d = document.createElement("div"); d.id = "spdFx"; d.setAttribute("aria-hidden", "true");
  if (SPD.pc) { SPD.b = document.createElement("i"); SPD.b.className = "b"; d.appendChild(SPD.b); } SPD.l = document.createElement("i"); SPD.l.className = "l"; d.appendChild(SPD.l); a.after(d); SPD.el = d; }
function spdTick(now) { requestAnimationFrame(spdTick); if (SPD.off) return; const dt = SPD.t ? Math.min(0.25, (now - SPD.t) / 1000) : 0.016; SPD.t = now;
  let want = 0; try { const c = G.car; if (G.playT0 && c && !G.onFoot && !G.map3d && !(typeof CINE === "object" && CINE.on) && !document.hidden) { const kmh = Math.abs(c.v) * 3.6; want = Math.min(1, Math.max(0, (kmh - 60) / 70)) * ((c.acc || 0) > 0.5 ? 1 : 0.7); } } catch (e) {}
  SPD.k += (want - SPD.k) * Math.min(1, dt * (want > SPD.k ? 2.2 : 3.5)); if (SPD.k < 0.004) SPD.k = 0;
  if (SPD.k > 0.2) { SPD.ft = (SPD.ft || 0.016) * 0.9 + dt * 0.1; if (SPD.ft > 0.034) { SPD.off = true; try { SPD.el && SPD.el.remove(); } catch (e) {} SPD.el = null; try { stat("flou-coupe-lent"); } catch (e) {} return; } } /* machine lente (moins de 30 i/s) : effet coupé pour la partie, la fluidité passe avant */
  if (SPD.k > 0 && !SPD.el) spdInit(); if (!SPD.el) return; const o = Math.round(SPD.k * 50) / 50; if (o !== SPD.o) { SPD.o = o; SPD.el.style.visibility = o > 0 ? "visible" : "hidden"; SPD.l.style.opacity = o; if (SPD.b) SPD.b.style.opacity = Math.min(1, o * 1.25); /* jamais d'opacité sur le parent : elle couperait le flou (backdrop-filter) */ if (o > 0.4 && !SPD.st) { SPD.st = 1; try { stat("flou-vitesse-" + (SPD.pc ? "pc" : "tel")); } catch (e) {} } }
  if (SPD.k > 0) { SPD.rot = (SPD.rot + 2.9 + Math.random() * 0.6) % 6.1; SPD.l.style.transform = "rotate(" + SPD.rot.toFixed(2) + "deg) scale(" + (1 + SPD.k * 0.06).toFixed(3) + ")"; } }
requestAnimationFrame(spdTick); window.__SPD = () => SPD; /* pour tests/flou_vitesse.js */
'''
rep('function snowPouf(k) {', F + 'function snowPouf(k) {')
open(p, "w", encoding="utf-8").write(s); print("232a ok")
