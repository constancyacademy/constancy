# V310.322 · PR23 · Compte à rebours 2027 (validé par Thomas le 23.12.2026 à 10h04, date fixe : prêt pour le 26.12) · base V310.321, GAME_V inchangé
#   Avant : le calendrier de l'Avent s'arrête le 24.12, puis plus rien n'attend le joueur chaque matin jusqu'au 6.1.
#   Après : du 26 au 31.12, 6 cases de plus sur la même carte (J-5 à Minuit), une par jour, un cadeau qui grossit
#           (7 000, 7 500, 8 000, 8 500, 9 000, 10 000 $, dans la suite des 6 500 $ du 24). La dernière donne la boule à facettes
#           du • Graphiste (gadget g32, toit de la voiture, jamais vendue, gardée) et rendez-vous au compte à rebours de minuit.
#   Aucune case le 25.12 ni le 1.1. La carte « Demain », la carte du coffre et la ligne sous l'objectif annoncent la case du lendemain.
#   Cases ouvertes : P.advent[26..31], comme celles de l'Avent. Mesures : decompte-vu, decompte-ouvert-<jour>, decompte-annonce.
#   0 dessin de plus en ville : la boule (1 dessin, 912 triangles, assets/3d/nouvelan_boule.glb, 60 Ko) n'est chargée que sur la voiture qui la porte.
#   Témoin : ?cd27=0 (pas de case après le 24, comme la 321). Dates forcées : ?date=2026-12-26 … ?date=2026-12-31.
# usage : python3 tools/patch_v310_322_decompte.py index.html   (les dictionnaires assets/i18n/*.json voisins reçoivent leurs clés, aucune clé existante n'est écrasée)
import sys, os, json
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# 1. dates, montants, libellés
rep('const RET = { t0: 0 };\nfunction advDay() {',
    '''const RET = { t0: 0 };
/* V310.322 (PR23) · compte à rebours 2027 : du 26 au 31.12, 6 cases de plus sur la carte de l'Avent (J-5 à Minuit), une par jour · aucune case le 25.12 ni le 1.1 · témoin ?cd27=0 */
const CD27 = { off: /[?&]cd27=0\\b/.test(location.search), gift: { 26: 7000, 27: 7500, 28: 8000, 29: 8500, 30: 9000, 31: 10000 } };
function cdDay() { if (CD27.off) return 0; const d = nowD(), j = d.getDate(); return d.getMonth() === 11 && j >= 26 ? j : 0; } /* la case du jour : 26 à 31 */
function cdTom() { if (CD27.off) return 0; const d = nowD(), j = d.getDate() + 1; return d.getMonth() === 11 && j >= 26 && j <= 31 ? j : 0; } /* la case de demain : du 25 au 30.12 */
function cdLab(n) { return n >= 31 ? shT("Minuit", "Midnight") : shT("J-" + (31 - n), (31 - n) + (n === 30 ? " day to go" : " days to go")); }
function cdTit(n) { return shT("Compte à rebours 2027", "Countdown to 2027") + " · " + cdLab(n); }
function advDay() {''')
rep('function advGift(n) { return 500 + n * 250; }', 'function advGift(n) { return CD27.gift[n] || 500 + n * 250; }')

# 2. carte du retour : le bouton ouvre la case du jour, Avent ou compte à rebours
rep('adv = advDay() && !(P.advent || {})[advDay()];', 'adv = (advDay() || cdDay()) && !(P.advent || {})[advDay() || cdDay()];')

# 3. la dernière case donne la boule à facettes
rep('const ADV_GAD = { 21: "g23", 22: "g26", 23: "g27" };', 'const ADV_GAD = { 21: "g23", 22: "g26", 23: "g27", 31: "g32" /* V310.322 (PR23) */ };')

# 4. carte de la case du jour
rep('function advCard() { const n = advDay(); if (!n ||', 'function advCard() { const n = advDay() || cdDay(), cd = n >= 26; /* V310.322 (PR23) */ if (!n ||')
rep('''<div class="ck">Calendrier de l'Avent · ${n} décembre</div>''', '''<div class="ck">${cd ? cdTit(n) : `Calendrier de l'Avent · ${n} décembre`}</div>''')
rep('''${ADV_GAD[n] ? "Cadeau du jour : " + gadget(ADV_GAD[n]).fr[0] : n < 24 ? "Le 24 : un véhicule d'hiver" : "Joyeux Noël ! Ton véhicule d'hiver est au garage."}''',
    '''${ADV_GAD[n] ? "Cadeau du jour : " + gadget(ADV_GAD[n]).fr[0] + (n === 31 ? "<span> · </span><span>Rendez-vous à minuit</span>" : "") : n < 24 ? "Le 24 : un véhicule d'hiver" : cd ? "Le 31 : un objet du Nouvel An à garder" : "Joyeux Noël ! Ton véhicule d'hiver est au garage."}''')
rep('stat("avent-vu");', 'stat(cd ? "decompte-vu" : "avent-vu");')
rep('stat("avent-ouvert");', 'stat(cd ? "decompte-ouvert-" + n : "avent-ouvert");')

# 5. carte « Demain » : la case du lendemain (date du jeu : nowD, la même que la carte de la case)
rep('const n = new Date(), dec = n.getMonth() === 11, tom = n.getDate() + 1, adv = dec && tom <= 24,',
    'const n = nowD(), dec = n.getMonth() === 11, tom = n.getDate() + 1, adv = dec && tom <= 24, cdt = cdTom() === tom, /* V310.322 (PR23) */')
rep('''${adv ? `Case de l'Avent n°${tom} · +${fmtSp(advGift(tom))} $` : `Prime de retour''',
    '''${adv ? `Case de l'Avent n°${tom} · +${fmtSp(advGift(tom))} $` : cdt ? `${shT("Compte à rebours 2027", "Countdown to 2027")} · +${fmtSp(advGift(tom))} $` : `Prime de retour''')
rep('''${adv && tom < 24 ? `<span> · </span><span>Le 24 : un véhicule d'hiver</span>` : ""}''',
    '''${adv && tom < 24 ? `<span> · </span><span>Le 24 : un véhicule d'hiver</span>` : cdt ? `<span> · </span><span>Le 31 : un objet du Nouvel An à garder</span>` : ""}''')

# 6. carte du coffre du Jour 1 et ligne sous l'objectif
rep('''${advDay() && advDay() < 24 ? `<div class="cw">+ ta case du calendrier de l'Avent</div>` : ""}''',
    '''${advDay() && advDay() < 24 ? `<div class="cw">+ ta case du calendrier de l'Avent</div>` : cdTom() ? `<div class="cw">+ ta case du compte à rebours 2027</div>` : ""}''')
rep('''if (advDay() && advDay() < 24) stat("avent-annonce"); setTimeout(() => { d.classList.remove("in");''',
    '''if (advDay() && advDay() < 24) stat("avent-annonce"); else if (cdTom()) stat("decompte-annonce"); setTimeout(() => { d.classList.remove("in");''')
rep('''if (!G.advAn) { G.advAn = 1; stat("avent-annonce"); } } /* V310.204 : rendez-vous du lendemain */''',
    '''if (!G.advAn) { G.advAn = 1; stat("avent-annonce"); } } /* V310.204 : rendez-vous du lendemain */
  if (!t && !CREATOR && P && !P.dream && P.chestOpen && cdTom()) { t = "Demain : ta case du compte à rebours 2027."; if (!G.advAn) { G.advAn = 1; stat("decompte-annonce"); } } /* V310.322 (PR23) */''')

# 7. le gadget : boule à facettes, toit de la voiture, jamais vendue (visible dans la boutique seulement une fois reçue)
rep('''en: ["Party favors", "New Year: a party horn that unrolls and streamers on your shoulders."] },''',
    '''en: ["Party favors", "New Year: a party horn that unrolls and streamers on your shoulders."] },
  { id: "g32", cat: "car", slot: "top", p: 0, excl: 1, cd27: 1, ic: "✨", c: "#dfe6ee", fr: ["Boule à facettes", "Compte à rebours 2027 : la boule à facettes sur ton toit. Elle tourne et scintille la nuit. Jamais vendue."], en: ["Mirror ball", "Countdown to 2027: a mirror ball on your roof. It spins and sparkles at night. Never sold."] }, /* V310.322 (PR23) : dernière case du compte à rebours */''')
rep('''${g.xmas || g.noel || g.ny ? `<small class="gxm">${shT("Édition limitée · jusqu'au 6 janv.", "Limited edition · until Jan 6")}</small>` : ""}''',
    '''${g.xmas || g.noel || g.ny ? `<small class="gxm">${shT("Édition limitée · jusqu'au 6 janv.", "Limited edition · until Jan 6")}</small>` : g.cd27 ? `<small class="gxm">${shT("Compte à rebours 2027", "Countdown to 2027")}</small>` : ""}''')
rep('if (id === "g23") return c === "car";', 'if (id === "g23" || id === "g32") return c === "car";')

# 8. le modèle : chargé à la demande, boule codée en attendant le fichier ou s'il manque
rep('/* ---------- voiture : pose et retrait',
    '''/* V310.322 (PR23) : boule à facettes du • Graphiste (912 triangles, 1 dessin), chargée seulement quand une voiture la porte · en attendant le fichier, ou s'il manque, une boule codée à facettes */
const NYB = { p: 0, geo: null, mat: null, g0: null, m0: null, wait: [] };
function nyBallLoad(m) { if (!THREE.GLTFLoader || NYB.p === 2) return; NYB.wait.push(m); if (NYB.p) return; NYB.p = 1; /* p : 0 pas demandé, 1 en cours, 2 fini (chargé ou fichier absent) */
  new THREE.GLTFLoader().load("assets/3d/nouvelan_boule.glb", g => { try { let me = null; g.scene.updateMatrixWorld(true); g.scene.traverse(o => { if (!me && o.isMesh) me = o; }); if (me) { const geo = me.geometry; dqGeo(geo); geo.applyMatrix4(me.matrixWorld); geo.computeBoundingBox(); const b = geo.boundingBox, w = Math.max(b.max.x - b.min.x, b.max.z - b.min.z); if (w > 0.01) { geo.translate(-(b.min.x + b.max.x) / 2, -b.min.y, -(b.min.z + b.max.z) / 2); geo.scale(2 / w, 2 / w, 2 / w); geo.computeBoundingBox(); geo.computeBoundingSphere(); /* base à 0, centrée, rayon 1 */
          const mt = new THREE.MeshPhongMaterial({ map: me.material.map, emissiveMap: me.material.map, emissive: 0x000000, shininess: 110, specular: 0xffffff }); mt.userData.noSnow = true; NYB.geo = geo; NYB.mat = mt; NYB.wait.forEach(q => { try { if (q.parent) { q.geometry = geo; q.material = mt; } } catch (e) {} }); } } } catch (e) {} NYB.p = 2; NYB.wait.length = 0; }, undefined, () => { NYB.p = 2; NYB.wait.length = 0; }); }
function nyBall(R) { if (!NYB.g0) { NYB.g0 = new THREE.IcosahedronGeometry(1, 2); NYB.g0.translate(0, 1, 0); NYB.m0 = new THREE.MeshPhongMaterial({ color: 0xcfd6e2, flatShading: true, shininess: 140, specular: 0xffffff, emissive: 0x15151c }); NYB.m0.userData.noSnow = true; }
  const m = new THREE.Mesh(NYB.geo || NYB.g0, NYB.mat || NYB.m0); m.scale.setScalar(R); if (!NYB.geo) nyBallLoad(m); return m; }
/* ---------- voiture : pose et retrait''')
rep('''  if (id === "g22") { const st = (P && P.gadCol && P.gadCol.g22) || 0,''',
    '''  if (id === "g32") { /* V310.322 (PR23) : boule à facettes posée sur le toit (rayons verticaux, le plus haut point touché), elle tourne et scintille la nuit */ const cx = (B.min.x + B.max.x) / 2, zc = (B.min.z + B.max.z) / 2 + Lz * 0.03, rc = new THREE.Raycaster(), parts = []; car.updateMatrixWorld(true); car.traverse(o => { if (o.isMesh && !o.userData.gShop && !/wheel/i.test((o.parent && o.parent.name || "") + o.name)) parts.push(o); });
    const R = clamp(Wx * 0.15, 0.2, 0.3); let y0 = -1e9; [[0, 0], [R * 0.6, 0], [-R * 0.6, 0], [0, R * 0.6], [0, -R * 0.6]].forEach(([dx, dz]) => { try { const org = new THREE.Vector3(cx + dx, B.max.y + 1, zc + dz).applyMatrix4(car.matrixWorld), dir = new THREE.Vector3(0, -1, 0).transformDirection(car.matrixWorld); rc.set(org, dir); const H = rc.intersectObjects(parts, false); if (H.length) y0 = Math.max(y0, car.worldToLocal(H[0].point.clone()).y); } catch (e) {} }); if (y0 < B.min.y) y0 = B.max.y - 0.02;
    const ball = put(nyBall(R)); ball.position.set(cx, y0 - R * 0.06, zc); tk.push(t => { ball.rotation.y = t * 0.8; const k = typeof nightK === "number" ? nightK : 0, mt = ball.material; if (mt.emissiveMap) mt.emissive.setScalar(0.28 + 0.3 * k * (0.8 + 0.2 * Math.sin(t * 2.3))); /* le jour, les facettes restent argentées côté ombre · la nuit elles brillent et scintillent */ }); }
  if (id === "g22") { const st = (P && P.gadCol && P.gadCol.g22) || 0,''')
open(p, "w", encoding="utf-8").write(s)

# 9. dictionnaires : français → anglais, puis anglais → allemand, espagnol, portugais, russe
EN = {"Le # : un objet du Nouvel An à garder": "Dec #: a New Year item to keep", "Cadeau du jour : Boule à facettes": "Today's gift: Mirror ball", "Rendez-vous à minuit": "See you at midnight",
      "+ ta case du compte à rebours #": "+ your # countdown box", "Demain : ta case du compte à rebours #.": "Tomorrow: your # countdown box."}
X = {
 "de": {"Countdown to # · # days to go": "Countdown # · Noch # Tage", "Countdown to # · # day to go": "Countdown # · Noch # Tag", "Countdown to # · Midnight": "Countdown # · Mitternacht", "Countdown to #": "Countdown #",
        "Dec #: a New Year item to keep": "Am #.: ein Silvester-Objekt zum Behalten", "Today's gift: Mirror ball": "Heutiges Geschenk: Discokugel", "See you at midnight": "Wir sehen uns um Mitternacht",
        "+ your # countdown box": "+ dein Türchen vom Countdown #", "Tomorrow: your # countdown box.": "Morgen: dein Türchen vom Countdown #.",
        "Mirror ball": "Discokugel", "Countdown to #: a mirror ball on your roof. It spins and sparkles at night. Never sold.": "Countdown #: eine Discokugel auf deinem Dach. Sie dreht sich und funkelt nachts. Nie im Verkauf."},
 "es": {"Countdown to # · # days to go": "Cuenta atrás # · Faltan # días", "Countdown to # · # day to go": "Cuenta atrás # · Falta # día", "Countdown to # · Midnight": "Cuenta atrás # · Medianoche", "Countdown to #": "Cuenta atrás #",
        "Dec #: a New Year item to keep": "El # de dic.: un objeto de Año Nuevo para siempre", "Today's gift: Mirror ball": "Regalo de hoy: Bola de espejos", "See you at midnight": "Nos vemos a medianoche",
        "+ your # countdown box": "+ tu casilla de la cuenta atrás #", "Tomorrow: your # countdown box.": "Mañana: tu casilla de la cuenta atrás #.",
        "Mirror ball": "Bola de espejos", "Countdown to #: a mirror ball on your roof. It spins and sparkles at night. Never sold.": "Cuenta atrás #: una bola de espejos en tu techo. Gira y brilla de noche. Nunca a la venta."},
 "pt": {"Countdown to # · # days to go": "Contagem regressiva # · Faltam # dias", "Countdown to # · # day to go": "Contagem regressiva # · Falta # dia", "Countdown to # · Midnight": "Contagem regressiva # · Meia-noite", "Countdown to #": "Contagem regressiva #",
        "Dec #: a New Year item to keep": "Dia # de dez.: um item de Ano-Novo para guardar", "Today's gift: Mirror ball": "Presente de hoje: Globo de espelhos", "See you at midnight": "Até a meia-noite",
        "+ your # countdown box": "+ sua casa da contagem regressiva #", "Tomorrow: your # countdown box.": "Amanhã: sua casa da contagem regressiva #.",
        "Mirror ball": "Globo de espelhos", "Countdown to #: a mirror ball on your roof. It spins and sparkles at night. Never sold.": "Contagem regressiva #: um globo de espelhos no seu teto. Ele gira e brilha à noite. Nunca à venda."},
 "ru": {"Countdown to # · # days to go": "Обратный отсчёт # · Осталось # дн.", "Countdown to # · # day to go": "Обратный отсчёт # · Остался # день", "Countdown to # · Midnight": "Обратный отсчёт # · Полночь", "Countdown to #": "Обратный отсчёт #",
        "Dec #: a New Year item to keep": "# дек.: новогодний предмет навсегда", "Today's gift: Mirror ball": "Подарок дня: Зеркальный шар", "See you at midnight": "Увидимся в полночь",
        "+ your # countdown box": "+ твоя ячейка обратного отсчёта #", "Tomorrow: your # countdown box.": "Завтра: твоя ячейка обратного отсчёта #.",
        "Mirror ball": "Зеркальный шар", "Countdown to #: a mirror ball on your roof. It spins and sparkles at night. Never sold.": "Обратный отсчёт #: зеркальный шар на твоей крыше. Он вращается и сверкает ночью. Не продаётся."},
}
d = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
def add(name, kv):
    f = os.path.join(d, name + ".json")
    if not os.path.exists(f): return
    raw = open(f, encoding="utf-8").read(); j = json.loads(raw); new = {k: v for k, v in kv.items() if k not in j}
    if not new: return
    body = raw.rstrip(); assert body.endswith("}")
    multi = "\n" in body.strip()[1:-1]
    extra = ("," + ("\n " if multi else " ")).join(json.dumps(k, ensure_ascii=False) + ": " + json.dumps(v, ensure_ascii=False) for k, v in new.items())
    body = body[:-1].rstrip() + ("," + ("\n " if multi else " ")) + extra + ("\n}" if multi else "}")
    json.loads(body); open(f, "w", encoding="utf-8").write(body)
if os.path.isdir(d):
    add("en", EN)
    for l, kv in X.items(): add(l, kv)
print("ok")
