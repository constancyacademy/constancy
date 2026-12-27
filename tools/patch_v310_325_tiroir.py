#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · OEIL1 : l'œil et les néons sont là dès la prise de contrôle, après le rêve (Thomas, 27.12 : « un menu qui se déroule, plus attirant », la forme est à nous).
· Ils ne sont plus cachés par l'écran allégé du Jour 1 (PR18), qui garde tout le reste.
· Au téléphone, une languette rose sort du bouton menu et déroule l'œil et les néons au premier instant au volant. Un toucher la replie ou la déroule, le choix est gardé.
· Ordinateur : boutons au même endroit qu'avant, présents dès le départ.
?tiroir=0 pour couper. Usage : python3 tools/patch_v310_325_tiroir.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const TIR = {" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("function m18Css() {", r"""/* V310.325 (OEIL1) · l'œil et les néons dès la prise de contrôle · au téléphone, une languette les déroule · ?tiroir=0 */
const TIR = { on: !/[?&]tiroir=0\b/.test(location.search), el: null, vu: false, k: "constancy-tiroir" };
if (TIR.on) M18.L = M18.L.filter(g => !g.includes("#viewBtn"));
function tirPose() { const v = $("viewBtn"), sh = $("shopBtn"), h = $("hornBtn"); if (!v || !sh || !TOUCH_DEV()) { TIR.el = 0; return; }
  const st = document.createElement("style"); st.id = "tircss"; st.textContent = `#tir{position:relative;display:flex;align-items:center;gap:8px;max-width:240px;margin-left:3px;transition:max-width .42s cubic-bezier(.3,1.15,.45,1)}
#tir::before{content:"";position:absolute;inset:-5px -4px -5px -6px;border-radius:999px;background:linear-gradient(90deg,rgba(255,45,149,.30),rgba(120,40,160,.24) 60%,rgba(63,240,255,.16));border:1px solid rgba(255,122,198,.62);box-shadow:0 0 16px rgba(255,45,149,.35);transform-origin:0 50%;transition:transform .42s cubic-bezier(.3,1.3,.5,1);pointer-events:none}
#tir .menu-btn{flex:none;transition:transform .42s cubic-bezier(.3,1.45,.5,1),opacity .22s,background .2s}#tir #shopBtn{transition-delay:.06s}#tir #hornBtn{transition-delay:.12s}
#tirBtn{position:relative;flex:none;width:30px;height:38px;margin:0 2px 0 -2px;padding:0;border:0;background:none;color:#ffb3dc;pointer-events:auto;cursor:pointer;display:grid;place-items:center;-webkit-tap-highlight-color:transparent}
#tirBtn::after{content:"";position:absolute;inset:-8px -8px -8px -2px}#tirBtn svg{width:16px;height:16px;transition:transform .42s cubic-bezier(.3,1.3,.5,1);filter:drop-shadow(0 0 5px #ff2d95)}
#tir.plie{max-width:34px}#tir.plie .menu-btn{position:absolute;left:0;opacity:0;pointer-events:none;transform:translateX(-30px) scale(.3) rotate(-60deg);transition-delay:0s}#tir.plie #tirBtn{margin-left:2px}#tir.plie #tirBtn svg{transform:rotate(180deg)}
#tir.neuf::before{animation:tirLum 1.1s ease-out .3s 2}@keyframes tirLum{0%,100%{box-shadow:0 0 16px rgba(255,45,149,.35)}45%{box-shadow:0 0 30px 5px rgba(255,79,200,.85)}}
@media (prefers-reduced-motion:reduce){#tir,#tir *,#tir::before{transition:none!important;animation:none!important}}`; document.head.appendChild(st);
  const d = document.createElement("div"); d.id = "tir"; d.className = "plie"; v.before(d); d.append(v, sh); if (h) d.append(h);
  const b = document.createElement("button"); b.type = "button"; b.id = "tirBtn"; b.setAttribute("aria-label", "Vue et boutique"); b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>'; d.append(b); TIR.el = d;
  b.addEventListener("click", e => { e.stopPropagation(); const p = d.classList.toggle("plie"); d.classList.remove("neuf"); try { localStorage.setItem(TIR.k, p ? "0" : "1"); } catch (x) {} stat(p ? "tiroir-plie" : "tiroir-deroule"); }); }
/* premier instant au volant : la languette se déroule d'elle-même, sauf si le joueur l'a repliée */
function tirTick() { if (!TIR.on || TIR.vu || TIR.el === 0 || (typeof DREAM !== "undefined" && DREAM.on) || G.mode !== "play" || !G.started) return; if (!TIR.el) { tirPose(); TIR.t = performance.now(); return; } if (performance.now() - TIR.t < 700) return; TIR.vu = true;
  let z = "1"; try { z = localStorage.getItem(TIR.k) || "1"; } catch (e) {} if (z !== "0") { TIR.el.classList.remove("plie"); TIR.el.classList.add("neuf"); setTimeout(() => TIR.el.classList.remove("neuf"), 3200); } }
function m18Css() {""")
rep("function m18Tick(dt) { if (M18.done) return;", "function m18Tick(dt) { if (!TIR.vu) tirTick(); if (M18.done) return;")
rep("""    const st = GUIDE[i]; let el = $(st.el);""", """    const st = GUIDE[i]; if (st.el === "viewBtn" && TIR.el) TIR.el.classList.remove("plie"); let el = $(st.el);""")
open(f, "w", encoding="utf-8").write(s); print("posé")
