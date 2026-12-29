#!/usr/bin/env python3
"""• Graphiste, 27.12.2026 · FOND1 : le fond du chargement remplit tout l'écran (retour de Thomas, 27.12 à 17h53, « déjà demandé »).
· Cause : la vidéo gardait son format 9/16. Sur iPhone, quand la barre de Safari est affichée, l'écran est plus large que 9/16 : bandes floues à gauche et à droite.
· Maintenant : bord à bord dans tous les formats, sans déformer (les bords sont coupés). Téléphone couché : la version horizontale, qui existe déjà, et elle suit si on tourne le téléphone.
· Textes, logo, barre et sons inchangés. ?fond1=0 pour revenir. Usage : python3 tools/patch_graphiste_fond1.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(f, encoding="utf-8").read()
if "const FOND1 = " in s: print("déjà posé"); sys.exit(0)
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
rep('ov.appendChild(st); ov.style.background = "#000";', 'const FOND1 = !/[?&]fond1=0\\b/.test(location.search); /* FOND1 (• Graphiste) : le fond remplit l\'écran, voir tools/patch_graphiste_fond1.py */ if (FOND1) st.textContent += "#plSlides video{left:0!important;top:0!important;width:100%!important;height:100%!important;min-height:0!important;transform:none!important;aspect-ratio:auto!important;object-fit:cover}"; ov.appendChild(st); ov.style.background = "#000";')
i = s.index('PST2 = VPC ? "'); j = s.index('" : PST;', i)
s = s[:i] + 'couche = () => FOND1 ? innerWidth > innerHeight * 1.05 : VPC, PSTH = "' + s[i + len('PST2 = VPC ? "'):j] + '", PST2 = couche() ? PSTH : PST;' + s[j + len('" : PST;'):]
rep('v.src = v.canPlayType(\'video/mp4; codecs="avc1.42E01E"\') ? (VPC ? "assets/load/v4.mp4" : "assets/load/v3.mp4") : (VPC ? "assets/load/v4.webm" : "assets/load/v3.webm");',
    'v.src = vSrc(couche());')
rep('const cap = document.createElement("div"); cap.id = "plCap";', 'const vSrc = h => "assets/load/" + (h ? "v4" : "v3") + (v.canPlayType(\'video/mp4; codecs="avc1.42E01E"\') ? ".mp4" : ".webm");\n      if (FOND1 && window.CONSTANCY_PORTAIL !== "pk") { let h0 = couche(); const tourne = () => { if (!document.getElementById("plLoad")) { removeEventListener("resize", tourne); return; } const h = couche(); if (h === h0) return; h0 = h; v.poster = h ? PSTH : PST; v.style.backgroundImage = bg.style.backgroundImage = "url(" + v.poster + ")"; v.src = vSrc(h); try { const pr = v.play(); if (pr && pr.catch) pr.catch(() => {}); } catch (e) {} }; addEventListener("resize", tourne); }\n      const cap = document.createElement("div"); cap.id = "plCap";')
open(f, "w", encoding="utf-8").write(s); print("FOND1 : posé")
