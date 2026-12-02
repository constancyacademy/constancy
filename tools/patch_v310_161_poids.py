# V310.161 (BUSINESS 2/12 16h06 : « repasser sous 16 Mo au chargement », V310.155 à 16,5 Mo sur CrazyGames contre 16,1 Mo en V310.148)
# · diaporama de chargement : images 960 × 540 recompressées (356 → 241 ko, fichiers dans assets/load), chacune téléchargée juste avant d'être montrée
# · CrazyGames : moutons et cochons animés de la ferme (0,6 Mo) téléchargés une fois en jeu, comme les vaches et les chevaux
import sys
p = sys.argv[1]; s = open(p).read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)

rep("""      setTimeout(() => imgs.forEach((im, i) => { if (i) im.src = "assets/load/" + SL[i][0] + ".webp"; }), 1200);""",
    """      /* V310.161 : chaque image est demandée juste avant son tour (avant : les 7 d'un coup à 1,2 s, comptées dans le poids du chargement) */ const want = i => { const im = imgs[i]; if (im && !im.src) im.src = "assets/load/" + SL[i][0] + ".webp"; }; setTimeout(() => want(1), 900);""")
rep("""const j = (cur + 1) % SL.length, im = imgs[j]; if (im.complete && im.naturalWidth > 0) { imgs[cur].className = ""; im.className = "on"; cur = j;""",
    """const j = (cur + 1) % SL.length, im = imgs[j]; want(j); if (im.complete && im.naturalWidth > 0) { imgs[cur].className = ""; im.className = "on"; cur = j; want((j + 1) % SL.length);""")
rep("""|cowq|combine3|horseq|""", """|cowq|sheepq|pigq|combine3|horseq|""")
rep("""    spawnPen(); MODELS_P.then(() => { try { spawnPen(); } catch (e) {} }); }""",
    """    spawnPen(); MODELS_P.then(() => { try { spawnPen(); } catch (e) {} }); { /* V310.161 : sur CrazyGames, moutons et cochons arrivent après l'entrée en jeu · on les pose dès qu'ils sont là */ let n = 0; const again = () => { if (!(COUNTRY.penA || []).some(q => !q.m) || ++n > 120) return; try { spawnPen(); } catch (e) {} setTimeout(again, 5000); }; setTimeout(again, 5000); } }""")
# aéroport « dans le noir » sur la carte (Thomas, 2/12 16h14, retour ouvert depuis le 1/12) : le béton de la presqu'île (1 440 × 320 m) prenait la teinte mauve sombre du soir · béton plus clair et légère lueur propre, comme les tarmacs éclairés
rep("""  const conc = new THREE.MeshLambertMaterial({ color: 0xc9c6bf, map: imgTex("pave", 40) }), wallM""", """  const conc = new THREE.MeshLambertMaterial({ color: 0xe6e3dc, emissive: 0x2c2a33, map: imgTex("pave", 40) }) /* V310.161 (Thomas : « l'aéroport est toujours dans le noir, en vue de la map ») */, wallM""")

open(p, 'w').write(s); print('OK poids', p)
