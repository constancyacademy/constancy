#!/usr/bin/env python3
"""• Développeur · Missions, 27.12.2026 · CONVOI1 : « Ramène la Constancy City », essai court des missions principales (fiches 17 et 18 f, g).
Mots de Thomas (27.12) : « j'avais la vieille voiture au début et, d'un coup, j'ai eu la Constancy City en conduisant. »
· Jamais de changement de voiture en conduisant : Iris attend au bord de la route, la voiture ralentit à côté d'elle, le joueur descend, monte dans la Constancy City, et l'inverse à l'arrivée. Deux scènes de 5 s, passées d'un toucher.
· Le but reste écrit (« Rejoins Iris », puis « Ramène la Constancy City »), le GPS et la flèche suivent chaque étape. Descendu en route : on remonte, rien n'est perdu.
· SCN : le petit moteur de scènes (caméra du jeu quittée et rendue en douceur, sans coupe à l'écran), réutilisé par la suite des missions.
Paie, distance, tremplin, ralenti et suite de la 2e commande : inchangés. Aucun dessin en plus hors des scènes (Iris, 1 dessin).
?convoi=0 pour revenir. Usage : python3 tools/patch_v310_325_convoi.py index.html assets/i18n · rejouable."""
MARQUE = "const SCN = "
import json, os, sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
d18 = sys.argv[2] if len(sys.argv) > 2 else "assets/i18n"
s = open(f, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

SCENES = r'''/* ---------- V310.325 · SCN · LES SCÈNES DES MISSIONS PRINCIPALES ----------
   scnGo({ n, plans: [{ d, cam(t, k) → [x, y, z, visé x, y, z, champ], qui, txt, titre, sous, deb(), pas(dt, t), att() }], fin(passée) })
   La caméra part de là où elle est, glisse au premier plan, puis revient d'elle-même à la vue de conduite. Un toucher, Entrée ou Échap passe la scène. */
const SCN = { on: 0, S: null, i: -1, t: 0, T: 0, el: null, dir: 0, p0: null, l0: null, a0: null, f0: 60, ED: 1.25, out: 0, OD: 1.2, p1: null, l1: null, a1: null, raw: null, cote: 1, m: new THREE.Matrix4(), o: new THREE.Object3D() };
const scnE = k => k <= 0 ? 0 : k >= 1 ? 1 : k * k * (3 - 2 * k);
function scnCss() { if (document.getElementById("scnCss")) return; const st = document.createElement("style"); st.id = "scnCss"; st.textContent = `#cine.scn{pointer-events:auto;cursor:pointer;touch-action:none}#cine.scn .cb{transition:height .45s cubic-bezier(.2,.7,.2,1)}#cine.scn.in .cb{height:9vh}#cine.scn .scQ{position:absolute;left:50%;bottom:calc(9vh + 14px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);box-sizing:border-box;width:max-content;max-width:min(620px,88vw);text-align:center;padding:9px 18px 11px;border-radius:14px;background:rgba(10,8,16,.62);color:#fff;font:600 clamp(15px,2.3vmin + 7px,21px)/1.32 Inter,system-ui,sans-serif;opacity:0;transition:opacity .25s}#cine.scn .scQ.on{opacity:1}#cine.scn .scQ b{display:block;font-size:11.5px;letter-spacing:.07em;text-transform:uppercase;color:#ff8ccb;margin-bottom:3px}#cine.scn .scQ b:empty{display:none}#cine.scn .scT{position:absolute;left:0;right:0;top:calc(9vh + 14px + env(safe-area-inset-top,0px));text-align:center;color:#fff;font:900 clamp(22px,6.2vmin,46px)/1.08 Inter,system-ui,sans-serif;letter-spacing:-.02em;text-shadow:0 2px 18px rgba(0,0,0,.75);padding:0 16px;opacity:0;transform:translateY(-8px);transition:opacity .35s,transform .35s}#cine.scn .scT.on{opacity:1;transform:none}#cine.scn .scT i{display:block;font:700 12px/1.2 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#ffd36b;margin-bottom:5px}#cine.scn .scT i:empty{display:none}#cine.scn .scT em{display:block;font-style:normal}#cine.scn .scT small{display:block;font:600 clamp(14px,2.6vmin,19px)/1.3 Inter,system-ui,sans-serif;letter-spacing:0;margin-top:6px;color:#fff}#cine.scn .scP{position:absolute;right:calc(14px + env(safe-area-inset-right,0px));bottom:calc((9vh - 30px) / 2);height:30px;display:flex;align-items:center;font:600 13px Inter,system-ui,sans-serif;color:rgba(255,255,255,.82)}`; document.head.appendChild(st); }
function scnGo(S) { if (SCN.on || CINE.on || ITV.on || G.mode !== "play") return false; scnCss(); SCN.on = 1; SCN.S = S; SCN.i = -1; SCN.T = 0; SCN.out = 0; SCN.fp = G.fpv && !G.onFoot;
  SCN.p0 = camera.position.clone(); SCN.l0 = scnVise(); SCN.f0 = camera.fov; SCN.ED = S.entree || 1.25; SCN.cote = S.cote || 1; SCN.dir = 0; { const o = target(); SCN.a0 = new THREE.Vector3(o.x, GH(o.x, o.z), o.z); } if (ownMark) ownMark.visible = false; destBeacon.visible = false; if (S.avant) S.avant(); { const o = target(); SCN.gel = traffic.filter(a => a.mesh && !a.frozen && Math.hypot(a.x - o.x, a.z - o.z) < 55); SCN.gel.forEach(a => { a.frozen = true; }); } setMode("cine"); document.body.classList.add("cinema");
  const d = document.createElement("div"); d.id = "cine"; d.className = "scn"; d.innerHTML = '<div class="cb t"></div><div class="cb b"></div><div class="scT"></div><div class="scQ"><b></b><span></span></div><div class="scP">Passer ›</div>'; document.body.appendChild(d); SCN.el = d; requestAnimationFrame(() => d.classList.add("in"));
  d.addEventListener("pointerdown", e => { e.preventDefault(); e.stopPropagation(); if (SCN.T > 0.35) scnFin(1); }); addEventListener("keydown", scnKey, true); stat("scene-" + S.n); scnPlan(0); if (!S.cote) { const c = S.plans[0].cam(0, 0); SCN.dir = scnSens(SCN.a0, SCN.p0, c[0], c[2]); } return true; }
function scnKey(e) { if (!SCN.on) return; if (/^(Enter|Escape|Space)$/.test(e.code)) { e.preventDefault(); e.stopPropagation(); if (!e.repeat && SCN.T > 0.35) scnFin(1); } }
function scnTexte(p) { const d = SCN.el; if (!d) return; const q = d.querySelector(".scQ"), t = d.querySelector(".scT"); q.children[0].textContent = p.qui || ""; q.children[1].textContent = p.txt || ""; q.classList.toggle("on", !!p.txt); if (p.titre) { t.innerHTML = `<i>${p.genre || ""}</i><em>${p.titre}</em><small>${p.sous || ""}</small>`; } t.classList.toggle("on", !!p.titre); }
function scnPlan(i) { const p = SCN.S.plans[i]; SCN.i = i; SCN.t = 0; if (p.deb) p.deb(); scnTexte(p); }
function scnFin(passee) { if (!SCN.on) return; const S = SCN.S; if (passee) { stat("scene-passee-" + S.n); for (let j = SCN.i + 1; j < S.plans.length; j++) if (S.plans[j].deb) try { S.plans[j].deb(); } catch (e) {} }
  SCN.on = 0; SCN.S = null; (SCN.gel || []).forEach(a => { a.frozen = false; }); SCN.gel = null; removeEventListener("keydown", scnKey, true); const d = SCN.el; SCN.el = null; if (d) { d.style.pointerEvents = "none"; d.classList.remove("in"); d.querySelectorAll(".on").forEach(e => e.classList.remove("on")); d.querySelector(".scP").remove(); setTimeout(() => d.remove(), 500); }
  setMode("play"); try { if (S.fin) S.fin(!!passee); } catch (e) { console.warn("scène", e); } G.snapCam = true; G.lookYaw = G.lookPitch = 0; SCN.p1 = camera.position.clone(); SCN.l1 = scnVise(); { const o = target(); SCN.a1 = new THREE.Vector3(o.x, 0, o.z); } SCN.cote = -SCN.cote; { const o = target(), h = G.onFoot ? G.me.h : G.car.h; SCN.dir = scnSens(o, SCN.p1, o.x - Math.sin(h) * 7, o.z - Math.cos(h) * 7); } SCN.raw = null; SCN.OD = passee ? 0.75 : 1.2; try { updateHud(0); } catch (e) {} SCN.out = G.fpv && !G.onFoot ? 0 : SCN.OD; document.body.classList.remove("cinema"); }
/* le tour [angle, rayon] : quand une des vues est loin, on tourne d'abord près du joueur, puis on s'éloigne dans l'axe de la route */
function scnTour(r0, r1, k) { const p = clamp(Math.max(r0, r1) / 9, 1, 3), q = 1 + (p - 1) * 0.4, loin = r1 > r0; return [loin ? 1 - Math.pow(1 - k, q) : Math.pow(k, q), r0 + (r1 - r0) * (loin ? Math.pow(k, p) : 1 - Math.pow(1 - k, p)) + Math.sin(k * Math.PI) * 1.2]; }
/* d'une vue à l'autre en tournant autour du joueur, du côté de la route : jamais à travers une voiture ni un mur */
function scnArc(piv, p0, l0, p1, l1, k) { const x0 = p0.x - piv.x, z0 = p0.z - piv.z, x1 = p1.x - piv.x, z1 = p1.z - piv.z, r0 = Math.hypot(x0, z0), r1 = Math.hypot(x1, z1), a0 = Math.atan2(x0, z0); let d = Math.atan2(x1, z1) - a0; d = Math.atan2(Math.sin(d), Math.cos(d)); if (SCN.dir ? Math.abs(d) > 0.5 && Math.sign(d) !== SCN.dir : Math.abs(d) > 2.2 && Math.sign(d) !== SCN.cote) d += (SCN.dir || SCN.cote) * 2 * Math.PI; const T = scnTour(r0, r1, k), a = a0 + d * T[0], r = T[1], cp = camera.position; cp.set(piv.x + Math.sin(a) * r, p0.y + (p1.y - p0.y) * k + Math.sin(k * Math.PI) * 0.9, piv.z + Math.cos(a) * r); const kl = Math.sin(k * Math.PI) * 0.7, lx = l0.x + (l1.x - l0.x) * k, ly = l0.y + (l1.y - l0.y) * k, lz = l0.z + (l1.z - l0.z) * k; camera.lookAt(lx + (piv.x - lx) * kl, ly + (piv.y + 1 - ly) * kl, lz + (piv.z - lz) * kl); }
/* à l'aller comme au retour, le sens qui reste sur la route : ni trottoir, ni poteau, ni arbre, ni voiture devant la vue */
function scnSens(piv, A, x1, z1) { const a0 = Math.atan2(A.x - piv.x, A.z - piv.z), r0 = Math.hypot(A.x - piv.x, A.z - piv.z), r1 = Math.hypot(x1 - piv.x, z1 - piv.z); let g = Math.atan2(x1 - piv.x, z1 - piv.z) - a0; g = Math.atan2(Math.sin(g), Math.cos(g)); if (Math.abs(g) < 0.5) return 0;
  const prix = s => { const d = Math.sign(g) === s ? g : g + s * 2 * Math.PI; let n = Math.abs(d) * 0.5; for (let i = 1; i < 10; i++) { const T = scnTour(r0, r1, i / 10), a = a0 + d * T[0], q = T[1], x = piv.x + Math.sin(a) * q, z = piv.z + Math.cos(a) * q; if (GH(x, z) > 0.12) n += 1; try { if (collide({ x, z }, 0.8)) n += 2; } catch (e) {} if (scnAutos(x, z).some(m => Math.hypot(m.position.x - x, m.position.z - z) < 3)) n += 2; } return n; };
  return prix(1) <= prix(-1) ? 1 : -1; }
/* les voitures autour d'un point, celle du joueur mise à part */
function scnAutos(x, z) { const L = vehNear(x, z, 6); for (const g of [CV.old, G.parked && G.parked.mesh]) if (g && g.parent && g !== carMesh && !L.includes(g)) L.push(g); return L; }
function scnVise(d) { const v = camera.getWorldDirection(new THREE.Vector3()); return v.multiplyScalar(d || 12).add(camera.position); }
/* un pas de scène : la caméra du jeu est mise de côté */
function scnCam(dt) { const S = SCN.S, p = S.plans[SCN.i]; SCN.t += dt; SCN.T += dt; if (ownMark) ownMark.visible = false; const c = p.cam(SCN.t, Math.min(1, SCN.t / p.d)), cp = camera.position, o = SCN.o; if (p.pas) p.pas(dt, SCN.t);
  o.position.set(c[0], c[1], c[2]); SCN.m.lookAt(o.position, new THREE.Vector3(c[3], c[4], c[5]), camera.up); o.quaternion.setFromRotationMatrix(SCN.m); let fv = c[6] || 50; if (innerWidth < innerHeight) fv = Math.min(78, fv * 1.42);
  const k = SCN.fp ? 1 : scnE(SCN.T / SCN.ED); if (k < 1) { scnArc(SCN.a0, SCN.p0, SCN.l0, o.position, new THREE.Vector3(c[3], c[4], c[5]), k); scnDessus(k); fv = SCN.f0 + (fv - SCN.f0) * k; } else { cp.copy(o.position); camera.quaternion.copy(o.quaternion); }
  if (Math.abs(camera.fov - fv) > 0.02) { camera.fov = fv; camera.updateProjectionMatrix(); } if (cockpit) cockpit.visible = false; if (pCockpit) pCockpit.visible = false; if (NCK) NCK.visible = false; try { habShow(false); } catch (e) {} if (carMesh) carMesh.visible = true;
  const q = target(); sky.position.copy(cp); sun.position.set(q.x - 160, 220, q.z + 100); sun.target.position.set(q.x, 0, q.z); G.camYaw = Math.atan2(c[3] - cp.x, c[5] - cp.z);
  if (SCN.on && SCN.S === S && SCN.t >= p.d && (!p.att || !p.att() || SCN.t > p.d + 3)) { if (SCN.i + 1 < S.plans.length) scnPlan(SCN.i + 1); else scnFin(0); } }
/* retour : la vue de conduite est calculée comme d'habitude, l'image y glisse */
function scnSuit(dt) { if (!SCN.raw) SCN.raw = new THREE.Vector3(); SCN.raw.copy(camera.position); SCN.out -= dt; if (SCN.out <= 0 || G.mode !== "play") { SCN.out = 0; SCN.raw = null; return; } const k = scnE(1 - SCN.out / SCN.OD), o = target(), dx = o.x - SCN.a1.x, dz = o.z - SCN.a1.z; SCN.a1.set(o.x, G.onFoot || !carMesh ? GH(o.x, o.z) : carMesh.position.y, o.z); SCN.p1.x += dx; SCN.p1.z += dz; SCN.l1.x += dx; SCN.l1.z += dz; scnArc(SCN.a1, SCN.p1, SCN.l1, SCN.raw, scnVise(), k); scnDessus(k); }
/* une voiture sur le chemin : la vue passe au-dessus, jamais à travers */
function scnDessus(k) { const cp = camera.position, f = Math.min(1, k / 0.15, (1 - k) / 0.15); for (const m of scnAutos(cp.x, cp.z)) { const w = clamp((4.6 - Math.hypot(cp.x - m.position.x, cp.z - m.position.z)) / 1.8, 0, 1), y = m.position.y + vehCap(m)._ct + 0.5; if (w > 0 && cp.y < y) cp.y += (y - cp.y) * w * w * (3 - 2 * w) * f; } }
/* ---------- CONVOI1 · Iris donne la mission, on descend d'une voiture pour monter dans l'autre · ?convoi=0 ---------- */
/* l'étoile dorée des missions principales : une seule à la fois, au-dessus de qui attend le joueur (1 dessin, seulement quand quelqu'un attend) */
const HIST = { et: null, x: 0, z: 0, y: 0 };
function histEtoile(x, z) { if (x == null) { if (HIST.et) { scene.remove(HIST.et); HIST.et = null; } return; } if (!HIST.et) { if (!HIST.mat) { const c = document.createElement("canvas"); c.width = c.height = 128; const g = c.getContext("2d"), tr = r => { g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * 0.46 : r; g.lineTo(64 + Math.cos(a) * q, 68 + Math.sin(a) * q); } g.closePath(); }; g.lineJoin = "round"; g.shadowColor = "rgba(255,190,60,.9)"; g.shadowBlur = 14; g.strokeStyle = "#5a3500"; g.lineWidth = 9; tr(44); g.stroke(); g.shadowBlur = 0; const l = g.createLinearGradient(0, 20, 0, 112); l.addColorStop(0, "#fff0ab"); l.addColorStop(0.5, "#ffc93c"); l.addColorStop(1, "#f29a12"); g.fillStyle = l; tr(44); g.fill(); HIST.mat = new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthTest: false, depthWrite: false, fog: false }); HIST.mat.toneMapped = false; } HIST.et = new THREE.Sprite(HIST.mat); HIST.et.renderOrder = 998; scene.add(HIST.et); } HIST.x = x; HIST.z = z; HIST.y = cvsSol(x, z) + 2.75; histBat(); }
function histBat() { const e = HIST.et; if (!e) return; const d = Math.hypot(camera.position.x - HIST.x, camera.position.z - HIST.z), k = clamp(d * 0.052, 0.75, 4.5), t = performance.now() / 420; e.position.set(HIST.x, HIST.y + k * 0.35 + Math.sin(t) * 0.12, HIST.z); e.scale.set(k * (0.86 + 0.14 * Math.cos(t * 0.8)), k, 1); }
const CVS = { on: !/[?&]convoi=0\b/.test(location.search), iris: null, pas: 0, frein: 0 };
const cvsF = h => [Math.sin(h), Math.cos(h)], cvsR = h => [-Math.cos(h), Math.sin(h)]; /* devant, à droite */
function cvsPt(o, h, av, dr) { const f = cvsF(h), r = cvsR(h); return [o.x + f[0] * av + r[0] * dr, o.z + f[1] * av + r[1] * dr]; }
function cvsSol(x, z) { return Math.max(0, GH(x, z)); }
function cvsIris(x, z, vx, vz, clip) { cvsIrisOff(); const A = lcsActor("client_repartitrice", x, z, clip); if (!A) return; const i = LCS.act.indexOf(A); if (i >= 0) LCS.act.splice(i, 1); A.w.rotation.y = Math.atan2(vx - x, vz - z); CVS.iris = A; }
function cvsIrisOff() { histEtoile(null); const A = CVS.iris; CVS.iris = null; if (A) try { A.mx.stopAllAction(); scene.remove(A.w); } catch (e) {} }
/* il descend, à pied du côté conducteur · renvoie sa voiture garée */
function cvsSort() { if (!G.onFoot) { G.car.v = 0; CVS.sc = 1; const m = G.mode; G.mode = "play"; try { toggleCar(); } finally { G.mode = m; CVS.sc = 0; } } const u = meMesh.userData; if (u.s0 != null) meMesh.scale.setScalar(u.s0); meMesh.visible = true; }
/* il marche vers un point, ou reste sur place */
function cvsMarche(dt, x, z, v) { const me = G.me, dx = x - me.x, dz = z - me.z, d = Math.hypot(dx, dz), on = d > 0.25; if (on) { const s = Math.min(d, v * dt); me.x += dx / d * s; me.z += dz / d * s; let a = Math.atan2(dx, dz) - me.h; a = Math.atan2(Math.sin(a), Math.cos(a)); me.h += a * Math.min(1, dt * 9); } meMesh.position.set(me.x, cvsSol(me.x, me.z) + 0.25, me.z); meMesh.rotation.set(0, me.h, 0); animHuman(meMesh, on ? v : 0, dt); return on; }
function cvsMonte(n) { const t = n.own ? G.parked : n.r, p = cvsPt(t, t.h, 0.9, -2.7); G.me.x = p[0]; G.me.z = p[1]; G.me.h = Math.atan2(t.x - p[0], t.z - p[1]); G.me.lvl = null; CVS.n = n; G.entering = { t: 0, n }; }
function cvsAssis() { if (!CVS.n) return; const n = CVS.n; if (G.entering) { const E = G.entering; G.entering = null; try { gstFree(meMesh); } catch (e) {} if (E.door) G.doorClose = { door: E.door, t: 0.02 }; finishEnter(n); } CVS.n = null; G.helpTimer = 0; $("help").classList.remove("on"); }
function cvsTour(dt) { if (G.entering) updateEnter(dt); updateDoorClose(dt); if (CVS.iris) CVS.iris.mx.update(dt); }
/* freinage doux : la voiture s'arrête d'elle-même au bon endroit */
function cvsFrein(dt, s) { const c = G.car, m = s == null ? Math.max(0, Math.abs(c.v) - 17 * dt) : Math.sqrt(Math.max(0, 26 * s)); if (Math.abs(c.v) > m) c.v = Math.sign(c.v) * m; return Math.abs(c.v) < 0.8; }
/* la place : au bord de la route, 30 à 60 m devant, libre */
function cvsPlace(at, h, s1) { const r = cvsR(h); for (const s of [s1, s1 + 6, s1 - 6, s1 + 12, s1 + 18, s1 - 10]) for (const l of [5.6, 5]) { const a = at(s), x = a[0] + r[0] * l, z = a[1] + r[1] * l; let b = false; try { b = !!collide({ x, z }, 1.5) || !!collide({ x: x + Math.sin(h) * 3.4, z: z + Math.cos(h) * 3.4 }, 0.6); } catch (e) {} if (!b && !isWater(x, z)) return [x, z, s]; } return null; }
function cvsAppel(M) { M.type = "convoi"; M.fx = M.dx; M.fz = M.dz; destBeacon.visible = false; CVS.frein = 0; CVS.pas = 0; lcsWant("client_repartitrice"); aplSay({ img: IRIS.img, nom: IRIS.nom, txt: "Ici Iris, du Dépôt. Pas mal. Rejoins-moi un peu plus loin : J'ai une vraie mission pour toi.", s: 6.5 }); }
/* 1 · en route vers Iris */
function cvsVa(dt) { const M = CV.M, c = G.onFoot ? G.me : G.car, K = CV.mesh, h = CV.h0, S = LCS.src.client_repartitrice; if (!CVS.iris && S && S.sc) { const p = cvsPt({ x: CV.px, z: CV.pz }, h, 3.7, -0.4); cvsIris(p[0], p[1], c.x, c.z, "greet_big"); histEtoile(p[0], p[1]); } histBat();
  if (CVS.iris) { const w = CVS.iris.w; w.rotation.y = Math.atan2(c.x - w.position.x, c.z - w.position.z); if (Math.hypot(c.x - w.position.x, c.z - w.position.z) < 90) CVS.iris.mx.update(dt); }
  const f = cvsF(h), r = cvsR(h), dx = c.x - CV.px, dz = c.z - CV.pz, av = dx * f[0] + dz * f[1], lat = dx * r[0] + dz * r[1], d = Math.hypot(dx, dz);
  if (G.onFoot) { if (d < 6 && G.parked && G.parked.mesh && !G.entering && !G.saut && !G.swimming && !G.para) cvsDebut(); return; }
  if (G.ride.kind !== "own" || !carMesh || c.air > 0) return; const v = Math.abs(c.v), dans = Math.cos(c.h - h) > 0.75 && Math.abs(lat) < 14 && av < 1; let ok = false;
  if (dans) { const s = -av - 10.8; /* la place de la vue derrière la Constancy City reste libre */ if (s < v * v / 26 + 0.6) ok = cvsFrein(dt, s); } else if (d < 9) ok = cvsFrein(dt); if (ok || (v < 0.8 && d < 13)) cvsDebut(); }
function cvsDebut() { const M = CV.M, K = { x: CV.px, z: CV.pz }, h = CV.h0, m = Math.max(10, Math.round(Math.hypot(M.fx - CV.px, M.fz - CV.pz) / 10) * 10), c = G.onFoot ? G.me : G.car, q = (c.x - K.x) * Math.sin(h) + (c.z - K.z) * Math.cos(h) > 2 ? -1 : 1, y = cvsSol(K.x, K.z), P = (av, dr, h1, a2, d2, h2, fv) => { const a = cvsPt(K, h, av * q, dr), b = cvsPt(K, h, a2 * q, d2); return [a[0], Math.max(y, GH(a[0], a[1])) + h1, a[1], b[0], y + h2, b[1], fv]; }; aplHide(); histEtoile(null);
  let monte = 0; const monter = () => { if (monte) return; monte = 1; const g = G.parked; if (g && g.mesh && CVS.iris) { const p = cvsPt(g, g.h, 2.9, -1.1); CVS.iris.w.position.set(p[0], cvsSol(p[0], p[1]), p[1]); CVS.iris.w.rotation.y = Math.atan2(K.x - p[0], K.z - p[1]); cvsClip("thumb"); } cvsMonte({ kind: "voiture", r: { kind: "voiture", mesh: CV.mesh, x: K.x, z: K.z, h: CV.mesh.rotation.y } }); };
  scnGo({ n: "convoi-debut", avant: cvsSort, plans: [
    { d: 2.9, qui: IRIS.nom, txt: "Un client attend sa Constancy City. Ramène-la sans une rayure.", cam: (t, k) => P(8.4 - k * 0.7, -2.6, 1.65, 1.6, -1.1, 1.0, 46), deb: () => cvsClip("talk"), pas: (dt, t) => { cvsTour(dt); const I = CVS.iris; if (I) I.w.rotation.y = Math.atan2(G.me.x - I.w.position.x, G.me.z - I.w.position.z); const p = cvsPt(K, h, 4.6 * q, -2.4); if (t > 0.35) cvsMarche(dt, p[0], p[1], 3.4); else cvsMarche(dt, G.me.x, G.me.z, 0); } },
    { d: 2.6, qui: IRIS.nom, txt: "Prends le volant. Je te suis avec ta voiture.", genre: "Mission principale", titre: "Ramène la Constancy City", sous: `À livrer à ${m} m · Sans une rayure`, cam: (t, k) => P(6.6 + k * 0.5, -4.4, 1.25, 0.2, -0.5, 0.75, 44), deb: monter, pas: cvsTour, att: () => !!G.entering }],
    fin: () => { monter(); cvsAssis(); cvsPart(); } }); }
function cvsVoir(m) { m.traverse(o => { if (o.isMesh && o.layers.mask !== 1) o.layers.mask = 1; }); } /* une voiture sortie de la scène restait rangée avec les objets lointains (calques 0 et 128), et ne se rallumait que plusieurs secondes après son retour */
function cvsClip(n) { const A = CVS.iris; if (!A) return; const S = LCS.src[A.k], a = S && S.an.find(q => q.name === n); if (!a) return; A.mx.stopAllAction(); A.mx.clipAction(a).reset().play(); }
/* 2 · au volant de la Constancy City */
function cvsPart() { const M = CV.M, c = G.car; M.type = "livraison"; M.dx = M.fx; M.dz = M.fz; destBeacon.position.set(M.dx, 0, M.dz); destBeacon.visible = true; cvsRide(); c.v = 0; CV.old = G.parked && G.parked.mesh; CVS.ou = G.parked && { x: G.parked.x, z: G.parked.z }; G.parked = null; CV.on = 2; CV.t = 0; CV.b0 = G.bumps || 0; CV.bt = 0; M.time = 0; lastMissionKey = "";
  if (CV.old && G.joy == null) keys.clear(); try { R3A.t = 0; R3A.yw = null; R3A.i0 = R3A.pl = performance.now(); } catch (e) {} stat("convoyage-volant"); setTimeout(() => { try { if (G.mission === M) routeBills(); } catch (e) {} }, 400); }
function cvsRide() { G.ride = { kind: "voiture", snd: "nacre", cv: 1, def: Object.assign({}, RIDES.voiture, { max: CV_V, id: "nacre" }) }; }
/* hors de vue seulement */
function cvsCache(x, z, d) { const cp = camera.position, dx = x - cp.x, dz = z - cp.z, e = Math.hypot(dx, dz), v = camera.getWorldDirection(CMD.v3); return e > d || (e > 14 && (dx * v.x + dz * v.z) / e < 0.2); }
function cvsRoule(dt) { const M = CV.M, o = CV.old; if (o && o.parent && CVS.ou && cvsCache(CVS.ou.x, CVS.ou.z, 90)) { scene.remove(o); cvsIrisOff(); CVS.ou = null; } else if (CVS.iris) CVS.iris.mx.update(dt);
  if (carMesh === CV.mesh) { if (!G.ride.cv) { cvsRide(); G.helpTimer = 0; $("help").classList.remove("on"); lastMissionKey = ""; } CVS.pied = 0; return true; }
  /* descendu en route : elle l'attend */
  const c = G.onFoot ? G.me : G.car, p = CV.mesh.position; if (!CVS.pied) { CVS.pied = 1; lastMissionKey = ""; CV.b0 = G.bumps || 0; } CV.b0 = G.bumps || 0; if (Math.hypot(c.x - p.x, c.z - p.z) > 130 || isWater(p.x, p.z)) { cvsRend("perdue"); } return false; }
/* elle est perdue de vue : Iris la reprend, la livraison continue avec sa voiture */
function cvsRend(r) { const i = rentals.findIndex(q => q.mesh === CV.mesh); if (i >= 0) rentals.splice(i, 1); const M = CV.M; if (M) M.cv = 0; lastMissionKey = ""; cvsIrisOff(); cvBack(r); help("<b>Iris a repris la Constancy City.</b> Ta voiture est garée tout près. Finis la livraison avec elle.", 7); }
/* 3 · livrée : on rend les clés */
function cvsArrive(dt) { if (G.j1Arm) G.j1Arm = performance.now(); const c = G.car; if (G.onFoot || carMesh !== CV.mesh) { cvsIrisOff(); cvBack("arrivee"); return; } if (c.air > 0) return; const st = cvsFrein(dt); if (st && CV.t > 1.5 && !G.joyBusy) cvsFinale(); }
function cvsFinale() { const M = CV.M, c = G.car, N = { x: c.x, z: c.z }, h = c.h, y = c.jy != null ? c.jy : cvsSol(c.x, c.z), nac = CV.mesh, old = CV.old; let pl = null; for (const [av, dr] of [[-1.2, 4.7], [-1.2, -4.7], [-8.5, 0.6], [8.5, 0.6], [3.5, 5], [3.5, -5]]) { const p = cvsPt(N, h, av, dr); let b = false; try { b = !!collide({ x: p[0], z: p[1] }, 1.8); } catch (e) {} if (!b && !traffic.some(a => a.mesh && a.mesh.visible && Math.hypot(a.x - p[0], a.z - p[1]) < 5.5) && !isWater(p[0], p[1]) && Math.abs(GH(p[0], p[1]) - GH(N.x, N.z)) < 0.5) { pl = [p[0], p[1], av, dr]; break; } }
  if (!old || !pl || y > cvsSol(N.x, N.z) + 0.6) { cvBack("arrivee"); return; } const O = { x: pl[0], z: pl[1] }, sd = Math.abs(pl[3]) < 2 ? 1 : Math.sign(pl[3]), md = pl[3] / 2, mv = Math.max(0, pl[2]) , ir = cvsPt(O, h, 3.2, -1.3 * sd), g = cvsPt(O, h, 4.6, -1.9 * sd);
  const P = (av, dr, h1, a2, d2, h2, fv) => { const a = cvsPt(N, h, av, dr), b = cvsPt(N, h, a2, d2); return [a[0], Math.max(y, GH(a[0], a[1])) + h1, a[1], b[0], y + h2, b[1], fv]; }; let monte = 0;
  const poser = () => { if (CV.old) { scene.add(old); old.visible = true; cvsVoir(old); old.position.set(O.x, cvsSol(O.x, O.z), O.z); old.rotation.set(0, h, 0); G.parked = { mesh: old, x: O.x, z: O.z, h }; CV.old = null; const i = rentals.findIndex(q => q.mesh === nac); if (i >= 0) rentals.splice(i, 1); } cvsIris(ir[0], ir[1], N.x, N.z, "talk"); }, monter = () => { if (monte) return; monte = 1; cvsMonte({ own: true, kind: "own" }); cvsClip("greet_big"); };
  if (!scnGo({ n: "convoi-fin", avant: () => { cvsSort(); poser(); }, plans: [
    { d: 2.6, qui: IRIS.nom, txt: M.cvN === 5 ? "Pas une rayure. Voilà tes clés." : "Elle est arrivée à bon port. Voilà tes clés.", cam: (t, k) => P(mv + 9.2 - k * 0.6, md, 1.7, mv + 0.6, md, 0.95, 48), pas: (dt, t) => { cvsTour(dt); cvsVoir(old); const I = CVS.iris; if (I) I.w.rotation.y = Math.atan2(G.me.x - I.w.position.x, G.me.z - I.w.position.z); cvsMarche(dt, t > 0.3 ? g[0] : G.me.x, t > 0.3 ? g[1] : G.me.z, 3.6); } },
    { d: 2.8, qui: IRIS.nom, txt: "Un jour, ce sera la tienne.", genre: "Mission réussie", titre: "Ramène la Constancy City", sous: "Ensuite : Ta première vraie voiture", cam: (t, k) => P(6.4, -sd * (3.6 - k * 1.4), 1.15, 0, sd * 0.9, 0.7, 46), deb: monter, pas: cvsTour, att: () => !!G.entering }],
    fin: () => { monter(); cvsAssis(); G.ride = { kind: "own" }; CV.mesh = null; CV.rest = { m: nac, x: N.x, z: N.z, t: 9 }; cvBack("arrivee"); if (G.j1Arm) G.j1Arm = performance.now(); saveNow(); stat("convoyage-cles"); } })) cvBack("arrivee"); }
'''

if MARQUE in s:
    print("déjà posé")
else:
    rep("/* ---------- PR15 · LA SÉRIE SUR LA PLAQUE", SCENES + "/* ---------- PR15 · LA SÉRIE SUR LA PLAQUE")
    # caméra
    rep("if (vpTick(dt)) { xwsOff(); vinHide(); return; } updateCamera0(dt, follow);", "if (vpTick(dt)) { xwsOff(); vinHide(); return; } if (SCN.on) { scnCam(dt); xwsOff(); vinHide(); return; } if (SCN.out > 0 && SCN.raw) camera.position.copy(SCN.raw); updateCamera0(dt, follow); if (SCN.out > 0) scnSuit(dt);")
    # la commande : la voiture attend plus loin, sur une place libre, Iris à côté
    rep("CV.px = a[0] - Math.cos(h) * 6.6; CV.pz = a[1] + Math.sin(h) * 6.6;", "CV.px = a[0] - Math.cos(h) * 6.6; CV.pz = a[1] + Math.sin(h) * 6.6; CV.h0 = h; if (CVS.on) { const q = cvsPlace(at, h, s1); if (!q) return cvNo(\"place\"); CV.px = q[0]; CV.pz = q[1]; }")
    rep("const s1 = clamp(10 + 1.2 * Math.abs(c.v || 0), 17, 56),", "const s1 = CVS.on ? clamp(26 + 1.4 * Math.abs(c.v || 0), 30, 60) : clamp(10 + 1.2 * Math.abs(c.v || 0), 17, 56),")
    rep('''  aplSay({ img: IRIS.img, nom: IRIS.nom, txt: "Ici Iris, du Dépôt. Pas mal. Maintenant, ramène-moi cette voiture. Sans une rayure.", s: 7 });
''', '''  if (CVS.on) cvsAppel(M); else aplSay({ img: IRIS.img, nom: IRIS.nom, txt: "Ici Iris, du Dépôt. Pas mal. Maintenant, ramène-moi cette voiture. Sans une rayure.", s: 7 });
''')
    rep("if (G.mission === M) routeBills(); } catch (e) {} }, 400); return true; }\nfunction cvTake", "if (G.mission === M && M.type === \"livraison\") routeBills(); } catch (e) {} }, 400); return true; }\nfunction cvTake")
    # déroulé
    rep('stat("convoyage-arrivee-" + (5 - M.cvN));\n        aplSay(', 'stat("convoyage-arrivee-" + (5 - M.cvN));\n        if (!CVS.on) aplSay(')
    rep('else if (!CV.busy) { aplHide(); cvBack(', 'else if (!CV.busy) { aplHide(); if (CVS.on) { cvsIrisOff(); if (CV.on === 1 && CV.old == null) { cvBack("abandon"); return; } } cvBack(')
    rep('  scene.add(old); old.visible = true;\n', '  scene.add(old); old.visible = true; cvsVoir(old);\n')
    rep('  if (CV.on === 1) { if (G.onFoot) {', '  if (CVS.on) { if (CV.on === 1) { cvsVa(dt); return; } if (CV.on === 3) { cvsArrive(dt); return; } if (!cvsRoule(dt)) return; }\n  if (CV.on === 1) { if (G.onFoot) {')
    rep("r.t -= dt; if (r.t <= 0 || Math.hypot(c.x - r.x, c.z - r.z) > 70) {", "r.t -= dt; if (CVS.on ? r.t < 0 && cvsCache(r.x, r.z, 70) : r.t <= 0 || Math.hypot(c.x - r.x, c.z - r.z) > 70) { if (CVS.on) cvsIrisOff();")
    rep('if (CV.on >= 2) cvBack(CV.on === 3 ? "arrivee" : "sortie");', 'if (CV.on >= 2 && !CVS.on) cvBack(CV.on === 3 ? "arrivee" : "sortie");')
    # monter dans la Constancy City : pas la bulle des voitures de location
    rep('    help(n.traffic ? "Le conducteur te laisse le volant. Bonne route !"', '    if (!CV.on || n.r.mesh !== CV.mesh) help(n.traffic ? "Le conducteur te laisse le volant. Bonne route !"')
    rep('function nearestRide() {\n', 'function nearestRide() {\n  if (CVS.on && CV.on === 2 && CV.mesh && G.onFoot) { const r = rentals.find(q => q.mesh === CV.mesh); if (r && Math.hypot(r.x - G.me.x, r.z - G.me.z) < 6.5) return { kind: r.kind, r, d: 0 }; } /* V310.325 : descendu de la Constancy City, c\'est elle qu\'il reprend */\n')
    # on ne livre que dans la Constancy City
    rep("    if (dd < (G.onFoot ? 6.5 : 10)) { endMission(true); return; } /* V310.214b", "    if (M.cv && CVS.on && CV.on === 2 && carMesh !== CV.mesh) return; /* V310.325 : descendu en route, il la reprend d'abord */\n    if (dd < (G.onFoot ? 6.5 : 10)) { endMission(true); return; } /* V310.214b")
    # but, GPS et flèche
    rep('  if (M && M.type === "livraison") return { x: M.dx, z: M.dz, color: COL.business };', '  if (M && M.type === "convoi") return { x: CV.px, z: CV.pz, color: COL.business }; if (M && M.cv && CVS.on && CV.on === 2 && CV.mesh && carMesh !== CV.mesh) return { x: CV.mesh.position.x, z: CV.mesh.position.z, color: COL.business };\n  if (M && M.type === "livraison") return { x: M.dx, z: M.dz, color: COL.business };')
    rep('TX.a && TX.j1, M = TXg ? { type: "livraison", dx: TX.a.x, dz: TX.a.z, txg: 1 } : G.mission,', 'TX.a && TX.j1, M = TXg ? { type: "livraison", dx: TX.a.x, dz: TX.a.z, txg: 1 } : G.mission && G.mission.type === "convoi" ? { type: "livraison", dx: CV.px, dz: CV.pz, txg: 1 } : G.mission,')
    rep('(M.cv ? "v" + M.cvN : "")', '(M.cv ? "v" + M.cvN + (M.type === "convoi" ? "c" + (G.onFoot || G.ride.kind !== "own") + Math.round(cvsLoin() / 5) : CVS.on && CVS.pied ? "p" : "") : "")')
    rep("      box.innerHTML = M.type === \"voisin\"", "      box.innerHTML = M.cv && CVS.on ? cvsBut(M) : M.type === \"voisin\"")
    rep("/* ---------- PR15 · LA SÉRIE SUR LA PLAQUE", '''function cvsLoin() { const o = target(); return Math.hypot(o.x - CV.px, o.z - CV.pz); }
function cvsBut(M) { const v = M.type === "convoi", p = v ? G.onFoot || G.ride.kind !== "own" : CVS.pied; return `<div class="k">Mission principale</div><div class="t">${v ? "Rejoins Iris" : p ? "Remonte dans la Constancy City" : "Ramène la Constancy City"}</div><div class="s">${v ? (p ? "Reprends ta voiture ou marche jusqu'à elle" : `Elle t'attend au bord de la route · ${Math.max(5, Math.round(cvsLoin() / 5) * 5)} m`) : cvTxt(M)}</div>`; }
/* ---------- PR15 · LA SÉRIE SUR LA PLAQUE''')
    open(f, "w", encoding="utf-8").write(s); print("posé")

T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "patch_v310_325_convoi.json"), encoding="utf-8"))
en = json.load(open(f"{d18}/en.json", encoding="utf-8")); n = 0
for l in ["en", "de", "es", "pt", "ru"]:
    p = f"{d18}/{l}.json"; d = json.load(open(p, encoding="utf-8")); brut = open(p, encoding="utf-8").read()
    for fr, t in T.items():
        k = fr if l == "en" else en.get(fr, t["en"]); v = en.get(fr, t["en"]) if l == "en" else t[l]
        if k not in d: d[k] = v; n += 1
    if l == "en": en = d
    ind = 1 if brut.startswith("{\n \"") else 0 if brut.startswith("{\n\"") else None
    sep = (",", ":") if '":"' in brut[:400] else None
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=ind, separators=sep) + ("\n" if brut.endswith("\n") else ""))
print("textes ajoutés", n)
