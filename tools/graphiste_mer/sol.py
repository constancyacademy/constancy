# usage : sol.py PORT [n] [prefixe js]  → roule de (0, -90) cap 0, de nuit, lit le sol à chaque image · images sombres = luminance du sol sous le seuil
import sys, json, urllib.request
port = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 44; pre = sys.argv[3] if len(sys.argv) > 3 else ""
def ev(js, t=600):
    r = urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % port, data=js.encode(), method="POST"), timeout=t).read().decode()
    try: return json.loads(r)
    except Exception: return r
print(ev(open("/home/user/t/w11/sol_probe.js").read()))
night = "const T = __T(), W = __W(); W.P.nightStart = 1; W.creatorSetHour(8.3); "
print(ev(night + pre + " window.__camK = null; window.__tp(0, -90, 0); await window.__step(4); return [W.G.car.x, W.G.car.z, W.G.car.h, T.PHONE, T.TELQ && T.TELQ.on, T.GFX && T.GFX.lite, T.cv.className];"))
res = ev("return await window.__stepP(%d, { v: 25, h: 0, x: 0 });" % n)
if isinstance(res, dict) and "ok" in res: res = res["ok"]
if not isinstance(res, list): print(str(res)[:600]); sys.exit()
lum = lambda p: 0.2126 * p[0] + 0.7152 * p[1] + 0.0722 * p[2]
dark = 0
for i, f in enumerate(res):
    L = [round(lum(p)) for p in f["px"]]; d = sum(1 for l in L[:4] if l < 45) >= 3; dark += d
    print("%2d %s z %6.1f v %4.1f lum %s px0 %s tn %3d K %s R %s w %s rk %s su %s SC %s pr %s vk %s fx %d cls [%s] d %d t %d" % (i, "SOMBRE" if d else "      ", f["z"], f["v"], L, f["px"][0], f["tn"], f["K"], f["R"], f["w"], f["rk"], f["su"], f["SC"], f["pr"], f["vk"], f["fx"], f["cls"], f["calls"], f["tri"]))
print("images sombres : %d sur %d" % (dark, len(res)))
json.dump(res, open("/home/user/t/w11/sol/last_%s.json" % port, "w"))
