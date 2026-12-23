# usage : sol_verif2.py PORT  → page avec le correctif posé : trajet avec la mer de la page (64 × 64), puis avec une dalle en 2 triangles remise en direct
import sys, json, urllib.request
port = sys.argv[1]
def ev(js, t=900):
    r = urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % port, data=js.encode(), method="POST"), timeout=t).read().decode()
    try: return json.loads(r).get("ok")
    except Exception: return r
print(ev(open("/home/user/t/w11/sol_probe.js").read()), ev(open("/home/user/t/w11/sol_dl.js").read()))
print(ev("const T = __T(), W = __W(); W.P.nightStart = 1; W.creatorSetHour(8.3); window.__virtOn = true; T.FXR.on = true; W.G.viewK = 1; T.renderer.setPixelRatio(1.6); window.dispatchEvent(new Event('resize')); await window.__step(3); return { idx: T.sea.geometry.index.count, sommets: T.sea.geometry.attributes.position.count, PHONE: T.PHONE, pr: T.renderer.getPixelRatio(), rt: [T.FXR.comp.renderTarget2.width, T.FXR.comp.renderTarget2.height], cls: T.cv.className };"))
run = "window.__fr = []; window.__camK = null; window.__tp(0, -90, 0); await window.__step(3); const o = await window.__stepD(44, { v: 25, h: 0, x: 0 }, true); return [o.filter(f => f.dark).length, o.length, o.map(f => f.dark ? 'S' : '.').join(''), __T().FXR.on, +__T().renderer.getPixelRatio().toFixed(2)];"
pre = "const T = __T(), W = __W(), sea = T.sea; window.__sea0 = window.__sea0 || sea.geometry; "
for nom, two in (("page corrigée (64 × 64)", 0), ("même page, dalle en 2 triangles remise", 1), ("page corrigée (64 × 64)", 0)):
    ev(pre + ("sea.geometry = new THREE.PlaneGeometry(26000, 26000);" if two else "sea.geometry = window.__sea0;") + " return 1;")
    print(nom, ev(pre + run), flush=True)
ev(pre + "sea.geometry = window.__sea0; return 1;")
print("erreurs", urllib.request.urlopen("http://localhost:%s/errs" % port, timeout=30).read().decode()[:400])
