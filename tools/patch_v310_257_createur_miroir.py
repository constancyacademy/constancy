# V310.257 · Mode créateur : deux-roues, bateaux et avions livrés comme les voitures (file de l'Expert n°5, MODIFICATION 13.12) · flèche du miroir en fondu (Rés. 2)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:90],c); s=s.replace(a,b)
# 257a · créateur : tout ce qui roule, navigue et vole est déjà à toi · « Faire livrer ici » dans le garage du téléphone (bateau près de l'eau, avion à l'aéroport)
rep("P.cash = Math.max(P.cash, 9999999); CARS.forEach(c => { if (!P.cars.includes(c.id)) P.cars.push(c.id); }); P.jokers = 99;",
    "P.cash = Math.max(P.cash, 9999999); CARS.forEach(c => { if (!P.cars.includes(c.id)) P.cars.push(c.id); }); P.jokers = 99; try { P.veh = P.veh || []; VEH.forEach(v => { if (!P.veh.includes(v.id)) P.veh.push(v.id); }); } catch (e) {} /* V310.257a (MODIFICATION 13.12 : « en mode créateur… deux roues, bateau, avion, je n'ai pas besoin d'aller au GPS pour l'acheter… comme les voitures ») */")
# 257b · le doigt « Reste appuyé sur le miroir » disparaissait d'un coup : l'animation d'entrée (fill both) bloquait le fondu de sortie
rep(".holdhint.out{opacity:0;transition:opacity .6s}", ".holdhint.out{animation:hhOut .6s ease forwards}@keyframes hhOut{from{opacity:1;transform:translate(-50%,0)}to{opacity:0;transform:translate(-50%,-8px)}} /* V310.257b : sortie en fondu (MODIFICATION 13.12 : « la flèche, il n'y a pas de fondu, elle disparaît d'un coup ») */")
rep("const iv = setInterval(() => { if (!MIR.on) { hh.remove(); clearInterval(iv); } }, 500);",
    "const hhOff = () => { if (!hh.isConnected || hh.classList.contains(\"out\")) return; hh.classList.add(\"out\"); setTimeout(() => hh.remove(), 650); }; const iv = setInterval(() => { if (!MIR.on || MIR.hold) { hhOff(); clearInterval(iv); } }, 200);")
assert s.count('GAME_V = "310.256"')==1; s=s.replace('GAME_V = "310.256"','GAME_V = "310.257"')
open(p,'w').write(s); print("ok")
