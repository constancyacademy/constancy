# V310.181 · ENTRÉE EN JEU · UNE VIDÉO DE CHARGEMENT QUI DONNE ENVIE D'ATTENDRE (Thomas, 3/12 19h37 : « il faut jouer absolument sur des photos
# qui donnent envie d'attendre… surtout, faut que ça soit des vidéos, pas des images. Évidemment, qualité 60 fps et montrer les meilleurs lieux
# du jeu… des extraits de missions telles que les cyclones, les incendies… » · expert jeu 3/12, tâche 2 · BUSINESS 19h31-19h40 : conversion du gameplay)
# Sous l'écran de chargement des plateformes : une boucle de 12,3 s en 60 i/s, 9 plans de 1,4 s tirés des rushes propres du jeu (branche « rushes ») :
# volcan géant qui crache, cyclone qui suit la voiture, immeuble en feu, coupé nacre aux néons, séisme qui fend la route, T-rex, immeuble en feu de nuit,
# la ville au coucher vue du drone, la tornade qui avale la rue. Vertical 540 × 960 (le format du téléphone, là où 62 % des joueurs partent avant de jouer),
# H.264 1,08 Mo (VP9 en secours), lue pendant qu'elle arrive (faststart). Sa 1re image (15 Ko) est DANS la page : jamais d'écran vide, même avant la vidéo.
# Sur ordinateur : la vidéo au centre, son image floutée derrière. Plus de voile violet. « Your first delivery is waiting. » reste.
# Usage : python3 tools/patch_v310_181_video_chargement.py index.html assets/load/v1_poster.webp
import sys, base64
src, poster = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
P64 = base64.b64encode(open(poster, "rb").read()).decode()
i = s.find('/* V310.149 : diaporama des décors sous l\'écran de chargement */ try {'); j = s.find('} catch (e) { console.warn("diaporama", e); }', i); assert i > 0 and j > i
NEW = '''/* V310.181 (Thomas 3/12 19h37 : des vidéos, pas des images, 60 i/s, cyclones, incendies…) : vidéo de chargement, 1re image dans la page */ try { const PST = "data:image/webp;base64,''' + P64 + '''";
      const st = document.createElement("style"); st.textContent = "#plSlides{position:absolute;inset:0;z-index:-1;overflow:hidden;background:#000}#plSlides .plBg{position:absolute;inset:-60px;background-position:center;background-size:cover;filter:blur(26px) brightness(.5);transform:scale(1.1)}#plSlides video{position:absolute;left:50%;top:0;height:100%;width:auto;max-width:none;aspect-ratio:9/16;transform:translateX(-50%);object-fit:cover;background:center/cover no-repeat}@media (max-aspect-ratio:9/16){#plSlides video{width:100%;height:auto;min-height:100%;top:50%;transform:translate(-50%,-50%)}}#plSlides:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15) 0%,rgba(0,0,0,0) 20%,rgba(0,0,0,0) 55%,rgba(0,0,0,.6) 78%,rgba(0,0,0,.86) 100%)}#plCap{font:800 clamp(20px,3.4vw,34px) Inter,system-ui,sans-serif;letter-spacing:.01em;text-shadow:0 2px 14px rgba(0,0,0,.7);margin-bottom:22px;max-width:92vw}";
      ov.appendChild(st); ov.style.background = "#000"; ov.style.justifyContent = "flex-end"; ov.style.paddingBottom = "max(5vh,24px)"; ov.style.boxSizing = "border-box";
      const box = document.createElement("div"); box.id = "plSlides"; const bg = document.createElement("div"); bg.className = "plBg"; bg.style.backgroundImage = "url(" + PST + ")"; box.appendChild(bg);
      const v = document.createElement("video"); v.muted = true; v.defaultMuted = true; v.loop = true; v.autoplay = true; v.playsInline = true; v.setAttribute("playsinline", ""); v.setAttribute("webkit-playsinline", ""); v.setAttribute("muted", ""); v.preload = "auto"; v.poster = PST; v.style.backgroundImage = "url(" + PST + ")"; box.appendChild(v);
      const cap = document.createElement("div"); cap.id = "plCap"; cap.textContent = "Tornadoes. Fires. A volcano. Your city."; ov.insertBefore(cap, ov.firstChild); ov.insertBefore(box, ov.firstChild);
      v.src = v.canPlayType('video/mp4; codecs="avc1.42E01E"') ? "assets/load/v1.mp4" : "assets/load/v1.webm"; /* H.264 partout (Safari, Chrome) ; VP9 si le navigateur n'a pas H.264 */ const go = () => { try { const pr = v.play(); if (pr && pr.catch) pr.catch(() => {}); } catch (e) {} }; go(); v.addEventListener("canplay", go, { once: true }); addEventListener("pointerdown", go, { once: true, capture: true }); /* lecture refusée (économie d'énergie) : la 1re image reste, la vidéo part au 1er toucher */
      v.addEventListener("playing", () => { if (!window.__plVid) { window.__plVid = Math.round(performance.now()); try { stat("chargement-video-lue"); } catch (e) {} } }, { once: true });
      const kill = setInterval(() => { if (!document.getElementById("plLoad")) { clearInterval(kill); try { v.pause(); v.removeAttribute("src"); v.load(); } catch (e) {} } }, 500); /* jeu lancé : la vidéo s'arrête et libère la mémoire */
    '''
s = s[:i] + NEW + s[j:]
open(src, "w", encoding="utf-8").write(s)
import json, os
for lg, v in {"es": "Tornados. Incendios. Un volcán. Tu ciudad.", "pt": "Tornados. Incêndios. Um vulcão. Sua cidade.", "de": "Tornados. Brände. Ein Vulkan. Deine Stadt."}.items():
    q = os.path.join(os.path.dirname(os.path.abspath(src)), "assets", "i18n", lg + ".json"); d = json.load(open(q, encoding="utf-8")); d["Tornadoes. Fires. A volcano. Your city."] = v
    json.dump(d, open(q, "w", encoding="utf-8"), ensure_ascii=False, indent=None, separators=(",", ":"))
print("OK V310.181 vidéo de chargement 60 i/s (1re image dans la page : %d o)" % len(base64.b64decode(P64)))
