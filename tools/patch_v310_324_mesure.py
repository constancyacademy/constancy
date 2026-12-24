#!/usr/bin/env python3
"""V310.324 · MESURE1 · Images par seconde chez les joueurs : une mesure qui ne peut plus noter lent un jeu fluide
Thomas, 24.12 19h52 : « 9 images par seconde, c'est pas possible […] c'est tes analyses qui ne sont pas bonnes. »
Prouvé au cloud (tools/banc_developpeur/ifps.js) : dans la page d'une plateforme, si le joueur fait défiler le jeu hors de l'écran, le navigateur arrête les images sans dire que l'onglet est caché. L'ancienne mesure comptait ce temps : 1,9 i/s notée pour un jeu à 47.
Après :
· 3 mesures de 10 s : 20 s, 1 min et 3 min après l'entrée en jeu (avant : 40 s et 3 min).
· Une pause du navigateur (plus de 1,5 s sans image alors que la page vit encore, ou jeu hors de l'écran) est retirée du temps et comptée à part. Un vrai blocage du jeu reste compté.
· Moyenne, image médiane et pire 5 %.
Lignes (40 caractères au plus, rien de personnel) :
  gpu-<pc|tel>-<20|60|180>-f<moyenne>-m<médiane>-w<pire 5 %>-z<pauses>-v<1 toujours visible>-b<zones en file>[t : terres pas finies]-d<dessins>
  mat-<pc|tel>-f<moyenne à 1 min>-<largeur>x<hauteur>x<densité>-i<1 dans un cadre>-e<1 écran bridé à 30>-<carte graphique>
ecran-email-<1, 2… ou lieu> et email-plus-tard[-<lieu>] : une fois par partie.
fps- = 1 min, fps3m- = 3 min (mêmes noms qu'avant), fps20- = 20 s.
Usage : python3 tools/patch_v310_324_mesure.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "FPSM.TT" in s:
    print("déjà posé"); sys.exit(0)

def entre(a, b, neuf):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    i = s.index(a); j = s.index(b, i); s = s[:i] + neuf + s[j:]

entre("function fpsMeasure(dt) {", "/* V310.315 · mesure joueurs enrichie", r"""/* V310.324 (MESURE1) : voir tools/patch_v310_324_mesure.py */ FPSM.TT = [20000, 60000, 180000];
function fpsmVoir() { if (FPSM.io) return; FPSM.io = 1; FPSM.vr = 1; try { new IntersectionObserver(L => { FPSM.vr = L[L.length - 1].intersectionRatio; if (FPSM.vr < 0.5) FPSM.v0 = 1; }, { threshold: [0, 0.25, 0.5, 0.75] }).observe(cv); } catch (e) {} setInterval(() => { if (FPSM.t0) FPSM.tk = (FPSM.tk || 0) + 1; }, 250); }
function fpsMeasure(dt) { const now = performance.now(); if (FPSM.k > 2 || DIAG.on || G.mode !== "play" || !G.playT0 || document.hidden || G.map3d) { FPSM.t0 = 0; fpsmWrap(0); return; } if (now - G.playT0 < FPSM.TT[FPSM.k]) return; if (FPSM.k < 2 && now - G.playT0 > FPSM.TT[FPSM.k + 1]) { FPSM.k++; FPSM.t0 = 0; return; } fpsmVoir();
  if (!FPSM.t0) { FPSM.t0 = FPSM.lt = now; FPSM.n = FPSM.bq = FPSM.lg = FPSM.sp = FPSM.dc = FPSM.z = FPSM.v0 = FPSM.tk = 0; FPSM.iv = []; if (FPSM.vr < 0.5) FPSM.v0 = 1; fpsmWrap(1); return; }
  const iv = now - FPSM.lt, vit = FPSM.tk; FPSM.lt = now; FPSM.tk = 0; if (iv > 1500 && (vit >= 3 || FPSM.vr < 0.5)) { FPSM.z++; FPSM.t0 += iv; return; } /* le navigateur a arrêté les images, pas le jeu */
  FPSM.n++; FPSM.iv.push(iv); FPSM.bq = Math.max(FPSM.bq, DEFER.q.length); if (iv > 100) FPSM.lg++; FPSM.sp += typeof G6 !== "undefined" ? G6.n : 1; if (now - FPSM.t0 < 10000) return;
  const f = FPSM.n / ((now - FPSM.t0) / 1000), b = f >= 52 ? 60 : f >= 38 ? 45 : f >= 26 ? 30 : 20, fine = !!(window.matchMedia && matchMedia("(pointer:fine)").matches), pr = renderer ? renderer.getPixelRatio() : 0; try { stat(["fps20-", "fps-", "fps3m-"][FPSM.k] + (fine ? "pc" : "tel") + "-" + b + "-pr" + pr.toFixed(2)); } catch (e) {} window.__fpsM = (window.__fpsM || []).concat([{ f: +f.toFixed(1), pr, dpr: devicePixelRatio, w: innerWidth, h: innerHeight }]); fpsmWrap(0); try { fpsDetail(f, fine); } catch (e) {} FPSM.k++; FPSM.n = 0; FPSM.t0 = 0; }
""")
entre("function fpsDetail(f, fine) {", "\nconst FPSL = {", r"""function fpsDetail(f, fine) { const n = Math.max(1, FPSM.n), I = FPSM.iv.slice().sort((a, b) => a - b), i7 = q => Math.min(99, Math.round(1000 / Math.max(1, I[Math.min(I.length - 1, Math.floor(I.length * q))] || 1000))), d = fine ? "pc" : "tel", L = ["gpu-" + d + "-" + FPSM.TT[FPSM.k] / 1000 + "-f" + Math.round(f) + "-m" + i7(0.5) + "-w" + i7(0.95) + "-z" + Math.min(9, FPSM.z) + "-v" + (FPSM.v0 ? 0 : 1) + "-b" + Math.min(9, FPSM.bq) + (RGNL.r && !RGNL.done ? "t" : "") + "-d" + Math.round(FPSM.dc / n / 50) * 50];
  if (FPSM.k === 1) { let cadre = 1; try { cadre = window.top === window ? 0 : 1; } catch (e) {} L.push("mat-" + d + "-f" + Math.round(f) + "-" + window.screen.width + "x" + window.screen.height + "x" + Math.round(devicePixelRatio) + "-i" + cadre + "-e" + (loop.pf && loop.pf.c30 ? 1 : 0) + "-" + fpsGpu().n); }
  for (let nm of L) { nm = nm.slice(0, 40).replace(/-+$/, ""); window.__fpsD = nm; try { if (window.__stats.length < 400) window.__stats.push(nm); } catch (e) {} if (NOSTAT || !onWeb || TESTACC() || !VERIFY_URL) continue; fetch(VERIFY_URL + "?action=ev&e=" + encodeURIComponent(nm) + "&s=" + encodeURIComponent(SRC || "direct") + devQ(), { mode: "no-cors", keepalive: true, cache: "no-store" }).catch(() => {}); } }""")
# écran e-mail : étapes renvoyées au tableau (elles ne partaient plus que dans GoatCounter depuis la V310.298)
a = "function mesHit(name) { try { if (!VERIFY_URL || !/^(fps|"
assert s.count(a) == 1, s.count(a)
s = s.replace(a, a + "ecran-email-|email-plus-tard|")
open(f, "w", encoding="utf-8").write(s)
print("posé")
