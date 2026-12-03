# V310.181 · ENTRÉE EN JEU · UN ÉCRAN DE CHARGEMENT QUI DONNE ENVIE (file de l'expert jeu du 3/12 17h30, tâche 2 · ordre BUSINESS 19h06, point 1)
# Vu par l'expert (zip CrazyGames V310.171, téléphone, 4 s) : une seule photo violette et délavée, sans action, pendant 10 à 20 s.
# Le diaporama montre les 6 images les plus fortes du jeu, en action (coupé néon de nuit sous la pluie, volcan en éruption au-dessus du parc,
# T-rex, immeuble en feu, la ville au coucher du soleil vue d'en haut, la voiture qui saute), une toutes les 1,8 s avec un léger zoom,
# couleurs justes (plus de voile violet : un simple dégradé noir en bas pour lire), légende courte en bas, « Your first delivery is waiting. » reste.
# Les 2 premières images sont DANS la page (moins de 150 Ko en tout) : la 1re s'affiche avant tout téléchargement ; les 4 autres arrivent après, une par une.
# Usage : python3 tools/patch_v310_181_diaporama.py index.html dossier_images assets/i18n   (dossier : d1.webp … d6.webp, captures du jeu, tests/diapo_capture.js)
import sys, os, base64, json, shutil
src, idir, i18n = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
b64 = [base64.b64encode(open(os.path.join(idir, "d%d.webp" % k), "rb").read()).decode() for k in (1, 2)]
tot = sum(os.path.getsize(os.path.join(idir, "d%d.webp" % k)) for k in (1, 2)); assert tot < 150000, tot
for k in range(3, 7): shutil.copy(os.path.join(idir, "d%d.webp" % k), os.path.join(os.path.dirname(os.path.abspath(src)), "assets", "load", "d%d.webp" % k))
CAP = ["Your neon coupe. Tonight.", "The volcano wakes up.", "The T-rex is loose.", "Fire on the 3rd floor.", "Constancy City at sunset.", "Jump it."]
rep('const SL = [["l1", "Build your life in Constancy City"], ["l2", "Drive your first neon coupe"], ["l3", "Ride the Ferris wheel on the neon pier"], ["l4", "Cruise the palm avenue to your own island"], ["l5", "Every street is a new chance"], ["l6", "A whole world to explore"], ["l7", "From zero to a life of luxury"]];',
    'const SL = [' + ", ".join('["d%d", %s]' % (k + 1, json.dumps(c, ensure_ascii=False)) for k, c in enumerate(CAP)) + '], SLD = ["data:image/webp;base64,' + b64[0] + '", "data:image/webp;base64,' + b64[1] + '"]; /* V310.181 (expert, tâche 2) : 6 images en action, les 2 premières dans la page */')
rep('#plSlides{position:absolute;inset:0;z-index:-1;overflow:hidden;background:#0b0418}#plSlides img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .9s ease;will-change:opacity,transform}#plSlides img.on{opacity:1;animation:plKB 7s linear forwards}@keyframes plKB{from{transform:scale(1.0)}to{transform:scale(1.09)}}#plSlides:after{content:\'\';position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,4,24,.25) 0%,rgba(11,4,24,0) 35%,rgba(11,4,24,.55) 62%,rgba(11,4,24,.92) 100%)}',
    '#plSlides{position:absolute;inset:0;z-index:-1;overflow:hidden;background:#000}#plSlides img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .45s ease;will-change:opacity,transform}#plSlides img.on{opacity:1;animation:plKB 2.6s linear forwards}@keyframes plKB{from{transform:scale(1.0)}to{transform:scale(1.06)}}#plSlides:after{content:\'\';position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.18) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 52%,rgba(0,0,0,.62) 78%,rgba(0,0,0,.86) 100%)}')
rep('ov.appendChild(st); ov.style.justifyContent = "flex-end";', 'ov.appendChild(st); ov.style.background = "#000"; /* V310.181 : plus de fond violet sous les images */ ov.style.justifyContent = "flex-end";')
rep('imgs[0].src = "assets/load/l1.webp"; imgs[0].className = "on";', 'imgs[0].src = SLD[0]; imgs[1].src = SLD[1]; imgs[0].className = "on";')
rep('if (im && !im.src) im.src = "assets/load/" + SL[i][0] + ".webp"; }; setTimeout(() => want(1), 900);', 'if (im && !im.src) im.src = "assets/load/" + SL[i][0] + ".webp"; }; setTimeout(() => want(2), 1200);')
rep('want((j + 1) % SL.length); cap.style.opacity = 0; setTimeout(() => { cap.textContent = SL[j][1]; cap.style.opacity = 1; }, 450); } }, 2500);',
    'want((j + 1) % SL.length); cap.style.opacity = 0; setTimeout(() => { cap.textContent = SL[j][1]; cap.style.opacity = 1; }, 250); } }, 1800);')
open(src, "w", encoding="utf-8").write(s)
X = {"es": ["Tu coupé de neón. Esta noche.", "El volcán despierta.", "El T-rex anda suelto.", "Fuego en el 3.er piso.", "Constancy City al atardecer.", "Sáltalo."],
     "pt": ["Seu cupê neon. Hoje à noite.", "O vulcão acorda.", "O T-rex está solto.", "Fogo no 3º andar.", "Constancy City ao pôr do sol.", "Salta!"],
     "de": ["Dein Neon-Coupé. Heute Nacht.", "Der Vulkan erwacht.", "Der T-Rex ist los.", "Feuer im 3. Stock.", "Constancy City bei Sonnenuntergang.", "Spring!"]}
for lg, L in X.items():
    p = os.path.join(i18n, lg + ".json"); d = json.load(open(p, encoding="utf-8"))
    for k, v in zip(CAP, L): d[k.replace("3rd", "#rd")] = v.replace("3.er", "#.er").replace("3º", "#º").replace("3.", "#.")
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=None, separators=(",", ":"))
print("OK V310.181 diaporama 6 images en action (2 dans la page : %d o)" % tot)
