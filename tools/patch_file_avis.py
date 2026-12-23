#!/usr/bin/env python3
# V310.323 · F4 : « Donne ton avis », un champ dans le menu pause, +500 $ une fois · python3 tools/patch_file_avis.py index.html assets/i18n
# CACHÉ tant que le script des joueurs ne connaît pas action=avis : visible seulement avec ?avis=1. Pour l'ouvrir à tous, passer AVIS.pret à true.
# Envoi : VERIFY_URL?action=avis&m=<texte, 240 caractères>&s=<source>&d=<jour>, puis appareil et version (devQ) · réponse attendue {"ok":true} · les 500 $ ne tombent qu'après cette réponse.
import sys, json, os
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
T = {
 "Donne ton avis · +$#": ("Share your feedback · +$#", "Sag deine Meinung · +$#", "Danos tu opinión · +$#", "Dê sua opinião · +$#", "Оставь отзыв · +$#"),
 "Donne ton avis": ("Share your feedback", "Sag deine Meinung", "Danos tu opinión", "Dê sua opinião", "Оставь отзыв"),
 "Une idée, un bug, ce que tu veux voir arriver. N'écris ni ton nom ni ton e-mail.": ("An idea, a bug, what you want to see next. Don't write your name or email.", "Eine Idee, ein Fehler, was du dir wünschst. Schreib weder deinen Namen noch deine E-Mail.", "Una idea, un error, lo que quieres ver. No escribas tu nombre ni tu correo.", "Uma ideia, um erro, o que você quer ver. Não escreva seu nome nem seu e-mail.", "Идея, ошибка, что ты хочешь увидеть. Не пиши своё имя и почту."),
 "Écris ici": ("Write here", "Hier schreiben", "Escribe aquí", "Escreva aqui", "Пиши здесь"),
 "Envoyer mon avis": ("Send my feedback", "Meinung senden", "Enviar mi opinión", "Enviar minha opinião", "Отправить отзыв"),
 "Écris au moins quelques mots.": ("Write at least a few words.", "Schreib mindestens ein paar Wörter.", "Escribe al menos unas palabras.", "Escreva pelo menos algumas palavras.", "Напиши хотя бы пару слов."),
 "Envoi en cours": ("Sending", "Wird gesendet", "Enviando", "Enviando", "Отправка"),
 "Envoi impossible pour l'instant. Réessaie plus tard.": ("Can't send right now. Try again later.", "Senden gerade nicht möglich. Versuch es später noch einmal.", "No se puede enviar ahora. Inténtalo más tarde.", "Não foi possível enviar agora. Tente mais tarde.", "Сейчас не отправить. Попробуй позже."),
 "Merci, ton avis est bien arrivé.": ("Thanks, your feedback has arrived.", "Danke, deine Meinung ist angekommen.", "Gracias, tu opinión ha llegado.", "Obrigado, sua opinião chegou.", "Спасибо, отзыв получен."),
}
if len(sys.argv) > 2:
    n = 0
    for i, l in enumerate(["en", "de", "es", "pt", "ru"]):
        f = os.path.join(sys.argv[2], l + ".json"); raw = open(f, encoding="utf-8").read(); J = json.loads(raw); c = 0
        for fr, t in T.items():
            k = fr if l == "en" else t[0]
            if k in J: continue
            q = raw.rindex("}"); raw = raw[:q].rstrip() + "," + json.dumps(k, ensure_ascii=False) + ":" + json.dumps(t[i], ensure_ascii=False) + raw[q:]; c += 1
        if c: json.loads(raw); open(f, "w", encoding="utf-8").write(raw); n += c
    print("F4 : dictionnaires, %d textes ajoutés" % n)
if "const AVIS = " in s: print("F4 : déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep("function openMenu() {\n", r'''/* V310.323 · F4 (R46) : l'avis du joueur, écrit dans le jeu, sans lien sortant · +500 $ une fois, seulement quand il est bien arrivé · caché tant que le script des joueurs ne sait pas le ranger (?avis=1 pour l'essayer) */
const AVIS = { pret: false, prime: 500, busy: false }; function avisOn() { return !!VERIFY_URL && (AVIS.pret || /[?&]avis=1\b/.test(location.search)) && !CREATOR && !!P && !P.avis && (P.deliveries || 0) >= 1; }
function avisNet(t) { return String(t).replace(/[^\s@]+@[^\s@]+/g, "…").replace(/https?:\S+|www\.\S+/gi, "…").replace(/(?:\+?\d[\s.-]?){8,}/g, "…").replace(/\s+/g, " ").trim().slice(0, 240); } /* ni e-mail, ni lien, ni téléphone */
function openAvis() { show(`<div class="panel pm" data-out><h2>Donne ton avis</h2><p class="lead" style="font-size:14px;line-height:1.5">Une idée, un bug, ce que tu veux voir arriver. N'écris ni ton nom ni ton e-mail.</p><textarea id="avT" class="eginp" rows="3" maxlength="240" placeholder="Écris ici" style="width:100%;box-sizing:border-box;resize:none;height:84px;font-size:16px;text-align:left"></textarea><div id="avE" class="note" role="status" style="min-height:18px;font-size:13px;margin:6px 0"></div><button class="btn" id="avGo" type="button">Envoyer mon avis</button><button class="btn alt" id="avBack" type="button">Retour</button></div>`);
  const t = $("avT"), e = $("avE"); ["keydown", "keyup"].forEach(n => t.addEventListener(n, v => v.stopPropagation())); /* les touches du jeu ne prennent pas les lettres */ on("avBack", openMenu);
  on("avGo", async () => { if (AVIS.busy) return; const m = avisNet(t.value); if (m.length < 4) { e.textContent = "Écris au moins quelques mots."; return; } AVIS.busy = true; e.textContent = "Envoi en cours"; let ok = false;
    try { const r = await fetch(VERIFY_URL + "?action=avis&m=" + encodeURIComponent(m) + "&s=" + encodeURIComponent(SRC || "direct") + "&d=" + (P.day || 1) + devQ() + "&t=" + Date.now(), { cache: "no-store" }), j = await r.json(); ok = !!(j && j.ok); } catch (x) {} AVIS.busy = false;
    if (!ok) { e.textContent = "Envoi impossible pour l'instant. Réessaie plus tard."; stat("avis-echec"); return; } if (P.avis) return; P.avis = 1; stat("avis-envoye"); resume(); addCash(AVIS.prime, true); saveNow(); help("Merci, ton avis est bien arrivé.", 4); }); }
function openMenu() {
''')
rep('''<button class="pm-t" id="guideT" type="button">${pmIcon("guide")}<span>Revoir le guide</span></button>''', '''<button class="pm-t" id="guideT" type="button">${pmIcon("guide")}<span>Revoir le guide</span></button>
      ${avisOn() ? `<button class="pm-t pk" id="avisM" type="button">${pmIcon("share")}<span>Donne ton avis · +$${fmt(AVIS.prime)}</span></button>` : ""}''')
rep('''  on("persoM", openPersoDetails); on("collM"''', '''  on("avisM", openAvis); on("persoM", openPersoDetails); on("collM"''')
open(p, "w", encoding="utf-8").write(s); print("F4 : posé (3 remplacements) · caché, ?avis=1 pour l'essayer")
