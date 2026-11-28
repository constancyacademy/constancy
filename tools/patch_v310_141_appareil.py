# V310.141 · DATA « smartphone ou ordinateur » (commande claude/constancy-commande-appareil-28-11.txt, Thomas 15h12) : &dv= (mob, tab, pc) et &os= (ios, android, windows, mac, linux, autre)
# sur chaque envoi : lignes anonymes (action=pl, plSend et 1re ligne immédiate de l'écran HTML) et entonnoir (action=ev, funnelHit). Calculé une fois au démarrage,
# puis précisé par le SDK CrazyGames (user.systemInfo.device.type) quand il est prêt. Aucune donnée personnelle.
import os
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b, cnt=1):
    global s, n
    if s.count(a) != cnt: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
DET = 'var ua=navigator.userAgent||"",mt=navigator.maxTouchPoints||0,dv="pc";try{if(navigator.userAgentData&&navigator.userAgentData.mobile)dv="mob";}catch(e){}if(dv==="pc"){if(/iPad/.test(ua)||(/Macintosh/.test(ua)&&mt>1)||(/Android/.test(ua)&&!/Mobile/.test(ua)))dv="tab";else if(/iPhone|iPod|Android.*Mobile|Mobi/.test(ua))dv="mob";}var os=/iPhone|iPad|iPod/.test(ua)||(/Macintosh/.test(ua)&&mt>1)?"ios":/Android/.test(ua)?"android":/Windows/.test(ua)?"windows":/Macintosh|Mac OS X/.test(ua)?"mac":/Linux|CrOS/.test(ua)?"linux":"autre";'
# 1re ligne immédiate (écran HTML de l'expert)
rep('+"&s="+q+"&d=1&m=0&nl=1&e="', '+"&s="+q+"&d=1&m=0&nl=1"+(function(){try{' + DET + 'return"&dv="+dv+"&os="+os;}catch(e){return"";}})()+"&e="')
# DEV global + précision par le SDK CrazyGames
rep('function plTest() {', 'var DEV = (function () { try { ' + DET + ' return { dv: dv, os: os }; } catch (e) { return { dv: "pc", os: "autre" }; } })(); /* V310.141 · appareil (commande BUSINESS 28/11) */\nfunction devQ() { try { return "&dv=" + DEV.dv + "&os=" + DEV.os; } catch (e) { return ""; } }\nfunction plTest() {')
rep('(window.__cgInitP || window.CrazyGames.SDK.init()).then(() => { PSDK.cg = window.CrazyGames.SDK;',
    '(window.__cgInitP || window.CrazyGames.SDK.init()).then(() => { PSDK.cg = window.CrazyGames.SDK; try { const ty = PSDK.cg.user && PSDK.cg.user.systemInfo && PSDK.cg.user.systemInfo.device && PSDK.cg.user.systemInfo.device.type; const m = { desktop: "pc", mobile: "mob", tablet: "tab" }[String(ty || "").toLowerCase()]; if (m) DEV.dv = m; } catch (e) {} /* V310.141 : appareil donné par CrazyGames */')
# plSend et funnelHit
rep('const q = "?action=pl&id=" + id + "&s=" + PORTALS[PORTAL].s + "&d="', 'const q = "?action=pl&id=" + id + "&s=" + PORTALS[PORTAL].s + devQ() + "&d="')
rep('fetch(VERIFY_URL + "?action=ev&e=" + k + "&s=" + encodeURIComponent(SRC || "direct"),', 'fetch(VERIFY_URL + "?action=ev&e=" + k + "&s=" + encodeURIComponent(SRC || "direct") + devQ(),')
rep('fetch(VERIFY_URL + "?action=ev&e=" + b + "&s=" + encodeURIComponent(SRC || "direct"),', 'fetch(VERIFY_URL + "?action=ev&e=" + b + "&s=" + encodeURIComponent(SRC || "direct") + devQ(),')
open(p, "w", encoding="utf-8").write(s); print("OK", n, "remplacements")
