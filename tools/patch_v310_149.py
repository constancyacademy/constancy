# V310.149 · DIAPORAMA PENDANT LE CHARGEMENT DES PLATEFORMES (Thomas 21h28 : « on affiche les images de l'accueil… de quoi faire patienter la personne et se dire que ça vaut le coup d'attendre »,
# point 1 bis de claude/constancy-commande-chargement-rejoins-moi-28-11.txt) · 7 décors du jeu (rendus du jeu lui-même, de nuit : tours, coupé néon de la concession, grande roue du port,
# avenue des palmiers vers La Palme, la ville, vue du nord, allée dorée) en WebP (347 Ko en tout, assets/load/l1..l7.webp), une image toutes les 2,5 s, fondu enchaîné, zoom lent,
# une phrase en anglais par image, la barre et le % en bas · 1re image dès l'écran HTML (0,5 s), les suivantes 1,2 s après, en priorité basse · jamais d'image vide (on reste sur la précédente tant que la suivante n'est pas chargée, dans l'ordre)
import os, re
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if s.count(a) != 1: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
# écran HTML immédiat : 1re image en fond
rep('var b=document.getElementById("boot0");if(b)b.style.display="flex";',
    'var b=document.getElementById("boot0");if(b){b.style.display="flex";b.style.background="linear-gradient(180deg,rgba(11,4,24,.2),rgba(11,4,24,.85)),url(assets/load/l1.webp) center/cover no-repeat,#0b0418";}')
# diaporama dans l'écran de chargement
rep('    const put = () => { if (document.body) document.body.appendChild(ov); else setTimeout(put, 30); }; put();',
    '''    /* V310.149 : diaporama des décors sous l'écran de chargement */ try { const SL = [["l1", "Build your life in Constancy City"], ["l2", "Drive your first neon coupe"], ["l3", "Ride the Ferris wheel on the neon pier"], ["l4", "Cruise the palm avenue to your own island"], ["l5", "Every street is a new chance"], ["l6", "A whole world to explore"], ["l7", "From zero to a life of luxury"]];
      const st = document.createElement("style"); st.textContent = "#plSlides{position:absolute;inset:0;z-index:-1;overflow:hidden;background:#0b0418}#plSlides img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .9s ease;will-change:opacity,transform}#plSlides img.on{opacity:1;animation:plKB 7s linear forwards}@keyframes plKB{from{transform:scale(1.0)}to{transform:scale(1.09)}}#plSlides:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,4,24,.25) 0%,rgba(11,4,24,0) 35%,rgba(11,4,24,.55) 62%,rgba(11,4,24,.92) 100%)}#plCap{font:800 clamp(20px,3.4vw,34px) Inter,system-ui,sans-serif;letter-spacing:.01em;text-shadow:0 2px 14px rgba(0,0,0,.6);margin-bottom:22px;transition:opacity .5s;max-width:92vw}";
      ov.appendChild(st); ov.style.justifyContent = "flex-end"; ov.style.paddingBottom = "max(5vh,24px)"; ov.style.boxSizing = "border-box";
      const box = document.createElement("div"); box.id = "plSlides"; const cap = document.createElement("div"); cap.id = "plCap"; cap.textContent = SL[0][1]; ov.insertBefore(cap, ov.firstChild); ov.insertBefore(box, ov.firstChild);
      const imgs = SL.map(([f], i) => { const im = new Image(); im.decoding = "async"; im.alt = ""; if (i) { try { im.fetchPriority = "low"; } catch (e) {} } box.appendChild(im); return im; }); imgs[0].src = "assets/load/l1.webp"; imgs[0].className = "on";
      setTimeout(() => imgs.forEach((im, i) => { if (i) im.src = "assets/load/" + SL[i][0] + ".webp"; }), 1200);
      let cur = 0; const iv = setInterval(() => { if (!document.getElementById("plLoad")) { clearInterval(iv); return; } const j = (cur + 1) % SL.length, im = imgs[j]; if (im.complete && im.naturalWidth > 0) { imgs[cur].className = ""; im.className = "on"; cur = j; cap.style.opacity = 0; setTimeout(() => { cap.textContent = SL[j][1]; cap.style.opacity = 1; }, 450); } }, 2500);
    } catch (e) { console.warn("diaporama", e); }
    const put = () => { if (document.body) document.body.appendChild(ov); else setTimeout(put, 30); }; put();''')
open(p, "w", encoding="utf-8").write(s)
w = os.path.join(R, "sw.js"); ws = open(w, encoding="utf-8").read(); ws2 = re.sub(r"const V = 'constancy-\d+';", "const V = 'constancy-202611282215';", ws, count=1); assert ws2 != ws; open(w, "w", encoding="utf-8").write(ws2)
print("OK", n, "remplacements")
