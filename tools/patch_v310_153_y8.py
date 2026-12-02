# V310.153 · PORTE Y8 (refus Y8 du 1/12 : SDK, pub, anglais, erreur au chargement) · priorité n°1 du sprint (claude/constancy-correctif-demarrage-90-pourcent-30-11.txt, bloc du haut)
# 1) Porte y8 = « nomail » comme CrazyGames (aucun mail, aucun lien externe, aucun « Garde ta partie sur constancy.fr »)
# 2) SDK Y8 officiel chargé depuis leur CDN dans l'en-tête du zip (tools/mkportail.py, code copié tel quel du portail : Game ID 295639, App ID 6b071a8aa1da3cb00baadcd6), initialisé avant toute pub
# 3) Pubs Y8 : « start » 1,5 s après l'entrée en jeu (après Play), « next » 2,5 s après chaque mission réussie (au plus une toutes les 60 s), jamais pendant une mission ni pendant la conduite d'une mission,
#    jeu en pause (menu sans panneau) et son coupé pendant la pub, reprise à la fin · statistiques pub-y8-<type>-ok / -vide
import os
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if s.count(a) != 1: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
rep('y8: { door: "first", s: "y8", n: "Y8" }', 'y8: { door: "nomail", s: "y8", n: "Y8" } /* V310.153 : porte Y8 sans mail ni lien, comme CrazyGames */')
rep('/* V310.132 : le jeu s\'arrête pendant la pub (mode menu, sans panneau) et repart à la fin */ function adPause() { if (PORTAL !== "pg") return;',
    '/* V310.132 : le jeu s\'arrête pendant la pub (mode menu, sans panneau) et repart à la fin */ function adPause() { if (PORTAL !== "pg" && PORTAL !== "y8") return;')
rep('function adRewarded() {', r'''/* V310.153 · Y8 : pubs « start » (après Play) et « next » (après une mission réussie), le jeu en pause et le son coupé pendant la pub */
function y8Ad(type, name) { try { const sdk = window.__y8Sdk; if (PORTAL !== "y8" || CREATOR || !sdk || !sdk.showAd || y8Ad.busy) return; if (type === "next" && (G.mission || G.mode !== "play" || Date.now() - (y8Ad.t || 0) < 60000)) return; y8Ad.busy = 1; y8Ad.t = Date.now(); let open = 0;
  const done = ok => { if (done.d) return; done.d = 1; y8Ad.busy = 0; y8Ad.t = Date.now(); try { const c = SND.ctx; if (y8Ad.mute && c) { y8Ad.mute = 0; c.resume(); } } catch (e) {} if (open) adUnpause(); stat("pub-y8-" + type + (ok ? "-ok" : "-vide")); };
  sdk.showAd({ type, name, beforeAd: () => { open = 1; adPause(); try { const c = SND.ctx; if (c && c.state === "running") { c.suspend(); y8Ad.mute = 1; } } catch (e) {} }, afterAd: () => done(1), adBreakDone: info => done(open && info && info.breakStatus === "viewed") }).catch(() => done(0)); setTimeout(() => { if (!open) done(0); }, 9000); } catch (e) { y8Ad.busy = 0; } }
function adRewarded() {''')
rep('if (ok && M.type === "livraison") setTimeout(() => { try { txArm(); } catch (e) {} }, 400);',
    'if (ok && PORTAL === "y8") setTimeout(() => { try { y8Ad("next", "mission-complete"); } catch (e) {} }, 2500); /* V310.153 */ if (ok && M.type === "livraison") setTimeout(() => { try { txArm(); } catch (e) {} }, 400);')
rep('setTimeout(() => { try { hypeStart(); } catch (e) {} }, 700); }',
    'setTimeout(() => { try { hypeStart(); } catch (e) {} }, 700); if (PORTAL === "y8" && !y8Ad.started) { y8Ad.started = 1; setTimeout(() => { try { y8Ad("start", "game-start"); } catch (e) {} }, 1500); } }')
open(p, "w", encoding="utf-8").write(s)
# mkportail : SDK Y8 officiel dans l'en-tête du zip y8
m = os.path.join(R, "tools", "mkportail.py"); t = open(m, encoding="utf-8").read()
if "cdn.y8.com" not in t:
    a = 'open(d + "/index.html", "w", encoding="utf-8").write(s)'
    b = r'''if por == "y8":  # V310.153 : SDK Y8 officiel (portail Y8 › Constancy › SDK Initialization, relevé par la BUSINESS le 2/12 12h20), chargé depuis leur CDN, jamais copié dans le zip
    Y8 = """<script src="https://cdn.y8.com/minimal-sdk/2-0/y8.min.js" async></script>
<script>
let y8Sdk;
window.addEventListener("y8sdk.ready", function () {
  y8Sdk = y8.sdk(); window.__y8Sdk = y8Sdk;
  const appConfig = { appId: '6b071a8aa1da3cb00baadcd6', autoLogin: true };
  const adConfig = { gameId: '295639', preloadAdBreaks: 'on', sound: 'on', onReady: () => { window.__y8Ready = 1; } };
  y8Sdk.init(appConfig, adConfig);
  y8Sdk.onAuth((user, error) => {});
}, { once: true });
if (window.y8 && window.y8.emitReadyEvent) { window.y8.emitReadyEvent(); }
</script>
"""
    s = s.replace('<script>window.CONSTANCY_PORTAIL = "y8";</script>', '<script>window.CONSTANCY_PORTAIL = "y8";</script>\n' + Y8, 1); assert "cdn.y8.com/minimal-sdk/2-0/y8.min.js" in s and "295639" in s
''' + a
    assert t.count(a) == 1; t = t.replace(a, b); open(m, "w", encoding="utf-8").write(t)
print("OK", n, "remplacements + mkportail")
