# V310.215b · Expert jeu (8/12 4h55, tâche 2, fuite n°1) · BUDGET DE DESSIN DU DÉPART : CrazyGames téléphone à 7 i/s, 611 à 1 047 appels de dessin au départ (tests/budget_dessin.js)
# a) Le tri des objets ajoute une règle de distance (sans toucher à leur visibilité, donc sans conflit avec les autres systèmes) :
#    petits objets (rayon < 8 m : voitures, passants, vitrines, panneaux, mobilier) au-delà de 60 m sur téléphone, 120 m sur ordinateur · grands objets au-delà de 350 m (téléphone, dans la brume qui commence à 220 m), 1 200 m (ordinateur)
#    pendant les 2 premières minutes de jeu, puis un cran plus loin toutes les 20 s si le jeu tient 55 i/s (petits jusqu'à 160 m, grands sans limite)
#    jamais pour les objets instanciés ni ceux que le jeu dessine toujours (frustumCulled = false), ni sur la carte 3D, aux points de vue, en visite, en avion ou caméra à plus de 60 m
# b) Le régulateur réagit plus vite pendant la 1re minute de jeu : mesure toutes les secondes et une seule mauvaise mesure suffit (avant : 2 s et 2 mauvaises de suite)
# c) Stat à 15 s de jeu : fps15-<pc|tel>-<palier 60/45/30/20>-c<appels de dessin arrondis à la centaine> · stat budget-cran-<n> à chaque cran remonté
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = "function loop(now) {"
assert s.count(a) == 1
s = s.replace(a, """const BUD = { on: false, ds: 3600, dl: 360000, c: null, k: 0, sp: null, t15: 0, fps: [], lastUp: 0 };
(function () { try { const io = THREE.Frustum.prototype.intersectsObject; BUD.sp = new THREE.Sphere(); THREE.Frustum.prototype.intersectsObject = function (o) { if (!io.call(this, o)) return false; if (!BUD.on || !BUD.c || o.isInstancedMesh) return true; const g = o.geometry; if (!g || !g.boundingSphere) return true; const S = BUD.sp.copy(g.boundingSphere).applyMatrix4(o.matrixWorld), d2 = S.center.distanceToSquared(BUD.c); return S.radius < 8 ? d2 <= BUD.ds : d2 <= BUD.dl; }; } catch (e) {} })();
function budTick() { try { if (typeof G === "undefined" || G.mode !== "play" || !G.playT0 || !camera) { BUD.on = false; return; } if (G.map3d || (self.__VP && self.__VP.on) || (typeof VISIT !== "undefined" && VISIT.on) || camera.position.y > 60 || (G.ride && typeof isPlane === "function" && isPlane(G.ride.kind))) { BUD.on = false; return; } /* carte 3D, points de vue, visites, avion, caméra en l'air : vue entière */ const ph = typeof PHONE !== "undefined" && PHONE, t = (performance.now() - G.playT0) / 1000; BUD.c = camera.position;
    if (!BUD.base) { BUD.base = 1; const s0 = ph ? 60 : 120, l0 = ph ? 350 : 1200; BUD.s = s0; BUD.l = l0; }
    if (t > 120 && performance.now() - BUD.lastUp > 20000 && (BUD.s < 160 || BUD.l < 1e5)) { const f = BUD.fps.length ? BUD.fps.reduce((a, b) => a + b, 0) / BUD.fps.length : 0; BUD.lastUp = performance.now(); if (f >= 55) { BUD.k++; BUD.s = Math.min(160, BUD.s + 30); BUD.l = BUD.l >= 2400 ? 1e5 : Math.min(2400, BUD.l * 2); stat("budget-cran-" + BUD.k); } }
    BUD.ds = BUD.s * BUD.s; BUD.dl = BUD.l * BUD.l; BUD.on = !(BUD.s >= 160 && BUD.l >= 1e5) || t < 120;
    if (!BUD.t15 && t >= 15) { BUD.t15 = 1; const f = BUD.fps.length ? BUD.fps.reduce((a, b) => a + b, 0) / BUD.fps.length : 0, b = f >= 52 ? 60 : f >= 38 ? 45 : f >= 26 ? 30 : 20, c = Math.round(((renderer && renderer.info && renderer.info.render.calls) || 0) / 100) * 100; stat("fps15-" + (ph ? "tel" : "pc") + "-" + b + "-c" + c); } } catch (e) {} }
setInterval(budTick, 500); { let n = 0, t0 = performance.now(); (function fr() { requestAnimationFrame(fr); n++; const now = performance.now(); if (now - t0 >= 1000) { BUD.fps.push(n * 1000 / (now - t0)); if (BUD.fps.length > 5) BUD.fps.shift(); n = 0; t0 = now; } })(); } /* V310.215b : budget de dessin du départ */
""" + a)
b = "if (PF.t > 2) { const fps = PF.n / PF.t"
s = s.replace(b, "const early_ = G.playT0 && performance.now() - G.playT0 < 60000; /* V310.215b */ if (PF.t > (early_ ? 1 : 2)) { const fps = PF.n / PF.t")
c = "if (PF.bad >= 2) { PF.bad = 0;"
s = s.replace(c, "if (PF.bad >= (early_ ? 1 : 2)) { PF.bad = 0;")
open(p, "w", encoding="utf-8").write(s); print("215b ok")
