import json, urllib.request, urllib.parse, sys
P=sys.argv[1]; tag=sys.argv[2]; D='/home/user/t/w13/s/'
def ev(js, t=400):
    d = json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % P, data=js.encode()), timeout=t).read().decode())
    if 'err' in d: raise RuntimeError(d['err'][:1200])
    return d.get('ok')
def shot(n): urllib.request.urlopen("http://localhost:%s/shot?path=%s&q=90" % (P, urllib.parse.quote(D + n + '.jpg')), timeout=120).read()
HUD = "if (!document.getElementById('gfxHide')) { const st = document.createElement('style'); st.id = 'gfxHide'; st.textContent = 'body > *:not(#game):not(script):not(style){visibility:hidden !important}'; document.head.appendChild(st); }"
night = len(sys.argv) > 4 and sys.argv[4] == 'nuit'
hour = "W.P.nightStart = 1; W.creatorSetHour(8.3);" if night else "W.P.nightStart = false; W.creatorSetHour(13);"
CAMS = json.loads(sys.argv[3])
print(ev("const T = __T(), W = __W(); %s %s window.__hold = true; window.__camK = null; if (!window.__tpd) { window.__tp(0, -90, 0); window.__tpd = 1; } await window.__step(6); return [T.LR2.on, T.LR2.n, T.LR2.ko, T.LR2.rev];" % (HUD, hour)))
for name, cam in CAMS.items():
    for et, on in (('avant', 0), ('apres', 1)):
        r = ev("const T = __T(); T.LR2.on = %d; T.lr2Re(); const cam = %s; window.__camK = () => cam; await window.__step(2); T.rf(); return [T.renderer.info.render.calls, T.renderer.info.render.triangles, T.renderer.info.programs.length];" % (on, json.dumps(cam)))
        shot('%s_%s_%s' % (tag, name, et)); print(name, et, r)
print(urllib.request.urlopen("http://localhost:%s/errs" % P, timeout=30).read().decode()[:1800])
