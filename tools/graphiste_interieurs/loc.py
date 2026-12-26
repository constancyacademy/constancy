import sys;sys.path.insert(0,'/home/user/t')
from in_ import *
import time
P=9001;ev(INIT,P);voiture(P,'citadine');heure(P,sys.argv[2] if len(sys.argv)>2 else 'J')
L=eval(sys.argv[1]);im=Image.new('RGB',(1690,197*len(L)));H="T.scene.traverse(o=>{if(o.isMesh&&o.renderOrder===999&&o.material.depthTest===false&&o.material.map)o.material.opacity=0;});"
for i,(k,c,pt) in enumerate(L):
    r=ev("window.__take('%s',%s,%s);const G=__W().G;G.fpv=true;G.camView=3;await window.__step(3);const T=__T(),S=T.carMesh.userData.habScan;return [T.HAB.id,S&&S.id,S&&S.pt!=null?S.pt.toString(16):S&&S.pt]"%(k,c,'true' if pt else 'false'),P)
    dedans(P,'/tmp/w1.jpg',0.04,0.16,H+"T.renderer.setPixelRatio(1);T.renderer.setSize(innerWidth,innerHeight,false)")
    dehors(P,'/tmp/w2.jpg',a=.7,d=4.6,h=1.6)
    for x,f in ((0,'w2'),(424,'w1')): im.paste(Image.open('/tmp/%s.jpg'%f).resize((422,195)),(x+(i%2)*846,197*(i//2)))
    print(k,r)
im.crop((0,0,1690,197*((len(L)+1)//2))).save('/tmp/loc.jpg',quality=90)
print(errs(P)[-700:])
