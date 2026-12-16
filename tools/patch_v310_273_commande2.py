# V310.273 · LOT 1 b · 2E COMMANDE (fuite n°1, Expert jeu 15/12 13h41, file épongée du 16/12)
# · flèche violette : toujours vue de face, tournée dans son plan (plus de trait à 90°, plus de « tout droit » pour un demi-tour)
# · montant annoncé = montant payé (+1 800 $ · ×3 avec la prime du Jour 1)
# · rien par-dessus la commande du Jour 1 des plateformes (bulles mises en file, phares, feu d'artifice, sapin attendent)
# · GameMonetize léger : images dessinées dans un canvas chargées avec crossOrigin (plus de « Tainted canvases »)
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
# flèche
rep('const g = new THREE.Group(), tilt = new THREE.Group(); tilt.rotation.x = 1.0; tilt.add(mk(0x14062a, 0.55, 1.16, 998)); const f = mk(0xc77dff, 0.97, 1, 999); f.position.y = 0.02; tilt.add(f); g.add(tilt); g.visible = false;',
    'const g = new THREE.Group(), tilt = new THREE.Group(), spin = new THREE.Group(); tilt.rotation.x = 1.0; spin.add(mk(0x14062a, 0.55, 1.16, 998)); const f = mk(0xc77dff, 0.97, 1, 999); f.position.y = 0.02; spin.add(f); tilt.add(spin); g.add(tilt); R3A.sp = spin; R3A.yw = null; g.visible = false; /* V310.273 : flèche toujours de face, tournée dans son plan */')
rep('if (R3A.dir != null) { let a = R3A.dir - g.rotation.y; a = Math.atan2(Math.sin(a), Math.cos(a)); g.rotation.y += a * Math.min(1, dt * 6); }',
    'if (R3A.dir != null) { if (R3A.yw == null) R3A.yw = R3A.dir; let a = R3A.dir - R3A.yw; a = Math.atan2(Math.sin(a), Math.cos(a)); R3A.yw += a * Math.min(1, dt * 6); g.rotation.y = Math.atan2(camera.position.x - g.position.x, camera.position.z - g.position.z); R3A.sp.rotation.y = R3A.yw - g.rotation.y; }')
# montant annoncé = montant payé
P3 = '${j1Prime() ? "+" + fmtSp(1800) + " $ · ×3" : "+600 $"}'
rep('m · +600 $.</b>`', 'm · ' + P3 + '.</b>`', 2)
rep('m · +600 $.</b>${coupeLast()', 'm · ' + P3 + '.</b>${coupeLast()')
rep(': M.r3 ? "+600 $" :', ': M.r3 ? (M.chain && j1Prime() ? "+" + fmtSp(1800) + " $ · ×3" : "+600 $") :')
# rien par-dessus la commande
rep('function startQuiet() { try { if (CREATOR || G.mode !== "play" || !G.playT0) return false;',
    'function cmdQuiet() { try { const M = G.mission; return !!(PORTAL && !CREATOR && P && (P.day || 1) === 1 && M && M.type === "livraison" && M.chain && M.chain <= 2); } catch (e) { return false; } } /* V310.273 : la 2e commande seule à l\'écran */\nfunction startQuiet() { try { if (CREATOR || G.mode !== "play" || !G.playT0) return false; if (cmdQuiet()) return true;')
rep('|| G.helpTimer > 0 || (typeof TX !== "undefined" && TX.on))) && G.mode === "play" && !G.onFoot', '|| G.mission || G.helpTimer > 0 || (typeof TX !== "undefined" && TX.on))) && G.mode === "play" && !G.onFoot')
rep('&& !((PORTAL && !CREATOR && P && (P.day || 1) === 1) && !(G.pay1 && performance.now() - G.pay1 > 45000))) { FW.nightShown', '&& !((PORTAL && !CREATOR && P && (P.day || 1) === 1) && (G.mission || !(G.pay1 && performance.now() - G.pay1 > 45000)))) { FW.nightShown')
rep('if (P && !CREATOR && (P.deliveries || 0) > 0 && P.xmasA !== todayStr()', 'if (P && !CREATOR && (P.deliveries || 0) > (PORTAL && (P.day || 1) === 1 ? 2 : 0) && P.xmasA !== todayStr()')
# crossOrigin (GameMonetize léger servi depuis constancy.fr)
rep('const im = new Image(); im.onload = () => { BIGS.thImg = im;', 'const im = new Image(); im.crossOrigin = "anonymous"; im.onload = () => { BIGS.thImg = im;')
rep('const im = new Image(); im.onload = () => { g.drawImage(im, 0, 0);', 'const im = new Image(); im.crossOrigin = "anonymous"; im.onload = () => { g.drawImage(im, 0, 0);')
rep('im = new Image(); im.decoding = "async"; im.src = "assets/sat_"', 'im = new Image(); im.crossOrigin = "anonymous"; im.decoding = "async"; im.src = "assets/sat_"')
rep('const pre = new Image(); pre.onerror', 'const pre = new Image(); pre.crossOrigin = "anonymous"; pre.onerror')
open(dst, "w", encoding="utf-8").write(s); print("ok")
