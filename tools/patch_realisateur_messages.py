# • Réalisateur · V310.322 · Messages à l'écran pendant la conduite (Thomas, 23.12 15h27)
# Usage : python3 tools/patch_realisateur_messages.py index.html
# Une seule insertion, juste avant « function help( ». Aucune ligne existante modifiée. Témoin : ?msgl=0 rend l'affichage d'avant.
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
A = 'function help(text, secs = 5) {'
assert s.count(A) == 1, s.count(A); assert "MSGL" not in s, "déjà posé"
B = r'''/* V310.322 (Thomas, 23.12 15h27 : « les écritures, ça se met souvent devant la voiture… on doit être en capacité de swiper ») · MSGL : tous les messages de conduite dans une seule colonne (#lane), hors de la voiture et de la route · à l'horizontale : à gauche, sous le menu · en vertical : en haut, sous la mission · un glissement ou un appui les chasse · ni flou ni filtre · témoin ?msgl=0 */
const MSGL = { off: /[?&]msgl=0\b/.test(location.search), el: null, top: -1, s: null };
(function () { if (MSGL.off) return; const h = $("help"), n = $("notes"), sb = $("sub"); if (!h || !n || !sb) return;
  const st = document.createElement("style"); st.id = "msglCss"; const L = "body.msgl #lane", F = "body.msgl:has(#lane>.on,#lane .note-bar.on)";
  st.textContent = `
${L}{position:fixed;z-index:30;display:flex;flex-direction:column;gap:6px;pointer-events:none;left:max(12px,env(safe-area-inset-left,0px));top:calc(64px + env(safe-area-inset-top,0px));width:min(330px,calc(50vw - 150px));align-items:flex-start}
${L}>#help,${L}>#voteInv,${L}>#talkie,${L}>#notes,${L}>#sub{position:static!important;inset:auto!important;margin:0!important;max-width:100%!important;box-sizing:border-box;text-align:left!important}
${L}>#help,${L}>#voteInv{order:2;width:auto;font-size:12.5px!important;line-height:1.35!important;padding:8px 12px!important;border:1px solid var(--edge)!important;border-left:2px solid #c9b98a!important;border-radius:12px!important;transform:translateX(-10px)}
${L}>#talkie{order:3;width:100%!important;transform:translateX(-14px)}${L}>#notes{order:4;width:100%!important;transform:none!important}${L}>#sub{order:5;width:auto!important;font-size:12.5px!important;transform:none!important}${L}>#sub:empty{display:none}
${L}>.on{transform:none!important}
${L}>#help:not(.on),${L}>#voteInv:not(.on),${L}>#talkie:not(.on){position:absolute!important;top:0!important;left:0!important;visibility:hidden;transition:opacity .3s,transform .3s,visibility 0s .3s}
${L}>#help,${L}>#voteInv,${L}>#talkie,${L} .note-bar{background:linear-gradient(180deg,rgba(30,26,40,.93),rgba(12,10,18,.95))!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
${L} .note-bar.gold{background:linear-gradient(135deg,rgba(44,10,26,.95),rgba(22,10,18,.95))!important}${L} .note-bar.blue{background:linear-gradient(135deg,rgba(8,26,48,.95),rgba(10,18,32,.95))!important}
${L} .note-bar{font-size:12.5px;padding:8px 12px 8px 10px;transform:translateX(-18px)}${L} .note-bar.on{transform:none}
${L}>#help.on,${L}>#voteInv.on,${L}>#talkie.on,${L} .note-bar.on{pointer-events:auto!important;touch-action:none;cursor:pointer}
body.msgl .chestc.chestt{background:linear-gradient(180deg,rgba(30,26,40,.93),rgba(12,10,18,.95));-webkit-backdrop-filter:none;backdrop-filter:none}
@media (orientation:landscape){body.msgl .chestc.chestt{left:max(12px,env(safe-area-inset-left,0px));right:auto;bottom:auto;top:calc(64px + env(safe-area-inset-top,0px));width:min(300px,calc(50vw - 150px));transform:translateX(-14px);touch-action:none}body.msgl .chestc.chestt.in{transform:none}}
@media (orientation:portrait){body.msgl .chestc.chestt{bottom:auto;top:var(--mlt,calc(112px + env(safe-area-inset-top,0px)));touch-action:none}${L}{left:12px;right:12px;width:auto;top:var(--mlt,calc(112px + env(safe-area-inset-top,0px)));align-items:center}${L}>#help,${L}>#voteInv,${L}>#sub{text-align:center!important}${L}>#help,${L}>#voteInv{border-left:1px solid var(--edge)!important;border-bottom:2px solid #c9b98a!important;transform:translateY(-8px)}${L}>#talkie,${L}>#notes{max-width:440px!important}${L}>#r3Ban{position:static!important;transform:none!important;order:0;max-width:100%!important;box-sizing:border-box;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;background:rgba(12,10,18,.8)!important}${F} .tr .main,${F} #goals{opacity:0!important;pointer-events:none;transition:opacity .3s}}
@media (orientation:landscape) and (max-height:540px){
${L}{width:min(300px,calc(50vw - 88px - max(12px,env(safe-area-inset-left,0px))));top:calc(60px + env(safe-area-inset-top,0px));gap:5px}
${L}>#help,${L}>#voteInv,${L}>#talkie,${L}>#sub,${L} .note-bar{font-size:11.5px!important;line-height:1.3!important}${L}>#help,${L}>#voteInv,${L} .note-bar{padding:6px 10px!important}
${L} .note-bar{flex-direction:column;gap:4px}${L}>#talkie{padding:6px 10px 6px 8px!important;gap:8px}${L}>#talkie .ti{height:28px;width:17px}${L}:has(>#help.on,>#talkie.on)>#notes,${L}:has(>.on,.note-bar.on)>#sub{display:none!important}
${L}>#actBar,${L}>#txBar,${L}>#ctBar{position:static!important;transform:none!important;width:100%!important;box-sizing:border-box;padding:6px 10px!important;font-size:11px!important;order:0}
${L}>#r3Ban{position:static!important;transform:none!important;order:0;white-space:normal!important;max-width:100%!important;box-sizing:border-box;font-size:11.5px!important;padding:5px 11px!important;border-radius:12px!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;background:rgba(12,10,18,.8)!important}
${L}>#cmdTag,${L}>#serieTag{position:static!important;transform:none!important;order:1;font-size:13px!important;padding:4px 12px 5px!important}${L}>#cmdTag:not(.on),${L}>#serieTag[style*="opacity: 0"]{display:none}
body.msgl #zoneT{left:max(12px,env(safe-area-inset-left,0px))!important;right:auto!important;top:calc(62px + env(safe-area-inset-top,0px))!important;text-align:left!important;max-width:calc(50vw - 84px)}body.msgl #zoneT>div{letter-spacing:.06em!important;margin:0!important;font-size:12px!important}body.msgl #zoneT>div:nth-child(2){font-size:24px!important;letter-spacing:0!important}${F} #zoneT{opacity:0!important}
body.msgl #l0bDist{top:calc(60px + env(safe-area-inset-top,0px))!important}body.msgl:has(#mission.hidden) #l0bDist{top:calc(12px + env(safe-area-inset-top,0px))!important}body.msgl #l0bDist .d{font-size:22px!important;display:inline-block;vertical-align:middle}body.msgl #l0bDist .g{margin:0 0 0 8px!important;vertical-align:middle;font-size:11px!important;padding:2px 9px 3px!important;white-space:nowrap!important}
body.msgl #ldCd{top:56px!important;font-size:52px!important}body.msgl #cmdTag,body.msgl #serieTag{max-width:100%}
body.msgl .chestc,body.msgl .pkeep,body.msgl #shopToast{left:max(12px,env(safe-area-inset-left,0px))!important;right:auto!important;bottom:auto!important;top:calc(60px + env(safe-area-inset-top,0px))!important;margin:0!important;width:min(300px,calc(50vw - 72px))!important;transform:none!important;box-sizing:border-box}
body.msgl #aidC .aidL{left:max(12px,env(safe-area-inset-left,0px))!important;top:calc(58px + env(safe-area-inset-top,0px))!important;transform:none!important;font-size:13px!important;padding:6px 13px!important}body.msgl:has(#aidC) #lane{visibility:hidden}
body.msgl:has(#actions:not(.hidden) #quitBtn:not(.hidden)) #mainGoal{visibility:hidden!important}}
@media (orientation:landscape) and (max-height:540px) and (max-width:899px){body.msgl #l0bDist .g span{display:none}}
@media (orientation:landscape) and (max-height:540px) and (min-width:900px){${L}{width:min(300px,calc(50vw - 200px - max(12px,env(safe-area-inset-left,0px))))}}
@media (orientation:landscape) and (max-height:310px){${L}:has(>#help.on)>#talkie{display:none!important}body.msgl:has(#actions:not(.hidden) #turboBtn:not(.hidden)) #mainGoal{visibility:hidden!important}${F} .blrow,body.msgl:has(#actBar,#txBar,#ctBar,#aidC,.chestc,.pkeep,#shopToast,#lane>#cmdTag.on) .blrow{visibility:hidden!important}}
`; document.head.appendChild(st);
  const l = MSGL.el = document.createElement("div"); l.id = "lane"; h.parentNode.insertBefore(l, h); l.append(h, n, sb); document.body.classList.add("msgl");
  /* les cartes créées plus tard (talkie, jauges de poursuite, pourboire, série) rejoignent la colonne */
  const ID = { talkie: 1, actBar: 1, txBar: 1, ctBar: 1, cmdTag: 1, serieTag: 1, r3Ban: 1 }, take = e => { if (e.nodeType === 1 && ID[e.id] && e.parentNode !== l) l.appendChild(e); };
  [...document.body.children].forEach(take); new MutationObserver(M => { for (const m of M) m.addedNodes.forEach(take); }).observe(document.body, { childList: true });
  /* en vertical, la colonne commence sous la mission, la distance et le bandeau · lu 4 fois par seconde, seulement si un message est affiché */
  setInterval(() => { try { if (innerWidth > innerHeight || !(document.querySelector(".chestt") || h.classList.contains("on") || n.childElementCount || sb.innerHTML || (TALKIE.card && TALKIE.card.classList.contains("on")))) return; let b = 104; for (const e of document.querySelectorAll("#mission,#l0bDist,#l0bDist>*,#rexGauge,#cyGauge,#sqGauge")) { const r = e.getBoundingClientRect(); if (r.height > 2 && r.top < innerHeight * 0.4) b = Math.max(b, r.bottom); } b = Math.round(b + 8); if (b !== MSGL.top) { MSGL.top = b; document.documentElement.style.setProperty("--mlt", b + "px"); } } catch (e) {} }, 250);
  /* chasser un message : glissement dans n'importe quel sens (24 px) ou simple appui */
  const bye = (t, dx, dy) => { const k = Math.hypot(dx, dy) || 1, X = dx || dy ? dx / k * 150 : -150, Y = dx || dy ? dy / k * 110 : 0, tel = t.id === "talkie", nb = t.classList.contains("note-bar"); t.style.pointerEvents = "none";
    let fini = 0; const end = () => { if (fini) return; fini = 1; if (t.id === "help") { t.classList.remove("on"); G.helpTimer = 0; } else if (tel) { if (MR.on) mrSkip(); else { TALKIE.hideT = 0; t.classList.remove("on"); document.body.classList.remove("tkon"); } } else if (nb || t.id === "voteInv") t.remove(); t.style.pointerEvents = ""; t.style.translate = ""; t.style.transition = ""; };
    try { const a = t.animate([{ translate: `${dx}px ${dy}px`, opacity: 1 }, { translate: `${X}px ${Y}px`, opacity: 0 }], { duration: 200, easing: "ease-in" }); a.onfinish = end; setTimeout(end, 260); } catch (e) { end(); } try { stat("message-chasse"); } catch (e) {} };
  l.addEventListener("pointerdown", e => { if (e.target.closest("button,a")) return; const t = e.target.closest("#help,#talkie,#voteInv,.note-bar"); if (!t) return; e.stopPropagation(); MSGL.s = { t, id: e.pointerId, x: e.clientX, y: e.clientY, dx: 0, dy: 0 }; try { t.setPointerCapture(e.pointerId); } catch (_) {} }, true);
  l.addEventListener("pointermove", e => { const s = MSGL.s; if (!s || s.id !== e.pointerId) return; s.dx = e.clientX - s.x; s.dy = e.clientY - s.y; s.t.style.translate = s.dx + "px " + s.dy + "px"; }, true);
  const up = e => { const s = MSGL.s; if (!s || s.id !== e.pointerId) return; MSGL.s = null; const d = Math.hypot(s.dx, s.dy); if (e.type === "pointerup" && (d > 24 || d < 7)) bye(s.t, d < 7 ? 0 : s.dx, d < 7 ? 0 : s.dy); else s.t.style.translate = ""; };
  l.addEventListener("pointerup", up, true); l.addEventListener("pointercancel", up, true);
  /* les cartes « Demain », coffre et Avent se chassent aussi d'un glissement (l'appui garde leurs boutons) */
  let c0 = null; document.addEventListener("pointerdown", e => { const c = e.target.closest && e.target.closest(".chestc.chestt"); c0 = c ? { c, id: e.pointerId, x: e.clientX, y: e.clientY } : null; }, true);
  document.addEventListener("pointerup", e => { const k = c0; c0 = null; if (!k || k.id !== e.pointerId || Math.hypot(e.clientX - k.x, e.clientY - k.y) < 28) return; const g = k.c.querySelector("#tmwGo"); if (g) g.click(); else { k.c.classList.remove("in"); setTimeout(() => k.c.remove(), 500); } }, true);
})();
'''
s = s.replace(A, B + A); open(p, "w", encoding="utf-8").write(s); print("ok, messages de conduite posés")
