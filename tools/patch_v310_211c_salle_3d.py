# V310.211c · bug 16 (gameplay de Thomas 7/12, 16:30 « on ne voit pas le perso faire les exercices ») :
# pendant la séance, le perso 3D fait le vrai mouvement (Mixamo : curl, pompes, squat) face à la caméra, la jauge passe en bas sur fond transparent
# le rythme du mouvement suit la jauge (plus tu tapes vite, plus il pousse vite) · repli : l'ancien dessin si le clip n'existe pas
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
css = ".gym-art{height:180px;"
assert s.count(css) == 1
s = s.replace(css, "#screen.gym3d{background:linear-gradient(180deg,rgba(5,3,10,0) 0%,rgba(5,3,10,0) 45%,rgba(5,3,10,.78) 100%)!important;backdrop-filter:none!important;-webkit-backdrop-filter:none!important;align-items:flex-end!important}#screen.gym3d .gym-art{display:none}#screen.gym3d .gym{grid-template-columns:1fr}#screen.gym3d .bar-v{height:14px;width:100%}#screen.gym3d .bar-v i{position:absolute;left:0;bottom:0;top:0;width:var(--gw,0%);height:100%!important}\n" + css, 1)
a = """    <p class="note">Tape vite, sans t'arrêter. Jauge pleine = 1 rep. Clavier : Espace.</p></div>`);"""
assert s.count(a) == 1
s = s.replace(a, a[:-3] + """`, gymClip3d(street) ? "gym3d" : ""); /* V310.211c */""")
b = """    const f = $("gFill"); if (f) f.style.height = (S.fill * 100) + "%";"""
assert s.count(b) == 1
s = s.replace(b, b + """ if (G.gym3d && f) { f.style.setProperty("--gw", (S.fill * 100) + "%"); try { const u = meMesh.userData; if (u.act) u.act.timeScale = 0.55 + S.fill * 1.1; meMesh.rotation.y = G.me.h + Math.PI; } catch (e) {} } /* V310.211c */""")
c = """    if (S.done) return; S.done = true; G.gymKey = null;"""
assert s.count(c) == 1
s = s.replace(c, c + """ if (G.gym3d) { G.gym3d = null; try { setClip(meMesh, null); resetPose && resetPose(); meMesh.rotation.y = G.me.h; } catch (e) {} } /* V310.211c */""")
d = "function startGym(street) {"
assert s.count(d) == 1
s = s.replace(d, """function gymClip3d(street) { G.gym3d = null; try { if (!meMesh || !meMesh.userData || !meMesh.userData.mixer || !(HQ.clips && HQ.clips.m)) return false; const k = street ? "Push_Up" : ({ bras: "Bicep_Curl", pecs: "Push_Up", jambes: "Back_Squat", fessiers: "Air_Squat" })[P.muscle] || "Bicep_Curl"; meMesh.visible = true; if (!setClip(meMesh, k, 0.55)) return false; meMesh.rotation.y = G.me.h + Math.PI; G.gym3d = k; stat("salle-3d"); return true; } catch (e) { return false; } } /* V310.211c (bug 16) : le perso fait l'exercice en 3D pendant la séance */
""" + d)
open(p, "w", encoding="utf-8").write(s); print("211c ok")
