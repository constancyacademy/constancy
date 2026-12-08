# V310.236 · CORRECTIF D'URGENCE PLATEFORMES (Thomas, 8/12 17h57-18h19 : « le jeu est injouable », écran noir, guide bloquant, avion collé à la voiture, cartes qui se chevauchent)
# python3 tools/patch_v310_236_urgence.py index.html   (rejouable : ne fait rien si déjà appliqué)
import sys
f = sys.argv[1]; s = open(f, encoding="utf-8").read()
if "V310.236" in s: print("déjà appliqué"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# 236a · L'AVION COLLÉ À LA VOITURE : updateGuing() sortait tout de suite tant que les guinguettes n'étaient pas construites (différées sur les plateformes depuis 229b) · tout ce qui était appelé derrière ne tournait plus au départ : avion à banderole resté à l'origine (= au départ du joueur), GPS, garage, palmiers, ascenseur…
rep("if (!GUING.list.length) return; const me = target(), nk = nightK;", "const me = target(), nk = nightK; /* V310.236a : plus de sortie anticipée sans guinguettes (différées sur les plateformes), l'avion à banderole et tout ce qui suit tournent dès le départ */")
rep("scene.add(holder); BANNER.g = holder;", "scene.add(holder); BANNER.g = holder; try { updateBanner(0); } catch (e) {} /* V310.236a : posé tout de suite sur sa trajectoire, jamais à l'origine */")

# 236b · ÉCRAN NOIR : le navigateur retire la carte graphique (plusieurs onglets, mémoire pleine) · la ville restait noire · on sauvegarde et on recharge proprement
rep('  try { renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: !TOUCH_DEV(), powerPreference: "high-performance" })',
    '  try { cv.addEventListener("webglcontextlost", e => { try { e.preventDefault(); } catch (_) {} glLost(); }, false); cv.addEventListener("webglcontextrestored", () => { glBack(); }, false); } catch (e) {} /* V310.236b */\n  try { renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: !TOUCH_DEV(), powerPreference: "high-performance" })')
GL = r'''
/* V310.236b · ÉCRAN NOIR (Thomas, 8/12 17h58 : GamePix, itch, Game Jolt) : quand le navigateur retire la carte graphique au jeu, la ville restait noire derrière les boutons · on sauvegarde, on affiche « Reprise de la ville… » et on recharge la page (2 rechargements au plus en 3 min, sinon on attend que la carte revienne) */
const GLL = { on: false };
function glVeil(on) { let v = document.getElementById("glVeil"); if (!on) { if (v) v.remove(); return; } if (v) return; v = document.createElement("div"); v.id = "glVeil"; v.style.cssText = "position:fixed;inset:0;z-index:9999;display:flex;align-items:center;justify-content:center;background:#000;color:#f2f0ec;font:600 15px Inter,system-ui,sans-serif;letter-spacing:.04em"; v.textContent = (typeof LANG !== "undefined" && LANG === "en") ? "Restoring the city…" : "Reprise de la ville…"; document.body.appendChild(v); }
function glLost() { if (GLL.on) return; GLL.on = true; try { stat("gl-perdu"); } catch (e) {} try { if (typeof saveNow === "function" && P) saveNow(); } catch (e) {} glVeil(true);
  let n = []; try { n = JSON.parse(sessionStorage.getItem("cyGlR") || "[]").filter(t => Date.now() - t < 180000); } catch (e) {}
  if (n.length < 2) { n.push(Date.now()); try { sessionStorage.setItem("cyGlR", JSON.stringify(n)); } catch (e) {} setTimeout(() => { try { stat("gl-recharge"); } catch (e) {} location.reload(); }, 1200); } }
function glBack() { try { stat("gl-revenu"); } catch (e) {} if (GLL.on) setTimeout(() => location.reload(), 300); }
'''
rep("function notify(kind, html, secs = 7) {", GL + "function notify(kind, html, secs = 7) {")

# 236c · UNE SEULE BULLE À LA FOIS (« You're back » sur « Info Fireworks », capture itch 18h01)
rep("while (box.children.length > 2) box.firstChild.remove();", "while (box.children.length > 1) box.firstChild.remove(); /* V310.236c : une seule bulle à la fois */")

# 236d · GUIDE « 1/8 » : plus jamais lancé tout seul sur les plateformes (Thomas : « on arrête de mettre 3 000 trucs au début ») · gardé dans Menu › Revoir le guide · bulle toujours entière dans l'écran, au-dessus de tout, barre des touches cachée pendant le guide
rep("  P.guideSeen = 1; try { saveNow(); } catch (e) {}",
    "  if (PORTAL && !CREATOR && !force) { P.guided = true; P.guideSeen = 1; try { saveNow(); } catch (e) {} try { stat(\"guide-saute-plateforme\"); } catch (e) {} if (storyStep() && !G.mission) setTimeout(storyStart, 700); return; } /* V310.236d */\n  P.guideSeen = 1; try { saveNow(); } catch (e) {}")
rep('if (below) { bub.style.top = cy + d / 2 + 44 + "px"; bub.style.bottom = "auto"; } else { bub.style.top = "auto"; bub.style.bottom = innerHeight - (cy - d / 2 - 44) + "px"; }',
    'if (below) { bub.style.top = cy + d / 2 + 44 + "px"; bub.style.bottom = "auto"; } else { bub.style.top = "auto"; bub.style.bottom = innerHeight - (cy - d / 2 - 44) + "px"; }\n    { const bh = bub.offsetHeight || 0, mg = 8; if (bh) { let top = below ? cy + d / 2 + 44 : innerHeight - (innerHeight - (cy - d / 2 - 44)) - bh; if (top + bh > innerHeight - mg) top = innerHeight - mg - bh; if (top < mg) top = mg; bub.style.top = top + "px"; bub.style.bottom = "auto"; const ab = parseFloat(arr.style.top) || 0; arr.style.visibility = (ab > top - 30 && ab < top + bh) ? "hidden" : ""; } } /* V310.236d : la bulle reste entière dans l\'écran (cadre GamePix 667 × 375) */')
rep("#guide{position:fixed;inset:0;z-index:40;pointer-events:none}",
    "#guide{position:fixed;inset:0;z-index:60;pointer-events:none}\nbody:has(#guide) #plKeys,body:has(#guide) #aidC,body:has(#guide) #r3Ban,body:has(#guide) #notes{visibility:hidden!important} /* V310.236d */\n#guide .bub{max-height:calc(100vh - 16px);overflow:auto}\n"
    "body:has(.chestc) #r3Ban,body:has(#txBar) #mainGoal{visibility:hidden!important} /* V310.236e : jamais deux cartes l'une sur l'autre */\n"
    "body.mgx #mainGoal{display:none!important}\n#mainGoal{position:relative}\n#mainGoal .mgx{position:absolute;top:4px;right:6px;width:22px;height:22px;border:0;border-radius:50%;background:rgba(255,255,255,.08);color:rgba(242,240,236,.75);font:600 12px/22px Inter,system-ui,sans-serif;padding:0;cursor:pointer;pointer-events:auto}\n#mainGoal .mgx:hover{background:rgba(255,255,255,.18);color:#fff}\n#mainGoal .k{padding-right:20px}")

# 236e · CROIX ✕ SUR LA CARTE « NEON COUPE » / OBJECTIF (Thomas 18h00 : « il faut une croix pour que le joueur ait l'opportunité de l'enlever »)
rep('<div class="main" id="mainGoal"><div class="k">',
    '<div class="main" id="mainGoal"><button type="button" class="mgx" id="mgX" aria-label="Fermer">✕</button><div class="k">')
MGX = r'''
/* V310.236e : la croix ferme la carte de l'objectif jusqu'à la prochaine partie */
document.addEventListener("click", e => { const b = e.target && e.target.closest && e.target.closest("#mgX"); if (!b) return; e.stopPropagation(); e.preventDefault(); document.body.classList.add("mgx"); try { sfx.ui(); } catch (_) {} try { stat("objectif-ferme"); } catch (_) {} }, true);
document.addEventListener("pointerdown", e => { if (e.target && e.target.closest && e.target.closest("#mgX")) e.stopPropagation(); }, true);
'''
rep("function notify(kind, html, secs = 7) {", MGX + "function notify(kind, html, secs = 7) {")

# 236f · BANDEAU « Livre ta première commande » : sobre et premium (Thomas 18h16 : « cette fiche violette est très moche… plus premium et plus discrète »)
rep('padding:8px 18px;border-radius:999px;background:rgba(20,6,42,.78);border:2px solid #c77dff;color:#fff;font:800 clamp(14px,2.3vw,20px) Inter,system-ui,sans-serif;box-shadow:0 6px 24px rgba(199,125,255,.35);transition:opacity .4s"',
    'padding:6px 14px 6px 12px;border-radius:999px;background:rgba(12,10,18,.58);border:1px solid rgba(255,255,255,.14);color:#f2f0ec;font:600 clamp(12px,1.5vw,14px) Inter,system-ui,sans-serif;letter-spacing:.01em;box-shadow:0 4px 18px rgba(0,0,0,.28);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);transition:opacity .4s" /* V310.236f */')
rep("<b style=\"color:#c77dff\">▲</b> <span>Livre ta première commande",
    "<b style=\"display:inline-block;width:7px;height:7px;border-radius:50%;background:#b68cff;box-shadow:0 0 8px #b68cff;margin-right:7px;vertical-align:1px\"></b><span>Livre ta première commande")

# 236g · LE MOT DE THOMAS AU DÉPART : retiré des plateformes (Thomas 18h09 : réservé à constancy.fr et à sa cinématique)
rep("P.proloM1 = 1; saveNow(); if (PORTAL) { msgRoule(); return; }",
    "P.proloM1 = 1; saveNow(); if (PORTAL) { P.prologue = true; saveNow(); try { stat(\"msg-roule-retire\"); } catch (e) {} if ((PORTAL === \"pg\" || PORTAL === \"gp\" || PORTAL === \"gs\") && !CREATOR) pgInter.want = { t: performance.now() }; return; } /* V310.236g : plus de message de Thomas sur les plateformes */")

# 236h · PLUS DE FEUX D'ARTIFICE NI DE PLUIE DE BILLETS AU DÉPART SUR LES PLATEFORMES (Thomas 18h09 : « on arrête de mettre 3 000 trucs au début »)
rep('function hypeStart() { if (HYPE.done || G.mode !== "play") return;',
    'function hypeStart() { if (HYPE.done || G.mode !== "play") return; if (PORTAL && !CREATOR) { HYPE.done = true; try { stat("hype-retire"); } catch (e) {} return; } /* V310.236h */')

# 236i · « On y va. » restait en français dans la version anglaise
rep(">On y va.</button>", ">${shT(\"On y va.\", \"Let's go.\")}</button>")

# 236j · L'heure affichait « JOUR » en anglais dès qu'une série existait (traduction ratée sur le texte composé)
rep('" · JOUR " + P.day + ((P.streakDays || 1) >= 2', '(LANG === "en" ? " · DAY " : " · JOUR ") + P.day + ((P.streakDays || 1) >= 2')

# 236k · MINI-CARTE NOIRE OU BLEUE AU DÉPART (Thomas 18h32, et point 5 de sa liste) : sur les plateformes, le fond de carte n'était dessiné qu'une fois les terres prêtes (20 s et plus) · il est dessiné tout de suite (par tranches), puis redessiné quand les terres sont prêtes
rep("if (RGNL.r) RGNL.map = true; else await drawMapBase();", "if (RGNL.r) { RGNL.map = true; setTimeout(() => { try { drawMapBase(true); } catch (e) {} }, 0); /* V310.236k : version rapide (mer, montagne, côte, ville) tout de suite */ } else await drawMapBase();")
rep("async function drawMapBase() {", "async function drawMapBase(quick) { /* V310.236k : quick = sans les couches lourdes (campagne, régions, continent, marais, détails) */")
rep('g.fillStyle = "#0e5f86"; g.fillRect(0, 0, MAPW, MAPW);', 'if (quick || !window.__dmbq) { g.fillStyle = "#0e5f86"; g.fillRect(0, 0, MAPW, MAPW); } if (quick) window.__dmbq = 1; /* après la version rapide, la carte complète se peint par-dessus sans repasser au bleu */')
rep("{ const st = 8; for (let x = CS.cx - CS.rx * 1.15;", "if (!quick) { const st = 8; for (let x = CS.cx - CS.rx * 1.15;")
rep("for (const R of REG) { const st = 10;", "if (!quick) for (const R of REG) { const st = 10;")
rep("if (CONT.on) { const st = CONT.st;", "if (CONT.on && !quick) { const st = CONT.st;")
rep("{ const st = 8; for (let x = -1290; x < -540; x += st)", "if (!quick) { const st = 8; for (let x = -1290; x < -540; x += st)")
rep("await bwSlice(); await drawMapExtras(g);", "await bwSlice(); if (!quick) await drawMapExtras(g);")

# 236l · RIEN NE SE CHEVAUCHE EN BAS DE L'ÉCRAN (Thomas 18h32 : la phrase du milieu couvrait la radio) · la bulle d'aide et la barre des touches restent entre la mini-carte et les boutons de droite, sinon la barre des touches se cache
rep("#guide{position:fixed;inset:0;z-index:60;pointer-events:none}",
    "#guide{position:fixed;inset:0;z-index:60;pointer-events:none}\n@media (min-width:601px){.tl .help{max-width:min(440px,calc(100vw - 380px))!important}#plKeys{max-width:calc(100vw - 380px);white-space:normal!important;text-align:center;font-size:12px!important;padding:8px 12px!important}}\n@media (max-width:700px) and (pointer:fine){#plKeys{display:none!important}}\nbody:has(.tl .help.on) #plKeys,body:has(.tl .help.on) #joyHint{visibility:hidden!important} /* V310.236l */")

open(f, "w", encoding="utf-8").write(s); print("V310.236 appliqué", f)
