#!/usr/bin/env python3
# V310.323.1 · LE JEU NE REDÉMARRE PLUS EN PLEINE PARTIE (Thomas, 23.12.2026 19h26, iMac M3 : « Le jeu redémarre alors que j'ai à peine roulé »)
#   CAUSE (trouvée par le • Testeur, lue dans cloudPush, présente depuis la V310.264) : à la 1re sauvegarde après le départ, le jeu lit la partie en ligne du compte
#   et, si elle est plus avancée (le joueur a joué sur son téléphone), il la recopiait et rechargeait la page 1,6 s plus tard, en conduite.
#   MAINTENANT :
#   1. La partie en ligne est lue pendant le chargement. Plus avancée : l'accueil propose directement celle-là (« Continuer · jour N »), sans rechargement.
#   2. Réponse trop tardive : rien ne bouge en jeu. Elle est proposée dans le menu Pause, au bilan du soir, et reprise au retour à l'accueil ou au prochain lancement.
#   3. Rien n'est écrasé : tant que la partie en ligne est devant, l'appareil n'envoie rien · la partie de l'appareil est copiée (constancy-copie) avant d'être remplacée ·
#      lecture en ligne en échec : rien n'est envoyé à l'aveugle (avant : l'appareil écrasait la partie en ligne), nouvel essai à la minute suivante.
#   + numéro de version discret à l'accueil et dans le menu Pause (demande du coordinateur, 19h30)
#   + descente de voiture : le joueur est posé à côté de la portière, plus 3,4 m derrière (• Testeur, ?cote=0)
# usage : python3 tools/patch_v310_323_reprise.py index.html assets/i18n   (rejouable)
import sys, json, os
p, di = sys.argv[1], sys.argv[2]
s = open(p, encoding="utf-8").read()
if "function cloudTake(" in s: print("reprise : déjà posé"); sys.exit(0)
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:110]); s = s.replace(a, b)

i = s.index("  if (G.cloudChk !== 2) { if (G.cloudChk === 1) return;")
j = s.index(" const now = Date.now(); if (!force && now - (G.cloudAt || 0) < 60000) return; G.cloudAt = now;", i)
assert j - i < 2500
s = s[:i] + r'''  if (G.cloudChk === 2 && G.cloudRef && (G.cloudRef.m !== P.email || cloudSc(P) < G.cloudRef.s)) { G.cloudChk = 0; G.cloudRef = null; } /* V310.323.1 : autre compte ou partie recommencée depuis la lecture : on relit avant d'envoyer */
  if (G.cloudChk === 4) { if (!cloudAheadOf(P)) { G.cloudAhead = null; G.cloudChk = 2; } else return; } /* la partie en ligne reste devant : rien n'est envoyé par-dessus */
  if (G.cloudChk !== 2) { if (G.cloudChk === 1 || Date.now() - (G.cloudErr || 0) < 60000) return; cloudRead(P, () => cloudPush(true)); return; }''' + s[j:]

rep("function cloudPush(force) { // sauvegarde en ligne", r'''/* V310.323.1 · plus jamais de rechargement en pleine partie : lecture de la partie en ligne (au chargement, sinon à la 1re sauvegarde) */
function cloudSc(q) { return (q.earned || 0) + (q.deliveries || 0) * 500 + ((q.day || 1) - 1) * 5000; }
function cloudAheadOf(q) { const d = G.cloudAhead; return !!(d && q && d.email === q.email && (cloudSc(d) > cloudSc(q) + 600 || (d.day || 1) > (q.day || 1))); }
function cloudRead(q, then) { const m = q.email, h = q.pwH; G.cloudChk = 1; const ko = () => { G.cloudErr = Date.now(); G.cloudChk = 0; };
  fetch(VERIFY_URL + "?action=load&email=" + encodeURIComponent(m) + "&h=" + h + "&t=" + Date.now(), { cache: "no-store" }).then(r => r.json()).then(async j => { let d = null;
    if (!j || j.state === "error") { ko(); return; }
    if (j.ok && j.data) { try { d = JSON.parse(await unpackSave(j.data)); } catch (e) {} if (!d || typeof d !== "object") { ko(); return; } }
    if (P && P.email !== m) { G.cloudChk = 0; return; }
    const cur = P || store.load() || q; G.cloudRef = { m, s: cloudSc(cur) };
    if (d) { d.email = m; d.pwH = h; G.cloudAhead = d; if (cloudAheadOf(cur)) { stat("sauvegarde-serveur-plus-avancee"); G.cloudChk = 4; if (!P && !G.started && G.mode === "title" && $("cont")) titleScreen(); return; } G.cloudAhead = null; }
    G.cloudChk = 2; if (then && P) then(); }).catch(ko); }
function cloudTake() { /* seulement à l'accueil, aucune partie en cours · la partie de l'appareil est gardée en copie */
  const d = G.cloudAhead; if (!d) return false; const old = localStorage.getItem(SAVE_KEY); let q = null; try { q = JSON.parse(old); } catch (e) {}
  if (q && q.email && q.email !== d.email) { G.cloudAhead = null; G.cloudChk = 0; return false; }
  if (q && !cloudAheadOf(Object.assign({}, q, { email: d.email }))) { G.cloudAhead = null; G.cloudChk = 2; return false; }
  const js = JSON.stringify(d); try { if (old) localStorage.setItem("constancy-copie", old); } catch (e) {}
  try { localStorage.setItem(SAVE_KEY, js); } catch (e) { return false; }
  G.cloudAhead = null; G.cloudChk = 2; G.cloudRef = { m: d.email, s: cloudSc(d) }; stat("sauvegarde-serveur-reprise"); return true; }
function cloudOffer() { /* moment calme : menu Pause et bilan du soir */ if (G.cloudChk !== 4 || !P || !cloudAheadOf(P)) return ""; const d = G.cloudAhead; return `<p class="note" style="margin:8px 0 4px">Ta partie la plus avancée est en ligne.</p><button class="btn alt" id="cldGo" type="button">Continuer · jour ${d.day || 1} · $${fmt(d.cash || 0)}</button>`; }
function cloudGo() { try { saveNow(); } catch (e) {} G.started = false; G.mission = null; P = null; try { hideScreen(); } catch (e) {} titleScreen(); const c = $("cont"); if (c) c.click(); }
setTimeout(() => { try { if (!VERIFY_URL || navigator.webdriver || P || G.cloudChk) return; const q = store.load(); if (q && q.email && q.pwH) cloudRead(q, null); } catch (e) {} }, 0);
function vNum() { return `<div class="vnum" aria-hidden="true" style="position:fixed;right:calc(8px + env(safe-area-inset-right));bottom:calc(4px + env(safe-area-inset-bottom));font:500 10px var(--font-ui);letter-spacing:.04em;color:rgba(239,234,242,.45);pointer-events:none">V${GAME_V}</div>`; } /* numéro de version, petit et discret */
function cloudPush(force) { // sauvegarde en ligne''')

T0 = '  setMode("title"); setTimeout(() => { if (G.mode === "title") screen.classList.add("titled"); }, 0);\n'
rep(T0, "  if (G.cloudAhead && (!P || !G.started)) cloudTake(); /* V310.323.1 : la partie la plus avancée, lue en ligne, est reprise ici */\n" + T0)
rep('Sur téléphone, pousse le doigt au-delà du rond pour sprinter.</p></div>`);\n  on("cont",', 'Sur téléphone, pousse le doigt au-delà du rond pour sprinter.</p></div>${vNum()}`);\n  on("cont",')
rep('    <button class="btn" id="res" data-focus type="button">Reprendre</button>\n', '    <button class="btn" id="res" data-focus type="button">Reprendre</button>${cloudOffer()}\n')
rep('Arrêter la partie</button></div><button id="quitHidden" type="button" hidden></button></div>`);\n', 'Arrêter la partie</button></div><button id="quitHidden" type="button" hidden></button></div>${vNum()}`); on("cldGo", cloudGo);\n')
rep('    <button class="btn" id="next" data-focus type="button">Jour ${P.day} · 08:00</button>${dayN === 1', '    <button class="btn" id="next" data-focus type="button">Jour ${P.day} · 08:00</button>${cloudOffer()}${dayN === 1')
rep('  on("next", () => { if (G.dawnNext) { G.dawn = 2.6;', '  on("cldGo", cloudGo); on("next", () => { if (G.dawnNext) { G.dawn = 2.6;')
rep("G.me.lvl = null; if (c.jy != null && DK.ready && !(", "G.me.lvl = null; if (c.jy != null && (c.jy > GH(c.x, c.z) + 0.5 || /[?&]cote=0\\b/.test(location.search)) /* V310.323.1 : seulement sur un pont, au sol on reste à côté de la portière */ && DK.ready && !(")
open(p, "w", encoding="utf-8").write(s)

EN = "Your most advanced game is saved online."
T = {"en": ("Ta partie la plus avancée est en ligne.", EN), "de": (EN, "Dein weitester Spielstand ist online gespeichert."), "es": (EN, "Tu partida más avanzada está guardada en línea."),
     "pt": (EN, "Seu jogo mais avançado está salvo online."), "ru": (EN, "Твоя самая продвинутая игра сохранена онлайн.")}
for l, (k, v) in T.items():
    f = os.path.join(di, l + ".json"); raw = open(f, encoding="utf-8").read()
    if k in json.loads(raw): continue
    n = raw.rindex("}"); raw = raw[:n].rstrip() + "," + json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v, ensure_ascii=False) + raw[n:]
    json.loads(raw); open(f, "w", encoding="utf-8").write(raw)
print("reprise : posé")
