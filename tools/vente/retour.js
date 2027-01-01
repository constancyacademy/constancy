/* VENTE1 · retour de Stripe · UN PAIEMENT = SES NÉONS, UNE SEULE FOIS, reconnu par son identifiant (cs_…)
   P.payd : paiements déjà versés dans cette partie, enregistrés AVEC les Néons, dans la même sauvegarde
   cst-pay-order : paiements à livrer · cst-pay-info : joueur, date et réponse du script pour chacun · cst-pay-done et cst-pay-livre : livrés, seulement une fois relus dans la sauvegarde */
const PAYC = { n: 0, q: window.__payRetour ? 0 : 15000 };
function payLit(k, v) { try { return JSON.parse(localStorage.getItem(k) || "null") || v; } catch (e) { return v; } }
function payClef(cs) { return cs.slice(-24); }
function payAtt() { return (localStorage.getItem("cst-pay-order") || "").split(",").filter(Boolean); }
function payNote(cs, o) { const i = payLit("cst-pay-info", {}); i[cs] = Object.assign({}, i[cs], o); localStorage.setItem("cst-pay-info", JSON.stringify(i)); return i[cs]; }
function payOte(cs) { const l = payAtt().filter(x => x !== cs), i = payLit("cst-pay-info", {}); delete i[cs]; localStorage.setItem("cst-pay-info", JSON.stringify(i)); if (l.length) localStorage.setItem("cst-pay-order", l.join(",")); else localStorage.removeItem("cst-pay-order"); }
function payVerse(d, k, n) { d.payd = d.payd || []; if (d.payd.includes(k)) return false; d.payd.push(k); d.neons = (d.neons || 0) + n; return true; }
/* une autre page du jeu, restée ouverte avec la partie d'avant l'achat, ne l'efface pas en enregistrant : elle le reprend d'abord, une fois (même partie seulement, jamais une partie neuve) */
function payRattrape(d) { if (!d || d.dream || PORTAL) return; const L = payLit("cst-pay-livre", {}); for (const k in L) { if ((d.payd || []).includes(k)) continue; if (!d.pid) { const q = store.load(); if (q && q.pid === L[k].p && (q.email || "") === (d.email || "")) d.pid = q.pid; } if (d.pid && d.pid === L[k].p) payVerse(d, k, L[k].n); } }
/* la partie en ligne, plus avancée, remplace celle de l'appareil : les achats de l'appareil la suivent */
function paySuit(q, d) { try { const L = payLit("cst-pay-livre", {}); let n = 0; if (!q || !d || !q.pid) return; if (!d.pid) d.pid = q.pid; for (const k in L) if (L[k].p === q.pid) { L[k].p = d.pid; n = 1; } if (n) localStorage.setItem("cst-pay-livre", JSON.stringify(L)); payRattrape(d); } catch (e) {} }
/* ?achat=stripe&cs=cs_… → gardé puis adresse nettoyée */
(function () { try { const q = new URLSearchParams(location.search); if (q.get("achat") === "stripe") { const cs = q.get("cs") || ""; if (/^cs_(live|test)_[A-Za-z0-9]{10,200}$/.test(cs) && !payLit("cst-pay-done", []).includes(cs)) { if (!payLit("cst-pay-info", {})[cs]) payNote(cs, { p: localStorage.getItem("cst-pay-pid") || "", t: Date.now() }); if (!payAtt().includes(cs)) localStorage.setItem("cst-pay-order", payAtt().concat(cs).join(",")); } q.delete("achat"); q.delete("cs"); const rest = q.toString(); history.replaceState(null, "", location.pathname + (rest ? "?" + rest : "") + location.hash); window.__payRetour = 1; PAYC.q = 0; } } catch (e) {} })();
/* au retour (ou à chaque lancement), le script confirme l'achat auprès de Stripe avant de créditer · jamais de crédit sans réponse du script · une seule vérification à la fois */
async function payCheck() { if (PAYC.en || SHOP_PAY.provider !== "stripe" || !VERIFY_URL || PORTAL || !P || P.dream) return; const l = payAtt(); if (!l.length) return; PAYC.en = 1; PAYC.q = Infinity; let w = Infinity;
  for (const cs of l) { try { w = Math.min(w, await payUn(cs) || Infinity); } catch (e) { w = Math.min(w, 6000); } } PAYC.en = 0; PAYC.q = Math.min(PAYC.q, performance.now() + w); }
async function payUn(cs) { /* rend le délai avant un nouvel essai, rien si c'est fini */
  const k = payClef(cs); let e = payLit("cst-pay-info", {})[cs] || payNote(cs, { p: "", t: Date.now() }); if (payLit("cst-pay-done", []).includes(cs)) { payRattrape(P); payOte(cs); return; }
  if (!e.n) { if (!e.p) e = payNote(cs, { p: String(shopPayId() || "") }); /* le même joueur du début à la fin : le script ne livre qu'à lui */
    const a = new AbortController(), m = setTimeout(() => a.abort(), 45000), r = await fetch(VERIFY_URL + "?action=achat&cs=" + encodeURIComponent(cs) + "&pid=" + encodeURIComponent(e.p), { cache: "no-store", signal: a.signal }).then(x => x.json()).catch(() => null); clearTimeout(m);
    if (!r || !r.ok || !(r.neons > 0)) { const q = r && r.ok === false ? r.raison || "" : "";
      if (/non_paye|lien/.test(q) && Date.now() - e.t < 30 * 864e5) return 600000; /* payé mais pas encore encaissé, ou pack pas encore reconnu : gardé 30 jours, sans rien dire */
      if (/refus|deja|non_paye|lien/.test(q)) { payOte(cs); shopStat("achat_refuse", q); return; }
      PAYC.n++; if (PAYC.n < 21 && window.__payRetour) shopToast(shT("Paiement reçu, vérification en cours… tes Néons arrivent dans un instant.", "Payment received, checking… your Neons arrive in a moment.")); return PAYC.n < 20 ? 6000 : 60000; } /* jamais de Néons sans la confirmation de Stripe relue par le script */
    if (payLit("cst-pay-done", []).includes(cs)) { payRattrape(P); payOte(cs); return; } /* livré entre-temps par une autre page */
    e = payNote(cs, { n: r.neons, eur: r.eur, pack: r.pack || "" }); }
  if (!P || P.dream) return 1500; /* retour à l'accueil pendant la vérification : versé dès que la partie reprend */
  shopInit(); pid(); const neuf = payVerse(P, k, e.n); saveNow();
  if (neuf) { try { celebrate(2); sfx.win(); } catch (x) {} shopToast(`✓ <b>+◆ ${e.n}</b> ${shT("Néons. Merci !", "Neons. Thank you!")}`, shT("Boutique", "Shop"), () => openNeonShop()); if (G.mode === "menu") openNeonShop(); }
  if (!(localStorage.getItem(SAVE_KEY) || "").includes('"' + k + '"')) return 6000; /* pas encore enregistrés (joueur sans e-mail, mémoire pleine) : l'achat n'est pas noté livré */
  const L = payLit("cst-pay-livre", {}), c = Object.keys(L); L[k] = { n: e.n, p: P.pid }; if (c.length > 50) delete L[c[0]]; localStorage.setItem("cst-pay-livre", JSON.stringify(L)); const done = payLit("cst-pay-done", []); done.push(cs); localStorage.setItem("cst-pay-done", JSON.stringify(done.slice(-50))); payOte(cs); localStorage.removeItem("cst-pay-pend");
  payMonthAdd(e.eur); shopStat("achat_reussi", (e.pack || "") + "-" + (e.eur || "") + "-web"); try { if (localStorage.getItem("cst-noel-src") || (P.smokes || []).includes("noel")) { stat("code-noel-achat"); noelHit("code-noel-achat"); } } catch (x) {} /* V310.316 (F1) : achat confirmé par Stripe sur un appareil où le code NOEL a été saisi */ }
setInterval(() => { try { payRattrape(P); if (performance.now() >= PAYC.q) payCheck(); } catch (e) {} }, 1500);
addEventListener("focus", () => setTimeout(payCheck, 800)); addEventListener("online", () => setTimeout(payCheck, 800)); addEventListener("storage", e => { if (e.key === "cst-pay-livre") payRattrape(P); });
