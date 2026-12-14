# V310.259 · Voiture tombée dans l'eau (MODIFICATION 13.12 : « quand la voiture tombe dans l'eau, ça serait bien de l'avoir tombée dans l'eau ») · gerbe d'eau et onde à l'impact, bulles pendant qu'elle coule (avant : de la poussière de route)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:90],c); s=s.replace(a,b)
rep("SINK.list.push({ m, t: 0, y0: m.position.y, own: k === \"own\", dx, dz, h, rent, x: m.position.x, z: m.position.z });",
    "SINK.list.push({ m, t: 0, y0: m.position.y, own: k === \"own\", dx, dz, h, rent, x: m.position.x, z: m.position.z }); try { const x = m.position.x, z = m.position.z, fx = Math.sin(h), fz = Math.cos(h); splash(x + fx * 1.6, z + fz * 1.6, 1.7); splash(x, z, 1.3); splash(x - fx * 1.4, z - fz * 1.4, 1.0); splash(x + fz * 1.2, z - fx * 1.2, 1.1); splash(x - fz * 1.2, z + fx * 1.2, 1.1); } catch (e) {} /* V310.259 : gerbe et onde à l'impact */")
rep("if (Math.random() < 0.5) { try { emitDust(s.x + (Math.random() - 0.5) * 2.2, 0.15, s.z + (Math.random() - 0.5) * 3.2, 0, 0, 0.6); } catch (e) {} }",
    "s.bb = (s.bb || 0) - dt; if (s.bb <= 0) { s.bb = 0.35 + Math.random() * 0.3; try { splash(s.x + (Math.random() - 0.5) * 2.2, s.z + (Math.random() - 0.5) * 3.2, 0.32 + Math.random() * 0.2); } catch (e) {} } /* V310.259 : des bulles (plus de poussière de route) */")
assert s.count('GAME_V = "310.258"')==1; s=s.replace('GAME_V = "310.258"','GAME_V = "310.259"')
open(p,'w').write(s); print("ok")
