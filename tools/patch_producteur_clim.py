# V310.323 · • Producteur · Le bouton de la clim reste affiché (retour de Thomas du 23.12.2026 à 18h14 : « On laisse le bouton de la clim. Là, il s'enlève d'un coup. »)
#   · Avant : sur téléphone le bouton disparaissait 5 secondes après le départ, et partout dès qu'on tournait la tête.
#   · Maintenant : il reste sur le tableau de bord et tourne avec lui quand on regarde sur les côtés, voyant allumé une fois la clim mise.
#   Coupure : ?climfixe=0. Aucun dessin en plus, aucun texte ajouté.
# usage : python3 tools/patch_producteur_clim.py index.html   · rejouable · ne touche ni GAME_V ni tools/build_all.sh
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const CLIM_FIXE" in s: print("clim : déjà en place"); sys.exit(0)
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:110]); s = s.replace(a, b)
rep('function ckAC(age) {', 'const CLIM_FIXE = !/[?&]climfixe=0/.test(location.search), climK = () => NCK && NCK.visible ? 0.7 : 0.9; /* même inclinaison du regard que la cabine affichée */\nfunction ckAC(age) {')
rep('(co ? co.z : 0.1) - 1.36); ACB.g.visible = !VIN.on || (', '(co ? co.z : 0.1) - 1.36); const cx0 = ACB.g.position.x, cy0 = ACB.g.position.y, cz0 = ACB.g.position.z; ACB.g.visible = CLIM_FIXE ? !(VIN.on && G.ride && G.ride.kind === "tank") : !VIN.on || (')
rep('''zc = -(ACB.g.position.z + 0.2), tv = Math.tan(camera.fov * Math.PI / 360); ACB.P.set(nx * zc * tv * camera.aspect - ACB.g.position.x, ny * zc * tv - ACB.g.position.y, 0.2);''',
    '''zc = -(cz0 + 0.2), tv = Math.tan(camera.fov * Math.PI / 360); ACB.P.set(nx * zc * tv * camera.aspect - cx0, ny * zc * tv - cy0, 0.2);''')
rep('''ACB.base.position.copy(ACB.P); /* même place''', '''if (CLIM_FIXE && VIN.on) { /* le bouton tient au tableau de bord : même pivot et même angle que l'habitacle quand la tête tourne */ const g = ACB.g, px = co ? co.x : 0, py = co ? co.y : 0.22, pz = co ? co.z : 0.1; g.rotation.order = "XYZ"; g.rotation.set((G.lookPitch || 0) * climK(), -(G.lookYaw || 0), 0); g.position.set(cx0 - px, cy0 - py, cz0 - pz).applyEuler(g.rotation); g.position.x += px; g.position.y += py; g.position.z += pz; } ACB.base.position.copy(ACB.P); /* même place''')
rep('nx = !td ? 0.31 : land ? 0.32 : 0.36, ny = !td ? -0.6 : land ? -0.38 : -0.3,', 'nx = !td ? 0.31 : land ? 0.32 : CLIM_FIXE ? 0.68 : 0.36, ny = !td ? -0.6 : land ? CLIM_FIXE ? -0.49 : -0.38 : CLIM_FIXE ? -0.51 : -0.3, /* sur téléphone : posé sur le haut du tableau de bord, plus devant la route */')
rep('ACB.sc = td ? 1.6 : 1;', 'ACB.sc = td ? CLIM_FIXE ? 1.2 : 1.6 : 1;')
open(p, "w", encoding="utf-8").write(s); print("clim : posée")
