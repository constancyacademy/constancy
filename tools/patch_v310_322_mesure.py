#!/usr/bin/env python3
# V310.322 · Mesure ?fps=1 : l'appareil et la version en tête du nom, et 2 lignes courtes de plus par tranche de 30 s
#
# Demandes du • Analyste (23.12.2026 15h30 et 15h59) : « applegpu » ne distingue pas l'iPhone de Safari sur Mac, la version du jeu n'est pas
# dans le nom, la fin des noms est coupée à 40 caractères (dessins, définition et images lentes perdus), les triangles ne sont pas envoyés,
# et la ligne « carte » portait un faux « c0-r0 » (compteurs déjà remis à zéro par la ligne « jeu »).
#   · fpsq-iph322-jeu-min15-moy45-w1-c8-r6-applegpu   appareil (iph, ipad, and, mac, win, x) et version, puis tranche, calcul et rendu en ms
#   · fpsd-iph322-w1-d650-p160-l35-v55-t850-f10       dessins, définition × 100, % d'images de plus de 20 ms, vue × 100, milliers de triangles,
#                                                     halo (1 ou 0) puis couleur retirée (1 ou 0)
#   · fpsh-iph322-w1-m412-g7-p3-t2-e4-q0-o1           à-coups : plus longue image en ms, nombre d'images de plus de 100 ms, dont celles où un
#                                                     programme de rendu a été compilé (p), une texture envoyée (t), une géométrie envoyée (e),
#                                                     la définition changée (q), rien de tout cela (o)
#   La 2e et la 3e ligne ne partent qu'une fois par tranche, avec la première ligne de la tranche.
# Liens d'essai ?fps=1 seulement, comme avant. Aucune donnée personnelle.
#
# usage : python3 tools/patch_v310_322_mesure.py index.html
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:100])
    s = s.replace(a, b)


rep('for (const kk in FPSL.a) { const B = FPSL.a[kk]; if (!B.n) continue; const nm = "fpsq-" + kk + "-min" + Math.round(B.mn) + "-moy" + Math.round(B.s / B.n) + "-" + FPSL.gpu + (kk === "jeu" || !FPSL.a.jeu || !FPSL.a.jeu.n ? fpsSuf() : ""); FPSL.a[kk] = { mn: 1e9, s: 0, n: 0 }; window.__fpsq = (window.__fpsq || []).concat([nm]);\n    try {',
    '{ const dv_ = fpsDev(); let S_ = null; /* V310.322 : appareil et version en tête, chiffres utiles dans les 40 premiers caractères, 2 lignes courtes de plus par tranche (dessins, à-coups) */ for (const kk in FPSL.a) { const B = FPSL.a[kk]; if (!B.n) continue; const un_ = !S_; if (un_) S_ = fpsSuf3(); const nm0 = "fpsq-" + dv_ + "-" + kk + "-min" + Math.round(B.mn) + "-moy" + Math.round(B.s / B.n) + (un_ ? S_.q : "") + "-" + FPSL.gpu, L_ = un_ ? [nm0, "fpsd-" + dv_ + S_.d, "fpsh-" + dv_ + S_.h] : [nm0]; FPSL.a[kk] = { mn: 1e9, s: 0, n: 0 }; window.__fpsq = (window.__fpsq || []).concat(L_);\n    for (const nm of L_) { try {')
rep('encodeURIComponent(nm) + "&s=fpstest" + devQ(), { mode: "no-cors", keepalive: true, cache: "no-store" }).catch(() => {}); } catch (e) {} } }',
    'encodeURIComponent(nm) + "&s=fpstest" + devQ(), { mode: "no-cors", keepalive: true, cache: "no-store" }).catch(() => {}); } catch (e) {} } } } }')
rep('function fpsLog(f) {',
    'function fpsDev() { let d = "x"; try { const ua = navigator.userAgent || ""; d = /iPhone|iPod/.test(ua) ? "iph" : /iPad/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1) ? "ipad" : /Android/.test(ua) ? "and" : /Macintosh|Mac OS X/.test(ua) ? "mac" : /Windows/.test(ua) ? "win" : "x"; } catch (e) {} return d + String(GAME_V).replace(/^\\d+\\./, "").replace(/[^0-9]+/g, "_"); }\n'
    'function fpsSuf3() { const n = Math.max(1, FPSL.nf), pr = renderer ? renderer.getPixelRatio() : 0, w = "-w" + FPSL.w, fx = typeof FXR !== "undefined" && FXR.on ? 1 : 0, ng = cv.classList.contains("nograde") ? 1 : 0;\n'
    '  const o = { q: w + "-c" + Math.round(FPSL.cs / n) + "-r" + Math.round(FPSL.rs / n), d: w + "-d" + Math.round(FPSL.ds / n) + "-p" + Math.round(pr * 100) + "-l" + Math.round(FPSL.nl / n * 100) + "-v" + Math.round((G.viewK || 1) * 100) + "-t" + Math.round((FPSL.ts || 0) / n / 1000) + "-f" + fx + ng,\n'
    '    h: w + "-m" + Math.round(FPSL.mx || 0) + "-g" + (FPSL.hg || 0) + "-p" + (FPSL.hp || 0) + "-t" + (FPSL.ht || 0) + "-e" + (FPSL.he || 0) + "-q" + (FPSL.hq || 0) + "-o" + (FPSL.ho || 0) };\n'
    '  FPSL.nf = FPSL.nl = FPSL.cs = FPSL.rs = FPSL.ds = FPSL.ts = FPSL.mx = FPSL.hg = FPSL.hp = FPSL.ht = FPSL.he = FPSL.hq = FPSL.ho = 0; return o; }\n'
    '/* à-coups : une image de plus de 100 ms est rangée selon ce qui est arrivé pendant elle (programme compilé, texture ou géométrie envoyée à la puce, définition changée) */\n'
    'function fpsHit(iv) { try { const I = renderer.info, np = I.programs ? I.programs.length : 0, nt = I.memory.textures, ng = I.memory.geometries, pr = renderer.getPixelRatio(); if (iv > (FPSL.mx || 0)) FPSL.mx = iv;\n'
    '  if (iv > 100 && FPSL.hn != null) { FPSL.hg = (FPSL.hg || 0) + 1; let c = 0; if (np > FPSL.hn) { FPSL.hp = (FPSL.hp || 0) + 1; c = 1; } if (nt > FPSL.hx) { FPSL.ht = (FPSL.ht || 0) + 1; c = 1; } if (ng > FPSL.hy) { FPSL.he = (FPSL.he || 0) + 1; c = 1; } if (pr !== FPSL.hr) { FPSL.hq = (FPSL.hq || 0) + 1; c = 1; } if (!c) FPSL.ho = (FPSL.ho || 0) + 1; }\n'
    '  FPSL.hn = np; FPSL.hx = nt; FPSL.hy = ng; FPSL.hr = pr; } catch (e) {} }\n'
    'function fpsLog(f) {')
rep('FPSL.rf += performance.now() - t0; FPSL.dc += this.info.render.calls; }; }', 'FPSL.rf += performance.now() - t0; FPSL.dc += this.info.render.calls; FPSL.tc = (FPSL.tc || 0) + this.info.render.triangles; }; }')
rep('FPSL.ds += FPSL.dc; if (DIAG.on) diagFrame(iv); } FPSL.lt = nw; FPSL.rf = 0; FPSL.dl = FPSL.dc; FPSL.dc = 0; }',
    'FPSL.ds += FPSL.dc; FPSL.ts = (FPSL.ts || 0) + (FPSL.tc || 0); fpsHit(iv); if (DIAG.on) diagFrame(iv); } FPSL.lt = nw; FPSL.rf = 0; FPSL.dl = FPSL.dc; FPSL.dc = 0; FPSL.tc = 0; }')

open(p, "w", encoding="utf-8").write(s)
print("ok")
