# V310.316 (lot L0 bis de la file du jeu, 22.12) · base V310.315 · les deux fuites du Jour 1 (1re et 2e commande) et la mesure
#   · F3   : les plateformes envoient le nom détaillé quitte-commande2-<secondes>-<où> au tableau (avant : seulement le nom court), « -stop » si le joueur n'a pas avancé vers le client
#   · PR4a : 2e commande à 80-120 m, tout droit dans la rue de la voiture (le canal se traverse tout droit) · 3e à 110-170 m
#   · PR4b : 2e commande posée 0,8 s après la paie (1,2 s avant), flèche recalée tout de suite, faisceau au-dessus des toits, distance en grand, titre de quartier retenu, rappel après 8 s à l'arrêt
#   · PR4c : « Encore N livraisons pour ta coupé néon. » et sa barre dès la 2e commande (N calculé sur l'argent qui manque : jamais une promesse fausse)
#   · LM1a : le client est là dès la 1re commande (modèle chargé à l'entrée en jeu), fait signe de loin, saute de joie à l'arrivée et prend son colis
#   · PR4d : « la flèche violette » partout pendant les 3 premières commandes des plateformes, une bulle à la fois, plus de 2e « Livraison suivante »
#   · F1   : étapes « code-noel » et « code-noel-achat » envoyées au tableau avec la source de la visite
# Rien d'autre du Jour 1 ne change : ordre, paie, textes validés. GAME_V n'est pas touché.
# usage : python3 tools/patch_v310_316_l0bis.py index.html   (assets/i18n/*.json à côté de index.html, clés ajoutées sans en écraser aucune)
import sys, os, json
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# ---------- F3 · le nom détaillé part aussi vers le tableau (les plateformes en cadre ne comptent pas dans GoatCounter) ----------
rep('if (!VERIFY_URL || !/^(fps|budget-|pg-pause-|pg-ready-|construction-ralentie)/.test(name)) return;',
    'if (!VERIFY_URL || !/^(fps|budget-|pg-pause-|pg-ready-|construction-ralentie|quitte-commande2-|commande[23]-|c[23]-rappel-8s-1$)/.test(name)) return; /* V310.316 (F3) : le détail du départ pendant la 2e commande, la façon dont la commande a été posée et le 1er rappel de la 2e et de la 3e commande */')
rep('let ph; if (typeof CINE !== "undefined" && CINE.on) ph = "cine";',
    'let ph, st = ""; if (typeof CINE !== "undefined" && CINE.on) ph = "cine";')
rep('ph = d < 50 ? "0-50m" : d < 150 ? "50-150m" : d < 300 ? "150-300m" : "300m-plus"; } stat("quitte-commande2-" + ts + "s-" + ph + (G.onFoot ? "-pied" : ""));',
    'ph = d < 50 ? "0-50m" : d < 150 ? "50-150m" : d < 300 ? "150-300m" : "300m-plus"; if (!G.onFoot && M.d0 && d > M.d0 - 10) st = "-stop"; /* V310.316 (F3) : en voiture, moins de 10 m gagnés depuis l\'annonce */ } stat("quitte-commande2-" + ts + "s-" + ph + (G.onFoot ? "-pied" : st));')

# ---------- F1 · mesure du code NOEL ----------
rep('const SESS = { t0: Date.now(), sent: false };',
    '/* V310.316 (F1) · étapes du code NOEL au tableau, avec la source de la visite où le code a été saisi (?s=, sinon la 1re source de l\'appareil) · une fois par appareil et par étape · GoatCounter reçoit aussi « <étape>-<source> » */\n'
    'function noelHit(k) { try { let src = ""; try { src = localStorage.getItem("cst-noel-src") || ""; if (!src) { src = SRC_NOW || SRC || "direct"; localStorage.setItem("cst-noel-src", src); } } catch (e) {} src = src || "direct"; stat(k + "-" + src); if (NOSTAT || !onWeb || TESTACC() || !VERIFY_URL) return; const key = "cst-fu-" + k; if (localStorage.getItem(key)) return; localStorage.setItem(key, "1"); fetch(VERIFY_URL + "?action=ev&e=" + k + "&s=" + encodeURIComponent(src) + devQ(), { mode: "no-cors", keepalive: true, cache: "no-store" }).catch(() => {}); } catch (e) {} }\n'
    'const SESS = { t0: Date.now(), sent: false };')
rep('if (!k) return "bad"; stat("code-" + k); if (P && P.email)',
    'if (!k) return "bad"; stat("code-" + k); if (k === "noel") noelHit("code-noel"); /* V310.316 (F1) */ if (P && P.email)')
rep('shopStat("achat_reussi", (r.pack || "") + "-" + (r.eur || "") + "-web");',
    'shopStat("achat_reussi", (r.pack || "") + "-" + (r.eur || "") + "-web"); try { if (localStorage.getItem("cst-noel-src") || (P.smokes || []).includes("noel")) { stat("code-noel-achat"); noelHit("code-noel-achat"); } } catch (e) {} /* V310.316 (F1) : achat confirmé par Stripe sur un appareil où le code NOEL a été saisi */')

# ---------- le bloc du lot (avant j1Front) ----------
BLOC = r'''/* V310.316 · LOT L0 BIS (file du jeu, 22.12 · chiffres de l'Analyste et du Producteur : 23 départs pendant la 2e commande pour 21 joueurs en 1re mission) · relevé avant correction : la 1re commande est à 56 m plein sud, le canal est 68 m plus loin, et la recherche « devant la voiture » refusait l'autre rive : la 2e commande tombait au hasard, souvent derrière (demi-tour dès la 2e commande) */
const L0B = { q: [], seq: 0, ht: 0, hm: 0, hx: "", el: null, v: "", gm: null, t: 0, vis: true, beam: null, joy: null, bg: null, bm: null, all: true }; /* all : le client est remis à sa taille pour TOUTES les livraisons (23.12 : bug relevé par le Graphiste, 0,83 m et pieds à 0,90 m du sol hors des 3 premières commandes) */
/* les 3 premières commandes du Jour 1 (1re guidée, puis chaîne 1 et 2) */
function l0bM(M) { try { M = M || G.mission; return !!(M && P && (P.day || 1) === 1 && !CREATOR && M.type === "livraison" && M.r3 && !M.eclair && (M.chain || 0) <= 2); } catch (e) { return false; } }
/* la flèche violette est-elle affichée pour cette commande ? (mêmes conditions que updateR3Guide) */
function l0bArrow(M) { try { return !!(PORTAL && !CREATOR && P && M && ((!M.chain && (P.deliveries || 0) === 0) || ((P.day || 1) === 1 && M.chain && M.chain <= 2))); } catch (e) { return false; } }
/* PR4c : livraisons qu'il reste pour avoir l'argent de la coupé (même calcul que coupeLast : prix − remise du Jour 1 − argent, à 1 800 $ la livraison avec la prime) */
function coupeRest() { try { if (!coupeGoalOn()) return 0; const c = CARS.find(x => x.id === "coupe"), rest = c.price - 1500 - P.cash; return rest > 0 ? Math.ceil(rest / (j1Prime() ? 1800 : 600)) : 0; } catch (e) { return 0; } }
/* PR4a : un carrefour tout droit, dans la rue où roule la voiture, entre dMin et dMax m (le plus près de dBest) · le canal se traverse tout droit : chaque rue nord-sud a son pont */
function j1Straight(c, dMin, dMax, dBest) { const h = c.h || 0, fx = Math.sin(h), fz = Math.cos(h), ax = Math.abs(fx) > Math.abs(fz); if (Math.max(Math.abs(fx), Math.abs(fz)) < 0.82) return false; /* en biais dans la rue (plus de 35°) : pas de « tout droit » */
  const sg = ax ? Math.sign(fx) : Math.sign(fz), k = nearRoad(ax ? c.z : c.x); if (k < 1 || k > NB - 1) return false; const line = rc(k); if (Math.abs((ax ? c.z : c.x) - line) > ROAD / 2 + 1) return false; /* pas dans une rue */
  let best = null, bs = 1e9; for (let q = 1; q < NB; q++) { const pq = rc(q), d = (pq - (ax ? c.x : c.z)) * sg; if (d < dMin || d > dMax) continue; const sc = Math.abs(d - dBest); if (sc < bs) { bs = sc; best = ax ? [pq, line, d] : [line, pq, d]; } }
  if (!best) return false; G.j1F = best; return true; }
/* PR4d : UNE BULLE À LA FOIS · sur les plateformes, après la paie d'une des 3 premières commandes du Jour 1, chaque bulle reste le temps d'être lue avant la suivante (1,5 à 2,6 s selon sa longueur) · aucune n'est retirée, l'ordre est gardé, l'annonce de la commande passe en dernier et ne revient pas deux fois */
function l0bMin(t) { const n = String(t).replace(/<[^>]+>/g, "").length; return Math.max(1500, Math.min(2600, 900 + n * 45)); }
function l0bSeq() { return !!(L0B.seq && PORTAL && !CREATOR && performance.now() - L0B.seq < 16000); }
function l0bSeqStart(M) { try { if (!(PORTAL && !CREATOR) || !l0bM(M)) return; L0B.seq = performance.now(); L0B.q.length = 0; L0B.ht = 0; L0B.hm = 0; L0B.hx = ""; } catch (e) {} }
function l0bHold(text, secs) { if (!L0B.q.length && !l0bSeq()) return false; if (G.mode !== "play") return false; const now = performance.now(), h = $("help"), on = h.classList.contains("on") && G.helpTimer > 0;
  if (on && text === L0B.hx) { G.helpTimer = Math.max(G.helpTimer, secs); return true; } /* jamais deux fois la même phrase */ if (L0B.q.some(a => a[0] === text)) return true;
  if (!L0B.q.length && (!on || now - L0B.ht >= L0B.hm)) return false; const e = [text, secs, 0, null, now], i = L0B.q.findIndex(a => a[2]); if (i < 0) L0B.q.push(e); else L0B.q.splice(i, 0, e); return true; }
function l0bSay(fn, secs, M) { const now = performance.now(), h = $("help"), on = h.classList.contains("on") && G.helpTimer > 0; L0B.seq = now; if (!L0B.q.length && (!on || now - L0B.ht >= L0B.hm)) { help0(fn(), secs); return; } L0B.q.push([fn, secs, 1, M, now]); }
function l0bQTick() { const Q = L0B.q; if (!Q.length || G.mode !== "play") return; const now = performance.now(), h = $("help"), on = h.classList.contains("on") && G.helpTimer > 0; if (on && now - L0B.ht < L0B.hm) return; const e = Q.shift(); if (now - e[4] > 45000 || (e[3] && G.mission !== e[3])) return; help0(typeof e[0] === "function" ? e[0]() : e[0], e[1]); }
/* LM1a : où attend le client · sur le trottoir, au coin du carrefour d'arrivée situé AVANT la balise, du côté où on le voit le mieux : la caméra suit la voiture, un client posé dans l'axe est caché par la voiture et par la flèche jusqu'à 25 m (relevé au cloud) · au coin d'avant il est à l'écran pendant toute l'approche, de plus en plus grand, et la livraison (10 m avant la balise) tombe quand la voiture arrive à sa hauteur · toujours le coin de droite : le joueur apprend où regarder */
function l0bSpot(M) { const c0 = G.onFoot ? G.me : G.car; let ux = M.dx - c0.x, uz = M.dz - c0.z; try { const rt = gpsRoute(), pp = rt && rt.pts; if (pp) for (let q = pp.length - 1; q > 0; q--) { const sx = pp[q][0] - pp[q - 1][0], sz = pp[q][1] - pp[q - 1][1]; if (Math.hypot(sx, sz) > 3) { ux = sx; uz = sz; break; } } } catch (e) {}
  const ul = Math.hypot(ux, uz); if (ul < 3) return null; let fx = ux / ul, fz = uz / ul; const free = (x, z) => { let bl = false; try { bl = !!collide({ x, z }, 0.45); } catch (e) {} return !bl; };
  if (Math.abs(rc(nearRoad(M.dx)) - M.dx) < 0.6 && Math.abs(rc(nearRoad(M.dz)) - M.dz) < 0.6 && Math.abs(M.dx) < HALF - 40 && Math.abs(M.dz) < HALF - 40) { /* l'arrivée est un carrefour : les rues sont droites, l'axe d'arrivée est celui de la rue */
    if (Math.abs(fx) > Math.abs(fz)) { fx = Math.sign(fx); fz = 0; } else { fz = Math.sign(fz); fx = 0; }
    const s0 = 1; /* toujours à droite (le côté du trottoir où l'on s'arrête), à gauche seulement si le coin de droite est encombré */
    for (const [sd, L, fw] of [[s0, 9.2, -1], [s0, 10, -1], [-s0, 9.2, -1], [-s0, 10, -1], [s0, 9.2, 1], [s0, 10, 1], [-s0, 9.2, 1], [-s0, 10, 1]]) { const x = M.dx + fx * L * fw - fz * L * sd, z = M.dz + fz * L * fw + fx * L * sd; if (z > RZ0 - 6 && z < RZ1 + 6) continue; /* pas sur les quais du canal : les parapets du pont le cachent (relevé au cloud) · on prend alors le coin d'après */ if (free(x, z)) return [x, z]; } }
  const x = M.dx + fx * 3 - fz * 6.5, z = M.dz + fz * 3 + fx * 6.5; return free(x, z) ? [x, z] : null; }
function l0bCS(M) { if (M.cs === undefined) { try { M.cs = l0bSpot(M) || null; } catch (e) { M.cs = null; } } return M.cs; } /* choisi une fois par commande : le client et le faisceau sont au même endroit */
function l0bGY(x, z) { let y = Math.max(0, GH(x, z)); try { if (y < 0.25 && Math.abs(x) < HALF && Math.abs(z) < HALF) { const u = x + HALF, a = u - Math.floor(u / STEP) * STEP - ROAD; if (a >= 0 && ((z >= RZ0 - WALK && z <= RZ0) || (z >= RZ1 && z <= RZ1 + WALK))) y = 0.25; } } catch (e) {} return y; } /* les quais du canal sont des trottoirs (0,25 m) */
/* LM1a : le vrai client · relevé au cloud sur le jeu en ligne : (1) au chargement, le jeu lit la boîte de la pose de repos (2 unités de haut, centre au milieu) alors que le personnage animé fait 0,98 unité, pieds à 0 : affiché tel quel il mesure 0,86 m et flotte à 0,88 m du sol · (2) l'animation « greet » le fait avancer (3,6 unités en 3,5 s) puis le ramène d'un coup à chaque boucle · pour les 3 premières commandes du Jour 1, le client est remis à 1,75 m, pieds au sol (d'après ses os), il reste à sa place, et de loin il lève le bras sans arrêt (la partie « bras levé » de la même animation, en aller-retour) · depuis le 23.12 les autres livraisons reçoivent la même taille et restent sur place (L0B.all), sans le grossissement ni le signe de loin réservés à ces 3 commandes */
function l0bFit(w, o, ac, mx) { let hb = null; o.traverse(q => { if (!hb && q.isBone && /Hips/i.test(q.name)) hb = q; }); if (!hb) return; try { ac.time = 0.1; mx.update(0); } catch (e) {} hb.position.x = 0; hb.position.z = 0; w.updateMatrixWorld(true); const v = new THREE.Vector3(); let a = 1e9, b = -1e9, top = null; o.traverse(q => { if (!q.isBone) return; q.getWorldPosition(v); if (v.y < a) a = v.y; if (v.y > b) b = v.y; if (/HeadTop/i.test(q.name)) top = v.y; });
  const hh = (top != null ? top : b) - a; if (!(hh > 0.3 && hh < 1.45)) return; /* déjà à sa taille, ou os illisibles : on ne touche à rien */
  const f = 1.72 / hh, l0 = o.position.y; o.scale.multiplyScalar(f); o.position.y = 0.03 - (a - w.position.y - l0) * f; w.userData.fit = 1; w.userData.hb = hb; w.userData.ac = ac; }
function l0bAnim(w, mx, dt, wave) { const ac = w.userData.ac, hb = w.userData.hb; if (wave && ac) { const ph = (performance.now() / 1000 * wave) % 2; ac.time = 1.25 + (ph < 1 ? ph : 2 - ph) * 0.8; mx.update(0); } else mx.update(dt); if (hb) { hb.position.x = 0; hb.position.z = 0; } }
/* LM1a : à l'arrivée, le client reste 3 s : il saute de joie, le colis part de la voiture et arrive dans ses mains (une boîte, aucun nouveau modèle) */
function l0bPaid(M) { if (!l0bM(M)) return; const w = CLW.obj; if (!w || !w.visible) return; l0bJoyEnd(); const o = target(); let run = null; try { const sp = G.onFoot ? 0 : Math.abs(G.car.v || 0); if (sp < 9 && w.userData.fit) { let tx, tz; if (G.onFoot) { const ex = w.position.x - o.x, ez = w.position.z - o.z, el = Math.hypot(ex, ez) || 1; tx = o.x + ex / el * 2.4; tz = o.z + ez / el * 2.4; } else { const h = G.car.h || 0, fx = Math.sin(h), fz = Math.cos(h), sd = ((w.position.x - o.x) * -fz + (w.position.z - o.z) * fx) >= 0 ? 1 : -1; tx = o.x + fx * (5 + sp * 0.5) - fz * 3 * sd; tz = o.z + fz * (5 + sp * 0.5) + fx * 3 * sd; } if (Math.hypot(tx - w.position.x, tz - w.position.z) > 1.5 && !collide({ x: tx, z: tz }, 0.45)) run = [w.position.x, w.position.z, tx, tz]; } } catch (e) {} L0B.joy = { w, mix: CLW.mix, t: 0, run, k: w.scale.x || 1, y0: w.userData.y0 != null ? w.userData.y0 : w.position.y, box: null, fx: o.x, fz: o.z, fy: ((!G.onFoot && carMesh ? carMesh.position.y : (meMesh ? meMesh.position.y : 0)) || 0) + 1.1 }; CLW.obj = null; CLW.mix = null; CLW.key = ""; try { stat("client-joie"); } catch (e) {} }
function l0bJoyEnd() { const J = L0B.joy; if (!J) return; try { scene.remove(J.w); if (J.box) scene.remove(J.box); } catch (e) {} L0B.joy = null; }
function l0bJoyTick(dt) { const J = L0B.joy; if (!J) return; J.t += dt; const w = J.w, t = J.t; if (t > 3 || !G.started) { l0bJoyEnd(); return; }
  const o = target(), want = Math.atan2(o.x - w.position.x, o.z - w.position.z); let dh = want - w.rotation.y; while (dh > Math.PI) dh -= 2 * Math.PI; while (dh < -Math.PI) dh += 2 * Math.PI; w.rotation.y += dh * Math.min(1, dt * 6);
  if (J.run) { const k = Math.min(1, t / 0.6), e = k * (2 - k); w.position.x = J.run[0] + (J.run[2] - J.run[0]) * e; w.position.z = J.run[1] + (J.run[3] - J.run[1]) * e; J.y0 = l0bGY(w.position.x, w.position.z); } /* voiture au pas ou joueur à pied : il accourt (0,6 s) devant la voiture, de son côté */ w.position.y = J.y0 + (t < 1.65 ? Math.abs(Math.sin(t / 0.55 * Math.PI)) * 0.5 : 0); /* 3 sauts de joie */ if (J.mix) { if (w.userData.fit) l0bAnim(w, J.mix, dt, 2.6); else J.mix.update(dt * 1.7); }
  const t0 = J.run ? 0.5 : 0.1; if (t > t0) { if (!J.box) { L0B.bg = L0B.bg || new THREE.BoxGeometry(0.36, 0.28, 0.3); L0B.bm = L0B.bm || new THREE.MeshLambertMaterial({ color: 0xc8a06a }); J.box = new THREE.Mesh(L0B.bg, L0B.bm); scene.add(J.box); }
    const k = Math.min(1, (t - t0) / 0.45), e = k * k * (3 - 2 * k), hx = w.position.x + Math.sin(w.rotation.y) * 0.36 * J.k, hz = w.position.z + Math.cos(w.rotation.y) * 0.36 * J.k, hy = w.position.y + 1.05 * J.k;
    J.box.position.set(J.fx + (hx - J.fx) * e, J.fy + (hy - J.fy) * e + Math.sin(e * Math.PI) * 0.9, J.fz + (hz - J.fz) * e); J.box.rotation.y = w.rotation.y + (1 - e) * 4; }
  if (t > 2.6) { const sc = Math.max(0.01, 1 - (t - 2.6) / 0.4); w.scale.setScalar(sc * J.k); if (J.box) J.box.scale.setScalar(sc); } }
/* PR4b : le faisceau au-dessus des toits (260 m, visible de jour comme de nuit, hors brouillard) · un seul dessin, seulement pendant les 3 premières commandes du Jour 1 */
function l0bBeam(M, dd) { let b = L0B.beam; if (!M || !destBeacon || !destBeacon.visible || dd < 16) { if (b && b.visible) b.visible = false; return; }
  if (!b) { const c = document.createElement("canvas"); c.width = 4; c.height = 64; const g = c.getContext("2d"), gr = g.createLinearGradient(0, 64, 0, 0); gr.addColorStop(0, "rgba(255,255,255,.1)"); gr.addColorStop(0.06, "rgba(255,255,255,1)"); gr.addColorStop(0.45, "rgba(255,255,255,.85)"); /* le pied du faisceau (15 m) est presque transparent : il ne voile pas le client */ gr.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(0, 0, 4, 64);
    const geo = new THREE.CylinderGeometry(2.2, 2.2, 260, 10, 1, true); geo.translate(0, 130, 0); b = L0B.beam = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: 0xb56bff, map: new THREE.CanvasTexture(c), transparent: true, opacity: 0.6, depthWrite: false, side: THREE.DoubleSide, fog: false })); b.renderOrder = 2; scene.add(b); }
  const cs = l0bCS(M); b.visible = true; b.position.set(cs ? cs[0] : M.dx, 0, cs ? cs[1] : M.dz); /* le faisceau tombe sur le client : au coin du carrefour il se voit à côté de la flèche (posé sur la balise, la flèche le cachait) */ b.material.opacity = (0.52 + 0.12 * Math.sin(performance.now() / 300)) * Math.min(1, (dd - 16) / 30); }
/* PR4b + PR4c : la distance en grand sous la carte de mission (2e et 3e commandes), et dessous la barre des livraisons qu'il reste pour la coupé · la page n'est touchée que quand le nombre change */
function l0bHud(M, dd, dt) { let el = L0B.el; if (!M) { if (L0B.v !== "") { L0B.v = ""; L0B.gm = null; if (el) el.style.display = "none"; } return; }
  if (!el) { el = L0B.el = document.createElement("div"); el.id = "l0bDist"; el.style.cssText = "position:fixed;left:50%;top:84px;transform:translateX(-50%);z-index:29;pointer-events:none;text-align:center;white-space:nowrap;display:none"; el.innerHTML = '<div class="d"></div><div class="g"></div>'; document.body.appendChild(el);
    const st = document.createElement("style"); st.textContent = "#l0bDist .d{font:800 clamp(30px,6.4vw,44px)/1 Inter,system-ui,sans-serif;letter-spacing:-.02em;color:#fff;text-shadow:0 2px 0 rgba(20,6,42,.9),0 0 18px rgba(199,125,255,.95),0 0 3px #14062a}#l0bDist .g{display:inline-block;margin-top:6px;padding:3px 11px 4px;border-radius:999px;background:rgba(12,10,18,.62);border:1px solid rgba(255,255,255,.14);font:600 12px/1.3 Inter,system-ui,sans-serif;color:#f2f0ec;white-space:normal;max-width:86vw}#l0bDist .g:empty{display:none}#l0bDist .g i{display:inline-block;width:14px;height:5px;border-radius:3px;margin:0 2px 1px 0;background:rgba(255,255,255,.3);vertical-align:middle}#l0bDist .g i.on{background:var(--gold);box-shadow:0 0 6px var(--gold)}#l0bDist .g span{margin-left:6px}body.inmenu #l0bDist,body.ufoon #l0bDist,body:has(#guide) #l0bDist{visibility:hidden!important}"; document.head.appendChild(st); }
  const v = Math.max(10, Math.round(dd / 10) * 10) + (LANG2 === "ru" ? " м" : " m"), d = el.firstChild;
  if (v !== L0B.v) { const first = L0B.v === ""; L0B.v = v; d.textContent = v; if (first) { el.style.display = ""; L0B.t = 0; } else try { d.animate([{ transform: "scale(1.2)" }, { transform: "scale(1)" }], { duration: 200, easing: "ease-out" }); } catch (e) {} }
  if (L0B.gm !== M) { L0B.gm = M; const n = coupeRest(), done = Math.max(0, P.deliveries || 0); let hh = ""; if (n >= 1 && n <= 6) { for (let i = 0; i < done + n && i < 9; i++) hh += i < done ? '<i class="on"></i>' : "<i></i>"; if (n >= 2) { hh += "<span>Encore " + n + " livraisons pour ta coupé néon.</span>"; try { stat("coupe-encore-" + n); } catch (e) {} } } el.lastChild.innerHTML = hh; }
  L0B.t -= dt; if (L0B.t <= 0) { L0B.t = 0.3; try { const r = $("mission").getBoundingClientRect(), top = Math.round((r.height > 4 ? r.bottom : 64) + 8); let cx = innerWidth / 2, gb = 0; try { const g = $("mainGoal"), gr = g && g.getBoundingClientRect(); if (gr && gr.width > 4 && gr.bottom > top && gr.top < top + 96 && gr.left < innerWidth / 2 + 150 && getComputedStyle(g).visibility !== "hidden") { cx = Math.max(60, (gr.left - 8) / 2); gb = Math.round(gr.bottom + 6); } } catch (e) {} /* téléphone : la carte du but (en haut à droite) mord sur le milieu · la distance se range à sa gauche, la barre passe dessous, sur une ligne */ const key = top + "," + Math.round(cx) + "," + gb; if (el.__t !== key) { el.__t = key; el.style.top = top + "px"; el.style.left = Math.round(cx) + "px"; el.lastChild.style.cssText = gb ? "position:absolute;left:50%;top:" + (gb - top) + "px;margin-top:0;width:max-content;max-width:" + Math.round(innerWidth * 0.94) + "px;transform:translateX(calc(-50% + " + Math.round(innerWidth / 2 - cx) + "px))" : ""; } const vis = !document.querySelector("#notes .note-bar.on"); if (vis !== L0B.vis) { L0B.vis = vis; el.style.visibility = vis ? "" : "hidden"; } } catch (e) {} } }
function l0bTick(dt) { l0bQTick(); l0bJoyTick(dt); const M = G.mission, on = l0bM(M) && G.mode === "play" && !CINE.on; let dd = 0; if (on) { const o = target(); dd = Math.hypot(o.x - M.dx, o.z - M.dz); } l0bBeam(on ? M : null, dd); l0bHud(on && M.chain >= 1 && !G.inside && !G.map3d ? M : null, dd, dt); }
'''
rep('function j1Front(c, dMin, dMax, lat) {', BLOC + 'function j1Front(c, dMin, dMax, lat) {')

# ---------- PR4a + PR4b · j1Tick : 0,8 s après la paie, 80-120 m tout droit, puis 110-170 m ----------
rep('performance.now() - G.j1Arm < 1200) return; /* V310.188 : 1,2 s (3,5 s avant) */',
    'performance.now() - G.j1Arm < ((P && (P.day || 1) === 1 && !(G.j1N > 0)) ? 800 : 1200)) return; /* V310.188 : 1,2 s (3,5 s avant) · V310.316 (PR4b) : 0,8 s pour la 2e commande du Jour 1, flèche et tracé dans la seconde qui suit la paie */')
rep('const nn = (G.j1N || 0) + 1, D0 = (P.day || 1) === 1 ? (nn === 1 ? 110 : nn === 2 ? 150 : 220) : 220, D1 = (P.day || 1) === 1 ? (nn === 1 ? 170 : nn === 2 ? 230 : 340) : 340; /* V310.228b (expert) : la 3e livraison avant 2 min 30 */ if (!G.onFoot && (j1Front(G.car, D0, D1) || j1Front(G.car, D0 * 0.8, D1 * 1.25))) { x = G.j1F[0]; z = G.j1F[1]; d = G.j1F[2]; }',
    'const nn = (G.j1N || 0) + 1, J1 = (P.day || 1) === 1, D0 = J1 ? (nn === 1 ? 80 : nn === 2 ? 110 : 220) : 220, D1 = J1 ? (nn === 1 ? 120 : nn === 2 ? 170 : 340) : 340; let how = G.onFoot ? "pied" : "hasard"; /* V310.228b (expert) : la 3e livraison avant 2 min 30 · V310.316 (PR4a) : 2e commande à 80-120 m tout droit (110-170 m avant), 3e à 110-170 m (150-230 m avant) */ '
    'if (!G.onFoot && J1 && nn === 1 && ((j1Straight(G.car, D0, D1, 100) && (how = "droit")) || (j1Straight(G.car, 60, 150, 100) && (how = "droit-large")))) { x = G.j1F[0]; z = G.j1F[1]; d = G.j1F[2]; } /* V310.316 (PR4a) : tout droit d\'abord, sans virage (à défaut d\'un carrefour à 80-120 m, le plus près de 100 m entre 60 et 150 m) */ '
    'else if (!G.onFoot && ((j1Front(G.car, D0, D1) && (how = "cone")) || (j1Front(G.car, D0 * 0.8, D1 * 1.25) && (how = "cone-large")) || (J1 && nn === 2 && j1Straight(G.car, D0 * 0.8, D1 * 1.25, 140) && (how = "droit")))) { x = G.j1F[0]; z = G.j1F[1]; d = G.j1F[2]; }')
rep('G.j1N = (G.j1N || 0) + 1; G.mission = { type: "livraison", r3: true, chain: G.j1N, dx: x, dz: z, time: 0 }; destBeacon.position.set(x, 0, z); destBeacon.visible = true; try { sfx.ping(); } catch (e) {}\n'
    '  help(`<b>Livraison suivante · ${Math.max(10, Math.round(Math.hypot(x - c.x, z - c.z) / 10) * 10)} m · ${j1Prime() ? "+" + fmtSp(1800) + " $ · ×3" : "+600 $"}.</b>${coupeLast() ? "<br><b style=\\"color:var(--gold)\\">Plus qu\'une livraison pour ta coupé néon !</b>" : ""}`, 6); if (coupeLast()) stat("coupe-plus-une"); stat("mission-enchainee-" + G.j1N); setTimeout(routeBills, 400); { const M2 = G.mission,',
    'G.j1N = (G.j1N || 0) + 1; G.mission = { type: "livraison", r3: true, chain: G.j1N, dx: x, dz: z, time: 0, d0: Math.hypot(x - c.x, z - c.z) }; destBeacon.position.set(x, 0, z); destBeacon.visible = true; try { sfx.ping(); } catch (e) {}\n'
    '  const l0 = J1 && nn <= 2 && !CREATOR, l0q = l0 && !!PORTAL; if (l0) { try { R3A.t = 0; R3A.yw = null; R3A.i0 = R3A.pl = performance.now(); stat("commande" + (nn + 1) + "-" + how); } catch (e) {} } /* V310.316 (PR4b) : la flèche pointe la nouvelle commande tout de suite et bat 2,4 s · F3 : comment la commande a été posée */\n'
    '  const an = () => { const o = G.onFoot ? G.me : G.car; return `<b>Livraison suivante · ${Math.max(10, Math.round(Math.hypot(x - o.x, z - o.z) / 10) * 10)} m · ${j1Prime() ? "+" + fmtSp(1800) + " $ · ×3" : "+600 $"}.</b>${coupeLast() ? "<br><b style=\\"color:var(--gold)\\">Plus qu\'une livraison pour ta coupé néon !</b>" : ""}`; }; /* même annonce qu\'avant, la distance est celle du moment où la bulle s\'affiche */\n'
    '  if (l0q) l0bSay(an, 6, G.mission); else help(an(), 6); if (coupeLast()) stat("coupe-plus-une"); stat("mission-enchainee-" + G.j1N); setTimeout(routeBills, 400); if (!l0q) { const M2 = G.mission,')
rep('h.innerHTML = h0; h.classList.add("on"); G.helpTimer = 4.5; } } catch (e) {} }, 2400); } /* V310.261c */ }',
    'h.innerHTML = h0; h.classList.add("on"); G.helpTimer = 4.5; } } catch (e) {} }, 2400); } /* V310.261c · V310.316 (PR4d) : pour les 2e et 3e commandes du Jour 1 sur les plateformes, la file « une bulle à la fois » garantit le temps de lecture : l\'annonce ne revient plus une 2e fois */ }')

# ---------- PR4b · flèche qui bat, rappel après 8 s à l'arrêt (2e et 3e commandes) ----------
rep('g.scale.setScalar(1.05); /* au-dessus de la voiture, un peu devant */',
    'g.scale.setScalar(R3A.pl && performance.now() - R3A.pl < 2400 ? 1.05 + 0.4 * Math.abs(Math.sin((performance.now() - R3A.pl) / 300)) : 1.05); /* au-dessus de la voiture, un peu devant · V310.316 (PR4b) : elle bat 2,4 s à chaque nouvelle commande et à chaque rappel */')
rep(': "Reste appuyé sur ↑ ou W pour rouler. Suis la flèche violette.", 6); /* V310.142 : à pied, le rappel dit de monter (BUSINESS 16h50) */ /* V310.139 : plus de son (Thomas : « ce bruit de rebond toutes les 10 secondes, insupportable ») */ } }',
    ': "Reste appuyé sur ↑ ou W pour rouler. Suis la flèche violette.", 6); /* V310.142 : à pied, le rappel dit de monter (BUSINESS 16h50) */ /* V310.139 : plus de son (Thomas : « ce bruit de rebond toutes les 10 secondes, insupportable ») */ }\n'
    '  if (!R1 && !M.txg && M.chain && M.chain <= 2 && R3A.idle > 8 && (M.l0r || 0) < 3 && !L0B.q.length) { M.l0r = (M.l0r || 0) + 1; R3A.i0 = nw; R3A.pl = nw; try { stat("c" + (M.chain + 1) + "-rappel-8s-" + M.l0r) /* c2-… pendant la 2e commande, c3-… pendant la 3e : les deux ne se mélangent pas */; } catch (e) {} help(G.onFoot ? (TOUCH_DEV() ? "Touche « Monter » pour prendre ta voiture." : "Appuie sur F pour monter dans ta voiture.") : TOUCH_DEV() ? "Glisse le pouce vers le haut pour rouler. Suis la flèche violette." : "Reste appuyé sur ↑ ou W pour rouler. Suis la flèche violette.", 6); } /* V310.316 (PR4b) : 2e et 3e commandes, après 8 s à l\'arrêt, la flèche bat et le rappel de la 1re livraison revient (3 fois au plus par commande, mêmes phrases, pas de son) */ }')

# ---------- PR4b · rien par-dessus : pas de titre de quartier pendant les 2e et 3e commandes ----------
rep('const ztBusy = !!document.getElementById("lookCard") ||',
    'const ztBusy = (l0bM() && G.mission.chain >= 1) /* V310.316 (PR4b) */ || !!document.getElementById("lookCard") ||')
rep('const DP_COVER = "#lookCard, .chestc, #plKeys", DP_HUD = "#help, #sub, #joyHint, #minimap, .bl .menu-btn, #actions .act, #zoneT, #mission, .tr > *, .tl .menu-btn, #coupeBtn";',
    'const DP_COVER = "#lookCard, .chestc, #plKeys", DP_HUD = "#help, #sub, #joyHint, #minimap, .bl .menu-btn, #actions .act, #zoneT, #mission, .tr > *, .tl .menu-btn, #coupeBtn, #l0bDist";')

# ---------- PR4d · un seul mot : « la flèche violette » quand la flèche est à l'écran ----------
rep('M.r3 ? "Un client t\'attend · Suis le point violet" : "Livre le colis au point violet"',
    'M.r3 ? (l0bArrow(M) ? "Un client t\'attend · Suis la flèche violette" /* V310.316 (PR4d) */ : "Un client t\'attend · Suis le point violet") : "Livre le colis au point violet"')
rep('function help(text, secs = 5) { const h = $("help"); h.innerHTML = text; h.classList.add("on"); G.helpTimer = secs; }',
    'function help(text, secs = 5) { try { if (l0bHold(text, secs)) return; } catch (e) {} help0(text, secs); } /* V310.316 (PR4d) : une bulle à la fois après la paie des 3 premières commandes du Jour 1 (plateformes) · partout ailleurs, comme avant */\n'
    'function help0(text, secs) { const h = $("help"); h.innerHTML = text; h.classList.add("on"); G.helpTimer = secs; try { L0B.ht = performance.now(); L0B.hx = text; L0B.hm = L0B.seq ? l0bMin(text) : 0; } catch (e) {} }')

# ---------- la paie : le client fête, puis la suite des bulles démarre ----------
rep('if (M.type === "livraison" && M.r3 && ok) { destBeacon.visible = false; G.lvlB = null; const pr3 = j1Prime(); addCash(600);',
    'if (M.type === "livraison" && M.r3 && ok) { try { l0bPaid(M); } catch (e) {} /* V310.316 (LM1a) */ destBeacon.visible = false; G.lvlB = null; const pr3 = j1Prime(); addCash(600);')
rep('addXP(120); sfx.win();\n    if (M.eclair) { const ok2',
    'addXP(120); sfx.win(); l0bSeqStart(M); /* V310.316 (PR4d) */\n    if (M.eclair) { const ok2')

# ---------- LM1a · le client est là dès la 1re commande, fait signe de loin ----------
rep('performance.now() - CLW.t > 12000 && !CINE.on',
    'performance.now() - CLW.t > (l0bM() && !G.mission.chain ? (CLW.early = 1, 700) : 12000) /* V310.316 (LM1a) : Jour 1, 1re commande en cours : le 1er modèle part 0,7 s après l\'entrée en jeu (12 s avant : un joueur rapide livrait une balise sans personne) */ && !CINE.on')
rep('} catch (e) {} setTimeout(next, 1500); }, undefined,',
    '} catch (e) {} setTimeout(next, CLW.early && i === 1 ? Math.max(1500, 12500 - (performance.now() - CLW.t)) : 1500); /* V310.316 (LM1a) : les 3 autres modèles gardent leur heure (après 12 s) */ }, undefined,')
rep('w.position.set(px, Math.max(0, GH(px, pz)), pz); w.userData.clw = 1;',
    'const l0c = l0bM(M); if (l0c) { try { const sp = l0bCS(M); if (sp) { px = sp[0]; pz = sp[1]; } } catch (e) {} } /* V310.316 (LM1a) : pour les 3 premières commandes du Jour 1, le client attend au coin du trottoir, là où on le voit */ '
    'w.position.set(px, l0c ? l0bGY(px, pz) : Math.max(0, GH(px, pz)), pz); w.userData.clw = 1; w.userData.y0 = w.position.y;')
rep('mx.update(Math.random() * 1.5); CLW.obj = w; CLW.mix = mx; }',
    'mx.update(Math.random() * 1.5); CLW.obj = w; CLW.mix = mx; if (l0c || L0B.all) { try { l0bFit(w, o, ac, mx); } catch (e) {} } /* V310.316 (LM1a) : vraie taille, pieds au sol, sur place */ }')
rep('if (d < 80 && CLW.mix) { CLW.mix.update(dt);',
    'const far = l0bM(M); if (far && w.userData.fit) w.scale.setScalar(1 + 0.5 * Math.max(0, Math.min(1, (d - 22) / 30))); /* V310.316 (LM1a) : de loin il est grossi (×1,5 à 52 m, taille réelle à 22 m) : à l\'écran il grandit toujours quand on approche */ if (far && w.userData.y0 != null && !M.walk) w.position.y = w.userData.y0 + Math.abs(Math.sin(performance.now() / 240)) * 0.42 * Math.max(0, Math.min(1, (d - 12) / 13)); /* V310.316 (LM1a) : de loin, il sautille en faisant signe */ if (d < (far ? 150 : 80) && CLW.mix) { if (w.userData.fit) l0bAnim(w, CLW.mix, dt, far ? (d > 22 ? 1.4 : 1) : 0); else CLW.mix.update(dt);')
rep('beaconFx(destBeacon, dt); clwTick(dt); /* V310.208b */',
    'beaconFx(destBeacon, dt); clwTick(dt); /* V310.208b */ try { l0bTick(dt); } catch (e) { if (!L0B.err) { L0B.err = 1; console.warn("l0b", e); } } /* V310.316 */')

open(p, "w", encoding="utf-8").write(s)

# ---------- i18n : fr → en (en.json), en → de/es/pt/ru · format gardé, aucune clé écrasée ----------
d = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
ADD = {
  "en": {"Un client t'attend · Suis la flèche violette": "A customer is waiting · Follow the purple arrow",
         "Encore # livraisons pour ta coupé néon.": "# more deliveries for your Neon coupe."},
  "de": {"A customer is waiting · Follow the purple arrow": "Ein Kunde wartet · Folge dem lila Pfeil",
         "# more deliveries for your Neon coupe.": "Noch # Lieferungen bis zu deinem Neon-Coupé."},
  "es": {"A customer is waiting · Follow the purple arrow": "Un cliente te espera · Sigue la flecha morada",
         "# more deliveries for your Neon coupe.": "# entregas más para tu cupé neón."},
  "pt": {"A customer is waiting · Follow the purple arrow": "Um cliente te espera · Siga a seta roxa",
         "# more deliveries for your Neon coupe.": "Mais # entregas para o seu cupê neon."},
  "ru": {"A customer is waiting · Follow the purple arrow": "Клиент ждёт · Следуй за фиолетовой стрелкой",
         "# more deliveries for your Neon coupe.": "Осталось доставок до неонового купе: #."},
}
for lg, kv in ADD.items():
    f = os.path.join(d, lg + ".json"); t = open(f, encoding="utf-8").read(); cur = json.loads(t); multi = "\n" in t.strip()
    new = [(k, v) for k, v in kv.items() if k not in cur]
    if not new: continue
    body = t.rstrip(); assert body.endswith("}")
    if multi:
        add = "".join(",\n " + json.dumps(k, ensure_ascii=False) + ": " + json.dumps(v, ensure_ascii=False) for k, v in new)
        out = body[:-1].rstrip() + add + "\n}" + t[len(body):]
    else:
        add = "".join("," + json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v, ensure_ascii=False) for k, v in new)
        out = body[:-1] + add + "}" + t[len(body):]
    chk = json.loads(out); assert all(chk[k] == cur[k] for k in cur) and len(chk) == len(cur) + len(new)
    open(f, "w", encoding="utf-8").write(out)
print("ok")
