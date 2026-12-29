#!/usr/bin/env python3
"""• Graphiste, 27.12.2026 · CROIX1 : une croix toujours visible dans les menus, et un appui à côté ferme (retour de Thomas, 27.12 à 17h53, « Toucher à côté pour fermer » demandé depuis le 19.11).
· Croix de 46 px, fixe, en haut à droite (contre le menu sur grand écran), quel que soit le défilement. Elle fait la même chose que le bouton de sortie qui existe déjà dans le menu (Reprendre, Retour, Fermer, Plus tard…).
· Un appui à côté ferme aussi, dans tous les menus qui ont une sortie. Il faut appuyer ET relâcher à côté : glisser la carte ou faire défiler ne ferme rien. Un appui pendant qu'on écrit range seulement le clavier.
· Depuis un sous-menu de la pause (Classement, Crédits…), la croix ramène droit au jeu.
· Sans sortie d'origine (choix obligatoire : objectif, avatar, questions du Mentor, accueil), pas de croix. Aucun texte ni aucun bouton changé. ?croix1=0 pour revenir.
Usage : python3 tools/patch_graphiste_croix1.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(f, encoding="utf-8").read()
if "const CRX1 = " in s: print("déjà posé"); sys.exit(0)
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
rep('const f = screen.querySelector("[data-focus]"); if (f) f.focus({ preventScroll: true }); }\nfunction hideScreen()', '''const f = screen.querySelector("[data-focus]"); if (f) f.focus({ preventScroll: true }); if (CRX1.on) crx1Show(); }
/* CROIX1 (• Graphiste) : croix fixe et appui à côté, voir tools/patch_graphiste_croix1.py */
const CRX1 = { on: !/[?&]croix1=0\\b/.test(location.search), b: null, t: 0, bas: false, ids: ["back", "back2", "backM", "gBack", "gPkBack", "gcBack", "bdBack", "shBack", "crewBack", "cBack", "mBack", "close", "later", "leave", "no", "stay", "repNon", "res"] };
function crx1Sortie() { if (screen.classList.contains("hidden") || screen.querySelector("#emLater")) return null; const vu = id => { const b = screen.querySelector("#" + id); return b && !b.disabled && b.getClientRects().length ? b : null; };
  if (screen.querySelector(".phone,[data-out]")) return resume; for (const id of CRX1.ids) { const b = vu(id); if (b) return () => b.click(); } if (G.started) { const b = vu("ok"); if (b) return () => b.click(); } return null; }
function crx1Ferme() { const s = crx1Sortie(); if (!s) return; s(); if (G.started && !screen.classList.contains("hidden") && screen.querySelector(".pm[data-out],.phone")) resume(); }
function crx1Dehors(t) { if (!t || !t.closest) return false; if (!t.closest(".phone,.panel,.m3s")) return true; return !!t.closest(".pm") && t.matches(".pm,.pm-top,.pm-grid,.pm-links,.pm-chips,.pm-links i"); }
function crx1Place() { const b = CRX1.b, p = screen.querySelector(".phone,.panel"); if (!b || !p || !screen.classList.contains("hasx")) return; const r = p.getBoundingClientRect(), large = innerWidth - r.right > 66; b.style.left = large ? Math.round(r.right + 12) + "px" : ""; b.style.right = large ? "auto" : ""; b.style.top = large && r.top > 14 ? Math.round(r.top) + "px" : ""; }
function crx1Show() { if (!CRX1.b) { const st = document.createElement("style"); st.textContent = "#scX{display:none;position:fixed;z-index:60;top:calc(8px + env(safe-area-inset-top,0px));right:max(8px,env(safe-area-inset-right,0px));width:46px;height:46px;padding:0;border-radius:50%;border:1px solid rgba(255,255,255,.3);background:rgba(20,10,34,.92);color:#fff;align-items:center;justify-content:center;cursor:pointer;pointer-events:auto;touch-action:manipulation;-webkit-tap-highlight-color:transparent;box-shadow:0 4px 14px rgba(0,0,0,.45)}#scX:active{transform:scale(.94)}#scX svg{width:20px;height:20px;pointer-events:none}#screen.hasx:not(.hidden)~#scX{display:flex}@media (max-width:620px){#screen.map3d~#scX{top:calc(60px + env(safe-area-inset-top,0px))}#screen.hasx:not(.map3d){padding-top:calc(62px + env(safe-area-inset-top,0px))}}@media (orientation:landscape) and (max-height:540px){#screen.hasx:not(.map3d){padding-right:max(62px,calc(62px + env(safe-area-inset-right,0px)))}}"; document.head.append(st);
    const b = CRX1.b = document.createElement("button"); b.id = "scX"; b.type = "button"; b.setAttribute("aria-label", shT("Fermer", "Close")); b.innerHTML = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M3 3l14 14M17 3L3 17"/></svg>'; screen.after(b); b.addEventListener("click", e => { e.stopPropagation(); if (performance.now() - CRX1.t > 250) crx1Ferme(); });
    screen.addEventListener("pointerdown", e => { const a = document.activeElement; CRX1.bas = crx1Dehors(e.target) && !(a && /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName) && screen.contains(a)); }, true); addEventListener("resize", crx1Place); }
  const x = !!crx1Sortie(); CRX1.t = performance.now(); screen.classList.toggle("hasx", x); if (x) { crx1Place(); requestAnimationFrame(crx1Place); }
  if ((x || !screen.onclick) && !screen.classList.contains("map3d")) screen.onclick = x ? e => { if (e.target.closest && e.target.closest("#phBack")) { openPhone(); return; } if (CRX1.bas && crx1Dehors(e.target) && performance.now() - CRX1.t > 350) crx1Ferme(); } : null; }
function hideScreen()''')
open(f, "w", encoding="utf-8").write(s); print("CROIX1 : posé")
