import json, urllib.request, urllib.parse, sys
from PIL import Image
P=sys.argv[1]; tag=sys.argv[2]; IS=[int(x) for x in sys.argv[3].split(',')]; D='/home/user/t/w13/s/'
dist=float(sys.argv[4]) if len(sys.argv)>4 else 7.0; side=float(sys.argv[5]) if len(sys.argv)>5 else -3.0
def ev(js, t=400):
    d = json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % P, data=js.encode()), timeout=t).read().decode())
    if 'err' in d: raise RuntimeError(d['err'][:1200])
    return d.get('ok')
def shot(n): urllib.request.urlopen("http://localhost:%s/shot?path=%s&q=92" % (P, urllib.parse.quote(D + n + '.jpg')), timeout=120).read()
ims=[]
for i in IS:
    x=-88+16*i
    ev("const T = __T(); const cam = { p: [%f, 206.2, -90 - %f], t: [%f, 207.4, -90], fov: 46 }; window.__camK = () => cam; await window.__step(2); T.rf(); return 1;" % (x + side, dist, x))
    shot('%s_z%d' % (tag, i)); ims.append(Image.open(D+'%s_z%d.jpg' % (tag, i)).crop((240,0,1040,720)).resize((640,576)))
S=Image.new('RGB',(640*len(ims),576))
for j,im in enumerate(ims): S.paste(im,(j*640,0))
S.save('/tmp/l2_%s.jpg' % tag, quality=88); print(S.size)
