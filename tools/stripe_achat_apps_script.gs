// V310.251b · STRIPE · à ajouter au script « Comptes joueurs » (doGet), sans rien toucher d'autre
// 1) Dans doGet(e), tout en haut (avant les autres actions) :
//      var a = (e && e.parameter && e.parameter.action) || "";
//      if (a === "achat_pret") return stripeJson_({ ok: !!PropertiesService.getScriptProperties().getProperty("STRIPE_KEY") });
//      if (a === "achat") return stripeJson_(stripeAchat_(e.parameter.cs || "", e.parameter.pid || ""));
// 2) Coller les 3 fonctions ci-dessous à la fin du script.
// 3) Clé : Thomas crée une clé RESTREINTE Stripe (Checkout Sessions : lecture seule) et la colle dans
//    Paramètres du projet › Propriétés du script › STRIPE_KEY. Personne d'autre ne la tape.
// Tant que STRIPE_KEY est absente : achat_pret répond ok:false → le jeu affiche « Bientôt » sur les packs.

var STRIPE_PACKS_ = {
  "plink_1UlwV5KF1Bl9wAfJXfpPLMYm": { pack: "p1", neons: 100, eur: 0.99 },
  "plink_1UlwW5KF1Bl9wAfJfTanNIBd": { pack: "p2", neons: 330, eur: 2.99 },
  "plink_1UlwX5KF1Bl9wAfJOR767zuM": { pack: "p3", neons: 600, eur: 4.99 }
};

function stripeJson_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

function stripeAchat_(cs, pid) {
  if (!/^cs_(live|test)_[A-Za-z0-9]{10,200}$/.test(cs)) return { ok: false, raison: "refus_format" };
  var props = PropertiesService.getScriptProperties();
  var key = props.getProperty("STRIPE_KEY");
  if (!key) return { ok: false, raison: "cle_absente" }; // pas « refus » : le jeu garde l'achat et réessaiera
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var deja = JSON.parse(props.getProperty("STRIPE_CS_PAYES") || "{}"); // { cs: [pid, pack] }
    if (deja[cs]) { // réponse perdue : le même appareil peut récupérer son achat (le jeu ne crédite jamais deux fois le même cs), un autre appareil non
      var pk0 = null; for (var k in STRIPE_PACKS_) if (STRIPE_PACKS_[k].pack === deja[cs][1]) pk0 = STRIPE_PACKS_[k];
      if (pk0 && pid && deja[cs][0] === pid) return { ok: true, pack: pk0.pack, neons: pk0.neons, eur: pk0.eur, rejoue: true };
      return { ok: false, raison: "deja" };
    }
    var r = UrlFetchApp.fetch("https://api.stripe.com/v1/checkout/sessions/" + encodeURIComponent(cs) + "?expand[]=line_items", {
      method: "get", headers: { Authorization: "Bearer " + key }, muteHttpExceptions: true
    });
    if (r.getResponseCode() !== 200) return { ok: false, raison: "stripe_" + r.getResponseCode() };
    var s = JSON.parse(r.getContentText());
    if (s.payment_status !== "paid") return { ok: false, raison: "non_paye" };
    var pk = STRIPE_PACKS_[s.payment_link || ""];
    if (!pk) return { ok: false, raison: "lien_inconnu" };
    // le nombre de Néons vient du lien payé, jamais d'un paramètre envoyé par le jeu
    deja[cs] = [pid || "", pk.pack];
    var ks = Object.keys(deja); if (ks.length > 80) ks.slice(0, ks.length - 80).forEach(function (k) { delete deja[k]; });
    props.setProperty("STRIPE_CS_PAYES", JSON.stringify(deja));
    try {
      var sh = SpreadsheetApp.getActive().getSheetByName("Achats") || SpreadsheetApp.getActive().insertSheet("Achats");
      if (sh.getLastRow() === 0) sh.appendRow(["Date", "Joueur (client_reference_id)", "pid envoyé par le jeu", "Pack", "Néons", "€", "Session Stripe"]);
      sh.appendRow([new Date(), s.client_reference_id || "", pid || "", pk.pack, pk.neons, pk.eur, cs]);
    } catch (err) {}
    return { ok: true, pack: pk.pack, neons: pk.neons, eur: pk.eur };
  } finally {
    lock.releaseLock();
  }
}
