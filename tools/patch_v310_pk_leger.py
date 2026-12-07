# Poki < 8 Mo avant gameplayStart (prototype de l'expert jeu, 7/12 18h) : python3 patch_pk_leger.py index.html
# Tout est conditionné à PORTAL === "pk" sauf le cockpit (paresseux partout, -215 Ko sur toutes les plateformes)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read(); n0=len(s)
def rep(a,b,cnt=1):
    global s
    k=s.count(a); assert k==cnt,(a[:60],k); s=s.replace(a,b)
# 1. vidéo de chargement absente sur Poki (l'affiche PST2 reste) : -1 106 Ko
rep('v.src = v.canPlayType(\'video/mp4; codecs="avc1.42E01E"\')', 'if (window.CONSTANCY_PORTAIL !== "pk") v.src = v.canPlayType(\'video/mp4; codecs="avc1.42E01E"\')')
# 2. thème de l'écran de chargement absent sur Poki (le son du jeu et SND_FILES.theme arrivent après gameplayStart par CG_SND_LATER) : -615 Ko
rep('mu.src = "assets/mus_theme.mp3";', 'if (window.CONSTANCY_PORTAIL !== "pk") mu.src = "assets/mus_theme.mp3";')
# 3. cockpit de luxe téléchargé seulement la 1re fois qu'on l'affiche : -215 Ko partout
rep('<img id="cockpitOv" alt="" src="assets/cockpit_nacre.webp"', '<img id="cockpitOv" alt="" data-src="assets/cockpit_nacre.webp"')
rep('if (ov) { ov.style.display = lux ? "block" : "none";', 'if (ov) { if (lux && !ov.getAttribute("src")) ov.src = ov.dataset.src; ov.style.display = lux ? "block" : "none";')
# 4. Poki : modèles déjà facultatifs (le code teste MODELS[k] au moment de s'en servir) téléchargés après gameplayStart avec CG_LATER
rep('if (CGL.on) { CGL.keys = keys.filter(k => CG_LATER.test(k)); keys = keys.filter(k => !CG_LATER.test(k)); CGL.hold = true; }',
    'if (CGL.on) { const late_ = k => CG_LATER.test(k) || (PORTAL === "pk" && PK_LATER.test(k)); CGL.keys = keys.filter(late_); keys = keys.filter(k => !late_(k)); CGL.hold = true; }')
rep('const CG_LATER = /^(', 'const PK_LATER = /^(ambulance3|firetruck3|car_police3|car_taxi3|car_pickup3|car_oldpickup3|car_muscle3|car_sedan_dark3|car_coupe3|car_suv3|heli_amb' + ('|bougain' if '--bougain' in sys.argv else '') + ('|stand_\\w+' if '--stands' in sys.argv else '') + ')$/; /* Poki < 8 Mo */\nconst CG_LATER = /^(')
# 5. Poki : animations de salle, plage et rue (anims_mixamo, déjà non attendues avec CGL.on) demandées après gameplayStart : -195 Ko
rep('const mx = fetch("assets/anims_mixamo.json")', 'const mx = (PORTAL === "pk" ? new Promise(r_ => cgAfter(r_)) : Promise.resolve()).then(() => fetch("assets/anims_mixamo.json"))')
# 6. panneaux publicitaires : la version allégée (assets/m, 109 Ko) sur téléphone et sur Poki, comme les autres textures MTEX : -228 Ko
rep('im.src = "assets/billboards.jpg";', 'im.src = ((TOUCH_DEV() || PORTAL === "pk") && !/[?&]hdtex=1/.test(location.search) ? "assets/m/" : "assets/") + "billboards.jpg";')
# 7. Poki (--stands) : les 4 stands de la fête foraine (989 Ko) arrivent après gameplayStart avec CG_LATER, et se posent EN 3D à l'arrêt quand ils sont là (jamais la cabane en cubes, jamais en roulant ni pendant le message)
if '--stands' in sys.argv:
    rep('const m3 = STAND3[name]; if (m3 && MODELS[m3] && addModelGeo(m3, x, Y, zz + face * 0.6, face > 0 ? 0 : Math.PI, 1)) {',
        'const m3 = STAND3[name]; if (m3 && (MODELS[m3] ? addModelGeo(m3, x, Y, zz + face * 0.6, face > 0 ? 0 : Math.PI, 1) : pkStandLater(m3, x, Y, zz + face * 0.6, face > 0 ? 0 : Math.PI))) {')
    rep('h.position.set(x, Y, zz + face * (m3 && MODELS[m3] ? -0.2 : 0.95));', 'h.position.set(x, Y, zz + face * (m3 && (MODELS[m3] || pkStandLate(m3)) ? -0.2 : 0.95));')
    rep('const FAIR = { wheel: null,', 'const PKST = { q: [], n: 0 }; const pkStandLate = k => PORTAL === "pk" && CGL.on && PK_LATER.test(k); function pkStandLater(k, x, y, z, ry) { if (!pkStandLate(k)) return false; PKST.q.push([k, x, y, z, ry]); return true; } /* Poki < 8 Mo */\nfunction pkStandsNow() { if (!PKST.q.length) return; const v = Math.abs((G.car && G.car.v) || 0); if ((!G.onFoot && v > 1.5) || (typeof CINE !== "undefined" && CINE.on) || G.mode !== "play") { setTimeout(pkStandsNow, 1000); return; } const Q = PKST.q.splice(0); Q.forEach(e => { try { if (addModelGeo(e[0], e[1], e[2], e[3], e[4], 1)) PKST.n++; } catch (er) {} }); flushLater().catch(() => {}); window.__pkStands = PKST.n; }\nconst FAIR = { wheel: null,')
    rep('.then(() => { CGL.hold = false; window.__cgSuite', '.then(() => { CGL.hold = false; try { if (PKST.q.length) setTimeout(pkStandsNow, 500); } catch (e) {} window.__cgSuite')
open(p,'w',encoding='utf-8').write(s); print('OK', len(s)-n0, 'octets')
