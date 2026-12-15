# V310.269 · 4e mission d'action : CASCADEUR au Stunt Park (en arrivant en voiture au Stunt Park) · 60 s pour marquer des points : sauts (le temps en l'air × la vitesse), dérapages, vitesse · Bronze 250 → +800 $ · Argent 600 → +1 500 $ · Or 1 100 → +2 500 $ · stats act-cascade-*
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('/[?&]mission=(fourgon|rouge|crew)/', '/[?&]mission=(fourgon|rouge|crew|cascade)/')
# éligibilité : le Stunt Park est hors de la ville
rep('const c = G.car; if (Math.max(Math.abs(c.x), Math.abs(c.z)) > HALF - 30) return false;', 'const c = G.car; if (Math.max(Math.abs(c.x), Math.abs(c.z)) > HALF - 30 && !actNearStunt()) return false;')
rep('function actBar(title, sub) {', 'function actNearStunt() { try { return Math.hypot(G.car.x - STUNT.x, G.car.z - STUNT.z) < 110; } catch (e) { return false; } }\nfunction actBar(title, sub) {')
rep('k = k || actForce() || ["fourgon", "rouge", "crew"][ACT.rot % 3]; ACT.rot++;', 'k = k || actForce() || (actNearStunt() ? "cascade" : ["fourgon", "rouge", "crew"][ACT.rot % 3]); if (k !== "cascade") ACT.rot++;')
rep('  else { const n0 = nearestNode(c.x, c.z); let best = null, bd = 0;', '''  else if (k === "cascade") { ACT.t = 60; ACT.pts = 0; ACT.air0 = 0; actFlash("CASCADEUR"); actBar("CASCADEUR", "Saute, dérape, fonce !"); help("<b>60 secondes de cascades.</b> Sauts, dérapages, vitesse : fais crier la foule.", 6); }
  else { const n0 = nearestNode(c.x, c.z); let best = null, bd = 0;''')
# fin
rep('    else { pay(2000); help("<b>Tu as battu le crew.</b>', '''    else if (k === "cascade") { const p = Math.round(ACT.pts || 0), n = p >= 1100 ? 2500 : p >= 600 ? 1500 : 800, tier = p >= 1100 ? "or" : p >= 600 ? "argent" : "bronze"; stat("act-cascade-" + tier); pay(n); help(tier === "or" ? "<b>Médaille d'or.</b> La foule est debout. +2 500 $" : tier === "argent" ? "<b>Médaille d'argent.</b> Encore un saut et c'était l'or. +1 500 $" : "<b>Médaille de bronze.</b> Vise les tremplins pour l'or. +800 $", 6); try { stadeClap && stadeClap(); } catch (e) {} }
    else { pay(2000); help("<b>Tu as battu le crew.</b>''')
rep('k === "rouge" ? "<b>Le SAMU a pris le relais.</b> Merci d\'avoir essayé. +150 $" :', 'k === "rouge" ? "<b>Le SAMU a pris le relais.</b> Merci d\'avoir essayé. +150 $" : k === "cascade" ? "<b>Pas de médaille cette fois.</b> Prends les tremplins à fond. +150 $" :')
# boucle
rep('  else { const a = ACT.riv; if (ACT.cd > 0) {', '''  else if (ACT.k === "cascade") { const c = G.car; if (G.onFoot) { actEnd((ACT.pts || 0) >= 250, "pied"); return; } const v = Math.abs(c.v || 0); let add = 0; if ((c.air || 0) > 0) { add += dt * 90 * (1 + v / 25); ACT.air0 = c.air; } else if (ACT.air0 > 0.5) { const b = Math.round(ACT.air0 * 60); add += b; actFlash("SAUT +" + b); try { shakeAdd(0.3); } catch (e) {} ACT.air0 = 0; } else ACT.air0 = 0; try { if (SKID.k > 0.4 && v > 8) add += dt * 30 * SKID.k; } catch (e) {} if (v > 30) add += dt * 6; ACT.pts += add;
    const p = Math.round(ACT.pts), nx = p >= 1100 ? null : p >= 600 ? 1100 : p >= 250 ? 600 : 250; actUI(p / 1100, ACT.t, nx ? p + " pts · prochaine médaille à " + nx : p + " pts · médaille d'or !", p >= 1100 ? "CASCADEUR · OR" : p >= 600 ? "CASCADEUR · ARGENT" : p >= 250 ? "CASCADEUR · BRONZE" : "CASCADEUR");
    if (ACT.t <= 0) { if (p >= 250) actEnd(true); else actEnd(false, "zero"); } }
  else { const a = ACT.riv; if (ACT.cd > 0) {''')
# déclencheur : arriver au Stunt Park en voiture
rep('if (!ACT.on) { if (ACT.cool > 0) ACT.cool -= dt;', 'if (!ACT.on) { if (ACT.cool > 0) ACT.cool -= dt; else if (!G.onFoot && P && G.mode === "play" && actNearStunt() && !(P.casD && P.casD.t && Date.now() - P.casD.t < 10 * 60000)) { try { if (actEligible() && actStart("cascade")) P.casD = { t: Date.now() }; } catch (e) {} }')
open(dst, "w", encoding="utf-8").write(s); print("ok")
