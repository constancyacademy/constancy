# V310.323 · Gestes : portières de la Constancy City, de la police et de l'ambulance, animaux qui s'écartent et roulent (?animaux=0) · usage : python3 tools/patch_v310_323_gestes.py index.html (sur une 322 qui a déjà patch_v310_322_gestes.py)
import os, sys
F = sys.argv[1]; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gestes"); s = open(F, encoding="utf-8").read()
if "GST.ani =" in s: sys.exit("déjà posé")
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
js = "\n".join(open(os.path.join(D, n), encoding="utf-8").read().rstrip("\n") for n in ("gestes.js", "portieres.js", "animaux.js"))
fin = "/* ============ Sortir / monter ============ */"; assert s.count(fin) == 1; j = s.index(fin); deb = js[:js.index("\n")]; assert s.count(deb) == 1, "module 322 absent"; i = s.index(deb); assert i < j
s = s[:i] + js + "\n" + s[j:]
rep("if (!G.onFoot && carMesh && dp < 2.6) { G.car.v *= 0.2; }", "if (!G.onFoot && carMesh && dp < 2.6 && !(GST.ani && !a.yeti && a.key !== \"w_raptor\")) { G.car.v *= 0.2; }")
rep("    if (a.st === \"walk\" || a.st === \"flee\") {\n", "    if (a.mesh.userData.gstA) continue; /* geste en cours : placé par gaTick */\n    if (a.st === \"walk\" || a.st === \"flee\") {\n")
rep("function dogAnim(dg, dt) { ", "function dogAnim(dg, dt) { if (dg.mesh.userData.gstA) return; ")
open(F, "w", encoding="utf-8").write(s); print("gestes 323 posés", len(s))
