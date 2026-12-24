import sys;sys.path.insert(0,'/home/user/t')
from in_ import *
import time
P=9001;ev(INIT,P);ev("__T().HAB.on=true;return 1",P);heure(P,"N");C=sys.argv[1].split(',')
S=[('pluie',"W.WX.rain=1;W.WX.target=1;G.car.v=12;"),('choc',"W.WX.rain=0;W.WX.target=0;__X().crash(22);"),('gauche',"G.car.v=0;G.lookYaw=1.0;"),('droite',"G.lookYaw=-1.0;G.lookPitch=0.15;"),('braque',"G.lookYaw=0;G.lookPitch=0.2;G.wRot=1.9;"),('peinture',"G.lookPitch=0.1;__X().advGad('g21');W.P.gadCol=Object.assign(W.P.gadCol||{},{g21:%d});__X().GSHOP.dirtyCar=true;")]
im=Image.new('RGB',(424*len(S),197*len(C)))
for j,c in enumerate(C):
    voiture(P,c)
    for i,(n,js) in enumerate(S):
        if '%d' in js: js=js%(j+1)
        r=ev("const T=__T(),W=__W(),G=W.G;G.camView=3;G.fpv=true;T.renderer.setPixelRatio(1);T.renderer.setSize(innerWidth,innerHeight,false);%sawait window.__step(%d);if(%s){G.wRot=1.9;T.rf();}return [T.HAB.on,T.HAB.id,T.HAB.pt]"%(js,8 if n=='pluie' else 3,'true' if n=='braque' else 'false'),P);shot('/tmp/z.jpg',P);im.paste(Image.open('/tmp/z.jpg').resize((422,195)),(424*i,197*j));print(c,n,r)
im.save('/tmp/t4.jpg',quality=88)
print([l for l in errs(P).split('\n') if not any(k in l for k in ('resized','flatShading','toNonIndexed'))][-8:])
