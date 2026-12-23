# usage : sol_verif.py PORT  → même trajet (0, -90) cap 0, de nuit, halo allumé, vue entière, définition 1,6 · mer en 2 triangles puis découpée
import sys, json, urllib.request
port = sys.argv[1]
def ev(js, t=900):
    r = urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % port, data=js.encode(), method="POST"), timeout=t).read().decode()
    try: return json.loads(r).get("ok")
    except Exception: return r
run = "window.__fr = []; window.__camK = null; window.__tp(0, -90, 0); await window.__step(3); const o = await window.__stepD(44, { v: 25, h: 0, x: 0 }, true); return [o.filter(f => f.dark).length, o.length, o.map(f => f.dark ? 'S' : '.').join('')];"
pre = "const T = __T(), W = __W(), sea = window.__ob[803]; window.__sea0 = window.__sea0 || sea.geometry; "
for nom, seg in (("mer découpée 32", 32), ("mer en 2 triangles", 0), ("mer découpée 32", 32), ("mer en 2 triangles", 0), ("mer découpée 33", 33)):
    ev(pre + ("sea.geometry = new THREE.PlaneGeometry(26000, 26000, %d, %d);" % (seg, seg) if seg else "sea.geometry = window.__sea0;") + " return 1;")
    print(nom, ev(pre + run), flush=True)
ev(pre + "sea.geometry = window.__sea0; return 1;")
