#!/usr/bin/env python3
"""• Développeur, 25.12.2026 · FOULE1 (défaut trouvé par le • Testeur) : quand les personnages arrivent après la ville (premier venu sur constancy.fr, venus d'un réseau social), la fête foraine, la plage, les guinguettes, les feux de camp, les sportifs, la campagne, le golf, le motocross, les parcs et une partie des passants restaient vides toute la partie.
· Chaque personne posée pendant la construction passe par hqPpl : personnages déjà là, elle est posée tout de suite, comme avant. Sinon elle attend et se pose dès qu'ils arrivent, quelques-unes à la fois (4 ms au plus par passage en jeu). Le décor ne bouge pas.
· Un personnage gardé en réserve (Mamie, le Mentor, l'accueil de la salle) retrouve son geste.
Plateformes et joueur qui a déjà une partie : HQ.att reste à 0, rien ne change. À poser après patch_v310_324_arrivee.py.
Usage : python3 tools/patch_v310_324_foule.py index.html"""
import re, sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "function hqPpl" in s:
    print("déjà posé"); sys.exit(0)

def r(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110])
    s = s.replace(a, b)

def fin(i):
    """position de l'accolade qui ferme celle ouverte en i (chaînes et commentaires sautés)"""
    d = 0; q = None; j = i
    while j < len(s):
        c = s[j]
        if q:
            if c == "\\": j += 1
            elif c == q: q = None
        elif c in "\"'`": q = c
        elif s.startswith("/*", j): j = s.index("*/", j) + 1
        elif s.startswith("//", j): j = s.index("\n", j)
        elif c == "{": d += 1
        elif c == "}":
            d -= 1
            if d == 0: return j
        j += 1
    raise SystemExit("accolade")

def corps(debut, avant="", cond=""):
    """« debut » finit par l'accolade d'un corps de boucle : le corps passe dans hqPpl · avant = reste calculé tout de suite · cond = condition relue au moment de poser"""
    global s
    assert s.count(debut) == 1 and debut.endswith("{"), (s.count(debut), debut[:110])
    i = s.index(debut) + len(debut) - 1; j = fin(i)
    s = s[:i + 1] + avant + " hqPpl(() => { " + cond + s[i + 1:j] + "}); " + s[j:]

M = "HQ.clips && HQ.clips.m"
# la file d'attente
a = s.index("function hqWait(f) {"); b = s.index("\n", a)
s = s[:a] + ("function hqWait(f) { HQW.push(f); if (HQW.t) return; let n = 0; HQW.t = setInterval(() => { if (!HQ.ready || HQ.att || !G.villeOk) { if (++n > 1800) { clearInterval(HQW.t); HQW.t = 0; HQW.length = 0; } return; } "
  "const t0 = performance.now(), mx = G.mode === \"play\" ? 4 : 10; do { const q = HQW.shift(); try { q(); } catch (e) { console.warn(\"personnages\", e); } } while (HQW.length && performance.now() - t0 < mx); if (!HQW.length) { clearInterval(HQW.t); HQW.t = 0; } }, 100); }\n"
  "/* V310.324 (FOULE1) : une personne posée pendant la construction · HQ.att = personnages attendus après la ville */ function hqPpl(f) { if (HQ.att) hqWait(f); else f(); }") + s[b:]
r("G.directLoad = HTD;", "G.directLoad = HTD; HQ.att = HTD ? 1 : 0;")
r("built.then(() => { bootReady = true;", "built.then(() => { bootReady = true; G.villeOk = 1;")
r("}).then(ok => { if (!ok || !HQ.clips) return ok; const mx", "}).then(ok => { if (!ok || !HQ.clips) { HQ.att = 0; return ok; } const mx")
r("}).catch(() => true); return CGL.on ? ok : mx; });", "}).catch(() => true); mx.then(() => { if (HQ.att && HQ.clipsL) Object.keys(HQ.clipsL).forEach(k => Object.entries(HQ.clips[k]).forEach(([n, c]) => { if (!HQ.clipsL[k][n]) HQ.clipsL[k][n] = new THREE.AnimationClip(c.name, c.duration, c.tracks.filter(t => !HQ_FINGER.test(t.name))); })); HQ.att = 0; }).catch(() => { HQ.att = 0; }); return CGL.on ? ok : mx; });")
r("  all.then(ok => { if (ok && HQ.ready && typeof hqLateSwap", "  all.catch(() => { HQ.att = 0; }); all.then(ok => { if (ok && HQ.ready && typeof hqLateSwap")
r("setClip(g, cl); } } catch (e) {} HUP.n++; }", "setClip(g, cl); } else if (u.clip0) setClip(g, u.clip0); } catch (e) {} HUP.n++; }")
# personnages toujours présents : leur geste revient avec le vrai personnage
r("if (rec.userData.q) setClip(rec, \"Idle_Talking_Loop\");", "rec.userData.clip0 = \"Idle_Talking_Loop\"; if (rec.userData.q) setClip(rec, \"Idle_Talking_Loop\");")
r("scene.add(mamie); if (mamie", "scene.add(mamie); mamie.userData.clip0 = \"Idle_Talking_Loop\"; if (mamie")
r("scene.add(mentor); if (mentor", "scene.add(mentor); mentor.userData.clip0 = \"Idle_Talking_Loop\"; if (mentor")
# salle de sport
r("  const hasMx = HQ.clips && HQ.clips.m.Push_Up;\n  if (hasMx) {", "  const hasMx = () => HQ.clips && HQ.clips.m.Push_Up;\n  if (hasMx() || HQ.att) {")
corps("[\"Arm_Stretching\", IX - 10, IZ + 2, Math.PI / 4]].forEach(([clip, x, z, h], i) => {", cond="if (!hasMx()) return;")
corps("[IX + 8, IZ + 2.2, Math.PI]].forEach(([x, z, h], i) => {")
r("if (hasMx && (i === 0 || i === 3)) return;", "if (hasMx() && (i === 0 || i === 3)) return;")
# intérieur du club
r("  if (HQ.clips && HQ.clips.m) { const add = (x, z, ry, o, clip) => {", "  hqPpl(() => { if (HQ.clips && HQ.clips.m) { const add = (x, z, ry, o, clip) => {")
r("giveDrink(h); } }\n  g.visible = false; CLUBI.ppl.forEach(h => h.visible = false); }", "giveDrink(h); } } CLUBI.ppl.forEach(h => { h.visible = g.visible; }); });\n  g.visible = false; CLUBI.ppl.forEach(h => h.visible = false); }")
# golf
corps("  if (HQ.clips && HQ.clips.m) [[0.085, 0.42, \"Idle_Loop\"], [0.11, 0.58, \"Idle_Talking_Loop\"], [0.84, 0.44, \"Idle_Talking_Loop\"], [0.9, 0.56, \"Idle_Loop\"]].forEach(([u, v, clip], k) => {", cond="if (!(%s)) return; " % M)
r("  if (HQ.clips && HQ.clips.m) [[0.085, 0.42,", "  if (HQ.att || HQ.clips && HQ.clips.m) [[0.085, 0.42,")
i = s.index("  if (HQ.clips && HQ.clips.m) { const [gx, gz] = golfLocal(0.1, 0.5)"); j = fin(s.index("{", i))
s = s[:i] + "  hqPpl(() => {" + s[i + 1:j + 1] + " });" + s[j + 1:]
# motocross : public et pilotes
corps("  if (HQ.clips && HQ.clips.m && !LIGHT) for (let k = 0; k < 9; k++) {", cond="if (!(%s)) return; " % M)
r("  if (HQ.clips && HQ.clips.m && !LIGHT) for (let k = 0; k < 9; k++)", "  if ((HQ.att || HQ.clips && HQ.clips.m) && !LIGHT) for (let k = 0; k < 9; k++)")
r("    if (HQ.clips && HQ.clips.m) { const h = makeHuman({ shirt: jers[k]", "    hqPpl(() => { if (HQ.clips && HQ.clips.m) { const h = makeHuman({ shirt: jers[k]")
r("g.add(h); setClip(h, \"Driving_Loop\", 1); }\n    scene.add(g); MX.riders", "g.add(h); setClip(h, \"Driving_Loop\", 1); } });\n    scene.add(g); MX.riders")
# guinguettes
r("function buildGuinguettes() {\n  const C = HQ.clips && HQ.clips.m;\n", "function buildGuinguettes() {\n")
r("GUING.list.push({ x: gx, z: gz, pts: [p1, p2], glow });\n    if (!C) return;\n", "GUING.list.push({ x: gx, z: gz, pts: [p1, p2], glow });\n    if (!HQ.att && !(HQ.clips && HQ.clips.m)) return;\n")
corps("    people.forEach(([a, b, day, look], qi) => {", cond="if (!(%s)) return; " % M)
corps("    if (C.Dance_Loop) for (let q = 0; q < (PHONE ? 2 : 4); q++) {", cond="if (!(%s.Dance_Loop)) return; " % M)
r("    if (C.Dance_Loop) for (let q = 0; q < (PHONE ? 2 : 4); q++)", "    for (let q = 0; q < (PHONE ? 2 : 4); q++)")
# commerces : showroom et station-service (décor tout de suite)
i = s.index("function buildShopFolks() {"); j = fin(s.index("{", i)); z = s[i:j]
def rz(a, b, n=1):
    global z
    assert z.count(a) == n, (z.count(a), a[:90]); z = z.replace(a, b)
rz("  const C = HQ.clips && HQ.clips.m; if (!C) return;\n  const mk = (o, x, y, z, ry, clip, ts = 1) => { const h", "  if (!HQ.att && !(HQ.clips && HQ.clips.m)) return;\n  const mk = (o, x, y, z, ry, clip, ts = 1, fait = null) => hqPpl(() => { const C = HQ.clips && HQ.clips.m; if (!C) return; if (typeof clip === \"function\") clip = clip(C); const h")
rz("SHOPF.all.push(h); return h; };", "SHOPF.all.push(h); if (fait) fait(h); });")
rz("const w = mk(Object.assign({}, suit), cx, y - 0.1, cz - 2, 0, C.Walk_Formal_Loop ? \"Walk_Formal_Loop\" : \"Walk_Loop\", 0.85); SHOPF.walkers.push({ h: w, cx, cz: cz - 2.2, r: 2.4, a: 0, sp: 0.42 });",
   "mk(Object.assign({}, suit), cx, y - 0.1, cz - 2, 0, C => C.Walk_Formal_Loop ? \"Walk_Formal_Loop\" : \"Walk_Loop\", 0.85, w => SHOPF.walkers.push({ h: w, cx, cz: cz - 2.2, r: 2.4, a: 0, sp: 0.42 }));")
rz("SHOWROOM_C.guards = [mk(", "SHOWROOM_C.guards = []; const gd = h => SHOWROOM_C.guards.push(h); mk(")
rz("fz + 1.6, 0, \"Idle_Loop\", 0.6), mk(", "fz + 1.6, 0, \"Idle_Loop\", 0.6, gd); mk(", 2)
rz("fz - 2.6, Math.PI, \"Idle_Loop\", 0.6)];", "fz - 2.6, Math.PI, \"Idle_Loop\", 0.6, gd);")
s = s[:i] + z + s[j:]
# plage
r("  const C = HQ.clips && HQ.clips.m; if (!C || BEACH.built) return; BEACH.built = true;", "  if (!HQ.att && !(HQ.clips && HQ.clips.m) || BEACH.built) return; BEACH.built = true; const cl = n => HQ.clips && HQ.clips.m && HQ.clips.m[n];")
corps("  for (let k = 0; k < (PHONE ? 14 : 26); k++) {", cond="if (!cl(\"Walk_Loop\")) return; ")
corps("  if (C.Swim_Fwd_Loop) for (let k = 0; k < (PHONE ? 6 : 12); k++) {", cond="if (!cl(\"Swim_Fwd_Loop\")) return; ")
r("  if (C.Swim_Fwd_Loop) for (let k = 0; k < (PHONE ? 6 : 12); k++)", "  for (let k = 0; k < (PHONE ? 6 : 12); k++)")
r("    const players = []; [[-4, -1.8]", "    hqPpl(() => { const players = []; [[-4, -1.8]")
r("BEACH.volley.push({ players, ball, t: 0, from: 0, to: 2, cx, cz }); });", "BEACH.volley.push({ players, ball, t: 0, from: 0, to: 2, cx, cz }); }); });")
r("    if (C.Fixing_Kneeling) { const h", "    hqPpl(() => { if (cl(\"Fixing_Kneeling\")) { const h")
r("setClip(h, \"Fixing_Kneeling\", 0.7); h.userData.manual = true; BEACH.night.push(h); } }", "setClip(h, \"Fixing_Kneeling\", 0.7); h.userData.manual = true; BEACH.night.push(h); } }); }")
r("    if (C.Sitting_Idle_Loop) { const h", "    hqPpl(() => { if (cl(\"Sitting_Idle_Loop\")) { const h")
r("setClip(h, \"Sitting_Idle_Loop\"); h.userData.manual = true; BEACH.night.push(h); } });\n}", "setClip(h, \"Sitting_Idle_Loop\"); h.userData.manual = true; BEACH.night.push(h); } }); });\n}")
# fête foraine
i = s.index("function buildFair() {"); j = fin(s.index("{", i)); z = s[i:j]
rz("  const C = HQ.clips && HQ.clips.m;\n", "")
rz("    if (C) { const h = bodyVar(", "    hqPpl(() => { if (HQ.clips && HQ.clips.m) { const h = bodyVar(")
rz("if (q) giveDrink(cu); FAIR.people.push(cu); } } });", "if (q) giveDrink(cu); FAIR.people.push(cu); } } }); });")
rz("    if (C) { const fx = Math.sin(ry)", "    hqPpl(() => { if (HQ.clips && HQ.clips.m) { const fx = Math.sin(ry)")
rz("if (q === 1) giveDrink(cu); FAIR.people.push(cu); } } });", "if (q === 1) giveDrink(cu); FAIR.people.push(cu); } } }); });")
rz("  if (C) for (let k = 0; k < (PHONE ? 18 : 48); k++) { const h", "  for (let k = 0; k < (PHONE ? 18 : 48); k++) hqPpl(() => { if (!(HQ.clips && HQ.clips.m)) return; const h")
rz("lane: rand(-3.5, 3.5) }); }", "lane: rand(-3.5, 3.5) }); });")
rz("  const CF = HQ.clips && HQ.clips.m;\n", "")
rz("    if (CF && CF.Sitting_Idle_Loop && k % 5 !== 2 && !(PHONE && k % 2)) {", "    hqPpl(() => { if (HQ.clips && HQ.clips.m && HQ.clips.m.Sitting_Idle_Loop && k % 5 !== 2 && !(PHONE && k % 2)) {")
rz("gd.ppl.push(h); } } const roof", "gd.ppl.push(h); } } }); const roof")
s = s[:i] + z + s[j:]
# feux de camp
r("  const C = HQ.clips && HQ.clips.m, logM = new THREE.MeshLambertMaterial({ color: 0x4a3020 }), stoneM", "  const logM = new THREE.MeshLambertMaterial({ color: 0x4a3020 }), stoneM")
r("FIRES.list.push({ g, flames, glow, sparks, sd, x: S.x, z: S.z });\n    if (!C) return;\n", "FIRES.list.push({ g, flames, glow, sparks, sd, x: S.x, z: S.z });\n")
i = s.index("function buildCampfires() {"); j = fin(s.index("{", i)); z = s[i:j]
rz("    for (let q = 0; q < (PHONE ? 2 : 4); q++) { const a", "    for (let q = 0; q < (PHONE ? 2 : 4); q++) hqPpl(() => { if (!(HQ.clips && HQ.clips.m)) return; const a")
rz("h.visible = false; FIRES.people.push(h); }", "h.visible = false; FIRES.people.push(h); });")
s = s[:i] + z + s[j:]
# sportifs de la plage
r("function buildExercisers() {\n  const C = HQ.clips && HQ.clips.m; if (!C) return;", "function buildExercisers() {\n  if (!HQ.att && !(HQ.clips && HQ.clips.m)) return; const cl = n => HQ.clips && HQ.clips.m && HQ.clips.m[n];")
r("    if (!C[gr.clip]) return; const face", "    if (!HQ.att && !cl(gr.clip)) return; const face")
corps("    for (let r = 0; r < gr.rows; r++) for (let c = 0; c < gr.cols; c++) {", cond="if (!cl(gr.clip)) return;")
r("    if (gr.coach && C.Idle_Talking_Loop) { const cx", "    if (gr.coach) hqPpl(() => { if (!cl(\"Idle_Talking_Loop\")) return; const cx")
r("setClip(k, C.Jumping_Jacks && gi % 2 ? \"Jumping_Jacks\" : \"Idle_Talking_Loop\"); k.userData.manual = true; }", "setClip(k, cl(\"Jumping_Jacks\") && gi % 2 ? \"Jumping_Jacks\" : \"Idle_Talking_Loop\"); k.userData.manual = true; });")
# campagne : conducteur du tracteur et paysans
r("    let drv = null; if (HQ.clips && HQ.clips.m) { drv = makeHuman(", "    hqPpl(() => { if (HQ.clips && HQ.clips.m) { const drv = makeHuman(")
r("ht.position.set(0, 2.98, -0.8); g.add(ht); }", "ht.position.set(0, 2.98, -0.8); g.add(ht); } });")
corps("if (HQ.clips && HQ.clips.m) for (let q = 0; q < nF; q++) {", cond="if (!(%s)) return; " % M)
r("if (HQ.clips && HQ.clips.m) for (let q = 0; q < nF; q++)", "for (let q = 0; q < nF; q++)")
# parcs : musée, place, safari, gardes, visiteurs des enclos
corps("[5.2, -10.5, 0], [-6, -10.4, 0]].forEach(([x, z, ry], k) => {", cond="if (!(%s)) return; " % M)
r("JW.musPpl = []; if (HQ.clips && HQ.clips.m && !LIGHT) [[", "JW.musPpl = []; if (!LIGHT) [[")
corps("    if (HQ.clips && HQ.clips.m && !LIGHT) for (let k = 0; k < 14; k++) {", cond="if (!(%s)) return; " % M)
r("    if (HQ.clips && HQ.clips.m && !LIGHT) for (let k = 0; k < 14; k++)", "    if (!LIGHT) for (let k = 0; k < 14; k++)")
corps("    if (HQ.clips && HQ.clips.m) for (let q = 0; q < 10; q++) {", cond="if (!(%s)) return; " % M)
r("    if (HQ.clips && HQ.clips.m) for (let q = 0; q < 10; q++)", "    for (let q = 0; q < 10; q++)")
r("  if (!MODELS.dino_sleep || !(HQ.clips && HQ.clips.m)) return;", "  if (!MODELS.dino_sleep || !HQ.att && !(HQ.clips && HQ.clips.m)) return;")
corps("  [[x - 6, z + 7, 2.6], [x + 7, z + 5, 3.6], [x - 2, z - 8, 0.4]].forEach(([hx, hz, ry], k) => {", cond="if (!(%s)) return; " % M)
r("hz = vz + Math.sin(ga + Math.PI / 2) * off;\n      const h = makeHuman(", "hz = vz + Math.sin(ga + Math.PI / 2) * off; hqPpl(() => {\n      const h = makeHuman(")
r("JUNGLE.visit.push({ h, ph, snap: v % 2 === 0 }); }", "JUNGLE.visit.push({ h, ph, snap: v % 2 === 0 }); }); }")
# lac : le hasard du décor garde la même suite
corps("  if (C && C.Swim_Fwd_Loop) for (let k = 0; k < (LIGHT ? 4 : 8); k++) {", avant=" const a0 = r() * 6.28, r0 = 0.25 + r() * 0.45, s0 = k % 3 === 2 ? 0 : (0.012 + r() * 0.01) * (k % 2 ? 1 : -1);", cond="if (!(HQ.clips && HQ.clips.m && HQ.clips.m.Swim_Fwd_Loop)) return; ")
r("LIFE4.swim.push({ h, a: r() * 6.28, rr: 0.25 + r() * 0.45, sp: k % 3 === 2 ? 0 : (0.012 + r() * 0.01) * (k % 2 ? 1 : -1) });", "LIFE4.swim.push({ h, a: a0, rr: r0, sp: s0 });")
r("  if (C && C.Swim_Fwd_Loop) for (let k = 0; k < (LIGHT ? 4 : 8); k++)", "  if (HQ.att || C && C.Swim_Fwd_Loop) for (let k = 0; k < (LIGHT ? 4 : 8); k++)")
# station de campagne et chalets
r("      if (HQ.clips && HQ.clips.m) { const hm = bodyVar(makeHuman({ shirt: 0x8a3a2a", "      hqPpl(() => { if (HQ.clips && HQ.clips.m) { const hm = bodyVar(makeHuman({ shirt: 0x8a3a2a")
r("scene.add(hm); setClip(hm, \"Idle_Loop\", 0.9); } }", "scene.add(hm); setClip(hm, \"Idle_Loop\", 0.9); } }); }")
r("  try { const C = HQ.clips && HQ.clips.m; if (C) { const h = bodyVar(makeHuman({ skin: pick(SKINS), hair: pick(HAIRS), lite: true, shirt: pick([0xb3263a", "  try { hqPpl(() => { const C = HQ.clips && HQ.clips.m; if (C) { const h = bodyVar(makeHuman({ skin: pick(SKINS), hair: pick(HAIRS), lite: true, shirt: pick([0xb3263a")
r("h.userData.manual = true; it.items.push(h); it.who = h; } } catch (e) {}", "h.userData.manual = true; h.visible = false; it.items.push(h); it.who = h; } }); } catch (e) {}")
# plage : serviettes, danseurs, sportifs
r("    if (k % 3 && HQ.clips && HQ.clips.m.Laying_On_Back && k < 30) { // vrai plagiste allongé qui bouge un peu\n", "    if (k % 3 && (HQ.att || HQ.clips && HQ.clips.m.Laying_On_Back) && k < 30) hqPpl(() => { if (!(HQ.clips && HQ.clips.m.Laying_On_Back)) return; // vrai plagiste allongé qui bouge un peu\n")
r("setClip(p, \"Laying_On_Back\", 0.6); p.userData.manual = true;\n    } else if (k % 3 && !(HQ.clips && HQ.clips.m.Laying_On_Back)) {", "setClip(p, \"Laying_On_Back\", 0.6); p.userData.manual = true;\n    }); else if (k % 3 && !HQ.att && !(HQ.clips && HQ.clips.m.Laying_On_Back)) {")
i = s.index("  if (HQ.clips && HQ.clips.m.Salsa_Female) {"); j = fin(s.index("{", i))
s = s[:i] + "  if (HQ.att || HQ.clips && HQ.clips.m.Salsa_Female) {" + s[s.index("{", i) + 1:j] + s[j:]
corps("[\"Situps\", -HALF - 16, bC(3) - 5, true]].forEach(([clip, x, z, f], i) => {", cond="if (!(HQ.clips && HQ.clips.m.Salsa_Female)) return;")
corps("[-HALF - 20, bC(3) - 1.2, -2]].forEach(([x, z, ry], q) => {", cond="if (!(HQ.clips && HQ.clips.m.Salsa_Female)) return; ")
# passants et joggeurs de la ville
corps("  for (let k = 0; k < (PHONE ? 34 : 50); k++) {")
i = s.index("  const s = label(\"Street Workout\", COL.physique)"); a = s.rindex("  for (let k = 0; k < 10; k++) {\n", 0, i); j = fin(s.index("{\n", a)); d = s.index("{\n", a)
s = s[:d + 1] + " hqPpl(() => {" + s[d + 1:j] + "}); " + s[j:]
open(f, "w", encoding="utf-8").write(s)
print("posé")
