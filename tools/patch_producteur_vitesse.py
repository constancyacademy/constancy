# V310.323 · • Producteur · Effet de vitesse à chaque accélération (retour de Thomas du 23.12.2026 à 19h26 : « Pourquoi on le met une fois sur deux ? »)
#   Ce qui le coupait : 1. La qualité automatique éteint le halo, et le flou de vitesse partait avec lui. 2. Il ne commençait qu'à 61 km/h : Une accélération en ville ou un véhicule lent n'en avait jamais. 3. Téléphone à la verticale : Il ne touchait que le haut et le bas de l'image, on ne le voyait presque pas.
#   Maintenant : Il suit l'accélération dès 18 km/h (voiture, moto, tous les véhicules au sol et sur l'eau), et il reste quand le halo est éteint (même flou allégé, sans calcul du halo).
#   À vitesse stable, le dosage validé (V310.289) ne change pas. Le tremblement de la caméra ne change pas. 0 objet dessiné en plus.
#   Garde du 60 i/s : Halo éteint, si l'effet fait passer l'appareil de moins de 19 ms à plus de 24 ms par image, il est coupé pour la partie, pas une fois sur deux.
#   Coupure : ?vitesse=0 (comme avant)
# usage : python3 tools/patch_producteur_vitesse.py index.html · à passer après tools/patch_v310_322_flou.py · rejouable
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const VIT = {" in s: print("effet de vitesse : déjà en place"); sys.exit(0)
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:110]); s = s.replace(a, b)
rep("const SPD = { k: 0, s: 0 };\nfunction spdK() {", """const SPD = { k: 0, s: 0, b: 0 };
const VIT = { on: !/[?&]vitesse=0/.test(location.search), v: 0, t: 0, a: 0, err: 0, cut: 0, e0: 0, e1: 0, n: 0, tf: 0 };
function vitAcc(ok) { /* part de l'effet due à l'accélération, de 0 à 0,8 (0,95 avec le turbo) */ const now = performance.now(), dt = (now - VIT.t) / 1000, v = Math.abs(G.car.v || 0); if (!ok || dt > 0.25) { VIT.t = now; VIT.v = v; VIT.a = 0; return 0; } if (dt > 0.03) { const g = clamp((v - VIT.v) / dt / 4.5, 0, 1); VIT.a += (g - VIT.a) * Math.min(1, dt * 7); VIT.v = v; VIT.t = now; } const r = clamp((v - 5) / 8, 0, 1); return Math.max(VIT.a * 0.8, G.tbOn ? 0.95 : 0) * r; }
function vitA() { const a = innerWidth / Math.max(1, innerHeight); return VIT.on ? Math.max(1.2, a) : a; } /* écran vertical : les côtés sont étirés aussi, avant l'effet ne touchait que le haut et le bas */
function vitSeul(gu) { /* halo éteint : scène, copie réduite, étirement, image finale · jamais le calcul du halo */ const C = FXR.comp, rb = FXR.rb, rt = C.renderTarget1; grSet(gu ? 2 : 0); rb.uniforms.uK.value = SPD.k; rb.uniforms.uA.value = vitA(); try { cullInst(camera); } catch (e) {} renderer.setRenderTarget(rt); renderer.clear(); renderer.render(scene, camera); rb.draw(renderer, rt.texture, null, 0); renderer.setRenderTarget(null); }
function vitGarde(f) { const now = performance.now(), d = now - VIT.tf; VIT.tf = now; if (!(d > 0 && d < 120)) return; if (!f) { VIT.e0 += (d - VIT.e0) * (VIT.e0 ? 0.02 : 1); return; } VIT.e1 += (d - VIT.e1) * (VIT.e1 ? 0.02 : 1); if (++VIT.n > 240 && VIT.e0 && VIT.e0 < 19 && VIT.e1 > 24) VIT.cut = 1; }
function spdK() {""")
rep("  SPD.k += (want - SPD.k) * 0.12; if (SPD.k < 0.002) SPD.k = 0; return SPD.k; }",
    """  if (!VIT.on) { SPD.k += (want - SPD.k) * 0.12; if (SPD.k < 0.002) SPD.k = 0; return SPD.k; }
  SPD.b += (want - SPD.b) * 0.12; if (SPD.b < 0.002) SPD.b = 0; /* vitesse seule : le tremblement de la caméra, inchangé */
  let w2 = want; try { w2 = Math.max(want, vitAcc(G.started && !G.onFoot && G.ride && G.ride.kind !== "none" && !isPlane(G.ride.kind) && !window.__camK && !(CINE && CINE.on) && !(M3 && M3.on) && !G.inside && !(MIR && MIR.on))); } catch (e) {}
  SPD.k += (w2 - SPD.k) * 0.12; if (SPD.k < 0.002) SPD.k = 0; return SPD.b; }""")
rep("  try { if (renderer.getRenderTarget()) renderer.setRenderTarget(null); try { cullInst(camera); } catch (e) {} try { const tn = performance.now(); snowTick(",
    """  if (VIT.on && !FXR.on && !VIT.err) { const f = !VIT.cut && SPD.k > 0.01 && FXR.comp && FXR.rb && FXR.rb.lite && !MIR.on && !(DREAM && DREAM.on) && !G.inside && !G.map3d && !NOIR.fix; vitGarde(f); if (f) { try { const tn = performance.now(); snowTick(Math.min(0.1, (tn - (SNOW.t0 || tn)) / 1000)); SNOW.t0 = tn; } catch (e) {} try { vitSeul(gu); mmglDraw(); noirTest(); return; } catch (e) { VIT.err = 1; try { grSet(0); renderer.setRenderTarget(null); } catch (e2) {} } } } /* V310.323 : l'effet de vitesse ne dépend plus du halo */
  try { if (renderer.getRenderTarget()) renderer.setRenderTarget(null); try { cullInst(camera); } catch (e) {} try { const tn = performance.now(); snowTick(""")
rep("FXR.rb.uniforms.uA.value = innerWidth / Math.max(1, innerHeight); }", "FXR.rb.uniforms.uA.value = vitA(); }")
open(p, "w", encoding="utf-8").write(s); print("effet de vitesse : posé")
