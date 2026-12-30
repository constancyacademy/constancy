#!/usr/bin/env python3
"""• Développeur · Multijoueur, 30.12.2026 · TEMPETE1, étape A de la fiche 23 (tornade ajustée par le • Planificateur le 30.12 à 18h41).
Thom, 30.12 : « il faut qu'on crée des éléments différenciants ». Son oui du 23.12 à 10h04 à « la ville menace dès la 1re minute » (PR19).
· La tornade au loin (HOR, dessin inchangé) est déjà formée au bout de l'avenue quand le joueur prend la main. Plus de seuil d'images par seconde, plus d'attente.
· Elle reste là, plus proche à chaque livraison : 540 m, 460 m, 400 m, et un peu plus grande (1,1, 1,2, 1,35). Jamais à moins de 400 m, aucun dégât, aucun texte, aucun son.
  Pas 950 m au départ : Un nouveau joueur commence de nuit, et à 950 m elle ne se voit pas (vérifié en images, 30.12). À 540 m, à côté du faisceau du client et non derrière lui, son violet ressort.
· Le premier éclair, celui du dessin d'origine, tombe juste après la prise en main et au passage de chaque livraison, près de la colonne et non loin sur le côté. Il revient toutes les 2,2 à 3,4 s pendant les 12 premières secondes, puis au rythme d'origine.
· Quand le joueur change de rue, elle glisse derrière les immeubles jusqu'au bout de la nouvelle avenue. À vue, elle dérive seulement, doucement.
· À la 3e paie, elle recule et se défait au loin en 13 s (TORNADE1), et ne revient pas d'elle-même le Jour 1.
· 1 seul dessin, le même qu'avant. Son programme est préparé sous l'écran de chargement.
Essai en deux groupes : un nouveau joueur sur deux, tiré une fois, gardé sur l'appareil. L'autre moitié et les anciens joueurs gardent la V310.325. CrazyGames : pour tous.
?tempete=0 : comme la V310.325 · ?tempete=1 : toujours (Jour 1). Après patch_v310_325_tornade.py. Usage : python3 tools/patch_v310_326_tempete.py index.html · rejouable."""
MARQUE = "const TEMP1 = "
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("HOR.tick = dt => { if (HOR.st === 3)", r"""/* V310.326 · TEMPETE1 : la tornade est là dès la prise en main, plus proche à chaque livraison, et s'en va après la 3e · ?tempete=0, ?tempete=1 */
const TEMP1 = { q: (/[?&]tempete=([01])\b/.exec(location.search) || [])[1] || "", D: [540, 460, 400], S: [1.1, 1.4, 1.75], s: 1, n: 0, st: 0, d: 540, b: 0, but: 0, axe: null, tv: 0, vc: true, vn: true, t0: 20, g: null };
/* groupe de l'essai : « oui », « non », « tous » (CrazyGames, ?tempete=1) ou "" (ancien joueur, ?tempete=0) */
function tqGroupe() { const T = TEMP1; if (T.g !== null) return T.g; if (T.q) return T.g = T.q === "1" ? "tous" : ""; if (CREATOR) return T.g = ""; if (PORTAL === "cg") return T.g = "tous"; let d = null, neuf = true;
  try { d = JSON.parse(localStorage.getItem("cst-tempete") || "null"); neuf = !localStorage.getItem(SAVE_KEY); } catch (e) {}
  if (d && (d.g === "oui" || d.g === "non")) return T.g = d.g; if (!neuf) return T.g = ""; T.g = Math.random() < 0.5 ? "oui" : "non"; try { localStorage.setItem("cst-tempete", JSON.stringify({ g: T.g })); } catch (e) {} return T.g; }
const tqOui = () => { const g = tqGroupe(); return g === "oui" || g === "tous"; };
/* sous l'écran de chargement : la matière est prête avant la 1re image */
function tqPrepare() { try { if (HOR.on && tqOui() && !HOR.m) HOR.make(); } catch (e) {} }
/* la ligne de vue vers un point haut h, à la distance L et dans la direction b, passe-t-elle au-dessus et entre les immeubles ? */
function tqVoit(b, L, h) { const c = camera.position, sx = Math.sin(b), cz = Math.cos(b); for (let t = 10; t < L - 20; t += 7) { const x = c.x + sx * t, z = c.z + cz * t; if (Math.abs(x) > HALF || Math.abs(z) > HALF) { if (t > 60) return true; continue; }
    const B = BLOCK_BOXES.get(Math.floor((x + HALF) / STEP) + "," + Math.floor((z + HALF) / STEP)); if (!B) continue; const y = c.y + (h - c.y) * t / L; for (const q of B) if (x > q[0] && x < q[2] && z > q[1] && z < q[3] && y < (q[4] || 12)) return false; } return true; }
const tqTour = a => Math.atan2(Math.sin(a), Math.cos(a));
/* au bout de l'avenue, là où la colonne se voit le mieux */
function tqVise(axe, L) { const w = 24 * TEMP1.s / L; let m = axe, ms = -1; for (const o of [0.085, -0.085, 0.07, -0.07, 0.1, -0.1, 0.045, -0.045, 0, 0.14, -0.14]) { let n = 0; for (const k of [-w, 0, w]) if (tqVoit(axe + o + k, L, 90)) n++; if (n > ms) { ms = n; m = axe + o; if (n === 3) break; } } return m; }
/* rend 1 tant que la tornade tient sa place (HOR.tick la dessine), 0 sinon */
function tqTick(dt, jeu) { const T = TEMP1; if (T.st === 2 || !P || (P.day || 1) !== 1 || !G.started || P.dream || !tqOui()) { if (T.st === 1) tqPart(); return 0; }
  const n = P.deliveries || 0, avion = !G.onFoot && G.ride && isPlane(G.ride.kind); if (!T.st) { if (n >= 3) { T.st = 2; HOR.st = 3; return 0; } if (!jeu || avion) return 1; } else if (n >= 3 || avion || (typeof CY !== "undefined" && CY.on)) { if (jeu || avion) tqPart(); return jeu || avion ? 0 : 1; }
  const o = target(), h = G.onFoot ? G.me.h || 0 : G.car.h, q = Math.round(h / (Math.PI / 2)) * Math.PI / 2, ville = Math.abs(o.x) < HALF + 30 && Math.abs(o.z) < HALF + 30, v = G.onFoot ? G.me.speed || G.me.v || 0 : G.car.v || 0;
  if (!T.st) { if (!HOR.m) HOR.make(); T.st = 1; T.d = T.D[n]; T.L = T.d; T.axe = q; T.b = T.but = tqVise(q, T.d); HOR.st = 1; HOR.k = 1; HOR.t = 20; HOR.bas = 0; HOR.dx = HOR.dz = 0; TOR1.va = 0; T.s = T.S[n]; T.n = n; HOR.ft = 0.8; T.att = true; }
  else { if (T.att) { if (document.getElementById("plLoad")) HOR.ft = 0.8; else { T.att = false; T.t0 = HOR.t; } } if (T.n !== n) { T.n = n; HOR.ft = Math.min(HOR.ft, 1.2); T.tb = 0; T.re = true; } T.s += (T.S[n] - T.s) * (1 - Math.exp(-dt * 0.45)); T.d += (T.D[n] - T.d) * (1 - Math.exp(-dt * 0.45)); const ex = HOR.x - o.x, ez = HOR.z - o.z; T.L = Math.hypot(ex, ez) || T.d; T.b = Math.atan2(ex, ez); if (!jeu) return 1;
    T.L = clamp(T.L, T.d, ville ? T.d * 1.15 : Math.max(1400, T.d * 1.15)); if (ville) T.L += (T.d - T.L) * (1 - Math.exp(-dt * 0.3));
    if (ville) { T.tv -= dt; const ax = Math.abs(v) > 2 && Math.abs(tqTour(h - q)) < 0.4 && Math.abs(tqTour(q - T.axe)) > 0.1;
      if (ax) { T.axe = q; T.but = tqVise(q, T.L); T.tb = 1.5; } else if ((T.tb = (T.tb || 0) - dt) <= 0) { T.tb = 1.5; if (T.re || !tqVoit(T.but, T.L, 90)) T.re = false, T.but = tqVise(T.axe, T.L); }
      if (T.tv <= 0) { T.tv = 0.15; const e = camera.matrixWorld.elements, cam = Math.atan2(-e[8], -e[10]), fh = Math.atan(Math.tan(camera.fov * Math.PI / 360) * camera.aspect), a = Math.abs(tqTour(T.b - cam)); T.vc = a < fh + 60 / T.L && (tqVoit(T.b, T.L, 60) || tqVoit(T.b - 30 / T.L, T.L, 120) || tqVoit(T.b + 30 / T.L, T.L, 120)); T.vn = a < fh + 0.5 && tqVoit(T.b, T.L, 330); }
      const e = tqTour(T.but - T.b), r = T.vc ? Math.min(0.05, Math.abs(e) * 0.8) : T.vn ? 0.22 : 2.5; T.b += Math.sign(e) * Math.min(Math.abs(e), r * dt); } }
  HOR.x = o.x + Math.sin(T.b) * T.L; HOR.z = o.z + Math.cos(T.b) * T.L; HOR.f = Math.max(HOR.f, 45); return 1; }
/* la 3e livraison est payée : elle s'éloigne et se défait à vue, puis plus rien le Jour 1 */
function tqPart() { const T = TEMP1, cp = camera.position; T.st = 2; if (HOR.st !== 1) return; TOR1.va = 1e-6; TOR1.L = Math.hypot(HOR.x - cp.x, HOR.z - cp.z) || T.d; }
HOR.tick = dt => { if (HOR.st === 3)""")
rep("  if (HOR.st === 0) { if (!roule || Math.abs(G.car.v) < 3", "  const tp = tqTick(dt, jeu); if (HOR.st === 3 || (tp && HOR.st === 0)) return;\n  if (HOR.st === 0) { if (!roule || Math.abs(G.car.v) < 3")
rep("const fin = (TOR1.on && TOR1.va > 0) ||", "const fin = tp ? false : (TOR1.on && TOR1.va > 0) ||")
rep("k = L < 950 ? 950 / L : L > 1400 ? 1400 / L : 1; if (TOR1.on && fin)", "k = tp ? 1 : L < 950 ? 950 / L : L > 1400 ? 1400 / L : 1; if (TOR1.on && fin)")
rep("HOR.ft = 2.6 + Math.random() * 4.5;", "HOR.ft = tp && HOR.t < TEMP1.t0 + 12 ? 2.2 + Math.random() * 1.2 : 2.6 + Math.random() * 4.5;")
rep("U.uX.value = (Math.random() - 0.5) * 1.6; }", "U.uX.value = (Math.random() - 0.5) * (tp ? 0.5 : 1.6); }")
rep("m.position.set(HOR.x, -14, HOR.z);", "if (TEMP1.st) { if (!tp) TEMP1.s += (1 - TEMP1.s) * (1 - Math.exp(-dt * 0.3)); m.scale.setScalar(TEMP1.s); } m.position.set(HOR.x, -14, HOR.z);")
rep("buildTrafficLights(); buildTraffic(); await bwSlice();", "buildTrafficLights(); buildTraffic(); tqPrepare(); await bwSlice();")

# Même image au point près, moins de calcul : la pluie, la colonne, la poussière et le grain fin du nuage ne sont plus calculés là où ils valent zéro (vérifié image contre image, banc pareil.js)
rep("c3 = texture2D(uN, vec2(x * 1.9 + t * 0.01, y * 5.0)).r, base = 0.45 - 0.07 * exp(-x * x * 22.0) + 0.03 * sin(x * 2.3 + 1.0);", "base = 0.45 - 0.07 * exp(-x * x * 22.0) + 0.03 * sin(x * 2.3 + 1.0), c3 = 0.5; if (y > base - 0.09) c3 = texture2D(uN, vec2(x * 1.9 + t * 0.01, y * 5.0)).r;")
rep("float pl = texture2D(uN, vec2(x * 1.3 + y * 0.35, y * 0.1 + t * 0.05)).r, pluie = smoothstep(0.35, 0.9, pl)", "float pluie = 0.0; if (y < base + 0.06 && abs(x) < 1.9 && abs(x + 0.25) > 0.25) pluie = smoothstep(0.35, 0.9, texture2D(uN, vec2(x * 1.3 + y * 0.35, y * 0.1 + t * 0.05)).r)")
rep("float bout = base * (1.0 - uC * 1.1), tour =", "float col = 0.0, lum = 0.0; if (abs(q) < 1.21 && y < base + 0.071) { float bout = base * (1.0 - uC * 1.1), tour =")
rep("float col = (1.0 - smoothstep(0.66", "col = (1.0 - smoothstep(0.66")
rep("* uK, lum = 0.34 + 0.22 * q + (n1 - 0.5) * 0.6 + (n2 - 0.5) * 0.3;", "* uK; lum = 0.34 + 0.22 * q + (n1 - 0.5) * 0.6 + (n2 - 0.5) * 0.3; }")
rep("float p1 = texture2D(uN, vec2(x * 3.0 - t * 0.05, y * 8.0 - t * 0.05)).g, terre = (1.0 - smoothstep(0.3, 1.0, length(vec2((x - ax) / 0.17, (y - 0.02) / 0.075)) + (p1 - 0.5) * 0.9)) * smoothstep(0.75, 1.0, uC) * uK;", "float p1 = 0.0, terre = 0.0, pd = length(vec2((x - ax) / 0.17, (y - 0.02) / 0.075)); if (pd < 1.46) { p1 = texture2D(uN, vec2(x * 3.0 - t * 0.05, y * 8.0 - t * 0.05)).g; terre = (1.0 - smoothstep(0.3, 1.0, pd + (p1 - 0.5) * 0.9)) * smoothstep(0.75, 1.0, uC) * uK; }")

open(f, "w", encoding="utf-8").write(s)
print("tempête posée")
