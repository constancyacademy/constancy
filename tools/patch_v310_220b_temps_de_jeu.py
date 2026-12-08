# V310.220b · FILE DE L'EXPERT JEU 8/12 8h45, tâches 1 et 2 (refus CrazyGames : temps de jeu 1/5)
# a) Jamais un moment sans but (plateformes) : sans mission depuis 2,5 s après une livraison (5 s sinon), une commande arrive devant la voiture (stat sans-but-5s / commande-auto)
#    · au Jour 1 tant que la coupé n'est pas à lui : la chaîne existante (j1Tick) est relancée, sinon une commande enchaînée du même type (+600 $)
# b) SÉRIE : livraisons à moins de 90 s l'une de l'autre = +20 %, +50 %, puis ×2 (plafond), en grand sous le bandeau · stats serie-2|3|5|8
# c) Coupé néon : « Plus qu'une livraison pour ta coupé néon ! » quand la prochaine livraison suffit · stat coupe-gagnee-<livraisons>-<minutes>
# d) Compteur d'argent : avance à l'heure réelle (plus de comptage lent de 0 à 1 150 $ pendant 25 s sur machine lente), jamais de compte à rebours au départ
# e) Tâche 2 : aide de conduite à 4 s (2 s téléphone, inchangé) et la voiture avance doucement toute seule à 8 s sans toucher (10 s ou 20 m au plus, vers la livraison) · stat auto-avance
import sys, json, os
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
# b) série + fin de mission datée
rep('function endMission(ok) {\n  const M = G.mission; if (!M) return;',
    'function endMission(ok) {\n  const M = G.mission; if (!M) return; SB.end = performance.now(); if (ok && M.type === "livraison") try { serieHit(); } catch (e) {} /* V310.220b */')
# c) « plus qu'une livraison » dans la commande suivante du Jour 1
rep('help(`<b>Livraison suivante · ${Math.max(10, Math.round(Math.hypot(x - c.x, z - c.z) / 10) * 10)} m · +600 $.</b>`, 6);',
    'help(`<b>Livraison suivante · ${Math.max(10, Math.round(Math.hypot(x - c.x, z - c.z) / 10) * 10)} m · +600 $.</b>${coupeLast() ? "<br><b style=\\"color:var(--gold)\\">Plus qu\'une livraison pour ta coupé néon !</b>" : ""}`, 6); if (coupeLast()) stat("coupe-plus-une");')
rep('help(tip ? `<b>Livré.</b> <b style="color:var(--cash)">+600 $ · ×3</b><br>Pourboire du client : <b style="color:var(--cash)">+${fmtSp(tip)} $</b>. Ta coupé t\'attend.` : `<b>Livré.</b> <b style="color:var(--cash)">+600 $ · ×3</b>`, tip ? 6 : 5);',
    'const pTx = j1Prime() ? "+" + fmtSp(1800) + " $ · ×3" : "+600 $"; /* V310.220b : « ×3 » seulement avec la prime du Jour 1 */ help(tip ? `<b>Livré.</b> <b style="color:var(--cash)">${pTx}</b><br>Pourboire du client : <b style="color:var(--cash)">+${fmtSp(tip)} $</b>. Ta coupé t\'attend.` : `<b>Livré.</b> <b style="color:var(--cash)">${pTx}</b>`, tip ? 6 : 5);')
rep('stat("coupe-achetee"); stat("coupe-achetee-"', 'stat("coupe-gagnee-" + (P.deliveries || 0) + "-" + Math.min(30, Math.round(s0))); /* V310.220b */ stat("coupe-achetee"); stat("coupe-achetee-"')
# d) compteur à l'heure réelle
rep('G.shownCash += (P.cash - G.shownCash) * Math.min(1, dt * 4);',
    '{ const tn = performance.now(), rdt = Math.min(0.25, Math.max(dt, ((tn - (G.hudT || tn)) / 1000))); G.hudT = tn; if (!G.cashInit && G.mode === "play") { G.cashInit = 1; G.shownCash = P.cash; } G.shownCash += (P.cash - G.shownCash) * Math.min(1, rdt * 4); } /* V310.220b : à l\'heure réelle, pas de comptage depuis 0 au départ */')
# e) avance douce à 8 s sans toucher
rep("if (G.joy || (typeof keys !== \"undefined\" && keys.size) || (typeof GPAD !== \"undefined\" && GPAD.state) || Math.abs((G.car && G.car.v) || 0) > 0.8",
    "if (G.joy || (typeof keys !== \"undefined\" && keys.size) || (typeof GPAD !== \"undefined\" && GPAD.state) || (!AIDC.creep && !AIDC.creepDone && Math.abs((G.car && G.car.v) || 0) > 0.8)")
rep("if (n - AIDC.t0 > (TOUCH_DEV() ? 2000 : 4000)) aidcShow();",
    "if (n - AIDC.t0 > (TOUCH_DEV() ? 2000 : 4000)) aidcShow(); if (n - AIDC.t0 > 8000 && !AIDC.creep && !AIDC.creepDone && !G.onFoot && G.mission) { AIDC.creep = n; try { stat(\"auto-avance\"); } catch (e) {} } /* V310.220b */")
rep("return { fwd, side, brake: G.brake || keys.has(\"Space\") || joyBrake };\n}",
    """if (AIDC.creep && !fwd && !side && !G.onFoot) { if (!AIDC.c0) AIDC.c0 = [G.car.x, G.car.z]; if (AIDC.done || performance.now() - AIDC.creep > 10000 || Math.hypot(G.car.x - AIDC.c0[0], G.car.z - AIDC.c0[1]) > 20) { AIDC.creep = 0; AIDC.creepDone = 1; } else { fwd = 0.6; const M = G.mission; if (M && M.dx != null) { let a = Math.atan2(M.dx - G.car.x, M.dz - G.car.z) - G.car.h; a = Math.atan2(Math.sin(a), Math.cos(a)); side = clamp(-a * 1.2, -0.5, 0.5) * CREEP_SGN; } } } /* V310.220b : la voiture avance doucement toute seule */
  return { fwd, side, brake: G.brake || keys.has("Space") || joyBrake };
}""")
# a) + b) + c) fonctions
rep('function j1Rearm() {', '''/* V310.220b · TOUJOURS UNE COMMANDE, TOUJOURS UNE RÉCOMPENSE */ const SB = { t: 0, end: 0, n: 0, once: 0 }, CREEP_SGN = 1;
function coupeLast() { try { if (!coupeGoalOn()) return false; const c = CARS.find(x => x.id === "coupe"); const rest = c.price - 1500 - P.cash; return rest > 0 && rest <= (j1Prime() ? 1800 : 600); } catch (e) { return false; } }
function serieHit() { const now = performance.now(); G.serie = G.serieT && now - G.serieT < 90000 ? (G.serie || 1) + 1 : 1; G.serieT = now; const n = G.serie, mu = n >= 4 ? 2 : n === 3 ? 1.5 : n === 2 ? 1.2 : 1; if ([2, 3, 5, 8].includes(n)) stat("serie-" + n); if (mu <= 1) return;
  setTimeout(() => { try { addCash(Math.round(600 * (mu - 1))); serieTag(mu); } catch (e) {} }, 900); }
function serieTag(mu) { let d = document.getElementById("serieTag"); if (!d) { d = document.createElement("div"); d.id = "serieTag"; d.style.cssText = "position:fixed;left:50%;top:36%;transform:translateX(-50%) scale(1);z-index:70;pointer-events:none;white-space:nowrap;font:900 clamp(20px,4.2vw,32px) Inter,system-ui,sans-serif;letter-spacing:.04em;color:#fff;background:linear-gradient(90deg,#ff2d95,#ffb347);padding:6px 22px;border-radius:999px;box-shadow:0 0 28px rgba(255,45,149,.75);text-shadow:0 2px 6px rgba(0,0,0,.45);opacity:0;transition:opacity .25s,transform .25s"; document.body.appendChild(d); }
  d.textContent = mu >= 2 ? "SÉRIE ×2" : "SÉRIE · +" + Math.round((mu - 1) * 100) + " %"; d.style.opacity = "1"; d.style.transform = "translateX(-50%) scale(1.15)"; setTimeout(() => { d.style.transform = "translateX(-50%) scale(1)"; }, 220); clearTimeout(serieTag.t); serieTag.t = setTimeout(() => { d.style.opacity = "0"; }, 2400); try { jackpot(3); } catch (e) {} }
function sbBusy() { return G.mode !== "play" || !G.started || !!G.mission || G.inside || G.entering || G.map3d || G.race || G.msgOn || G.lookWait || !!G.j1Arm || !!G.eclairArm || (typeof CINE !== "undefined" && CINE.on) || (typeof TX !== "undefined" && TX.on) || (typeof FIRE !== "undefined" && FIRE.on && FIRE.st !== "done") || (typeof REXE !== "undefined" && REXE.on) || (typeof CY !== "undefined" && CY.on) || (typeof J1S !== "undefined" && J1S.on) || (G.proloWait && performance.now() - G.proloWait < 20000) || !!document.querySelector("#guide,#lookCard,.chestc,#plLoad,#txBar,#pkTitle,#screen:not(.hidden) .card"); }
function sbTick() { try { if (!PORTAL || CREATOR || !P || !P.r3) return; if (sbBusy()) { SB.t = 0; return; } const now = performance.now(); if (!SB.t) SB.t = now; const after = now - SB.end < 15000, lim = after ? 2500 : 5000; if (now - SB.t < lim) return; SB.t = 0;
    if (!after && !SB.once) { SB.once = 1; stat("sans-but-5s"); }
    if (coupeGoalOn()) { G.j1Arm = now - 1300; return; } /* la chaîne du Jour 1 garde la main (taxi, incendie, coffre) */
    const c = G.onFoot ? G.me : G.car; let x, z, k = 0, d = 0; if (!G.onFoot && j1Front(G.car, 200, 340)) { x = G.j1F[0]; z = G.j1F[1]; } else do { x = rc(Math.floor(rand(1, NB))); z = rc(Math.floor(rand(1, NB))); d = Math.hypot(x - c.x, z - c.z); k++; } while ((d < 200 || d > 340) && k < 80);
    SB.n++; G.mission = { type: "livraison", r3: true, chain: 100 + SB.n, dx: x, dz: z, time: 0 }; destBeacon.position.set(x, 0, z); destBeacon.visible = true; try { sfx.ping(); } catch (e) {}
    help(`<b>Nouvelle commande · ${Math.max(10, Math.round(Math.hypot(x - c.x, z - c.z) / 10) * 10)} m · +600 $.</b>`, 5); stat("commande-auto"); setTimeout(() => { try { routeBills(); } catch (e) {} }, 400); } catch (e) {} }
setInterval(sbTick, 250);
function j1Rearm() {''')
rep('const GAME_V = "310.220";', 'const GAME_V = "310.220";')
open(p, "w", encoding="utf-8").write(s)
d = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
EN = {"SÉRIE ×#": "STREAK ×#", "SÉRIE · +# %": "STREAK · +# %", "Plus qu'une livraison pour ta coupé néon !": "One more delivery for your Neon coupe!", "Nouvelle commande · # m · +# $.": "New order · # m · +# $.", "+# $ · ×#": "+# $ · ×#", "+# $": "+# $"}
TR = {"es": {"STREAK ×#": "RACHA ×#", "STREAK · +# %": "RACHA · +# %", "One more delivery for your Neon coupe!": "¡Una entrega más para tu cupé neón!", "New order · # m · +# $.": "Nuevo pedido · # m · +# $."},
      "pt": {"STREAK ×#": "SEQUÊNCIA ×#", "STREAK · +# %": "SEQUÊNCIA · +# %", "One more delivery for your Neon coupe!": "Mais uma entrega para o seu cupê neon!", "New order · # m · +# $.": "Novo pedido · # m · +# $."},
      "de": {"STREAK ×#": "SERIE ×#", "STREAK · +# %": "SERIE · +# %", "One more delivery for your Neon coupe!": "Noch eine Lieferung bis zu deinem Neon-Coupé!", "New order · # m · +# $.": "Neue Bestellung · # m · +# $."},
      "ru": {"STREAK ×#": "СЕРИЯ ×#", "STREAK · +# %": "СЕРИЯ · +# %", "One more delivery for your Neon coupe!": "Ещё одна доставка — и неоновое купе твоё!", "New order · # m · +# $.": "Новый заказ · # м · +# $."}}
def upd(f, m):
    raw = open(f, encoding="utf-8").read(); j = json.loads(raw); n = 0; ind = 1 if raw.startswith("{\n") else None
    for k, v in m.items():
        if k not in j: j[k] = v; n += 1
    open(f, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=ind) if ind else json.dumps(j, ensure_ascii=False, separators=(",", ":"))); return n
print("220b ok", upd(os.path.join(d, "en.json"), EN), *[(L, upd(os.path.join(d, L + ".json"), m)) for L, m in TR.items()])
