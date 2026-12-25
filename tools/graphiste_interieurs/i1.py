import sys;sys.path.insert(0,'/home/user/t')
from in_ import *
P=9001
ev(INIT,P);heure(P,"N")
for c in ("coupe","suv","gt","hyper","or","minuit"): voiture(P,c)
H="T.scene.traverse(o=>{if(o.isMesh&&o.renderOrder===999&&o.material.depthTest===false&&o.material.map)o.material.opacity=0;});"
for c in sys.argv[1].split(','):
    ev("__W().G.ride={kind:'own'};return 1",P);voiture(P,c);r=ev("const B=__T().BRC;const b0=B.on;B.on=false;const G=__W().G;G.fpv=true;G.camView=3;await window.__step(4);await new Promise(r=>setTimeout(r,2200));__T().MNS.off=0;await window.__step(9);return [G.ride.kind,__T().MNS.off]",P);print(c,r)
    ev("__T().MNS.off=0;return 1",P);dedans(P,f'/tmp/I_{c}.jpg',0.04,0.16,H+"T.renderer.setPixelRatio(2);T.renderer.setSize(innerWidth,innerHeight,false)")
