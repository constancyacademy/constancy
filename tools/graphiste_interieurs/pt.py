import sys;sys.path.insert(0,'/home/user/t')
from in_ import *
P=9001;ev(INIT,P);heure(P,'N');ev("__T().BRC.on=false;return 1",P)
for c in ('hyper','coupe','suv'): voiture(P,c)
L=['coupe','suv','gt','minuit','or','hyper'];im=Image.new('RGB',(392*7,844))
for i,c in enumerate(L):
    voiture(P,c);dedans(P,'/tmp/w.jpg',0,0,"T.MNS.off=0;T.renderer.setPixelRatio(1);T.renderer.setSize(innerWidth,innerHeight,false)");im.paste(Image.open('/tmp/w.jpg').resize((390,844)),(392*i,0))
print(ev("const f=document.getElementById('xFrost');if(f){f.style.display='';f.style.setProperty('visibility','visible','important');}__T().XWS.f0=performance.now();const G=__W().G;G.fpv=false;G.camView=0;await window.__step(2);G.fpv=true;G.camView=3;await window.__step(2);return [f&&f.style.opacity,__T().XWS.on,__T().HAB.id]",P));shot('/tmp/w.jpg',P);im.paste(Image.open('/tmp/w.jpg').resize((390,844)),(392*6,0))
im.resize((1372,422)).save('/tmp/pt.jpg',quality=90)
