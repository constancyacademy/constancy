# V310.322 · • Producteur · Invitation visible et photo du jeu (demandes de Thomas du 23.12.2026 à 15h24 et 15h26)
#   INVITER : bouton « Inviter un ami » à l'accueil pour qui a déjà une partie (constancy.fr, itch.io, Game Jolt) · au menu, un seul appui ouvre la feuille de partage
#     (téléphone) ou copie le lien (ordinateur), la carte validée reste derrière avec le lien · dans une page intégrée qui refuse le partage, copie de secours, sinon le lien
#     est sélectionné et le joueur est prévenu (avant : rien ne se passait) · textes anglais sans autre jeu cité, texte français inchangé · récompenses inchangées
#   PHOTO : +200 $ de jeu pour la 1re photo du jour, à la prise de vue, jamais liés à une publication · iPhone : feuille de partage (« Enregistrer l'image »), Android et
#     ordinateur : fichier enregistré · la photo reste affichée pour un appui long, donc jamais perdue si le partage est refusé · story et @constancygame sur constancy.fr seulement
#   Coupures : ?invite=0 et ?photo2=0 rendent le comportement d'avant. Aucun travail par image : tout part d'un appui.
# usage : python3 tools/patch_producteur_invite_photo.py index.html [dossier i18n]   · ne touche ni GAME_V ni tools/build_all.sh
import sys, json, os
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)

# ---------- 1. invitation
rep('async function shareGame() {\n', '''const INV_ON = !/[?&]invite=0/.test(location.search), PHO_ON = !/[?&]photo2=0/.test(location.search); /* • Producteur, 23.12 */
/* envoie un lien : feuille de partage, sinon copie, sinon copie à l'ancienne (page intégrée) · "ok", "copie", "non" (refermé par le joueur) ou "rate" */
async function invSend(text, url) {
  if (navigator.share) try { await navigator.share({ title: "Constancy", text, url }); return "ok"; } catch (e) { if (e && e.name === "AbortError") return "non"; }
  try { await navigator.clipboard.writeText(text + " " + url); return "copie"; } catch (e) {}
  try { const t = document.createElement("textarea"); t.value = text + " " + url; t.setAttribute("readonly", ""); t.style.cssText = "position:fixed;left:0;top:0;opacity:0"; document.body.appendChild(t); t.select(); t.setSelectionRange(0, 9999); const ok = document.execCommand("copy"); t.remove(); if (ok) return "copie"; } catch (e) {}
  return "rate"; }
const invText = () => trText("Pas le temps d'attendre GTA 6 ? Joue à Constancy, la ville où ta régularité fait le score. Gratuit, dans le navigateur :");
/* accueil : la partie n'est pas encore chargée, l'identifiant vient de la sauvegarde (créé et gardé s'il manque) */
async function invHome(saved, b) { if (!saved.pid) { saved.pid = Math.random().toString(36).slice(2, 10); store.save(saved); } stat("invite-accueil");
  const url = GAME_URL + "?p=" + saved.pid, r = await invSend(invText(), url); if (r === "ok" || r === "copie") stat("partage-accueil");
  if (!b || !b.isConnected || r === "ok" || r === "non") return; const tx = b.textContent;
  if (r === "copie") { b.textContent = trText("Lien copié."); setTimeout(() => { if (b.isConnected) b.textContent = tx; }, 2500); }
  else { const f = document.createElement("input"); f.className = "linkbox"; f.readOnly = true; f.value = url; f.style.cssText = "font-size:13px;box-sizing:border-box;width:100%;text-align:center"; b.replaceWith(f); f.focus(); f.select(); } }
async function shareGame() {
  if (INV_ON) { const url = GAME_URL + "?p=" + pid(), r = await invSend(invText(), url);
    if (r === "non") return;
    if (r === "rate") { stat("partage-refuse"); if (!document.querySelector("#screen .linkbox")) openShare(true); const f = document.querySelector("#screen .linkbox"); if (f) { f.focus(); f.select(); } help("Copie ton lien ici et envoie-le à tes amis.", 5); return; }
    if (r === "copie") help("<b>Lien copié.</b> Colle-le à tes amis (SMS, Insta, Snap…).", 5); shareDone(); return; }
''')
rep('  if (ok) { stat("partage-jeu"); const today = new Date().toDateString();', '  if (ok) shareDone();\n}\nfunction shareDone() {\n  { stat("partage-jeu"); const today = new Date().toDateString();')
rep('on("shareM", () => PORTAL === "cg" ? openCrewCG(true) : openShare(true));', 'on("shareM", () => { if (PORTAL === "cg") { openCrewCG(true); return; } openShare(true); if (INV_ON) shareGame(); });')
rep('''<button class="btn alt sm" id="tlogin" type="button">J'ai déjà un compte</button>`}
''', '''<button class="btn alt sm" id="tlogin" type="button">J'ai déjà un compte</button>`}
    ${INV_ON && saved && !CREATOR && DOOR !== "nomail" ? `<button class="btn alt sm" id="tInv" type="button">Inviter un ami</button>` : ""}
''')
rep('  on("tlogin", () => { audioInit(); openLogin(null); });\n', '  on("tInv", () => { audioInit(); invHome(saved, $("tInv")); });\n  on("tlogin", () => { audioInit(); openLogin(null); });\n')
rep('''Le jeu où ta régularité fait le score. Tu tiens combien de jours ?`; stat("partage-serie");''', '''Le jeu où ta régularité fait le score. Tu tiens combien de jours ?`; stat("partage-serie"); text = trText(text);''')
rep("const n = P.streakDays || 1, url = SITE_URL(), text = `Jour", "let n = P.streakDays || 1, url = SITE_URL(), text = `Jour")

# ---------- 2. photo
rep('x.fillText(`${P.badgeJ1 ? "Constancy · Jour 1 · " : ""}Jour ${P.streakDays || 1} d\'affilée${DOOR === "nomail" ? "" : " · constancy.fr"}`, 20 * s, H - 22 * s);',
    'x.fillText(`${P.badgeJ1 ? trText("Constancy · Jour 1") + " · " : ""}${trText(`Jour ${P.streakDays || 1} d\'affilée`)}${DOOR === "nomail" ? "" : " · constancy.fr"}`, 20 * s, H - 22 * s);\n'
    '  if (PHO_ON && !PORTAL) { x.textAlign = "right"; x.fillText(PHO_TAG, W - 20 * s, H - 22 * s); x.textAlign = "left"; }')
rep('  c.toBlob(async b => { if (!b) return; const f = new File([b], "constancy-photo.png", { type: "image/png" });\n', '  c.toBlob(async b => { if (!b) return; const f = new File([b], "constancy-photo.png", { type: "image/png" }); if (PHO_ON) { phoAfter(f); return; }\n')
rep('text: "Pris dans Constancy, le jeu où ta régularité fait le score." }); stat("photo-partagee"); help(ios', 'text: trText("Pris dans Constancy, le jeu où ta régularité fait le score.") }); stat("photo-partagee"); help(ios')
rep('function closePhoto() { PHOTO.on = false;', 'function closePhoto() { phoClose(); PHOTO.on = false;')
rep('function snapPhoto() {\n', '''const PHO_TAG = "@constancygame", PHO_CASH = 200; /* • Producteur, 23.12 : 1re photo du jour, payée à la prise de vue, jamais liée à une publication */
let phoEl = null, phoUrl = "";
function phoClose() { if (phoEl) { phoEl.remove(); phoEl = null; } if (phoUrl) { const u = phoUrl; phoUrl = ""; setTimeout(() => URL.revokeObjectURL(u), 4000); } }
async function phoShare(f) { if (!(navigator.canShare && navigator.canShare({ files: [f] }))) return "rate";
  try { await navigator.share({ files: [f], title: "Constancy", text: trText("Pris dans Constancy, le jeu où ta régularité fait le score.") }); stat("photo-partagee"); return "ok"; } catch (e) { return e && e.name === "AbortError" ? "non" : "rate"; } }
function phoSave(f) { try { const a = document.createElement("a"); a.href = phoUrl; a.download = f.name; document.body.appendChild(a); a.click(); a.remove(); stat("photo-enregistree"); } catch (e) {} }
function phoAfter(f) { const ios = /iP(hone|ad|od)/.test(navigator.userAgent) || (/Mac/.test(navigator.userAgent) && navigator.maxTouchPoints > 1), touch = ios || TOUCH_DEV(), site = !PORTAL;
  phoClose(); if (!PHOTO.on) return; phoUrl = URL.createObjectURL(f); let gain = 0; if (P && !CREATOR && P.photoDay !== todayStr()) { P.photoDay = todayStr(); gain = PHO_CASH; addCash(gain, true); saveNow(); stat("photo-du-jour"); }
  const canS = !!(navigator.canShare && navigator.canShare({ files: [f] })), el = document.createElement("div"); el.id = "phoCard";
  el.innerHTML = `<style>#phoCard{position:fixed;inset:0;z-index:60;display:flex;align-items:center;justify-content:center;padding:calc(env(safe-area-inset-top) + 12px) 16px calc(env(safe-area-inset-bottom) + 12px);background:rgba(6,4,10,.86);touch-action:manipulation}#phoCard .in{display:flex;flex-direction:column;align-items:center;gap:10px;width:min(420px,100%);max-height:100%;text-align:center;color:#f2f0ec;font:500 14px/1.4 Inter,system-ui,sans-serif}#phoCard img{min-height:0;max-width:100%;max-height:min(46vh,420px);border-radius:14px;box-shadow:0 10px 40px rgba(0,0,0,.6);-webkit-touch-callout:default;-webkit-user-select:auto;user-select:auto;pointer-events:auto}#phoCard p{margin:0}#phoCard .g{color:var(--cash);font-weight:800}#phoCard .btn{width:100%;margin:0;min-height:50px;border-radius:16px;font:700 16px/1.2 Inter,system-ui,sans-serif;letter-spacing:.3px;text-transform:none;white-space:normal}#phoCard .s{font-weight:700;font-size:15px}@media (max-height:460px) and (orientation:landscape){#phoCard .in{display:grid;grid-template-columns:auto minmax(0,1fr);width:min(760px,100%);align-items:center;gap:8px 18px}#phoCard img{grid-row:1/9;max-height:82vh;max-width:44vw}}</style><div class="in"><img alt="" draggable="false">
    ${gain ? `<p class="g">Photo du jour · +$${fmt(gain)}</p>` : ""}<p>${ios ? "Appui long sur la photo, puis <b>Enregistrer dans Photos</b>." : touch ? "Photo enregistrée. Sinon : appui long sur l'image pour la garder." : "Photo enregistrée dans tes téléchargements."}</p>
    ${site ? `<p class="s">Mets-la en story et identifie ${PHO_TAG}.</p>` : ""}
    ${site ? `<button class="btn pink" id="phoGo" type="button">${canS && touch ? "Partager la photo" : "Copier @constancygame"}</button>` : ios && canS ? `<button class="btn pink" id="phoGo" type="button">Enregistrer la photo</button>` : ""}
    <button class="btn alt" id="phoOk" type="button">Continuer</button></div>`;
  el.querySelector("img").src = phoUrl; document.body.appendChild(el); phoEl = el; stat("photo-carte");
  on("phoOk", phoClose); on("phoGo", async () => { const b = $("phoGo"), say = t => { if (b && b.isConnected) b.textContent = trText(t); };
    if (site) { try { navigator.clipboard.writeText(PHO_TAG).catch(() => {}); } catch (e) {} stat("photo-story"); if (!(canS && touch)) { say("Copié. Bonne story !"); return; } }
    if (await phoShare(f) === "rate") say("Appui long sur la photo pour la garder."); });
  if (ios) { if (canS) phoShare(f); } else phoSave(f); }
function snapPhoto() {
''')
open(p, "w", encoding="utf-8").write(s)

# ---------- 3. dictionnaires : anglais, puis les 4 langues qui partent de l'anglais
EN = {
 "📲 Installer l'appli gratuite": "📲 Install the free app", "Parrainage": "Invite", "Partager mon lien": "Share my link", "Créer ma sauvegarde · +$#": "Create my save · +$#", "💾 Créer ma sauvegarde · +$#": "💾 Create my save · +$#",
 "Colle-le à tes amis (SMS, Insta, Snap…).": "Send it to your friends (text, Insta, Snap…).",
 "Copie ton lien ici et envoie-le à tes amis.": "Copy your link here and send it to your friends.",
 "Pas le temps d'attendre GTA # ? Joue à Constancy, la ville où ta régularité fait le score. Gratuit, dans le navigateur :": "Use my link and start with $1,000 in Constancy, a free 3D city driving game. Play in your browser:",
 "Joue avec tes amis.": "Know someone who would like this?",
 "Jour # d'affilée sur Constancy. Le jeu où ta régularité fait le score. Tu tiens combien de jours ?": "Day # in a row on Constancy, the game where your streak is your score. How many days can you do?",
 "Pris dans Constancy, le jeu où ta régularité fait le score.": "Taken in Constancy, the game where your streak is your score.",
 "Constancy · Jour #": "Constancy · Day #", "Jour # d'affilée": "Day # in a row",
 "Photo du jour · +$#": "Photo of the day · +$#", "Appui long sur la photo, puis": "Long-press the photo, then", "Enregistrer dans Photos": "Save to Photos",
 "Photo enregistrée. Sinon : appui long sur l'image pour la garder.": "Photo saved. If not, long-press the image to keep it.",
 "Photo enregistrée dans tes téléchargements.": "Photo saved to your downloads.",
 "Mets-la en story et identifie @constancygame.": "Share it to your story and tag @constancygame.",
 "Partager la photo": "Share the photo", "Copier @constancygame": "Copy @constancygame", "Enregistrer la photo": "Save the photo",
 "Copié. Bonne story !": "Copied. Have fun with it!", "Appui long sur la photo pour la garder.": "Long-press the photo to keep it." }
X = {
 "Invite": ("Invitar", "Convidar", "Einladen", "Приглашение"), "Share my link": ("Compartir mi enlace", "Compartilhar meu link", "Meinen Link teilen", "Поделиться ссылкой"),
 "Create my save · +$#": ("Crear mi partida · +$#", "Criar meu save · +$#", "Spielstand anlegen · +$#", "Создать сохранение · +$#"), "💾 Create my save · +$#": ("💾 Crear mi partida · +$#", "💾 Criar meu save · +$#", "💾 Spielstand anlegen · +$#", "💾 Создать сохранение · +$#"),
 "Send it to your friends (text, Insta, Snap…).": ("Envíalo a tus amigos (SMS, Insta, Snap…).", "Envie aos seus amigos (SMS, Insta, Snap…).", "Schick ihn deinen Freunden (SMS, Insta, Snap…).", "Отправь её друзьям (SMS, Insta, Snap…)."),
 "Copy your link here and send it to your friends.": ("Copia aquí tu enlace y envíalo a tus amigos.", "Copie seu link aqui e envie aos seus amigos.", "Kopiere hier deinen Link und schick ihn deinen Freunden.", "Скопируй ссылку и отправь друзьям."),
 "Use my link and start with $#in Constancy, a free #D city driving game. Play in your browser:": ("", "", "", ""),
 "Know someone who would like this?": ("¿Conoces a alguien a quien le gustaría?", "Conhece alguém que ia gostar?", "Kennst du jemanden, dem das gefällt?", "Знаешь, кому это понравится?"),
 "Day # in a row on Constancy, the game where your streak is your score. How many days can you do?": ("Día # seguido en Constancy, el juego donde tu racha es tu puntuación. ¿Cuántos días aguantas tú?", "Dia # seguido no Constancy, o jogo em que sua sequência é sua pontuação. Quantos dias você aguenta?", "Tag # in Folge bei Constancy, dem Spiel, in dem deine Serie dein Punktestand ist. Wie viele Tage schaffst du?", "День # подряд в Constancy, игре, где твоя серия и есть твой счёт. Сколько дней продержишься ты?"),
 "Taken in Constancy, the game where your streak is your score.": ("Hecha en Constancy, el juego donde tu racha es tu puntuación.", "Tirada no Constancy, o jogo em que sua sequência é sua pontuação.", "Aufgenommen in Constancy, dem Spiel, in dem deine Serie dein Punktestand ist.", "Снято в Constancy, игре, где твоя серия и есть твой счёт."),
 "Constancy · Day #": ("Constancy · Día #", "Constancy · Dia #", "Constancy · Tag #", "Constancy · День #"), "Day # in a row": ("Día # seguido", "Dia # seguido", "Tag # in Folge", "День # подряд"),
 "Photo of the day · +$#": ("Foto del día · +$#", "Foto do dia · +$#", "Foto des Tages · +$#", "Фото дня · +$#"), "Long-press the photo, then": ("Mantén pulsada la foto y luego", "Mantenha a foto pressionada e depois", "Halte das Foto gedrückt, dann", "Удерживай фото, затем"),
 "Save to Photos": ("Guardar en Fotos", "Salvar em Fotos", "In Fotos sichern", "Сохранить в Фото"),
 "Photo saved. If not, long-press the image to keep it.": ("Foto guardada. Si no, mantén pulsada la imagen para guardarla.", "Foto salva. Se não, mantenha a imagem pressionada para salvar.", "Foto gespeichert. Falls nicht, halte das Bild gedrückt.", "Фото сохранено. Если нет, удерживай картинку, чтобы сохранить."),
 "Photo saved to your downloads.": ("Foto guardada en tus descargas.", "Foto salva nos seus downloads.", "Foto in deinen Downloads gespeichert.", "Фото сохранено в загрузках."),
 "Share it to your story and tag @constancygame.": ("Súbela a tu historia y etiqueta a @constancygame.", "Poste no seu story e marque @constancygame.", "Teile es in deiner Story und markiere @constancygame.", "Выложи в историю и отметь @constancygame."),
 "Share the photo": ("Compartir la foto", "Compartilhar a foto", "Foto teilen", "Поделиться фото"), "Copy @constancygame": ("Copiar @constancygame", "Copiar @constancygame", "@constancygame kopieren", "Скопировать @constancygame"), "Save the photo": ("Guardar la foto", "Salvar a foto", "Foto speichern", "Сохранить фото"),
 "Copied. Have fun with it!": ("Copiado. ¡Disfruta tu historia!", "Copiado. Bom story!", "Kopiert. Viel Spaß damit!", "Скопировано. Удачной истории!"), "Long-press the photo to keep it.": ("Mantén pulsada la foto para guardarla.", "Mantenha a foto pressionada para salvar.", "Halte das Foto gedrückt, um es zu behalten.", "Удерживай фото, чтобы сохранить.") }
import re
NUM = re.compile("\\d[\\d\u202f\u00a0 .,]*\\d|\\d")
INV = EN["Pas le temps d'attendre GTA # ? Joue à Constancy, la ville où ta régularité fait le score. Gratuit, dans le navigateur :"]
X = {k: v for k, v in X.items() if v[0]}
X[NUM.sub("#", INV)] = ("Usa mi enlace y empieza con $# en Constancy, un juego gratis de conducción en una ciudad #D. Juega en tu navegador:", "Use meu link e comece com $# no Constancy, um jogo grátis de direção em uma cidade #D. Jogue no navegador:", "Nutze meinen Link und starte mit $# in Constancy, einem kostenlosen #D-Fahrspiel in der Stadt. Spiel es im Browser:", "Открой мою ссылку и начни с $# в Constancy, бесплатной #D-игре про вождение по городу. Играй в браузере:")
if len(sys.argv) > 2:
    d = sys.argv[2]
    def put(l, m, force=()):
        f = os.path.join(d, l + ".json"); raw = open(f, encoding="utf-8").read(); j = json.loads(raw); n = 0
        for k, v in m.items():
            if k not in j or (k in force and j[k] != v): j[k] = v; n += 1
        c = json.dumps(j, ensure_ascii=False, separators=(",", ":") if '":"' in raw[:400] else None, indent=None if "\n" not in raw[:200] else 1); open(f, "w", encoding="utf-8").write(c + ("\n" if raw.endswith("\n") else "")); print(l, "+", n)
    put("en", EN, ("Pas le temps d'attendre GTA # ? Joue à Constancy, la ville où ta régularité fait le score. Gratuit, dans le navigateur :", "Joue avec tes amis."))
    for i, l in enumerate(("es", "pt", "de", "ru")): put(l, {k: v[i] for k, v in X.items()})
print("ok")
