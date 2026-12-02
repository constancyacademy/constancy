# V310.157 (sprint 2/12, début propre) · LES PREMIÈRES SECONDES SANS CHEVAUCHEMENT, TÉLÉPHONE D'ABORD (expert jeu, porte cg, 390×844)
# Causes trouvées (tests/debut_propre.js, relevé toutes les 0,5 s des rectangles de tout ce qui est visible) :
#  1. Le bandeau « Deliver your first order » était posé à 74 px du haut, en dur : en vertical il couvrait « +$600 » (ligne .t de la mission, 56-87 px),
#     l'heure (70-84 px) et le haut de la carte NEON COUPE (100 px). Le haut des chiffres « +$600 » (ou « at your own pace » de la mission kebab) dépassait
#     au-dessus du bandeau : c'est le « trait blanc » sous le titre « MISSION · … DELIVERY ». · Le bandeau se place maintenant sous le dernier élément
#     du haut qu'il croise (mission, colonne de droite, boutons), recalculé 4 fois par seconde et à sa création (avant le premier affichage).
#  2. « Mission 1 · Deliver your first kebab » (bulle #notes, 62 px du haut en paysage, 8 px sur ordinateur) passait sous le bandeau violet (z-index 45 > 30),
#     et son entrée et sa sortie (glissement de 140 px vers le haut) le traversaient · pendant le bandeau, les bulles se posent juste en dessous (--r3nb)
#     et entrent ou sortent par un petit glissement de 12 px.
#  3. Carte NEON COUPE : elle montrait P.cash (déjà arrivé) pendant que le compteur montait encore (G.shownCash), et « sur 12 000 $ » alors que le bouton
#     « Get my neon coupe » apparaît à 10 500 $ (remise du Jour 1 de 1 500 $, coupeBuy) et que « Il te manque … » compte déjà sur 10 500 $ · la carte suit
#     le compteur, l'objectif est l'argent vraiment nécessaire (10 500 $), la barre est pleine quand le bouton apparaît, puis « … $ · ready! ».
#  4. Après la 1re livraison : la carte du coffre (.chestc, 96 px du haut) passait sous les bulles (invitation, @kebabduport) et sur la carte NEON COUPE,
#     la carte « Make it yours » (en bas) laissait voir à travers la bulle d'aide, la mini-carte, TURBO, EXIT et « Slide here », et sur ordinateur
#     l'aide des touches (#plKeys) couvrait « Slide here » · une carte à l'écran efface ce qui est dessous (classe dpsous, sans transition)
#     et les bulles attendent qu'elle parte pour s'afficher (rien n'est perdu, 60 s au plus).
# Rien ne s'ouvre en plus, aucun lien, rien de nouveau dans la boucle de rendu tant qu'aucune carte n'est à l'écran (4 lectures par seconde au plus).
# Usage : python3 tools/patch_debut_propre.py index.html   (ajoute aussi 1 phrase dans assets/i18n/en.json, es, de, pt à côté de index.html)
import sys, os, json
p = sys.argv[1]; s = open(p, encoding="utf-8").read()

# --- 1. le bandeau se place sous le haut de l'écran, à sa création ---
a = 'document.body.appendChild(d); R3A.ban = d;'
b = 'document.body.appendChild(d); R3A.ban = d; try { r3BanPos(); } catch (e) {} /* V310.157 */'
assert s.count(a) == 1, "site r3Ban append"; s = s.replace(a, b)

a = 'st.textContent = "body.r3on #mission .s{display:none}";'
b = 'st.textContent = "body.r3on #mission .s{display:none}body.r3on #notes{top:var(--r3nb,120px)!important}body.r3on #notes .note-bar:not(.on){transform:translateY(-12px)}"; /* V310.157 : les bulles sous le bandeau */'
assert s.count(a) == 1, "site r3css"; s = s.replace(a, b)

a = 'const R3A = { g: null'
f = ('/* V310.157 (sprint 2/12, début propre) : le bandeau de la 1re livraison se pose sous le dernier élément du haut qu\'il croise (mission, argent, heure, carte NEON COUPE, boutons),\n'
     '   jamais par-dessus · les bulles (#notes) se posent juste en dessous (--r3nb) · les cartes (Make it yours, coffre, touches du clavier) effacent ce qui est sous elles, les bulles attendent leur départ */\n'
     'const DPT = { t: 0, on: false, nb: 0, mo: null };\n'
     'const DPQ = [];\n'
     'const DP_COVER = "#lookCard, .chestc, #plKeys", DP_HUD = "#help, #sub, #joyHint, #minimap, .bl .menu-btn, #actions .act, #zoneT, #mission, .tr > *, .tl .menu-btn, #coupeBtn";\n'
     'function dpHit(a, b, m) { m = m == null ? 4 : m; return a.left < b.right + m && b.left < a.right + m && a.top < b.bottom + m && b.top < a.bottom + m; }\n'
     'function r3BanPos() { const d = R3A.ban; if (!d || !d.isConnected) return; const H = innerHeight, b = d.getBoundingClientRect(); let top = 0;\n'
     '  document.querySelectorAll("#mission, .tr > *, .tl .menu-btn, #talkie, #coupeBtn").forEach(e => { if (!e.getClientRects().length) return; const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2 || r.top > H * 0.45 || r.right <= b.left - 6 || r.left >= b.right + 6) return;\n'
     '    if (e.id === "talkie") { const cs = getComputedStyle(e); if (cs.visibility === "hidden" || +cs.opacity < 0.05) return; } top = Math.max(top, r.bottom); });\n'
     '  const t = Math.round(Math.max(8, top + 8)); if (d.__t !== t) { d.__t = t; d.style.top = t + "px"; } const nb = t + Math.round(b.height) + 8; if (DPT.nb !== nb) { DPT.nb = nb; document.documentElement.style.setProperty("--r3nb", nb + "px"); } }\n'
     'function dpCovers() { return [...document.querySelectorAll(DP_COVER)].filter(e => e.getClientRects().length && getComputedStyle(e).display !== "none"); }\n'
     'function dpNoteBlocked() { const cv = dpCovers(); if (!cv.length) return false; const nb = document.getElementById("notes"); if (!nb) return false; const z = nb.getBoundingClientRect(), zone = { left: z.left, right: z.right, top: z.top, bottom: z.top + 110 }; return cv.some(c => dpHit(c.getBoundingClientRect(), zone, 0)); }\n'
     'function dpNoteWait(k, h, s) { if (!dpNoteBlocked()) return false; DPQ.push([k, h, s, performance.now()]); if (!DPT.iv) DPT.iv = setInterval(dpNoteFlush, 700); return true; }\n'
     'function dpNoteFlush() { if (dpNoteBlocked()) { while (DPQ.length && performance.now() - DPQ[0][3] > 60000) DPQ.shift(); if (DPQ.length) return; } clearInterval(DPT.iv); DPT.iv = 0; const q = DPQ.splice(0); q.forEach((a, i) => setTimeout(() => notify(a[0], a[1], a[2]), 300 + i * 2400)); }\n'
     'function dpTidy() { try { r3BanPos(); } catch (e) {} const cv = dpCovers(); DPT.on = cv.length > 0; const rs = cv.map(e => e.getBoundingClientRect());\n'
     '  const nr = [...document.querySelectorAll("#notes .note-bar.on")].map(e => e.getBoundingClientRect());\n'
     '  document.querySelectorAll(DP_HUD).forEach(e => { if (cv.some(c => c.contains(e))) return; let u = false; if ((rs.length || (nr.length && e.id === "zoneT")) && e.getClientRects().length) { const r = e.getBoundingClientRect(); if (r.width > 1 && r.height > 1) u = rs.some(q => dpHit(q, r)) || (e.id === "zoneT" && nr.some(q => dpHit(q, r))); } if (e.classList.contains("dpsous") !== u) e.classList.toggle("dpsous", u); });\n'
     '  if (rs.length) document.querySelectorAll("#notes .note-bar").forEach(el => { if (el.style.pointerEvents === "none") return; const r = el.getBoundingClientRect(); if (!rs.some(q => dpHit(q, r, 0))) return; const k = el.className.replace(/\\bnote-bar\\b|\\bon\\b|\\bout\\b/g, "").trim() || "info", t = el.children[1] ? el.children[1].innerHTML : ""; el.remove(); if (t) { DPQ.push([k, t, 6, performance.now()]); if (!DPT.iv) DPT.iv = setInterval(dpNoteFlush, 700); } }); }\n'
     'function dpTick(dt) { if (!DPT.mo && document.body && typeof MutationObserver !== "undefined") { DPT.mo = new MutationObserver(() => { try { dpTidy(); } catch (e) {} }); DPT.mo.observe(document.body, { childList: true }); }\n'
     '  DPT.t -= dt; if (DPT.on || DPT.t <= 0) { DPT.t = 0.25; dpTidy(); } }\n')
assert s.count(a) == 1, "site R3A"; s = s.replace(a, f + a)

# appel depuis updateHud (une ligne)
a = 'function updateHud(dt) {\n  G.shownCash'
b = 'function updateHud(dt) {\n  try { dpTick(dt); } catch (e) {} /* V310.157 (sprint 2/12, début propre) */\n  G.shownCash'
assert s.count(a) == 1, "site updateHud"; s = s.replace(a, b)

# CSS : ce qui est sous une carte disparaît d'un coup (jamais à moitié par-dessous)
a = '.note-bar.on{transform:none;opacity:1}'
b = a + '\n/* V310.157 (sprint 2/12, début propre) : sous une carte, rien ne transparaît */ .dpsous{opacity:0!important;transition:none!important;pointer-events:none!important}'
assert s.count(a) == 1, "site css note-bar"; s = s.replace(a, b)

# --- 2. bulles : attendent la fin d'une carte · sortie courte pendant le bandeau ---
a = 'function notify(kind, html, secs = 7) {\n  if (G.quiet && performance.now() < G.quiet)'
b = 'function notify(kind, html, secs = 7) {\n  try { if (dpNoteWait(kind, html, secs)) return; } catch (e) {} /* V310.157 (sprint 2/12, début propre) : jamais sous une carte */\n  if (G.quiet && performance.now() < G.quiet)'
assert s.count(a) == 1, "site notify"; s = s.replace(a, b)
a = '{ transform: `translateY(${from - 140}px) scale(.94)`, opacity: 0 }'
b = '{ transform: `translateY(${from - (document.body.classList.contains("r3on") ? 12 : 140)}px) scale(.94)`, opacity: 0 } /* V310.157 : ne traverse plus le bandeau */'
assert s.count(a) == 1, "site notify close"; s = s.replace(a, b)

# --- 3. carte NEON COUPE = compteur, sur l'argent vraiment nécessaire ---
# (trois petits morceaux, pour rester compatible avec la suite du Jour 1 qui modifie la même ligne)
a = 'if (cg) { const c = Math.min(P.cash, cpr)'
b = 'if (cg) { /* V310.157 (sprint 2/12, début propre) : la carte affiche le compteur (G.shownCash, arrondi comme fmt), sur l\'argent vraiment nécessaire au Jour 1 (12 000 $ − remise de 1 500 $ = seuil du bouton et de « Il te manque ») */ const cpn = cpr - 1500, c = Math.max(0, Math.round(G.shownCash || 0))'
assert s.count(a) == 1, "site carte coupe c"; s = s.replace(a, b)
a = '`${fmtSp(Math.floor(c))}\\u202f$ sur 12\\u202f000\\u202f$.`'
b = '(c >= cpn ? `${fmtSp(c)}\\u202f$ · prête !` : `${fmtSp(c)}\\u202f$ sur ${fmtSp(cpn)}\\u202f$.`)'
assert s.count(a) == 1, "site carte coupe texte"; s = s.replace(a, b)
a = 'clamp(c / cpr * 100, 2, 100)'
b = 'clamp(c / cpn * 100, 2, 100)'
assert s.count(a) == 1, "site carte coupe barre"; s = s.replace(a, b)

# --- 4 bis. « Make it yours » attend que la carte du coffre soit partie si elles se toucheraient (téléphone en paysage, 390 px de haut) ---
a = 'function lookCard() { if (document.getElementById("lookCard")) return;'
b = ('function lookCard() { if (document.getElementById("lookCard")) return;'
     ' { const tp = innerHeight - 280; if ((G.lkDef || 0) < 30 && [...document.querySelectorAll(".chestc")].some(c => c.getBoundingClientRect().bottom > tp)) { G.lkDef = (G.lkDef || 0) + 1; G.lookWait = 1; setTimeout(() => { G.lookWait = 0; lookCard(); }, 800); return; } } /* V310.157 (sprint 2/12, début propre) : jamais deux cartes l\'une sur l\'autre */')
assert s.count(a) == 1, "site lookCard"; s = s.replace(a, b)

# --- 4. ordinateur : l'aide des touches couvre « Slide here » → la carte de l'aide efface ce qui est dessous (dpTidy) : rien à changer ici ---

open(p, "w", encoding="utf-8").write(s); print("OK", p)

base = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
add = {"en": {"#\u202f$ · prête !": "#\u202f$ · ready!"},
       "es": {"# $ · ready!": "# $ · ¡lista!"}, "de": {"# $ · ready!": "# $ · bereit!"}, "pt": {"# $ · ready!": "# $ · pronta!"}}
for lg, kv in add.items():
    fp = os.path.join(base, lg + ".json")
    if not os.path.exists(fp): print("absent", fp); continue
    d = json.load(open(fp, encoding="utf-8")); d.update(kv); json.dump(d, open(fp, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("OK i18n", lg)
