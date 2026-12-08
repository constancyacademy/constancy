# V310.238c (Directeur 8/12 17h40, ordre de Thomas 17h26 : 82 visiteurs sur 84 ne touchent jamais « Jouer » sur constancy.fr · Thomas : « s'il faut le virer, on le vire »)
# · constancy.fr, nouveau visiteur : quand la ville est prête et qu'il n'a rien touché depuis 1,2 s, il entre tout seul et le rêve (mode histoire) démarre directement, sans écran « Touchez pour entrer » ni « Jouer maintenant »
# · le son part au premier toucher (pastille « 🔊 Touche l'écran pour le son » 7 s) · stats entree-auto, entree-auto-<src>, son-premier-toucher
# · rien ne change pour un joueur qui a une partie, ni sur les plateformes · ?accueil pour garder l'ancien écran
import sys
f = sys.argv[1]; s = open(f, encoding="utf-8").read()
if "V310.238c" in s: print("déjà appliqué"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('if (t) t.textContent = SOCIAL_DIRECT() ? "Touchez pour jouer" : "Touchez pour entrer"; if (bootPend && window.__bootGo) setTimeout(() => window.__bootGo(), 30); });',
    'if (t) t.textContent = SOCIAL_DIRECT() ? "Touchez pour jouer" : "Touchez pour entrer"; if (bootPend && window.__bootGo) setTimeout(() => window.__bootGo(), 30); else entreeAuto(); });')
EA = r'''
/* V310.238c · constancy.fr : le nouveau visiteur entre tout seul quand la ville est prête (82 sur 84 ne touchaient jamais « Jouer ») · le son part au premier toucher */
function entreeAuto() { try { if (PORTAL || CREATOR || /accueil|noreve|autostart/.test(location.search) || navigator.webdriver && !/entreeauto/.test(location.search)) return; let sv = null; try { sv = store.load(); } catch (e) {} if (sv) return;
  setTimeout(() => { try { if (!window.__bootGo || window.__bootGo.d) return; window.__tap0 = window.__tap0 || 1; stat("entree-auto"); stat("entree-auto-" + (SRC || "direct")); window.__bootGo({ type: "auto" }); sonPastille(); } catch (e) {} }, 1200); } catch (e) {} }
function sonPastille() { try { const c = SND.ctx; if (c && c.state === "running") return; const d = document.createElement("div"); d.id = "sonPill"; d.textContent = (LANG === "en" ? "🔊 Tap the screen for sound" : "🔊 Touche l'écran pour le son"); d.style.cssText = "position:fixed;left:50%;bottom:calc(22px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:99990;padding:9px 16px;border-radius:999px;background:rgba(12,10,18,.62);border:1px solid rgba(255,255,255,.16);color:#f2f0ec;font:600 13px Inter,system-ui,sans-serif;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);pointer-events:none;transition:opacity .5s"; document.body.appendChild(d);
  const un = () => { try { audioInit(); const c0 = SND.ctx; if (c0 && c0.state !== "running") c0.resume(); stat("son-premier-toucher"); } catch (e) {} try { d.style.opacity = "0"; setTimeout(() => d.remove(), 600); } catch (e) {} removeEventListener("pointerdown", un, true); removeEventListener("keydown", un, true); };
  addEventListener("pointerdown", un, true); addEventListener("keydown", un, true); setTimeout(() => { d.style.opacity = "0"; setTimeout(() => d.remove(), 600); }, 7000); } catch (e) {} }
'''
rep("function notify(kind, html, secs = 7) {", EA + "function notify(kind, html, secs = 7) {")
open(f, "w", encoding="utf-8").write(s); print("V310.238c appliqué", f)
