import json, urllib.request, urllib.parse, sys
from PIL import Image
P=sys.argv[1]; tag=sys.argv[2]; D='/home/user/t/w13/s/'
KS=[0,1,3,9,22,19,21,16,17,18,12,5]
def ev(js, t=400):
    d = json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % P, data=js.encode()), timeout=t).read().decode())
    if 'err' in d: raise RuntimeError(d['err'][:1200])
    return d.get('ok')
def shot(n): urllib.request.urlopen("http://localhost:%s/shot?path=%s&q=90" % (P, urllib.parse.quote(D + n + '.jpg')), timeout=120).read()
night = len(sys.argv) > 3 and sys.argv[3] == 'nuit'
side = float(sys.argv[4]) if len(sys.argv) > 4 else -7.0
print(ev("""const T = __T(), W = __W(); %s window.__hold = true;
if (!window.__banc) { window.__banc = []; const KS = %s; KS.forEach((k, i) => { const g = new THREE.BoxGeometry(14, 14, 1), uv = g.attributes.uv; const dims = [[1, 14], [1, 14], [14, 1], [14, 1], [14, 14], [14, 14]];
  for (let f = 0; f < 6; f++) for (let q = 0; q < 4; q++) { const j = f * 4 + q; uv.setXY(j, uv.getX(j) * dims[f][0] / 10, uv.getY(j) * dims[f][1] / 10); }
  const me = new THREE.Mesh(g, T.winMats[k]); me.position.set(-88 + 16 * i, 207.25, -90); me.frustumCulled = false; T.scene.add(me); window.__banc.push(me); }); }
return window.__banc.length;""" % ("W.P.nightStart = 1; W.creatorSetHour(8.3);" if night else "W.P.nightStart = false; W.creatorSetHour(13);", json.dumps(KS))))
ims=[]
for i,k in enumerate(KS):
    x=-88+16*i
    ev("const T = __T(); const cam = { p: [%f, 205.5, -90 - 15], t: [%f, 207.25, -90], fov: 50 }; window.__camK = () => cam; await window.__step(2); T.rf(); return 1;" % (x + side, x))
    shot('%s_b%d' % (tag, k)); ims.append(Image.open(D+'%s_b%d.jpg' % (tag, k)).crop((240,0,1040,720)).resize((480,432)))
cols=6; rows=2; S=Image.new('RGB',(480*cols,432*rows))
for i,im in enumerate(ims): S.paste(im,((i%cols)*480,(i//cols)*432))
S.save('/tmp/l2_%s.jpg' % tag, quality=86); print(S.size)
print(urllib.request.urlopen("http://localhost:%s/errs" % P, timeout=30).read().decode()[:600])
