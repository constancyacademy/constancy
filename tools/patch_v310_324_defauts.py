#!/usr/bin/env python3
"""V310.324 · Défauts relevés par le • Testeur sur d5e6e89 et mesure des joueurs (24.12.2026).
1. LM9 · l'appel du Rex : le Rex se charge dès que l'histoire en est à lui, sans attendre que le joueur passe devant le parc.
2. Titre de quartier : pas par-dessus la barre d'une activité, du convoyage ou de la police.
3. « Nage jusqu'au bord. » : traduit dans les 5 langues.
4. Plaque « JOUR n » : après un choc elle suit la carrosserie d'un bloc, sans se déformer.
5. F3 · quitte-livraison : le même détail que quitte-commande2 (temps depuis l'entrée en jeu, endroit), 40 caractères au plus, aucune donnée personnelle.
6. gpu- : les chiffres avant le nom de la carte graphique (40 caractères gardés), et une 2e fois à 3 min (gpu-tel3-, gpu-pc3-).
Usage : python3 tools/patch_v310_324_defauts.py index.html assets/i18n"""
import sys, json, os
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
d = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(f)), "assets/i18n")
s = open(f, encoding="utf-8").read()
if "V310.324 (LM9)" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

rep("if (!REX4.p && camera && Math.hypot(camera.position.x - REX.c[0], camera.position.z - REX.c[1]) < 400) rex4Load();",
    "if (!REX4.p && camera && (Math.hypot(camera.position.x - REX.c[0], camera.position.z - REX.c[1]) < 400 || (typeof lcsI === \"function\" && P && lcsI() === 7) /* V310.324 (LM9) : son appel arrive en ville */)) rex4Load(); if (DEFER.q.length > 1 && DEFER.q[0][0] !== \"parc\" && P && lcsI() === 7) { const i = DEFER.q.findIndex(z => z[0] === \"parc\"); if (i > 0) DEFER.q.unshift(DEFER.q.splice(i, 1)[0]); } /* et le parc se construit en premier */")
rep("const ztBusy = (l0bM() && G.mission.chain >= 1)", "const ztBusy = !!G.stars || (typeof ACT !== \"undefined\" && !!ACT.on) || (typeof CV !== \"undefined\" && !!CV.on) /* V310.324 */ || (l0bM() && G.mission.chain >= 1)")
# plaque
rep("g.userData = Object.assign({}, g0.userData); if (g0.boundingBox) g.boundingBox = g0.boundingBox.clone(); g.computeBoundingSphere(); b.userData.plqG0 = g0;",
    "g.userData = Object.assign({}, g0.userData, { plqN: n0 }); if (g0.boundingBox) g.boundingBox = g0.boundingBox.clone(); g.computeBoundingSphere(); b.userData.plqG0 = g0;")
rep("""    for (let i = 0; i < pa.count; i++) { v.fromBufferAttribute(pa, i).applyMatrix4(M); let dx = 0, dy = 0, dz = 0;
      for (const d of D) { const q = Math.hypot((v.x - d.x) * 0.9, (v.y - d.y) * 1.25, v.z - d.z); if (q >= d.r) continue; const w = Math.pow(1 - q / d.r, 2), cr = 0.75 + 0.35 * Math.sin(v.x * 31 + v.y * 17) * Math.sin(v.z * 23 + v.x * 7), a = d.dep * w * cr;
        dz -= d.sd * a; dx -= Math.sign(v.x - cx) * a * 0.28 * Math.abs(d.lat); dy -= a * 0.18; }
      if (dx""", """    const bos = (v) => { let dx = 0, dy = 0, dz = 0;
      for (const d of D) { const q = Math.hypot((v.x - d.x) * 0.9, (v.y - d.y) * 1.25, v.z - d.z); if (q >= d.r) continue; const w = Math.pow(1 - q / d.r, 2), cr = 0.75 + 0.35 * Math.sin(v.x * 31 + v.y * 17) * Math.sin(v.z * 23 + v.x * 7), a = d.dep * w * cr;
        dz -= d.sd * a; dx -= Math.sign(v.x - cx) * a * 0.28 * Math.abs(d.lat); dy -= a * 0.18; } return [dx, dy, dz]; };
    /* V310.324 : la plaque cousue (sommets après plqN) avance d'un bloc, du plus petit enfoncement trouvé sous elle : ses lettres restent droites et devant la tôle */
    const pN = g0.userData.plqN || pa.count, pB = {}; if (pN < pa.count) { for (const sd of [-1, 1]) { const b1 = new THREE.Box3(); for (let i = pN; i < pa.count; i++) { v.fromBufferAttribute(pa, i).applyMatrix4(M); if ((v.z > (bb.max.z + bb.min.z) / 2 ? 1 : -1) === sd) b1.expandByPoint(v); } if (b1.isEmpty()) continue; let m = null; for (let a = 0; a <= 4; a++) for (let c = 0; c <= 2; c++) { v.set(b1.min.x + (b1.max.x - b1.min.x) * a / 4, b1.min.y + (b1.max.y - b1.min.y) * c / 2, sd > 0 ? b1.max.z : b1.min.z); const q = bos(v)[2]; if (m === null || Math.abs(q) < Math.abs(m)) m = q; } pB[sd] = m || 0; } }
    for (let i = 0; i < pa.count; i++) { v.fromBufferAttribute(pa, i).applyMatrix4(M); const [dx, dy, dz] = i < pN ? bos(v) : [0, 0, pB[v.z > (bb.max.z + bb.min.z) / 2 ? 1 : -1] || 0];
      if (dx""")
# F3
rep("""stat("quitte-commande2-" + ts + "s-" + ph + (G.onFoot ? "-pied" : st)); } catch (e) {} }""",
    """stat("quitte-commande2-" + ts + "s-" + ph + (G.onFoot ? "-pied" : st)); } catch (e) {} } else if (k === "livraison") { try { const ts = t < 10 ? "0-10" : t < 30 ? "10-30" : t < 60 ? "30-60" : t < 120 ? "60-120" : "120plus", M = G.mission, o = G.onFoot ? G.me : G.car; let ph, st = ""; if (typeof CINE !== "undefined" && CINE.on) ph = "cine"; else if (document.querySelector("#screen:not(.hidden) .card, #screen:not(.hidden) .panel, .chestc, #lookCard")) ph = "ecran"; else if (!M || M.type !== "livraison") ph = "sans"; else { const d = Math.hypot(o.x - M.dx, o.z - M.dz); ph = d < 50 ? "0-50m" : d < 150 ? "50-150m" : d < 300 ? "150-300m" : "300m-plus"; if (!G.onFoot && M.d0 && d > M.d0 - 10) st = "-stop"; } stat("quitte-livraison-" + ts + "s-" + ph + (G.onFoot ? "-pied" : st)); } catch (e) {} } /* V310.324 (F3) : même détail pour la 1re livraison, temps depuis l'entrée en jeu */""")
rep("""const v = (bootReady ? "jeu" : "chargement") + "|" + Date.now(); localStorage.setItem(LIVE, v)""", """let ou = ""; if (bootReady && G.playT0 && G.mode !== "menu") { const o = G.onFoot ? G.me : G.car, m = (performance.now() - G.playT0) / 60000; ou = (m < 1 ? "0-1m" : m < 3 ? "1-3m" : m < 10 ? "3-10m" : "10mplus") + "-" + (Math.max(Math.abs(o.x), Math.abs(o.z)) < HALF ? "ville" : "dehors") + "-" + (G.onFoot ? "pied" : G.fpv ? "int" : "ext") + "-" + (innerWidth > innerHeight ? "h" : "v") + (!G.onFoot && Math.abs(G.car.v || 0) > 3 ? "-roule" : ""); } const v = (bootReady ? "jeu" : "chargement") + "|" + Date.now() + "|" + ou; localStorage.setItem(LIVE, v)""")
rep("""if (w) ldS("plantage-" + w.split("|")[0]); }""", """if (w) { const q = w.split("|"); ldS("plantage-" + q[0]); if (q[2]) stat("coupe-" + (TOUCH_DEV() ? "tel-" : "pc-") + q[2]); /* V310.324 (PLANTAGE1) : quand, où et dans quelle vue la partie d'avant s'est coupée toute seule */ } }""")
rep("quitte-commande2-|commande[23]-", "quitte-commande2-|quitte-livraison-|coupe-|commande[23]-")
# gpu-
rep("""nm = "gpu-" + (fine ? "pc" : "tel") + "-f" + Math.round(f) + "-sw" + g.sw + "-" + g.n + "-d" + Math.round(FPSM.dc / n / 50) * 50 + "-s" + Math.round(FPSM.sp / n * 10) + "-b" + (FPSM.bq ? 1 : 0) + "-h" + Math.min(99, FPSM.lg);""",
    """nm = ("gpu-" + (fine ? "pc" : "tel") + (FPSM.k ? "3" : "") + "-f" + Math.round(f) + "-d" + Math.round(FPSM.dc / n / 50) * 50 + "-s" + Math.round(FPSM.sp / n * 10) + "-b" + (FPSM.bq ? 1 : 0) + "-h" + Math.min(99, FPSM.lg) + (g.sw ? "-sw1" : "") + "-" + g.n).slice(0, 40).replace(/-+$/, ""); /* V310.324 : les chiffres d'abord, le nom de la carte ensuite */""")
rep("fpsmWrap(0); if (!FPSM.k) try { fpsDetail(f, fine); }", "fpsmWrap(0); if (FPSM.k < 2) try { fpsDetail(f, fine); }")
open(f, "w", encoding="utf-8").write(s)
T = {"en": "Swim to the shore.", "de": "Schwimm ans Ufer.", "es": "Nada hasta la orilla.", "pt": "Nade até a margem.", "ru": "Плыви к берегу."}
K = "Nage jusqu'au bord."
E = "Swim to the shore."
for l, t in T.items():
    p = os.path.join(d, l + ".json"); raw = open(p, encoding="utf-8").read(); j = json.loads(raw)
    k = K if l == "en" else E
    if k in j: continue
    j[k] = t
    ind = 1 if raw.startswith("{\n \"") else 2 if raw.startswith("{\n  \"") else None
    out = json.dumps(j, ensure_ascii=False, indent=ind, separators=(",", ": ") if ind else ((",", ":") if '":"' in raw[:200] else (", ", ": ")))
    assert abs(len(out) - len(raw)) < 200, (l, len(out), len(raw))
    open(p, "w", encoding="utf-8").write(out + ("\n" if raw.endswith("\n") else ""))
print("posé")
