#!/usr/bin/env python3
# VENTE1 · Mise en règle de la vente des packs de Néons, constancy.fr seulement (consigne du • Marketeur du 01.01.2027)
#   python3 tools/patch_vente1.py index.html [numéro]     (relançable : Une 2e pose ne change rien)
# Pose dans index.html les ajouts de la consigne, entre balises SITE, et dans tools/mkportail.py le retrait de ces balises pour TOUTES les plateformes.
#   Dans un texte à trous : ${/*@SITE*/ajout/*@FIN-SITE*/}        → retiré en entier
#   Dans le code          : /*@SITE*/nouveau/*@SINON:ancien:@*/   → ancien
#   Le retour de Stripe    : /*@SITE-RETOUR*/nouveau/*@FIN-RETOUR*/ → l'ancien code, gardé mot pour mot dans tools/vente/retour.ancien.js
# Les zips restent donc ceux de la version de base, sauf l'adresse du mot de passe oublié (point I, prévue pour la prochaine version complète).
# Ensuite : python3 tools/vente/pages.py (les 4 pages), voir tools/vente/champs.json.
import sys, re, os
f = sys.argv[1]; num = sys.argv[2] if len(sys.argv) > 2 else ""
s = open(f, encoding="utf-8").read()
def r(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
if "/*@SITE*/" not in s:
    # A, C · fonctions communes, juste avant les packs
    r("function shopPacksHtml() {", r'''/*@SITE*//* VENTE1 · deux cases avant de payer, jamais cochées d'avance, et les liens obligatoires · constancy.fr seulement */
const VENTE_V = "cgv1"; /* version des conditions acceptées, partie chez Stripe avec la langue */
function venteA(f, t) { return `<a class="tlink" href="${f}.html${LANG === "en" ? "#en" : ""}" target="_blank" rel="noopener">${t}</a>`; }
function venteLiens() { return PORTAL || DOOR === "nomail" ? "" : `<div class="tlinks" id="gLeg">${venteA("mentions-legales", shT("Mentions légales", "Legal notice"))}${venteA("conditions", shT("Conditions de vente", "Terms of sale"))}${venteA("confidentialite", shT("Confidentialité", "Privacy"))}</div><p style="margin:2px 0 10px;text-align:center"><a href="retractation.html${LANG === "en" ? "#en" : ""}" id="gRen" target="_blank" rel="noopener" style="display:inline-block;padding:8px 6px;color:#fff;font:700 15px Inter,sans-serif;text-decoration:underline;text-underline-offset:3px">${shT("Renoncer au contrat ici", "Withdraw from contract here")}</a></p>`; }
function venteMentions() { return PORTAL || DOOR === "nomail" ? "" : `<p style="margin:0 0 10px;text-align:center">${venteA("mentions-legales", shT("Mentions légales", "Legal notice"))}</p>`; }
function venteCases() { const L = (id, t) => `<label style="display:flex;gap:10px;align-items:flex-start;margin:0;padding:2px 0;font-size:13px;line-height:1.35;color:rgba(242,240,236,.9);cursor:pointer;text-align:left"><input id="${id}" type="checkbox" autocomplete="off" style="width:20px;height:20px;margin:0;accent-color:#ff3fa4;flex:none"><span>${t}</span></label>`, c = (fr, en) => `<a href="conditions.html${LANG === "en" ? "#en" : ""}" target="_blank" rel="noopener" style="color:#ff6fbf;font-weight:700">${shT(fr, en)}</a>`;
  return L("gPkA", shT("Je demande à recevoir mes Néons tout de suite. Je reconnais perdre mon droit de rétractation pour ceux que je dépense. Les autres restent remboursables pendant 14 jours.", "I want my Neons right away. I understand that I lose my right of withdrawal for the ones I spend. The others stay refundable for 14 days."))
    + L("gPkB", shT("J'ai lu et j'accepte les ", "I have read and accept the ") + c("conditions de vente", "terms of sale") + shT(". J'ai 18 ans ou plus, ou l'accord d'un parent.", ". I am 18 or older, or I have a parent's permission.")); }
function venteOk() { const a = $("gPkA"), b = $("gPkB"); return !!(a && b && a.checked && b.checked); }
function venteLier(vide) { const a = $("gPkA"), b = $("gPkB"), p = $("gPkPay"); if (!a || !b || !p) return; if (vide) a.checked = b.checked = false; else a.onchange = b.onchange = () => venteLier(); p.disabled = !venteOk(); }
addEventListener("pagehide", () => venteLier(true)); addEventListener("pageshow", () => venteLier(true)); /* retour depuis Stripe : cases vides */
/* tant qu'un champ vide reste dans une des 4 pages servies aux joueurs, la vente reste fermée (« Bientôt ») · pages relues sur le réseau, jamais dans le cache · la moindre panne ferme */
async function ventePages() { try { const P4 = ["mentions-legales", "conditions", "confidentialite", "retractation"].map(f => new URL(f + ".html?vente", location.href).href); if (window.caches) for (const k of await caches.keys()) { const c = await caches.open(k); for (const u of P4) await c.delete(u); }
  const t = await Promise.all(P4.map(u => fetch(u, { cache: "no-cache" }).then(r => r.ok ? r.text() : ""))); return t.every(x => x.includes("retractation.html") && x.includes("</html>") && !/COMPL[ÉE]TER|CONFIRMER|\{\{/.test(x)); } catch (e) { return false; } }
/*@SINON::@*/function shopPacksHtml() {''')
    r('.then(r => { SHOP_PAY.ready = !!(r && r.ok); })', '.then(/*@SITE*/async r => { SHOP_PAY.ready = !!(r && r.ok) && await ventePages(); }/*@SINON:r => { SHOP_PAY.ready = !!(r && r.ok); }:@*/)')
    # Un paiement donne ses Néons une seule fois (refus du • Testeur du 01.01.2027) : tools/vente/retour.js prend la place du retour de Stripe
    V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vente"); a = s.index("/* V310.251b · retour de Stripe"); b = s.index("/*@SANS-ACHAT:", a); assert s.count("/* V310.251b · retour de Stripe") == 1 and b - a < 6000
    open(V + "/retour.ancien.js", "w", encoding="utf-8").write(s[a:b]); s = s[:a] + "/*@SITE-RETOUR*/" + open(V + "/retour.js", encoding="utf-8").read().strip() + "/*@FIN-RETOUR*/" + s[b:]
    r('localStorage.setItem("cst-pay-pend", k.id); saveNow();', 'localStorage.setItem("cst-pay-pend", k.id); /*@SITE*/localStorage.setItem("cst-pay-pid", pid); /*@SINON::@*/saveNow();')
    r('&& !CREATOR && !PORTAL) return; try { const js = JSON.stringify(d);', '&& !CREATOR && !PORTAL) return; /*@SITE*/try { payRattrape(d); } catch (e) {} /*@SINON::@*/try { const js = JSON.stringify(d);')
    r('const js = JSON.stringify(d); try { if (old) localStorage.setItem("constancy-copie", old);', '/*@SITE*/paySuit(q, d); /*@SINON::@*/const js = JSON.stringify(d); try { if (old) localStorage.setItem("constancy-copie", old);')
    r('''"100 Neons ≈ 1 gadget. Secure payment.")}</p>`;''', '''"100 Neons ≈ 1 gadget. Secure payment.")}</p>${/*@SITE*/venteLiens()/*@FIN-SITE*/}`;''')
    r('''"Secure payment by Stripe (card, Apple Pay…).")}</p><button class="btn" id="gPkPay" type="button">''', '''"Secure payment by Stripe (card, Apple Pay…).")}</p>${/*@SITE*/venteCases()/*@FIN-SITE*/}<button class="btn" id="gPkPay" type="button">''')
    # A, B · bouton inactif, preuve de l'accord dans le numéro envoyé à Stripe
    r('''  on("gPkPay", () => { shopStat("paiement_stripe", k.id);''', '''  /*@SITE*/venteLier();/*@SINON::@*/on("gPkPay", () => { /*@SITE*/if (!venteOk()) return; /*@SINON::@*/shopStat("paiement_stripe", k.id);''')
    r('encodeURIComponent(pid); }); }', 'encodeURIComponent(/*@SITE*/pid.slice(0, 180) + "_" + VENTE_V + (LANG === "en" ? "en" : "fr")/*@SINON:pid:@*/); }); }')
    # C · crédits
    r('''Moteur 3D : three.js.</p>
    <button class="btn" id="back"''', '''Moteur 3D : three.js.</p>
    ${/*@SITE*/venteMentions()/*@FIN-SITE*/}<button class="btn" id="back"''')
    # D · fiche d'un gadget
    r('''<p class="note" style="margin:0 0 4px">${shT("Pour", "For")} <b>${vName(VV)}</b></p>` : ""}<button class="btn pink" id="gBuy"''', '''<p class="note" style="margin:0 0 4px">${shT("Pour", "For")} <b>${vName(VV)}</b></p>` : ""}${/*@SITE*/g.cat === "car" && VV.tmp && !PORTAL ? `<p class="note" style="margin:0 0 6px">${shT("Volé ou loué : ce gadget reste sur ce véhicule-là. Si tu en personnalises un autre, il est perdu.", "Stolen or rented: this gadget stays on this one. If you customize another one, it is lost.")}</p>` : ""/*@FIN-SITE*/}<button class="btn pink" id="gBuy"''')
    # I · mot de passe oublié (toutes les versions)
    l = [x for x in s.split("\n") if "contact@constancyacademy.com" in x]; assert len(l) == 1 and l[0].count("contact@constancyacademy.com") == 2 and "mdp-oublie" in l[0]
    s = s.replace("contact@constancyacademy.com", "constancy.game@gmail.com")
if num:
    assert len(re.findall(r'GAME_V = "[^"]*"', s)) == 1; s = re.sub(r'GAME_V = "[^"]*"', 'GAME_V = "%s"' % num, s)
open(f, "w", encoding="utf-8").write(s)
m = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mkportail.py"); t = open(m, encoding="utf-8").read()
if "@SITE" not in t:
    a = 's = open(src, encoding="utf-8").read()\n'; assert t.count(a) == 1
    t = t.replace(a, a + '''# VENTE1 · ce qui n'existe que sur constancy.fr (cases avant de payer, liens obligatoires) part de TOUS les zips, avant le reste
s = re.sub(r"\\$\\{/\\*@SITE\\*/[\\s\\S]*?/\\*@FIN-SITE\\*/\\}", "", s); s = re.sub(r"/\\*@SITE\\*/[\\s\\S]*?/\\*@SINON:([\\s\\S]*?):@\\*/", lambda m: m.group(1), s)
s = re.sub(r"/\\*@SITE-RETOUR\\*/[\\s\\S]*?/\\*@FIN-RETOUR\\*/", lambda m: open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vente/retour.ancien.js"), encoding="utf-8").read(), s)
assert not re.search(r"payRattrape|@SITE|@SINON|cgv1|retractation|mentions-legales|vente(Liens|Cases|Lier|Ok|Mentions|Pages)", s), "texte de vente de constancy.fr restant"
'''); open(m, "w", encoding="utf-8").write(t)
print("VENTE1 posé", num)
