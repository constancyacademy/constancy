#!/usr/bin/env python3
"""V310.324 · Appareils modestes (Thomas, 24.12.2026 à 16h28 : « 5,5 images par seconde sur téléphone et 10 sur ordinateur = pardon ? À régler d'office. »)
Mesuré au cloud, processeur freiné 4 fois, 844 x 390 : même endroit, 790 à 880 dessins sur un appareil rapide, 1 650 à 1 710 sur un lent.
1. Le tri des pièces cachées par les immeubles se mettait en veille 20 s dès qu'il coûtait plus de 3 ms, donc toujours sur un appareil lent, là où il rapporte le plus :
   il ne dort plus que s'il coûte plus que les dessins qu'il évite. Et il s'éteignait tout seul dès que la définition passait sous 0,83 (image de moins de 704 points de large),
   c'est-à-dire au dernier cran de la qualité automatique : sa grille suit maintenant la taille de l'image.
2. Sur téléphone, les décors construits après l'entrée en jeu partaient par tranches de 120 pièces, un maillage chacune : les tranches voisines sont réunies, comme sur ordinateur
   (30 000 sommets au plus). Et un autre chantier terminé pendant leur construction ne les fait plus partir une par une.
3. La liste des petits objets lointains se refait sur le temps libre : sur un appareil lent il n'y en a jamais, un petit morceau passe désormais à chaque image.
4. Sur un appareil sous 30 images par seconde (ordinateur ou téléphone), la carte graphique dit elle-même quelles pièces ne donnent aucun point à l'écran (requêtes de visibilité
   sur la boîte de chaque pièce, élargie selon la vitesse) : elles ne sont plus envoyées tant qu'elles restent cachées. Mesuré : 55 à 70 % des dessins en ville. ?vuq=0 pour couper,
   ?vuq=2 pour forcer. S'il ne fait rien gagner en 3 s, il se coupe tout seul.
5. Sur un appareil lent, les terres lointaines (relief, carte complète, campagne) mettaient plus de 3 minutes à se construire, 17 à 45 ms par image, pendant que le joueur roulait en ville :
   elles attendent qu'il s'arrête, ouvre la carte ou approche du bord de la ville (4 minutes d'attente au plus). Les parcelles de la campagne se construisent à 475 m au lieu de 900 m.
6. Carte graphique lente (le calcul n'est pas en cause) : le lissage des bords passe de 4 à 2 échantillons avant toute baisse de définition (• Testeur, iMac, 24.12 : 59,9 i/s au lieu de 54 à 59, image presque identique),
   retenu pour la visite suivante. Sous 22 i/s encore, il se coupe, seulement si l'essai de 4 s rapporte au moins 10 %, sinon il revient. ?msaa=N garde la main.
Rien ne change à l'image. Un appareil qui tient 60 images par seconde ne passe jamais par 1 et 3.
Témoin : ?modeste=0. Usage : python3 tools/patch_v310_324_modeste.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const MODEST" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

rep("function occEnd(t0, n) {", """/* V310.324 · APPAREILS MODESTES : gain estimé du tri par les immeubles = pièces cachées x coût mesuré d'un dessin (la moitié du calcul de l'image, répartie sur ses dessins) */
const MODEST = { on: !/[?&]modeste=0/.test(location.search) };
function occGain() { if (!MODEST.on || typeof loop === "undefined") return 0; const c = (renderer && renderer.info && renderer.info.render.calls) || 0; return OCC.avN * Math.min(0.5, (loop.cpu || 0) * 0.5 / Math.max(200, c)); }
function occEnd(t0, n) {""")
rep("if (OCC.ms > 3) { OCC.zz", "if (OCC.ms > Math.max(3, occGain())) { OCC.zz")
rep("let W = Math.round(Math.sqrt(14400 * asp)); W = W < 48 ? 48 : W > 256 ? 256 : W; let H = Math.round(14400 / W);", "const nC = MODEST.on ? Math.min(14400, pxW * pxH / 17) : 14400; let W = Math.round(Math.sqrt(nC * asp)); W = W < 48 ? 48 : W > 256 ? 256 : W; let H = Math.round(nC / W);")
rep("max: +((/[?&]flv=(\\d+)/.exec(location.search) || [])[1] || 120000)", "max: +((/[?&]flv=(\\d+)/.exec(location.search) || [])[1] || (TOUCH_DEV() ? 30000 : 120000))")
# les devantures et les détails se construisent pendant plusieurs dizaines de secondes sur un appareil lent : un autre lot terminé entre deux (voitures garées, zone) les faisait partir une par une
rep("async function flushLater() { const all = [...batches.entries()]; batches.clear();", """/* V310.324 : pièces mises de côté dans « lot » au lieu de la réserve commune, qu'un autre chantier peut vider à tout moment */
function lotPriv(lot, f) { if (!MODEST.on) return f(); const keep = [...batches.entries()]; batches.clear(); try { return f(); } finally { batches.forEach((B, k) => { const S = lot.get(k); if (S) { for (const g of B.list) S.list.push(g); } else lot.set(k, B); }); batches.clear(); keep.forEach(([k, B]) => batches.set(k, B)); } }
async function flushLater(lot) { const src = lot && lot.size ? lot : batches, all = [...src.entries()]; src.clear();""")
rep("BWS.lim = 30; for (const a of L) { try { shopFront3D(...a); } catch (e) {} await bwSlice(); } await flushLater();", "BWS.lim = 30; const lot = new Map(); for (const a of L) { try { lotPriv(lot, () => shopFront3D(...a)); } catch (e) {} await bwSlice(); } await flushLater(lot);")
rep("BWS.lim = 30; const t0 = performance.now(); for (let i = 0; i < Q.length; i++) { const e = Q[i]; Q[i] = null; try { if (e[0] === 0) addGeo(e[1], e[2], e[3], e[4], e[5], e[6], e[7], e[8], e[9], e[10], e[11]); else if (e[0] === 1) addModelGeo(e[1], e[2], e[3], e[4], e[5], e[6]); else addModelGeoTint(e[1], e[2], e[3], e[4], e[5], e[6], e[7]); } catch (er) {} if ((i & 3) === 3) await bwSlice(); } await flushLater();", "BWS.lim = 30; const t0 = performance.now(), lot = new Map(); for (let i = 0; i < Q.length; i++) { const e = Q[i]; Q[i] = null; try { lotPriv(lot, () => { if (e[0] === 0) addGeo(e[1], e[2], e[3], e[4], e[5], e[6], e[7], e[8], e[9], e[10], e[11]); else if (e[0] === 1) addModelGeo(e[1], e[2], e[3], e[4], e[5], e[6]); else addModelGeoTint(e[1], e[2], e[3], e[4], e[5], e[6], e[7]); }); } catch (er) {} if ((i & 3) === 3) await bwSlice(); } await flushLater(lot);")
rep("const Q = PKST.q.splice(0); Q.forEach(e => { try { if (addModelGeo(e[0], e[1], e[2], e[3], e[4], 1)) PKST.n++; } catch (er) {} }); flushLater()", "const Q = PKST.q.splice(0), lot = new Map(); lotPriv(lot, () => Q.forEach(e => { try { if (addModelGeo(e[0], e[1], e[2], e[3], e[4], 1)) PKST.n++; } catch (er) {} })); flushLater(lot)")
rep("const grp = FLG.on && !TOUCH_DEV();", "const grp = FLG.on && (MODEST.on || !TOUCH_DEV());")
rep("if (lim < 0.3) { if (t0 - last < 500) { travQ(run); return; } lim = 1; }", "if (lim < 0.3) { if (t0 - last < (MODEST.on && loop.cpu > 25 ? 100 : 500)) { travQ(run); return; } lim = MODEST.on && loop.cpu > 25 ? 2 : 1; }")
rep("  scene.onBeforeRender = function (r, sc, cam, rt) { const out = pb.apply(this, arguments); try { occShow(); if (OCC.on && cam === camera) occPass(r, cam); }", "  scene.onBeforeRender = function (r, sc, cam, rt) { const out = pb.apply(this, arguments); try { occShow(); if (OCC.on && cam === camera) { occPass(r, cam); vuqHide(r, cam); } }")
rep("  scene.onAfterRender = function () { try { occShow(); } catch (e) {}", '''  scene.onAfterRender = function (r, sc, cam) { try { occShow(); } catch (e) {} if (VUQ.act && cam === camera) try { vuqTest(r, cam); } catch (e) { VUQ.on = false; VUQ.act = 0; console.warn("vuq", e); }''')
rep("      o.layers.mask = 0; hid.push(o); n++; }\n    if (hit)", "      o.layers.mask = 0; it.qo = VUQ.fr; hid.push(o); n++; }\n    if (hit)")
rep("const bwSlice = (ms = 120) => { if (!BWS.lim) return performance.now() - BWS.t > ms ? bwYield() : null;", """/* V310.324 : appareil lent qui roule en ville : la construction des terres lointaines attend un arrêt, la carte ouverte ou le bord de la ville (4 minutes en tout) */
const bwAtt = () => { try { if (!MODEST.on || RGNL.done || !(loop.cpu > 25) || !bwMoving() || G.inside || (lcsI() === 7 && lcsOn()) || (BWS.att || 0) > 240000) return false; const c = G.onFoot ? G.me : G.car; return Math.max(Math.abs(c.x), Math.abs(c.z)) < HALF - 40; } catch (e) { return false; } };
const bwPause = () => new Promise(ok => { const w = () => { if (!bwAtt()) { BWS.t = performance.now(); BWS.end = 0; ok(); return; } BWS.att = (BWS.att || 0) + 250; setTimeout(w, 250); }; w(); });
const bwSlice = (ms = 120) => { if (!BWS.lim) return performance.now() - BWS.t > ms ? bwYield() : null; if (bwAtt()) return bwPause();""")
rep("let b = null, bd = 900;", "let b = null, bd = MODEST.on && loop.cpu > 25 ? CAMP.R + 260 : 900;")
rep("return function (sh, r) { if (own) own.call(this, sh, r); try { inj.call(this, sh); }", "return function (sh, r) { if (own) { own.call(this, sh, r); vuqSh(this, sh.vertexShader); } try { inj.call(this, sh); }")
rep("return function (sh, r) { if (own) own.call(this, sh, r); try { gfxInj.call(this, sh, r); }", "return function (sh, r) { if (own) { own.call(this, sh, r); vuqSh(this, sh.vertexShader); } try { gfxInj.call(this, sh, r); }")
rep("OCC.bz = 1; OCC.t = performance.now(); travS(scene, vis, fin); }", "OCC.bz = 1; OCC.t = performance.now(); OCC.vis = vis; travS(scene, vis, fin); }")
rep("        else if (DESK && PF.pr > Math.max(lo, 1.4) + 0.01 && (loop.cpu || 0) < 12.5) {", "        else if (msaaPas(PF, fps, DESK)) { }\n        else if (DESK && PF.pr > Math.max(lo, 1.4) + 0.01 && (loop.cpu || 0) < 12.5) {")
rep("PF.good = fps > (TEL_ && PF.c30 ? 29 : 58.5) ? (PF.good || 0) + 1 : 0;", "PF.good = fps > (TEL_ && PF.c30 ? 29 : 58.5) ? (PF.good || 0) + 1 : 0; msaaJuge(fps);")
rep("rt.samples = PXL.ms > 0 ? PXL.ms : PHONE ? 2 : 4;", "rt.samples = PXL.ms > 0 ? PXL.ms : PHONE ? 2 : MSA.memo() ? 2 : 4;")
rep("TOI.rt.samples = 4;", "TOI.rt.samples = MSA.n === undefined ? 4 : Math.max(1, MSA.n);")
rep("function vitA() {", """/* V310.324 · lissage des bords selon la carte graphique (appareils lents seulement) */
const MSA = { n: undefined, t: 0, f: 0, no: 0, memo: () => { try { return MODEST.on && PXL.ms < 0 && localStorage.getItem("cstMsaa") === "2"; } catch (e) { return false; } } };
function msaaSet(n) { const C = FXR.comp; if (!C) return; MSA.n = n; for (const rt of [C.renderTarget1, C.renderTarget2]) if (rt && rt.samples !== undefined && rt.isWebGLMultisampleRenderTarget) { rt.dispose(); rt.samples = n; } if (TOI.rt) { TOI.rt.dispose(); TOI.rt = null; } }
function msaaPas(PF, fps, desk) { if (!MODEST.on || PXL.ms >= 0 || !FXR.comp || !renderer.capabilities.isWebGL2 || MSA.t || (loop.cpu || 0) > 600 / Math.max(1, fps)) return false; const cur = FXR.comp.renderTarget1.samples; if (cur === undefined) return false;
  if (!G.playT0 || performance.now() - G.playT0 < 12000) return false; /* un démarrage chargé n'est pas une carte lente */
  if (desk && cur > 2) { MSA.m0 = fps; MSA.mt = performance.now(); msaaSet(2); PF.noTrial = 1; try { stat("lissage-2"); } catch (e) {} return true; }
  if (cur > 0 && fps < 22 && !MSA.no && ((G.viewK || 1) < 0.6 || (PF.skip && PF.skip.vk))) { MSA.t = performance.now(); MSA.f = fps; MSA.p = cur; msaaSet(0); PF.noTrial = 1; return true; } return false; }
function msaaJuge(fps) { if (MSA.mt && performance.now() - MSA.mt > 8000) { MSA.mt = 0; if (fps > MSA.m0 + 1.5) try { localStorage.setItem("cstMsaa", "2"); } catch (e) {} } if (!MSA.t || performance.now() - MSA.t < 4000) return; MSA.t = 0; if (fps < MSA.f * 1.1) { MSA.no = 1; msaaSet(MSA.p); } else try { stat("lissage-0"); } catch (e) {} }
function vitA() {""")
rep("function occInit() {", open(__file__.rsplit("/", 1)[0] + "/vuq.js", encoding="utf-8").read() + "function occInit() {")
open(f, "w", encoding="utf-8").write(s); print("posé")
