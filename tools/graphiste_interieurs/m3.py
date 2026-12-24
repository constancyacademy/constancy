import sys;sys.path.insert(0,'/home/user/t')
from in_ import *
print(ev("""const T=__T(),W=__W(),G=T.G;const m=T.MNS.h[0].children[0].material,r=[m.map.image.width,m.normalMap.image.width];
const vis=()=>[T.MNS.g.visible,T.HAB.id,T.HAB.cur.visible,T.HAB.hood.visible];r.push(vis());G.fpv=false;G.camView=0;await window.__step(3);r.push(vis());G.fpv=true;G.camView=3;await window.__step(3);r.push(vis());W.P.car='nacre';W.setCarW('nacre');await window.__step(6);r.push(vis());r.push(T.NCK&&T.NCK.visible);W.P.car='citadine';W.setCarW('citadine');await window.__step(6);r.push(vis());return r""",9002))
