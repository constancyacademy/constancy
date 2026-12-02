# V310.159 (Thomas, 2/12 16h14) : objectif respecté (plus de « salle de sport » pour un joueur Cash), feux d'artifice à la place des explosions de la première minute,
# billets ramassés avec un bruit de jackpot et un « +$ » qui se voit.
import sys
p = sys.argv[1]; s = open(p).read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)

# 1) la partie provisoire créée pendant l'écran de l'adresse prend l'objectif choisi au miroir (Cash par défaut), jamais « Muscle » d'office
rep("""  pickMus = look.gender === "femme" ? "fessiers" : "bras"; P = freshSave("muscle", pickMus); P.look = Object.assign({}, look); Object.assign(P, acc); saveNow();""",
    """  pickMus = look.gender === "femme" ? "fessiers" : "bras"; { /* V310.159 (Thomas, 2/12 16h14 : « on me demande d'aller à la salle de sport alors que j'ai choisi l'option cash ») : la partie provisoire (pendant l'écran de l'adresse) avait l'objectif Muscle · elle prend l'objectif choisi au miroir, Cash par défaut */ const k0 = MOBJ.k && OBJ[MOBJ.k] ? MOBJ.k : "cash"; P = freshSave(k0, pickMus); P.goal = { type: k0, tier: 0, base: k0 === "muscle" ? MUSCLES[pickMus].base : 0 }; } P.look = Object.assign({}, look); Object.assign(P, acc); saveNow();""")
rep("""        if (!P) { pickMus = look.gender === "femme" ? "fessiers" : "bras"; P = freshSave("muscle", pickMus); P.look = Object.assign({}, look); P.goal = { type: "muscle", tier: 0, base: MUSCLES[pickMus].base }; if (!after) after = () => startPlayHome(); }""",
    """        if (!P) { pickMus = look.gender === "femme" ? "fessiers" : "bras"; const k0 = MOBJ.k && OBJ[MOBJ.k] ? MOBJ.k : "cash"; /* V310.159 : objectif choisi, Cash par défaut (avant : Muscle d'office) */ P = freshSave(k0, pickMus); P.look = Object.assign({}, look); P.goal = { type: k0, tier: 0, base: k0 === "muscle" ? MUSCLES[pickMus].base : 0 }; if (!after) after = () => startPlayHome(); }""")

# 2) première minute : plus de boules de feu au sol ni de secousse, des gerbes de feux d'artifice dans le ciel
rep("""function hypeBoom() { const o = target(), f = hypeFwd(), sd = Math.random() < 0.5 ? -1 : 1, fw = 28 + Math.random() * 26, sw = sd * (11 + Math.random() * 12), x = o.x + f.x * fw - f.z * sw, z = o.z + f.z * fw + f.x * sw, y = GH(x, z) + 1.2;""",
    """/* V310.159 (Thomas, 2/12 16h14 : « les explosions au début, non, on dirait qu'on a la guerre · mettons davantage de feux d'artifice dans le ciel ») : plus de boule de feu au sol, plus de secousse ni de vibration · 2 à 3 gerbes de feux d'artifice haut dans le ciel, devant le joueur */
function hypeBoom() { const o = target(), f = hypeFwd(), n = 2 + (Math.random() < 0.5 ? 1 : 0); for (let k = 0; k < n; k++) { const sd = Math.random() < 0.5 ? -1 : 1, fw = 45 + Math.random() * 40, sw = sd * (8 + Math.random() * 30), x = o.x + f.x * fw - f.z * sw, z = o.z + f.z * fw + f.x * sw; try { fwBurst(x, GH(x, z) + 26 + Math.random() * 22, z); } catch (e) {} } HYPE.n++; }
function hypeBoomOld() { const o = target(), f = hypeFwd(), sd = Math.random() < 0.5 ? -1 : 1, fw = 28 + Math.random() * 26, sw = sd * (11 + Math.random() * 12), x = o.x + f.x * fw - f.z * sw, z = o.z + f.z * fw + f.x * sw, y = GH(x, z) + 1.2;""")
rep("""  if (!end && T >= HYPE.nextBoom) { HYPE.nextBoom = T + (T < 15 ? 2 : 3.5) + Math.random() * 2.5; try { hypeBoom(); } catch (e) {} }""",
    """  if (!end && T >= HYPE.nextBoom) { HYPE.nextBoom = T + (T < 15 ? 1.6 : 2.6) + Math.random() * 2; try { hypeBoom(); } catch (e) {} }""")

# 3) billets ramassés : jackpot qu'on entend + « +$ » qui se voit
rep("""  if (HYPE.acc && (HYPE.cashT -= dt) <= 0) { HYPE.cashT = 0.35; try { addCash(HYPE.acc * 10, true); } catch (e) {} HYPE.got = (HYPE.got || 0) + HYPE.acc; HYPE.acc = 0; }""",
    """  if (HYPE.acc && (HYPE.cashT -= dt) <= 0) { HYPE.cashT = 0.35; try { addCash(HYPE.acc * 10, true); jackpot(HYPE.acc); } catch (e) {} HYPE.got = (HYPE.got || 0) + HYPE.acc; HYPE.acc = 0; }""")
rep("""function cashFly(n) {""", """/* V310.159 (Thomas, 2/12 16h14 : « il faut qu'on entende des bruits de jackpot, que la personne comprenne qu'on gagne de l'argent ») · pièces qui tintent en cascade (synthèse, rien à télécharger), au plus une cascade toutes les 0,3 s */
let jackT = 0; function jackpot(n) { const t = performance.now(); if (t - jackT < 300) return; jackT = t; try { beep([[1568, .05], [2093, .05], [2637, .06], [3136, .12]], "triangle", 0.05); setTimeout(() => beep([[2349, .04], [3136, .09]], "square", 0.025), 90); if (n >= 3) setTimeout(() => beep([[2093, .05], [2637, .05], [3520, .14]], "triangle", 0.045), 170); } catch (e) {} }
function cashFly(n) {""")
rep("""d.style.color = n >= 0 ? "var(--cash)" : "var(--danger)"; d.classList.add("on");""",
    """d.style.color = n >= 0 ? "var(--cash)" : "var(--danger)"; d.classList.add("on"); if (n > 0) { d.classList.remove("pop"); void d.offsetWidth; d.classList.add("pop"); } /* V310.159 : le « +$ » rebondit à chaque gain */""")
rep(""".delta{font-family:var(--font-ui);font-weight:600;font-size:15px;height:18px;text-shadow:0 1px 4px #000}""",
    """.delta{font-family:var(--font-ui);font-weight:700;font-size:20px;height:24px;text-shadow:0 0 12px rgba(255,214,90,.75),0 1px 4px #000;transform-origin:100% 50%}.delta.pop{animation:dpop .55s cubic-bezier(.2,1.6,.4,1)}@keyframes dpop{0%{transform:scale(.6)}45%{transform:scale(1.4)}100%{transform:scale(1)}}""")

# 4) « Mon perso » : le vrai personnage 3D du jeu (même rendu que les looks), plus le dessin en blocs
rep("""<h2>Ton perso</h2>
    <div class="card avatar">${avatarSvg()}<div class="statline">""", """<h2>Ton perso</h2>
    <div class="card avatar">${persoPic()}<div class="statline">""")
rep("""function openPersoDetails() {""", """/* V310.159 (Thomas, 2/12 16h14 : « quand on clique sur mon perso, ça serait bien d'avoir un vrai personnage, plutôt qu'un truc en 3D en cube ») : vignette rendue avec le vrai modèle du jeu et ton look · le dessin d'avant reste en secours */
function persoPic() { try { if (!HQ.ready || !P || !P.look) return avatarSvg(); const L = P.look, src = snapshot("perso-" + JSON.stringify(L), () => { const h = makeHuman(lookHuman(L)); h.rotation.y = 0.3; const g = new THREE.Group(); g.add(h); return g; }, 180, 240, 0.85); if (!src) return avatarSvg(); return `<img src="${src}" alt="" style="width:120px;height:160px;object-fit:contain;flex:none;background:radial-gradient(circle at 50% 70%,rgba(255,79,163,.22),transparent 70%);border-radius:12px">`; } catch (e) { return avatarSvg(); } }
function openPersoDetails() {""")

# 5) flashs lumineux : l'éclair d'orage et les feux d'artifice proches éclairaient toute la ville d'un coup (lumière d'ambiance ×2,5 sur un éclair)
rep("""hemi.intensity *= 1 - 0.28 * w; hemi.intensity += f * 1.6;""", """hemi.intensity *= 1 - 0.28 * w; hemi.intensity += f * 0.5; /* V310.159 (Thomas, 2/12 16h14 : « parfois il y a de gros flashs lumineux, l'écran devient très lumineux ») : éclair 3 fois plus doux */""")
rep("""  FW.flash = Math.max(FW.flash || 0, clamp(1 - d / 700, 0, 1) * 0.5);""", """  FW.flash = Math.max(FW.flash || 0, clamp(1 - d / 700, 0, 1) * 0.2); /* V310.159 : lueur des feux d'artifice plus douce (plus de flash blanc pendant la première minute) */""")

open(p, 'w').write(s); print('OK retours 16h14', p)
