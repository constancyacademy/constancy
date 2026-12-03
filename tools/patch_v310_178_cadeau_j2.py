# V310.178 · RÉCOMPENSE DU RETOUR J2 BIEN VISIBLE (file de l'expert jeu du 3/12 17h30, tâche 1 · ordre BUSINESS 19h06, point 2)
# a) Le coffre du Jour 2 donne 15 000 $ ET le Scooter doré, qui ne s'obtient que comme ça (jamais en vente, jamais la Constancy City).
# b) Dès la fin de la 1re livraison, une ligne discrète et permanente sous l'objectif du HUD : « Demain : 15 000 $ + ton premier scooter. »,
#    qui devient « Ton cadeau du Jour 2 t'attend. » au retour · dans le bloc de l'objectif, donc jamais par-dessus une mission, sans toucher possible.
# c) Calendrier des 7 jours sur la carte du coffre (fin du Jour 1), la carte « Demain » et l'écran de retour : montants réels du code
#    (coffre 15 000 $ + scooter, prime de retour 150 $ par jour de série, gros cadeau du 7e jour 5 000 $ + 100 Néons), le jour en cours en rose.
# Stats j2-promesse-vue, j2-retour-ligne-vue, j2-coffre-ouvert, j2-vehicule-livre, j2-vehicule (1re fois sur le scooter).
# Usage : python3 tools/patch_v310_178_cadeau_j2.py index.html assets/i18n
import sys, json, os
src, idir = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

# 1. le véhicule cadeau (deux-roues déjà dans le jeu, peint en or) · hors vente
rep('''  { id: "trott", cat: "2r", kind: "trottinette", name: "Trottinette électrique", price: 900, max: 14, ic: "🛴" },''',
    '''  { id: "scootj2", cat: "2r", kind: "scooter", gift: true, paint: 0xffc94a, name: "Scooter doré", price: 0, max: 26, ic: "🛵" }, /* V310.178 : cadeau du coffre du Jour 2, ne s'achète pas */
  { id: "trott", cat: "2r", kind: "trottinette", name: "Trottinette électrique", price: 900, max: 14, ic: "🛴" },''')
rep('''  if (v.tint) g.traverse(o => { if (o.isMesh && o.material === RENT_M) o.material = new THREE.MeshLambertMaterial({ color: v.tint }); });''',
    '''  if (v.tint) g.traverse(o => { if (o.isMesh && o.material === RENT_M) o.material = new THREE.MeshLambertMaterial({ color: v.tint }); });
  if (v.paint) g.traverse(o => { if (o.isMesh && o.material && o.material.color && o.material.color.getHex() === 0xff2d55) o.material = new THREE.MeshPhongMaterial({ color: v.paint, shininess: 110, specular: 0xffffff }); }); /* V310.178 : le scooter du Jour 2 en or */''')
rep('''function vehBuy(id) { const v = VEH.find(x => x.id === id); if (!v) return;''', '''function vehBuy(id) { const v = VEH.find(x => x.id === id); if (!v || v.gift) return;''')
rep('''const C = VEH_CAT[cat], L = VEH.filter(v => v.cat === cat);''', '''const C = VEH_CAT[cat], L = VEH.filter(v => v.cat === cat && (!v.gift || (P.veh || []).includes(v.id)));''')
rep('''VEH.filter(v => v.cat === ck).map(v =>''', '''VEH.filter(v => v.cat === ck && (!v.gift || (P.veh || []).includes(v.id))).map(v =>''')
rep('''if (n.r && n.r.mine) G.ride.mine = n.r.mine;''', '''if (n.r && n.r.mine) G.ride.mine = n.r.mine; if (n.r && n.r.mine === "scootj2" && P && !P.j2Ride) { P.j2Ride = 1; stat("j2-vehicule"); }''')

# 2. la ligne sous l'objectif
rep('''<div class="gauge"><i id="mainBar"></i></div></div>''', '''<div class="gauge"><i id="mainBar"></i></div><div class="j2l" id="j2L"></div></div>''')
rep('''.chestc .cw{''', '''.j2l{display:none;margin:5px 0 0 auto;max-width:220px;font:600 10.5px/1.3 Inter,system-ui,sans-serif;letter-spacing:0;text-transform:none;color:#ffd27a;text-shadow:0 1px 4px rgba(0,0,0,.7);pointer-events:none}.j2l.on{display:block}
.cal7{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:3px;margin:12px 0 8px}.cal7 i{font-style:normal;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:2px;min-width:0;padding:5px 0 4px;border-radius:9px;background:rgba(255,255,255,.07);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12);color:rgba(255,255,255,.7)}.cal7 u{text-decoration:none;font:800 12px/1 Inter,sans-serif}.cal7 s{text-decoration:none;font:700 8px/1.1 Inter,sans-serif;letter-spacing:-.03em;white-space:nowrap;color:#5ef0a0}.cal7 em{font-style:normal;font:700 10px/1 Inter,sans-serif;color:#ffd27a;white-space:nowrap}.cal7 i.on{background:rgba(94,240,160,.14);color:#5ef0a0}.cal7 i.next{box-shadow:inset 0 0 0 1.5px #ff6fb8,0 0 10px rgba(255,111,184,.45);color:#fff}.cal7 i.cur{background:#ff2d95;color:#fff;box-shadow:0 0 12px rgba(255,45,149,.7)}.cal7 i.cur s,.cal7 i.cur em{color:#fff}
.chestc .cw{''')

# 3. les montants et le calendrier
CJ = '''const CHEST_J2 = 15000; /* V310.178 : le coffre du Jour 2 (avant 3 000 $, 5 livraisons) */
function cal7(cur) { const amt = i => i === 2 ? CHEST_J2 : i === 7 ? 5000 : i >= 3 ? Math.min(1000, 150 * i) : 0; /* montants réels : coffre, prime de retour de dailyReturn (150 $ par jour de série), gros cadeau du 7e jour */
  return `<div class="cal7">${[1, 2, 3, 4, 5, 6, 7].map(i => `<i class="${i === cur ? "cur" : i < cur ? "on" : i === cur + 1 ? "next" : ""}"><u>${i < cur ? "✓" : i}</u>${amt(i) ? `<s>${fmtSp(amt(i))} $</s>` : ""}${i === 2 ? "<em>🛵</em>" : i === 7 ? "<em>+◆100</em>" : ""}</i>`).join("")}</div>`; }
function chestCard() {'''
rep('''function chestCard() {''', CJ)
rep('''<div class="ct">Demain : <b>Jour 2 et ton coffre</b></div><div class="cr">+3 000 $</div><div class="cc">${[1, 2, 3, 4, 5, 6, 7].map(i => `<i class="${i === 1 ? "on" : i === 2 ? "next" : ""}">${i === 1 ? "✓" : i}</i>`).join("")}</div>''',
    '''<div class="ct">Demain : <b>Jour 2 et ton coffre</b></div><div class="cr">+${fmtSp(CHEST_J2)} $ + ton premier scooter</div>${cal7(1)}''')
rep('''<div class="ct">Demain : <b>Jour 2 · Ton coffre</b></div><div class="cr">+3 000 $</div>''',
    '''<div class="ct">Demain : <b>Jour 2 · Ton coffre</b></div><div class="cr">+${fmtSp(CHEST_J2)} $ + ton premier scooter</div>${cal7(1)}''')
rep('''<button class="btn" id="chestGo" type="button">Ouvrir · +3 000 $</button>''', '''<button class="btn" id="chestGo" type="button">Ouvrir · +${fmtSp(CHEST_J2)} $ + scooter</button>''')
rep('''<div class="chestw"><div class="ck">Coffre du Jour 2</div><button class="btn" id="chestGo" type="button">Ouvrir le coffre · +3 000 $</button></div>''',
    '''<div class="chestw"><div class="ck">Coffre du Jour 2</div>${cal7(2)}<button class="btn" id="chestGo" type="button">Ouvrir le coffre · +${fmtSp(CHEST_J2)} $ + scooter</button></div>''')
rep('''t.textContent = "Ton coffre t'attend"; cw.insertBefore(t, go);''', '''t.textContent = "Ton coffre t'attend"; cw.insertBefore(t, cw.querySelector(".cal7") || go);''')
rep('''P.chestOpen = 1; addCash(3000, true); stat("coffre-j2-ouvert"); saveNow(); const b = $("chestGo"); if (b) { b.textContent = "✓ +3 000 $ dans ta poche"; b.disabled = true; }''',
    '''P.chestOpen = 1; addCash(CHEST_J2, true); P.veh = P.veh || []; if (!P.veh.includes("scootj2")) { P.veh.push("scootj2"); P.j2Del = 1; } stat("coffre-j2-ouvert"); stat("j2-coffre-ouvert"); saveNow(); const b = $("chestGo"); if (b) { b.textContent = `✓ +${fmtSp(CHEST_J2)} $ et ton scooter`; b.disabled = true; }''')

# 4. la ligne, puis le scooter livré à côté du joueur dès qu'il est libre
J2T = '''setInterval(() => { try { chestToast(); } catch (e) {} }, 2500);
/* V310.178 (expert jeu 3/12, tâche 1) : la promesse du Jour 2 reste sous l'objectif dès la 1re livraison, puis le scooter du coffre est livré à côté du joueur */
function j2Line() { const el = document.getElementById("j2L"); if (!el || !P) return; let t = "", due = false;
  if (!CREATOR && !P.dream && (P.deliveries || 0) >= 1 && !P.chestOpen) { due = chestDue(); t = due ? "Ton cadeau du Jour 2 t'attend." : `Demain : ${fmtSp(CHEST_J2)} $ + ton premier scooter.`; }
  if (el.__t !== t) { el.__t = t; el.textContent = t; el.classList.toggle("on", !!t); }
  if (t && G.mode === "play" && G.started && !G.j2pv && !CINE.on) { const mg = $("mainGoal"), cs = mg && getComputedStyle(mg); if (cs && cs.visibility !== "hidden" && +cs.opacity > 0.5) { G.j2pv = 1; stat(due ? "j2-retour-ligne-vue" : "j2-promesse-vue"); } } } /* vue pour de vrai : objectif affiché, pas de cinématique */
function j2Deliver() { if (!P || !P.j2Del || !(P.veh || []).includes("scootj2")) return; if (G.mode !== "play" || !G.started || CINE.on || G.mission || G.inside || G.entering || G.race || document.getElementById("guide")) return;
  P.j2Del = 0; saveNow(); const o = G.onFoot ? G.me : G.car, h = o.h || 0; if (!vehDeliver("scootj2")) return; const r = rentals[rentals.length - 1];
  if (r && r.mine === "scootj2") { const sx = Math.sin(h), sz = Math.cos(h); let x = o.x + sx * 3.6, z = o.z + sz * 3.6; if (isWater(x, z)) { x = o.x - sx * 3.6; z = o.z - sz * 3.6; } r.x = x; r.z = z; r.mesh.position.set(x, Math.max(0, GH(x, z)) + 0.25, z); } /* à côté de la voiture, pas sous le pare-chocs */
  stat("j2-vehicule-livre"); help("🛵 Ton scooter doré t'attend juste à côté de toi. Il est à toi.", 6); }
setInterval(() => { try { j2Line(); j2Deliver(); } catch (e) {} }, 1000);'''
rep('''setInterval(() => { try { chestToast(); } catch (e) {} }, 2500);''', J2T)

open(src, "w", encoding="utf-8").write(s)

# dictionnaires : français → anglais (en.json), puis anglais → espagnol, portugais, allemand (nombres remplacés par #)
EN = {"Demain : # $ + ton premier scooter.": "Tomorrow: # $ + your first scooter.",
      "Ton cadeau du Jour # t'attend.": "Your Day # gift is waiting.",
      "+# $ + ton premier scooter": "+# $ + your first scooter",
      "Ouvrir · +# $ + scooter": "Open · +# $ + scooter",
      "Ouvrir le coffre · +# $ + scooter": "Open the chest · +# $ + scooter",
      "✓ +# $ et ton scooter": "✓ +# $ and your scooter",
      "Scooter doré": "Golden scooter",
      "🛵 Ton scooter doré t'attend juste à côté de toi. Il est à toi.": "🛵 Your golden scooter is waiting right next to you. It's yours."}
X = {"es": ["Mañana: # $ + tu primer scooter.", "Tu regalo del Día # te espera.", "+# $ + tu primer scooter", "Abrir · +# $ + scooter", "Abrir el cofre · +# $ + scooter", "✓ +# $ y tu scooter", "Scooter dorado", "🛵 Tu scooter dorado te espera justo a tu lado. Es tuyo."],
     "pt": ["Amanhã: # $ + sua primeira scooter.", "Seu presente do Dia # está esperando.", "+# $ + sua primeira scooter", "Abrir · +# $ + scooter", "Abrir o baú · +# $ + scooter", "✓ +# $ e sua scooter", "Scooter dourada", "🛵 Sua scooter dourada está esperando bem do seu lado. É sua."],
     "de": ["Morgen: # $ + dein erster Roller.", "Dein Geschenk für Tag # wartet.", "+# $ + dein erster Roller", "Öffnen · +# $ + Roller", "Truhe öffnen · +# $ + Roller", "✓ +# $ und dein Roller", "Goldener Roller", "🛵 Dein goldener Roller wartet direkt neben dir. Er gehört dir."]}
p = os.path.join(idir, "en.json"); d = json.load(open(p, encoding="utf-8")); d.update(EN)
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=None, separators=(",", ":"))
for lg, L in X.items():
    p = os.path.join(idir, lg + ".json"); d = json.load(open(p, encoding="utf-8"))
    for k, v in zip(EN.values(), L): d[k] = v
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=None, separators=(",", ":"))
print("OK V310.178 cadeau du Jour 2 (15 000 $ + Scooter doré, ligne HUD, calendrier 7 jours) + 4 dictionnaires")
