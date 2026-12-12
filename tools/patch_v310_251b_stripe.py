# V310.251b · STRIPE (Thomas 12/12 20h59, par le Directeur) : la boutique de Néons de constancy.fr passe de PayPal à Stripe (liens de paiement)
# · 3 liens Stripe (p1 0,99 € · p2 2,99 € · p3 4,99 €), ouverts avec client_reference_id = identifiant joueur (lettres, chiffres, - et _ seulement)
# · retour https://constancy.fr/?achat=stripe&cs={CHECKOUT_SESSION_ID} : cs gardé (cst-pay-order), adresse nettoyée, puis le script « Comptes joueurs » vérifie (action=achat&cs=…)
# · jamais de Néons sans réponse ok du script · le nombre de Néons vient du script (selon le lien payé), jamais du jeu · un cs n'est crédité qu'une fois (jeu ET script)
# · tant que le script ne répond pas « prêt » (action=achat_pret, clé Stripe absente), les packs restent « Bientôt » : rien ne casse, rien n'est vendu
# · constancy.fr seulement (PORTAL vide) · plafond 20 €/mois et prix en euros gardés · plus aucune mention de PayPal
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
def cut(a, b, new):
    global s
    i = s.find(a); j = s.find(b, i); assert i >= 0 and j > i and s.count(a) == 1, (a[:60], i, j); s = s[:i] + new + s[j:]
rep('const SHOP_PAY = { provider: "", paypalClientId: "", currency: "EUR" }; /* V310.88 (Thomas 26/11 : PayPal, compte pro déjà ouvert) · LE RÉGLAGE UNIQUE : provider = "paypal" et paypalClientId = l\'identifiant client PUBLIC de l\'application PayPal (jamais la clé secrète, qui reste dans les Propriétés du script) */',
    'const SHOP_PAY = { provider: "stripe", currency: "EUR", ready: null, links: { p1: "https://buy.stripe.com/28E9AU5LEfw2csNaFt0ZW00", p2: "https://buy.stripe.com/7sY6oI6PI6Zw64pbJx0ZW01", p3: "https://buy.stripe.com/9B628s6PIcjQfEZdRF0ZW02" } }; /* V310.251b (Thomas 12/12) : Stripe, liens de paiement · le script « Comptes joueurs » vérifie chaque achat avec la clé restreinte de Thomas (Propriétés du script, jamais dans le jeu) */')
rep('function payAllowed() { return SHOP_PAY.provider === "paypal" && !!SHOP_PAY.paypalClientId && DOOR !== "nomail" && !/^(y8)$/.test(PORTAL || "") && !!VERIFY_URL; }',
    'function payAllowed() { return SHOP_PAY.provider === "stripe" && SHOP_PAY.ready === true && !PORTAL && DOOR !== "nomail" && !!VERIFY_URL; } /* V310.251b : constancy.fr seulement, et seulement si le script confirme qu\'il sait vérifier (clé Stripe posée) */\nlet PAYR_T = -1e9; function payReady() { try { if (SHOP_PAY.provider !== "stripe" || PORTAL || !VERIFY_URL || performance.now() - PAYR_T < 300000) return; PAYR_T = performance.now(); fetch(VERIFY_URL + "?action=achat_pret", { cache: "no-store" }).then(x => x.json()).then(r => { SHOP_PAY.ready = !!(r && r.ok); }).catch(() => { SHOP_PAY.ready = false; }); } catch (e) {} } setTimeout(payReady, 4000);')
NEW = r'''  const pid = String(shopPayId() || "").replace(/[^A-Za-z0-9_-]/g, "").slice(0, 190), url = SHOP_PAY.links[k.id], eur = k.eur.toFixed(2);
  if (!url || !pid) { shopToast(shT("Paiement indisponible pour l'instant. Réessaie dans un moment.", "Payment unavailable right now. Try again in a moment.")); return; }
  show(`<div class="panel gshop" data-out><div class="kicker">${shT("Néons", "Neons")} · ${LANG === "en" ? "€" + eur : eur.replace(".", ",") + " €"}</div><h2>◆ ${k.n} <em>${shT("Néons", "Neons")}</em></h2><p class="lead" style="font-size:14px">${shT("Paiement sécurisé par Stripe (carte, Apple Pay…).", "Secure payment by Stripe (card, Apple Pay…).")}</p><button class="btn" id="gPkPay" type="button">${shT("Payer", "Pay")} ${LANG === "en" ? "€" + eur : eur.replace(".", ",") + " €"}</button><p class="note">${shT("Tu reviens ici juste après. Plafond : 20 € par mois sur cet appareil.", "You come straight back here. Limit: €20 a month on this device.")}</p><button class="btn alt" id="gPkBack" type="button">${shT("Retour", "Back")}</button></div>`); on("gPkBack", () => openShop(null, "packs")); shopStat("paiement_ouvert", k.id);
  on("gPkPay", () => { shopStat("paiement_stripe", k.id); try { localStorage.setItem("cst-pay-pend", k.id); saveNow(); } catch (e) {} location.href = url + (url.includes("?") ? "&" : "?") + "client_reference_id=" + encodeURIComponent(pid); }); }
/* V310.251b · retour de Stripe : ?achat=stripe&cs=cs_… → gardé puis adresse nettoyée */
(function () { try { const q = new URLSearchParams(location.search); if (q.get("achat") === "stripe") { const cs = q.get("cs") || ""; if (/^cs_(live|test)_[A-Za-z0-9]{10,200}$/.test(cs)) localStorage.setItem("cst-pay-order", cs); q.delete("achat"); q.delete("cs"); const rest = q.toString(); history.replaceState(null, "", location.pathname + (rest ? "?" + rest : "") + location.hash); window.__payRetour = 1; } } catch (e) {} })();
/* au retour (ou à chaque lancement), le script confirme l'achat auprès de Stripe avant de créditer · jamais de crédit sans réponse du script */
async function payCheck(now) { try { if (SHOP_PAY.provider !== "stripe" || !VERIFY_URL || PORTAL || !P) return; const cs = localStorage.getItem("cst-pay-order"); if (!cs) return;
  const done = JSON.parse(localStorage.getItem("cst-pay-done") || "[]"); if (done.includes(cs)) { localStorage.removeItem("cst-pay-order"); return; }
  const r = await fetch(VERIFY_URL + "?action=achat&cs=" + encodeURIComponent(cs) + "&pid=" + encodeURIComponent(shopPayId() || ""), { cache: "no-store" }).then(x => x.json()).catch(() => null);
  if (!r || !r.ok || !r.neons) { if (r && r.ok === false && /refus|deja|non_paye|lien/.test(r.raison || "")) { localStorage.removeItem("cst-pay-order"); shopStat("achat_refuse", r.raison || "?"); return; } PAYC.n = (PAYC.n || 0) + 1; if (now || window.__payRetour) shopToast(shT("Paiement reçu, vérification en cours… tes Néons arrivent dans un instant.", "Payment received, checking… your Neons arrive in a moment.")); if (PAYC.n < 20) setTimeout(payCheck, 6000); return; } /* jamais de Néons sans la confirmation de Stripe relue par le script */
  done.push(cs); localStorage.setItem("cst-pay-done", JSON.stringify(done.slice(-50))); localStorage.removeItem("cst-pay-order"); localStorage.removeItem("cst-pay-pend"); shopInit(); P.neons += r.neons; payMonthAdd(r.eur); saveNow(); shopStat("achat_reussi", (r.pack || "") + "-" + (r.eur || "") + "-web"); try { celebrate(2); sfx.win(); } catch (e) {} shopToast(`✓ <b>+◆ ${r.neons}</b> ${shT("Néons. Merci !", "Neons. Thank you!")}`, shT("Boutique", "Shop"), () => openShop()); if (G.mode === "menu") openShop(); } catch (e) {} }
const PAYC = { n: 0 }; setInterval(() => { try { if (window.__payRetour && P && localStorage.getItem("cst-pay-order") && !PAYC.go) { PAYC.go = 1; payCheck(true); } } catch (e) {} }, 1500);
'''
cut('  const ref = (shopPayId() || "x") + "." + k.id + "." + Date.now().toString(36), eur = k.eur.toFixed(2);', 'addEventListener("focus", () => setTimeout(payCheck, 800)); setTimeout(payCheck, 15000);', NEW)
rep('addEventListener("focus", () => setTimeout(payCheck, 800)); setTimeout(payCheck, 15000);', 'addEventListener("focus", () => setTimeout(payCheck, 800)); setTimeout(payCheck, 15000); /* V310.251b */')
assert "PayPal" not in s.replace("plus aucune mention de PayPal", ""), [s[m-80:m+40] for m in [s.find("PayPal")]]
open(p, "w", encoding="utf-8").write(s); print("251b ok")
s = open(p, encoding="utf-8").read()
rep('function openShop(focusId, tab) { if (!P) return;', 'function openShop(focusId, tab) { if (!P) return; try { payReady(); } catch (e) {} /* V310.251b */')
open(p, "w", encoding="utf-8").write(s); print("251b-2 ok")
