# V310.315 · banc d'essai ?diag=1 à VUE FIXE + mesure joueurs enrichie · base main-315 (avec G6)
#   A · Banc : la voiture est posée en (−6, −413), cap 0, commandes ignorées, heure figée (?dh=12 ou ?dh=23 pour la forcer), 13 réglages de 1,5 s + 5 s :
#       base · def1 · def05 · sanshalo (halo et composer coupés : rendu direct) · sansfiltre (filtre CSS de couleur ôté) · sansombres · sanspietons · sansvehicules · sansdecor · sansseries · rien · sanscalcul · base2
#       Par réglage : i/s, % d'images lentes, calcul, rendu, dessins réels, définition, temps de jeu / temps réel, pas G6. Panneau en haut à droite, window.__diag, étapes diag-<réglage>-… (source fpstest).
#       Les objets sont cachés par un accesseur posé sur « visible » (le jeu peut écrire dedans sans les remontrer, sa dernière valeur est rendue à la fin) : plus de remise à chaque image, plus de trou.
#       Défaut du banc 314 corrigé : la nuit, il rallumait les ombres du soleil pendant toute la mesure (une passe d'ombre que le jeu n'a pas la nuit).
#   B · Joueurs : une 2e étape de détail par partie, à la mesure de 40 s : fpsd-<pc|tel>-f<i/s à 5 près>-d<dessins à 50 près>-s<pas G6 ×10>-b<0|1 file de construction non vide>-h<images de plus de 100 ms>-sw<0|1 rendu logiciel>-<carte graphique>
#       Envoyée au tableau par le même canal que les étapes fps (action=ev, e=<nom>, s=<source de la visite>). Les noms fps-pc-… et fps-tel-… ne changent pas.
# usage : python3 tools/patch_v310_315_banc.py index.html
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# 1 · « sanscalcul » : la boucle des petits pas est sautée, le compteur et le banc tournent quand même
rep("  G6.n = n6; G6.fn++; G6.sn += n6; G6.an += (n6 - G6.an) * 0.05; FPSL.pas = G6.an;\n",
    "  G6.n = n6; G6.fn++; G6.sn += n6; G6.an += (n6 - G6.an) * 0.05; FPSL.pas = G6.an;\n"
    "  if (DIAG.nc) { n6 = 0; try { fpsTick(dt); } catch (e) {} } /* V310.315 · banc ?diag=1, réglage « sanscalcul » : seul le rendu tourne */\n")

# 2 · le rendu ne recache plus rien (les objets cachés le sont par un accesseur)
rep("if (DIAG.hid.length) for (const h of DIAG.hid) h[0].visible = false; /* V310.315 */ R0.call(this, a, b);", "R0.call(this, a, b);")

# 3 · mesure joueurs : dessins, file de construction, à-coups, pas G6 pendant les 10 s
rep('if (FPSM.k > 1 || G.mode !== "play" || !G.playT0 || document.hidden || G.map3d) { FPSM.n = 0; FPSM.t0 = 0; return; }',
    'if (FPSM.k > 1 || G.mode !== "play" || !G.playT0 || document.hidden || G.map3d) { FPSM.n = 0; FPSM.t0 = 0; fpsmWrap(0); return; }')
rep("if (!FPSM.t0) { FPSM.t0 = now; FPSM.n = 0; return; } FPSM.n++; if (now - FPSM.t0 < 10000) return;",
    "if (!FPSM.t0) { FPSM.t0 = now; FPSM.n = 0; FPSM.bq = FPSM.lg = FPSM.sp = FPSM.dc = 0; FPSM.lt = now; fpsmWrap(1); return; } FPSM.n++; if (DEFER.q.length) FPSM.bq++; if (now - FPSM.lt > 100) FPSM.lg++; FPSM.lt = now; FPSM.sp += typeof G6 !== \"undefined\" ? G6.n : 1; if (now - FPSM.t0 < 10000) return;")
rep("window.__fpsM = (window.__fpsM || []).concat([{ f: +f.toFixed(1), pr, dpr: devicePixelRatio, w: innerWidth, h: innerHeight }]); FPSM.k++; FPSM.n = 0; FPSM.t0 = 0; }\n",
    "window.__fpsM = (window.__fpsM || []).concat([{ f: +f.toFixed(1), pr, dpr: devicePixelRatio, w: innerWidth, h: innerHeight }]); fpsmWrap(0); if (!FPSM.k) try { fpsDetail(f, fine); } catch (e) {} FPSM.k++; FPSM.n = 0; FPSM.t0 = 0; }\n"
    + r'''/* V310.315 · mesure joueurs enrichie (Producteur 22.12 : médiane des joueurs à 15 i/s, cause inconnue) : pendant les 10 s de la mesure seulement, les dessins réels de chaque image sont comptés (le rendu est habillé puis rendu tel quel) · une étape de détail par partie, à la 1re mesure, envoyée au tableau par le canal des étapes fps */
function fpsmWrap(on) { try { if (on) { if (FPSM.R0 || FPSM.stay || !renderer) return; const R0 = FPSM.R0 = renderer.render; FPSM.W = renderer.render = function (a, b) { R0.call(this, a, b); FPSM.dc += this.info.render.calls; }; } else if (FPSM.R0) { if (renderer.render === FPSM.W) renderer.render = FPSM.R0; else FPSM.stay = 1; /* un autre habillage est venu par-dessus : le nôtre reste dessous, il ne fait que compter */ FPSM.R0 = null; } } catch (e) {} }
function fpsDetail(f, fine) { const n = Math.max(1, FPSM.n), g = diagGpu(), sw = /swiftshader|llvmpipe|softpipe|software|basic_render/.test(g) ? 1 : 0, nm = "fpsd-" + (fine ? "pc" : "tel") + "-f" + Math.round(f / 5) * 5 + "-d" + Math.round(FPSM.dc / n / 50) * 50 + "-s" + Math.round(FPSM.sp / n * 10) + "-b" + (FPSM.bq ? 1 : 0) + "-h" + Math.min(99, FPSM.lg) + "-sw" + sw + "-" + g;
  window.__fpsD = nm; try { if (window.__stats.length < 400) window.__stats.push(nm); } catch (e) {} if (NOSTAT || !onWeb || TESTACC() || !VERIFY_URL) return; fetch(VERIFY_URL + "?action=ev&e=" + encodeURIComponent(nm) + "&s=" + encodeURIComponent(SRC || "direct") + devQ(), { mode: "no-cors", keepalive: true, cache: "no-store" }).catch(() => {}); }
''')

# 4 · le banc : bloc entier remplacé (de l'en-tête V310.314 à fpsLog)
A, B = "/* V310.314 · banc d'essai ?diag=1", "function fpsLog(f)"
assert s.count(A) == 1 and s.count(B) == 1, (s.count(A), s.count(B)); i0, i1 = s.index(A), s.index(B); old = s[i0:i1]
for f in ("const DIAG = {", "const DIAG_K = [", "function diagGpu()", "function diagApply(k)", "function diagShow(t)", "function diagFrame(iv)"): assert old.count(f) == 1, f
gpu = re.search(r"^function diagGpu\(\).*$", old, re.M).group(0); show = re.search(r"^function diagShow\(t\).*$", old, re.M).group(0)
assert show.count("max-width:70vw") == 1; show = show.replace("max-width:70vw", "max-width:96vw")
NEW = r'''/* V310.314 · banc d'essai ?diag=1 · V310.315 : À VUE FIXE (le banc du 22.12 n'a rien prouvé : la vue bougeait, et « sansvehicules » comme « sanspietons » ne retiraient presque rien) · la voiture est posée en (−6, −413), cap au nord, commandes ignorées, heure figée (?dh=12 ou ?dh=23 pour la forcer) · chaque réglage 5 s après 1,5 s de mise en place · tout est rendu à la fin */
const DIAG = { on: /[?&]diag=1/.test(location.search), st: 0, i: 0, t0: 0, n: 0, nl: 0, c: 0, r: 0, d: 0, ms: 0, gt: 0, sp: 0, rs: 0, res: [], el: null, snap: null, hid: [], nc: false, X: -6, Z: -413, H: 0, day0: 0, dawn0: 0 };
const DIAG_K = ["base", "def1", "def05", "sanshalo", "sansfiltre", "sansombres", "sanspietons", "sansvehicules", "sansdecor", "sansseries", "rien", "sanscalcul", "base2"];
@GPU@
/* cacher sans toucher à l'état du jeu : un accesseur sur « visible » répond « caché » et garde la dernière valeur écrite par le jeu, rendue telle quelle à la fin du réglage */
function diagHide(o) { if (!o || !o.isObject3D || o.__dgh) return; try { o.__dv = o.visible; Object.defineProperty(o, "visible", { configurable: true, enumerable: true, get() { return false; }, set(v) { this.__dv = v; } }); o.__dgh = 1; DIAG.hid.push(o); } catch (e) {} }
function diagUnhide() { for (const o of DIAG.hid) { try { const v = o.__dv; delete o.visible; o.visible = v; } catch (e) {} delete o.__dv; delete o.__dgh; } DIAG.hid = []; }
function diagScan(k) { /* les objets du réglage (rappelé en fin de mise en place pour ceux apparus entre-temps) */
  if (k === "sanspietons") scene.traverse(o => { if (!o.isSkinnedMesh) return; let top = o, hum = null; for (let q = o; q && q !== scene; q = q.parent) { if (q === meMesh || q === carMesh) return; if (!hum && (HUMANS.has(q) || (q.userData && q.userData.q))) hum = q; top = q; } if (!hum) { let nn = 0; top.traverse(() => { nn++; }); hum = nn <= 400 ? top : o.parent || o; } diagHide(hum); }); /* la racine de chaque être animé (corps, cheveux, ombre de contact, accessoires), sauf le joueur */
  else if (k === "sansvehicules") { traffic.forEach(a => diagHide(a.mesh)); rentals.forEach(r => diagHide(r.mesh)); for (const g in PARK3D.G) { const P3 = PARK3D.G[g]; diagHide(P3.box); (P3.sets || []).forEach(q => q.parts.forEach(m => diagHide(m))); } (DK.cars || []).forEach(c => diagHide(c.m)); (RDX.cars || []).forEach(c => diagHide(c.m || c.mesh)); diagHide(carMesh); if (G.parked) diagHide(G.parked.mesh); for (const o of scene.children) if (o.userData && o.userData.isCar) diagHide(o); ["head", "tail", "beam", "blink", "agl"].forEach(n => diagHide(CARL[n])); }
  else if (k === "sansdecor") CHUNKS.forEach(m => diagHide(m));
  else if (k === "sansseries") scene.traverse(o => { if (o.isInstancedMesh) diagHide(o); }); }
function diagApply(k) { const S = DIAG.snap; diagUnhide(); DIAG.nc = false; DIAG.rs = 0; camera.layers.mask = S.lay;
  if (S.sh) { for (const m of SUNSH.cast) m.castShadow = SUNSH.act; renderer.shadowMap.autoUpdate = SUNSH.act; if (SUNSH.act) renderer.shadowMap.needsUpdate = true; } /* l'état normal du moment : ombres du soleil le jour, aucune la nuit (le banc 314 les rallumait la nuit) */
  renderer.setPixelRatio(k === "def1" ? Math.min(1, S.pr) : k === "def05" ? Math.min(0.5, S.pr) : S.pr); FXR.on = k === "sanshalo" ? false : S.fx; cv.classList.toggle("nograde", k === "sansfiltre" ? true : S.ng); G.viewK = S.vk; try { fxSize(); } catch (e) {}
  if (k === "sansombres" && S.sh) { for (const m of SUNSH.cast) m.castShadow = false; renderer.shadowMap.autoUpdate = false; }
  if (k === "rien") camera.layers.mask = 0; /* plus aucun objet dessiné : coût fixe de l'image (calcul du jeu, parcours de la scène, passes du halo) */ if (k === "sanscalcul") DIAG.nc = true; diagScan(k); }
@SHOW@
function diagHead() { const S = DIAG.snap; return shT("Banc à vue fixe", "Fixed-view benchmark") + " (" + DIAG.X + ", " + DIAG.Z + ") · " + hourNow().toFixed(1) + " h · " + shT("ombres ", "shadows ") + (S.cut ? shT("coupées avant le banc", "cut before the bench") : !S.sh ? shT("non", "off") : SUNSH.act ? shT("oui", "on") : shT("non (nuit)", "off (night)")) + "\n"; }
function diagFrame(iv) { const now = performance.now();
  if (DIAG.st === 0) { if (G.mode !== "play" || !G.playT0) return; G.idle = 0; const el0 = (now - G.playT0) / 1000, w = Math.max(30 - el0, DEFER.q.length && el0 < 90 ? 1 : 0, CINE.on || G.map3d || G.inside || G.entering ? 1 : 0); if (w > 0) { /* et après les constructions de fond */ diagShow(shT("Banc d'essai dans " + Math.ceil(w) + " s\nLa voiture sera posée au point de mesure.\nNe touche plus à rien (1 min 30).", "Benchmark in " + Math.ceil(w) + " s\nThe car will be moved to the test spot.\nHands off (1 min 30).")); return; }
    const c = G.onFoot ? G.me : G.car; DIAG.snap = { pr: renderer.getPixelRatio(), fx: !!FXR.on, ng: cv.classList.contains("nograde"), vk: G.viewK || 1, sh: !!(SUNSH.on && !SUNSH.cut), cut: !!SUNSH.cut, lay: camera.layers.mask, x: c.x, z: c.z, h: c.h, day: P.dayT, dawn: G.dawn || 0, ns: P.nightStart, auto: window.__auto, virt: window.__virtOn };
    const mh = /[?&]dh=([\d.]+)/.exec(location.search); if (mh) { P.nightStart = false; G.dawn = 0; P.dayT = (((+mh[1] - 8) % 24) + 24) % 24 * DAY_SECONDS / 24; } /* heure forcée pour le banc, rendue à la fin */
    DIAG.day0 = P.dayT; DIAG.dawn0 = G.dawn || 0; window.__virtOn = true; window.__auto = () => ({ fwd: 0, side: 0, brake: true }); /* commandes ignorées */ c.x = DIAG.X; c.z = DIAG.Z; c.h = DIAG.H; c.v = 0; G.snapCam = true; DIAG.st = 1; DIAG.i = 0; DIAG.t0 = now + 2500; /* la 1re mise en place dure 4 s (heure, caméra) */ diagApply(DIAG_K[0]); return; }
  if (DIAG.st !== 1) return; G.idle = 0; /* ni police ni dino pendant la mesure */ SUNSH.slow = 0; /* les ombres ne se coupent pas en cours de banc */ G.saveTimer = 0; { const c = G.onFoot ? G.me : G.car; c.x = DIAG.X; c.z = DIAG.Z; c.h = DIAG.H; c.v = 0; }
  const gd = P.dayT - DIAG.day0; P.dayT = DIAG.day0; if ((G.dawn || 0) !== DIAG.dawn0) G.dawn = DIAG.dawn0; /* heure figée · gd = temps de jeu gagné pendant cette image */
  if (G.mode !== "play" || G.map3d) { DIAG.t0 = now; diagShow(shT("Banc d'essai en pause : Ferme la carte ou le panneau ouvert.", "Benchmark paused: close the open map or panel.")); return; }
  const k = DIAG_K[DIAG.i], el = now - DIAG.t0;
  if (el < 1500) { if (!DIAG.rs && el > 1000) { DIAG.rs = 1; diagScan(k); } DIAG.n = DIAG.nl = DIAG.c = DIAG.r = DIAG.d = DIAG.ms = DIAG.gt = DIAG.sp = 0; diagShow(diagHead() + shT("Réglage ", "Setting ") + (DIAG.i + 1) + "/" + DIAG_K.length + " · " + k + "\n" + DIAG.res.map(x => x.txt).join("\n")); return; }
  DIAG.n++; DIAG.ms += iv; if (iv > 20) DIAG.nl++; DIAG.c += loop.cpu || 0; DIAG.r += FPSL.rf; DIAG.d += FPSL.dc; DIAG.gt += gd; DIAG.sp += G6.n;
  if (el < 6500) return; const n = Math.max(1, DIAG.n), f = 1000 / (DIAG.ms / n), o = { k, f: +f.toFixed(1), l: Math.round(DIAG.nl / n * 100), c: +(DIAG.c / n).toFixed(1), r: +(DIAG.r / n).toFixed(1), d: Math.round(DIAG.d / n), p: renderer.getPixelRatio(), q: Math.round(DIAG.gt / (DIAG.ms / 1000) * 100), s: +(DIAG.sp / n).toFixed(2), nh: DIAG.hid.length };
  o.txt = k.padEnd(13) + String(o.f).padStart(5) + shT(" i/s · lent ", " fps · slow ") + o.l + shT("% · calc ", "% · cpu ") + o.c + shT(" · rendu ", " · gl ") + o.r + " ms · " + o.d + shT(" dessins · déf ", " dc · pr ") + o.p.toFixed(2) + shT(" · jeu ", " · time ") + o.q + shT("% · pas ", "% · steps ") + o.s.toFixed(1); DIAG.res.push(o);
  fpsSend("diag-" + k + "-f" + Math.round(o.f) + "-l" + o.l + "-c" + Math.round(o.c) + "-r" + Math.round(o.r) + "-d" + o.d + "-p" + Math.round(o.p * 100) + "-q" + o.q + "-s" + Math.round(o.s * 10) + "-" + diagGpu());
  DIAG.i++; DIAG.t0 = now; if (DIAG.i < DIAG_K.length) { diagApply(DIAG_K[DIAG.i]); return; }
  const S = DIAG.snap, hr = hourNow(); diagApply("fin"); /* tout est rendu : objets, définition, halo, filtre, ombres, puis position, heure et commandes */ { const c = G.onFoot ? G.me : G.car; c.x = S.x; c.z = S.z; c.h = S.h; c.v = 0; G.snapCam = true; } P.nightStart = S.ns; P.dayT = S.day; G.dawn = S.dawn; window.__auto = S.auto; window.__virtOn = S.virt || false; DIAG.st = 2;
  window.__diag = DIAG.res.map(x => Object.assign({}, x, { txt: undefined })); window.__diagMeta = { x: DIAG.X, z: DIAG.Z, h: DIAG.H, heure: +hr.toFixed(1), ombres: S.cut ? "coupees" : !S.sh ? "non" : SUNSH.act ? "oui" : "nuit", gpu: diagGpu(), w: innerWidth, hh: innerHeight, dpr: devicePixelRatio };
  fpsSend("diag-fin-" + Math.round(innerWidth) + "x" + Math.round(innerHeight) + "-dpr" + devicePixelRatio + "-sh" + (S.cut ? "c" : S.sh && SUNSH.act ? 1 : 0) + "-h" + Math.round(hr * 10) + "-" + diagGpu());
  diagShow(shT("Banc d'essai terminé ✓ (envoyé) · ", "Benchmark done ✓ (sent) · ") + shT("vue fixe", "fixed view") + " (" + DIAG.X + ", " + DIAG.Z + ") · " + hr.toFixed(1) + " h · " + shT("ombres ", "shadows ") + window.__diagMeta.ombres + "\n" + DIAG.res.map(x => x.txt).join("\n")); }
'''
NEW = NEW.replace("@GPU@", gpu).replace("@SHOW@", show)
s = s[:i0] + NEW + s[i1:]
open(p, "w", encoding="utf-8").write(s); print("ok")
