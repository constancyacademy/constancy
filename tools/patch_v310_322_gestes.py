# V310.322 · Gestes : roulade des passants (?roulade=0), saut du joueur en marche (?saut=0) · usage : python3 tools/patch_v310_322_gestes.py index.html
# rejouable sur toute version qui a ces crochets : chaque repère doit être trouvé une seule fois, sinon rien n'est écrit
import sys, os
f = sys.argv[1]; s = open(f, encoding="utf-8").read(); D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gestes")
if "const GST = {" in s: sys.exit("déjà posé")
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
js = "\n".join(open(os.path.join(D, n), encoding="utf-8").read().rstrip("\n") for n in ("gestes.js", "portieres.js"))
rep("/* ============ Sortir / monter ============ */", js + "\n/* ============ Sortir / monter ============ */")
# le geste en cours n'est pas remplacé par la marche
rep('  const clip = u.clipSet[name]; if (!clip) return false;\n  if (u.clip === name)', '  if (u.gst && name !== u.gst) return true; /* geste en cours */ const clip = u.clipSet[name]; if (!clip) return false;\n  if (u.clip === name)')
rep('if (g === meMesh) { jumpPose(g, dt); legTuck(g); }', 'if (u.gstH > 0) gstHead(g); if (g === meMesh) { jumpPose(g, dt); legTuck(g); }')
# passants : trajet suspendu pendant le geste, plus d'arrêt net de la voiture
rep("    p.t += p.speed * dt;\n    const q = pedPos(p)", "    if (!gstF(p.mesh)) p.t += p.speed * dt;\n    const q = pedPos(p)")
rep("c.k = Math.min(1, c.k + 2.15 * dt / L);", "c.k = Math.min(1, c.k + (gstF(h) ? 0 : 2.15) * dt / L);")
rep("joggers.forEach(j => { j.t += j.s * dt;", "joggers.forEach(j => { if (!gstF(j.mesh)) j.t += j.s * dt;")
rep("    if (G.onFoot || !carMesh) return; const rx = x - G.car.x, rz = z - G.car.z;", "    if (G.onFoot || !carMesh || gstNoStop()) return; const rx = x - G.car.x, rz = z - G.car.z;")
rep("    if (!G.onFoot && carMesh) { const dx = G.car.x - h.position.x, dz = G.car.z - h.position.z, dc = Math.hypot(dx, dz); if (dc < 2.4) { const n = dc || 1; G.car.x += dx / n * (2.4 - dc); G.car.z += dz / n * (2.4 - dc); if (Math.abs(G.car.v) > 3 && !G.heyT)", "    if (!G.onFoot && carMesh) { const dx = G.car.x - h.position.x, dz = G.car.z - h.position.z, dc = Math.hypot(dx, dz); if (dc < 2.4 && !gstNoStop()) { const n = dc || 1; G.car.x += dx / n * (2.4 - dc); G.car.z += dz / n * (2.4 - dc); if (Math.abs(G.car.v) > 3 && !G.heyT)")
rep("      if (!G.onFoot && carMesh && h.visible) { const dx = G.car.x - h.position.x, dz = G.car.z - h.position.z, dc = Math.hypot(dx, dz); if (dc < 2.4) {", "      if (!G.onFoot && carMesh && h.visible) { const dx = G.car.x - h.position.x, dz = G.car.z - h.position.z, dc = Math.hypot(dx, dz); if (dc < 2.4 && !gstNoStop()) {")
rep("  if (!G.onFoot && carMesh) DISP.pair.forEach(h => {", "  if (!G.onFoot && carMesh && !gstNoStop()) DISP.pair.forEach(h => {")
rep("  if (playing && !G.onFoot) planeGuard();", "  if (playing) try { gstTick(dt); } catch (e) { if (!GST.err) { GST.err = 1; console.warn(\"gestes\", e); } } /* V310.322 */\n  if (playing && !G.onFoot) planeGuard();")
# joueur : saut en marche
rep('  if (G.mode !== "play" || G.entering) return;\n  if (!G.onFoot) {', '  if (G.mode !== "play" || G.entering || G.saut) return;\n  if (!G.onFoot) {')
rep("    if (Math.abs(G.car.v) > 4) { G.wantExit = true; return; }", "    if (Math.abs(G.car.v) > 4) { if (G.car.v <= 12.5 && gstJumpOk()) { gstJump(); return; } G.wantExit = true; return; }")
rep("G.car.v *= Math.pow(0.004, dt); if (Math.abs(G.car.v) < 4)", "G.car.v *= Math.pow(0.004, dt); if (G.car.v <= 12.5 && gstJumpOk()) gstJump(); else if (Math.abs(G.car.v) < 4)")
rep("  if (SCOPE.on) { if (!scopeNear()) toggleScope(); G.me.speed = 0; return; }\n  const me = G.me, inp = input();", "  if (SCOPE.on) { if (!scopeNear()) toggleScope(); G.me.speed = 0; return; }\n  if (G.saut && gstMe(dt)) return;\n  const me = G.me, inp = input();")
rep("const fpvFoot = follow && G.fpv && G.onFoot && !G.entering && meMesh;", "const fpvFoot = follow && G.fpv && G.onFoot && !G.entering && !G.saut && meMesh;")
# portières
rep("G.onFoot = false; sfx.door(); G.lastZone = null; G.eng = null;", "G.onFoot = false; if (GST.bruit) GST.bruit = 0; else sfx.door(); G.lastZone = null; G.eng = null;")
rep("function updateEnter(dt) {\n", "function updateEnter(dt) { if (gdEnter(dt)) return;\n")
rep("mesh.add(h0); return h0; /* V310.279.1", "mesh.add(h0); if (GST.porte) try { gdOpen(h0, mesh); } catch (e) { console.warn(\"portière\", e); } return h0; /* V310.279.1")
i = s.index("function jump() {"); assert s.count("function jump() {") == 1; s = s.replace("function jump() {", "function jump() { if (G.saut) return;")
open(f, "w", encoding="utf-8").write(s); print("gestes posés", len(s))
