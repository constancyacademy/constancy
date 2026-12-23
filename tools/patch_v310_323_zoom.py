#!/usr/bin/env python3
# V310.323 · iPhone : la page ne zoome plus quand on touche le côté de l'écran (Thomas, 23.12.2026 18h14 : « quand je clique sur le côté, ça zoome, et je suis en incapacité de dézoomer »)
#   1. Chaque élément porte sa propre règle de toucher (avant : seuls la page et l'image 3D l'avaient, pas les boutons des côtés) : ni double appui, ni pincement de page.
#   2. Les gestes de zoom de Safari sont refusés, le double appui sur l'image 3D aussi. Les boutons, les appuis rapides et le pincement de la carte et des vues restent.
#   3. Champs de texte à 16 px sur téléphone : Safari ne zoome plus dessus.
#   4. Filet : si la page se retrouve zoomée malgré tout, retour à l'échelle normale tout seul, et le pincement pour dézoomer est rendu.
#   5. Le pincement des vues (proche, moyenne, lointaine) demande deux doigts qui bougent sur l'image 3D : un pouce posé d'un côté et un appui de l'autre ne changent plus la vue.
# usage : python3 tools/patch_v310_323_zoom.py index.html   (rejouable · ?zoompage=1 : comme avant)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const ZPG =" in s: print("zoom : déjà posé"); sys.exit(0)
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:90]); s = s.replace(a, b)
JS = r'''/* ============ JAMAIS DE ZOOM DE PAGE SUR TÉLÉPHONE (?zoompage=1 : comme avant) ============ */
const ZPG = { on: !/[?&]zoompage=1/.test(location.search) && !!window.visualViewport && (navigator.maxTouchPoints > 0 || "ontouchstart" in window), z: false, n: 0, t: 0, fix: false, d: 0, lt: 0, lx: 0, ly: 0 };
if (ZPG.on) { const H = document.documentElement, vv = window.visualViewport, big = () => vv.scale > 1.02;
  const st = document.createElement("style"); st.textContent = "html.zpg{touch-action:none;-webkit-text-size-adjust:100%;text-size-adjust:100%}html.zpg body *{touch-action:pan-x pan-y}html.zpg #phoCard,html.zpg #screen{touch-action:pan-y}html.zpgz,html.zpgz body,html.zpgz body *{touch-action:auto!important}@media (pointer:coarse){html.zpg input:not([type=checkbox]):not([type=range]),html.zpg textarea,html.zpg select{font-size:16px!important}}"; document.head.insertBefore(st, document.head.firstChild); H.classList.add("zpg");
  ["gesturestart", "gesturechange", "gestureend"].forEach(n => document.addEventListener(n, e => { if (!ZPG.z && e.cancelable) e.preventDefault(); }, { passive: false, capture: true }));
  document.addEventListener("dblclick", e => { if (e.cancelable) e.preventDefault(); }, { passive: false, capture: true });
  /* deuxième appui rapproché sur l'image 3D ou le vide : refusé à la page (le jeu, lui, le reçoit déjà) · jamais sur un bouton */
  document.addEventListener("touchend", e => { const t = e.target, c = e.changedTouches[0]; if (!c || ZPG.z) return; const n = performance.now(), dbl = n - ZPG.lt < 380 && Math.hypot(c.clientX - ZPG.lx, c.clientY - ZPG.ly) < 60; ZPG.lt = n; ZPG.lx = c.clientX; ZPG.ly = c.clientY; if (dbl && e.cancelable && G.mode === "play" && (t === cv || t === document.body || t === H)) e.preventDefault(); }, { passive: false, capture: true });
  const typing = () => { const a = document.activeElement; return !!a && /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName); };
  const meta = document.querySelector('meta[name="viewport"]'), M0 = meta ? meta.content : "";
  ["touchstart", "touchend", "touchcancel"].forEach(n => window.addEventListener(n, e => { ZPG.d = e.touches.length; }, { passive: true, capture: true }));
  const pose = () => { const b = document.body.style; if (!ZPG.fix || !big()) { if (b.transform) { b.transform = ""; b.transformOrigin = ""; } return; } /* dernier recours : l'interface entière tient dans la partie visible */ b.transformOrigin = "0 0"; b.transform = "translate(" + vv.offsetLeft.toFixed(1) + "px," + vv.offsetTop.toFixed(1) + "px) scale(" + (1 / vv.scale).toFixed(4) + ")"; };
  const tick = () => { ZPG.t = 0; if (!big()) { if (ZPG.z) { ZPG.z = false; ZPG.n = 0; ZPG.fix = false; H.classList.remove("zpgz"); pose(); if (meta) meta.content = M0; window.scrollTo(0, 0); window.dispatchEvent(new Event("resize")); } return; }
    if (!ZPG.z) { ZPG.z = true; ZPG.n = 0; H.classList.add("zpgz"); try { stat("page-zoomee"); } catch (e) {} }
    if (typing()) return go(600); if (ZPG.d > 0 && !ZPG.fix) return go(150); /* un doigt est posé : on attend qu'il se lève */
    ZPG.n++; if (meta && ZPG.n <= 6) meta.content = "width=device-width,initial-scale=1,minimum-scale=1,maximum-scale=" + (ZPG.n % 2 ? "1" : "1.001") + ",viewport-fit=cover,user-scalable=" + (ZPG.n % 2 ? "no" : "0"); window.scrollTo(0, 0); if (ZPG.n >= 3) { ZPG.fix = true; pose(); } go(ZPG.n < 6 ? 160 : 700); };
  const go = ms => { if (!ZPG.t) ZPG.t = setTimeout(tick, ms); };
  const vu = () => { if (big() || ZPG.z) { if (ZPG.fix) pose(); go(60); } }; vv.addEventListener("resize", vu); vv.addEventListener("scroll", vu); window.addEventListener("pageshow", vu); window.addEventListener("orientationchange", () => setTimeout(vu, 500)); vu(); }
'''
rep('// pincer pour zoomer : deux doigts écartés', JS + '// pincer pour zoomer : deux doigts écartés')
rep('if ([...e.touches].every(t => t.clientY < H * 0.68)) pz = { d: d2(e.touches) };', 'if ([...e.touches].every(t => t.clientY < H * 0.68 && (!ZPG.on || t.target === cv)) && !(ZPG.on && (ZPG.z || joyId !== null))) pz = { d: d2(e.touches), s: [...e.touches].map(t => [t.clientX, t.clientY]) };')
rep('if (!pz || e.touches.length !== 2) return; const r = d2(e.touches) / pz.d,', 'if (!pz || e.touches.length !== 2) return; if (ZPG.on && [0, 1].some(i => Math.hypot(e.touches[i].clientX - pz.s[i][0], e.touches[i].clientY - pz.s[i][1]) < 10)) return; /* un vrai pincement : les deux doigts bougent */ const r = d2(e.touches) / pz.d,')
open(p, "w", encoding="utf-8").write(s); print("zoom posé", len(s))
