# V310.187 · tâche 2 de l'expert (4/12) : ceux qui ne touchent pas les commandes (27 % des joueurs en jeu sur CrazyGames partent sans avoir bougé)
# Plateformes, Jour 1, avant la 1re livraison : aucune commande touchée 4 s après l'entrée en jeu (et aucune carte ni message plein écran) →
#  téléphone : le rond du pouce pulse en rose, une main glisse vers le haut, « Slide up to drive » juste au-dessus
#  ordinateur : les touches ▲ et W dessinées en bas au centre qui s'enfoncent en boucle, « Hold ▲ to drive »
# Disparaît au 1er toucher, ne revient jamais. La voiture ne part JAMAIS seule (règle de Thomas du 22/11). Stats : aide-commandes-vue(-tel|-pc), aide-commandes-ok.
import re, sys, json
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('introuvable (%d) : %s' % (c, a[:90]))
    s = s.replace(a, b)

CODE = r'''
/* V310.187 (tâche 2 de l'expert, 4/12) : aide aux commandes · plateformes, Jour 1, avant la 1re livraison, aucune commande touchée 4 s après l'entrée en jeu · disparaît au 1er toucher et ne revient jamais · la voiture ne part jamais seule */
const AIDC = { t0: 0, done: 0, on: 0, el: null };
function aidcEnd() { if (AIDC.done) return; AIDC.done = 1; if (AIDC.on) { try { stat("aide-commandes-ok"); } catch (e) {} } aidcHide(); }
function aidcHide() { AIDC.on = 0; try { document.querySelectorAll("[data-aidc]").forEach(h => { h.style.visibility = ""; delete h.dataset.aidc; }); } catch (e) {} const d = AIDC.el; AIDC.el = null; if (d) { d.style.transition = "opacity .25s"; d.style.opacity = "0"; setTimeout(() => { try { d.remove(); } catch (e) {} }, 300); } }
function aidcShow() { if (AIDC.el) return; const tel = TOUCH_DEV(), d = document.createElement("div"); d.id = "aidC"; d.style.cssText = "position:fixed;z-index:46;pointer-events:none;left:0;top:0;width:100%;height:100%";
  if (!document.getElementById("aidCss")) { const st = document.createElement("style"); st.id = "aidCss"; st.textContent = "@keyframes aidP{0%,100%{transform:scale(1);box-shadow:0 0 0 3px rgba(255,45,149,.95),0 0 26px rgba(255,45,149,.75)}50%{transform:scale(1.12);box-shadow:0 0 0 6px rgba(255,45,149,.6),0 0 44px rgba(255,45,149,.95)}}@keyframes aidH{0%{transform:translate(-50%,0);opacity:0}12%{opacity:1}70%{transform:translate(-50%,-62px);opacity:1}100%{transform:translate(-50%,-70px);opacity:0}}@keyframes aidK{0%,40%,100%{transform:translateY(0);box-shadow:0 5px 0 #5a1a3c,0 8px 18px rgba(0,0,0,.5)}55%,85%{transform:translateY(4px);box-shadow:0 1px 0 #5a1a3c,0 3px 10px rgba(0,0,0,.5);background:#ff2d95}}#aidC .aidL{position:absolute;left:50%;transform:translateX(-50%);white-space:nowrap;font:800 15px Inter,system-ui,sans-serif;letter-spacing:.02em;color:#fff;background:rgba(20,6,42,.86);border:1.5px solid rgba(255,45,149,.9);border-radius:999px;padding:8px 16px;box-shadow:0 0 20px rgba(255,45,149,.55);text-shadow:0 1px 4px #000}#aidC .aidR{position:absolute;border-radius:50%;animation:aidP 1.1s ease-in-out infinite;will-change:transform}#aidC .aidM{position:absolute;font-size:38px;line-height:1;animation:aidH 1.3s ease-in-out infinite;will-change:transform,opacity;filter:drop-shadow(0 2px 6px rgba(0,0,0,.6))}#aidC .aidK{display:inline-flex;align-items:center;justify-content:center;width:54px;height:54px;margin:0 7px;border-radius:12px;background:#2a0f4a;border:2px solid #ff6fb8;color:#fff;font:800 22px Inter,system-ui,sans-serif;animation:aidK 1.2s ease-in-out infinite}"; document.head.appendChild(st); }
  const H = innerHeight, W = innerWidth;
  if (tel) { let cx = W / 2, cy = H - 95, r = 55; try { const j = document.getElementById("joyHint"); if (j && !j.classList.contains("hidden")) { const b = j.getBoundingClientRect(); if (b.width > 20) { cx = b.left + b.width / 2; cy = b.top + b.height / 2; r = b.width / 2; } } } catch (e) {}
    d.innerHTML = `<div class="aidR" style="left:${cx - r}px;top:${cy - r}px;width:${r * 2}px;height:${r * 2}px"></div><div class="aidM" style="left:${cx}px;top:${cy - 12}px">👆</div><div class="aidL" style="left:${Math.min(W - 110, Math.max(110, cx))}px;top:${cy - r - 96}px">Glisse vers le haut pour rouler</div>`; }
  else { try { const k = document.getElementById("plKeys"); if (k) k.remove(); } catch (e) {} d.innerHTML = `<div class="aidL" style="top:${H - 156}px">Reste appuyé sur ▲ pour rouler</div><div style="position:absolute;left:50%;top:${H - 98}px;transform:translateX(-50%);white-space:nowrap"><span class="aidK">▲</span><span class="aidK" style="animation-delay:.05s">W</span></div>`; }
  document.body.appendChild(d); AIDC.el = d; try { ["help"].concat(tel ? [] : ["joyHint"]).forEach(i => { const h = document.getElementById(i); if (h) { h.style.visibility = "hidden"; h.dataset.aidc = "1"; } }); } catch (e) {} /* une seule consigne à l'écran */ if (!AIDC.on) { AIDC.on = 1; if (!AIDC.seen) { AIDC.seen = 1; try { stat("aide-commandes-vue"); stat("aide-commandes-vue-" + (tel ? "tel" : "pc")); } catch (e) {} } } }
function aidcTick() { if (AIDC.done) return; try { if (!PORTAL || CREATOR || !P || P.dream || (P.day || 1) !== 1 || (P.deliveries || 0) > 0) { if (P && ((P.day || 1) > 1 || (P.deliveries || 0) > 0)) aidcEnd(); return; }
    if (G.joy || (typeof keys !== "undefined" && keys.size) || (typeof GPAD !== "undefined" && GPAD.state) || Math.abs((G.car && G.car.v) || 0) > 0.8 || (G.onFoot && ((G.me && G.me.speed) || 0) > 0.5)) { aidcEnd(); return; }
    const busy = G.mode !== "play" || !G.started || document.hidden || (typeof CINE !== "undefined" && CINE.on) || !!document.querySelector("#guide,#lookCard,.chestc,#pkTitle,#plLoad,#txBar,#screen:not(.hidden) .card");
    if (busy) { if (AIDC.on) aidcHide(); AIDC.t0 = 0; return; } const n = performance.now(); if (!AIDC.t0) AIDC.t0 = n; if (n - AIDC.t0 > 4000) aidcShow(); } catch (e) {} }
setInterval(aidcTick, 200);
addEventListener("keydown", e => { if (!AIDC.done && /^(Arrow(Up|Down|Left|Right)|Key[WASDZQ]|Space)$/.test(e.code || "")) { try { if (G.mode === "play") aidcEnd(); } catch (er) {} } }, true);
addEventListener("pointerdown", e => { if (!AIDC.done && e.target && e.target.tagName === "CANVAS") { try { if (G.mode === "play") aidcEnd(); } catch (er) {} } }, true);
'''
a = s.index('\nfunction r3Closer(')
s = s[:a] + CODE.rstrip('\n') + s[a:]

rep('const GAME_V = "310.186";', 'const GAME_V = "310.187";')
open(P, 'w', encoding='utf-8').write(s)
w = open('sw.js', encoding='utf-8').read(); w = re.sub(r"constancy-\d{12}", 'constancy-202612041330', w, count=1); open('sw.js', 'w', encoding='utf-8').write(w)

# dictionnaires : français → anglais, anglais → espagnol, portugais, allemand
T = {'Glisse vers le haut pour rouler': 'Slide up to drive', 'Reste appuyé sur ▲ pour rouler': 'Hold ▲ to drive'}
X = {'es': {'Slide up to drive': 'Desliza hacia arriba para conducir', 'Hold ▲ to drive': 'Mantén ▲ para conducir'},
     'pt': {'Slide up to drive': 'Deslize para cima para dirigir', 'Hold ▲ to drive': 'Segure ▲ para dirigir'},
     'de': {'Slide up to drive': 'Nach oben wischen zum Fahren', 'Hold ▲ to drive': '▲ gedrückt halten zum Fahren'}}
for l, add in [('en', T)] + list(X.items()):
    p = 'assets/i18n/%s.json' % l; d = json.load(open(p, encoding='utf-8')); d.update(add)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('V310.187 appliqué')
