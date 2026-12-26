import sys;sys.path.insert(0,'/home/user/t')
from in_ import *
import time
P=9001;ev(INIT,P);C=sys.argv[1].split(',');V=eval(sys.argv[2]) if len(sys.argv)>2 else [('N',0,0),('J',0,0),('N',.12,.34),('N',.9,.2)]
H="T.scene.traverse(o=>{if(o.isMesh&&o.renderOrder===999&&o.material.depthTest===false&&o.material.map)o.material.opacity=0;});"
last=None
for c in C:
    if c!='-': voiture(P,c)
    im=Image.new('RGB',(1690,393*((len(V)+1)//2)))
    for k,(h,y,p) in enumerate(V):
        if h!=last: heure(P,h);last=h;time.sleep(1.2)
        r=dedans(P,'/tmp/w.jpg',y,p,H+"T.renderer.setPixelRatio(1.5);T.renderer.setSize(innerWidth,innerHeight,false)");im.paste(Image.open('/tmp/w.jpg').resize((844,390)),(846*(k%2),393*(k//2)))
    im.save('/tmp/V_%s.jpg'%c,quality=90);print(c,r)
print(errs(P)[:600])
