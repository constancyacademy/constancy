# V310.242a · IMAGES PAR SECONDE SANS RIEN RECACHER (tâche 3 de l'Expert jeu, 9/12 22h55 · Thomas : « Le réalisme passe avant, trouve une autre solution »)
# La 239b avait coupé le budget de dessin (il cachait selon la distance du CENTRE : routes géantes, mesas, Mont, palmiers disparaissaient).
# Le budget revient avec une autre règle, la même pour la caméra et pour budHide :
#  · tout objet de rayon 15 m ou plus est TOUJOURS dessiné (routes, terres, mesas, Mont, quartiers fusionnés), les objets en lots (instanciés, dont les palmiers) aussi
#  · un petit objet n'est caché que s'il est invisible de toute façon : son BORD (distance moins le rayon) est au-delà de la fin du brouillard
#    (il serait entièrement de la couleur du brouillard), ou il ferait moins de 1 pixel à l'écran · jamais à moins de 40 m
#  · budHide ne cache plus ce qui sort d'un champ élargi (il se mettait à jour toutes les 0,5 s : un coup de caméra rapide aurait montré des objets qui arrivent)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

rep('const S = BUD.sp.copy(g.boundingSphere).applyMatrix4(o.matrixWorld), d2 = S.center.distanceToSquared(BUD.c); return S.radius < 8 ? d2 <= BUD.ds : d2 <= BUD.dl; };',
    'const S = BUD.sp.copy(g.boundingSphere).applyMatrix4(o.matrixWorld); return budKeep(S, o); }; /* V310.242a */')
rep('const BUD = { on: false,', 'function budKeep(S, o) { const r = S.radius; if (o) { if (o.isPoints || o.isLine || o.isSprite) return true; const m = o.material; if (m && (Array.isArray(m) ? m.some(q => q.fog === false || q.transparent) : (m.fog === false || m.transparent))) return true; } /* feux d\'artifice, faisceaux, lueurs : jamais (ils ignorent le brouillard) */ if (!(r < 15)) return true; const e = Math.sqrt(S.center.distanceToSquared(BUD.c)) - r; if (e <= 40) return true; if (e > BUD.ff) return false; return r * BUD.px / e >= 1; } /* V310.242a : caché seulement s\'il est invisible (au-delà du brouillard ou sous 1 pixel) */\nconst BUD = { on: false, ff: 1e9, px: 1000,')
rep('BUD.ds = BUD.s * BUD.s; BUD.dl = BUD.l * BUD.l; BUD.on = false; /* V310.239b : budget de dessin coupé (routes, montagnes et palmiers ne disparaissent plus) */',
    'BUD.ds = BUD.s * BUD.s; BUD.dl = BUD.l * BUD.l; try { BUD.ff = scene.fog && scene.fog.isFog ? scene.fog.far : 1e9; BUD.px = window.innerHeight * (renderer.getPixelRatio ? renderer.getPixelRatio() : 1) / Math.tan(camera.fov * Math.PI / 360); } catch (e) { BUD.ff = 1e9; BUD.px = 1000; } BUD.on = !/[?&]budget=0/.test(location.search) && !self.__budOff; /* V310.242a : budget revenu, règle du bord et de la taille à l\'écran (voir budKeep) · ?budget=0 pour comparer */')
rep('const lim = S.radius < 8 ? BUD.s : BUD.l, far = S.center.distanceTo(BUD.c) - S.radius > lim || (S.radius < 400 && !wf.intersectsSphere(S)); /* hors d\'un champ de vision élargi (× 1,7) : caché aussi */',
    'const far = !budKeep(S, o); /* V310.242a : seulement l\'invisible, plus rien selon le champ de vision */')
open(p, "w", encoding="utf-8").write(s); print("242a ok")
