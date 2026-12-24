import sys;sys.path.insert(0,'/home/user/t')
from in_ import *
H="T.scene.traverse(o=>{if(o.isMesh&&o.renderOrder===999&&o.material.depthTest===false&&o.material.map)o.material.opacity=0;});"
CFG=eval(sys.argv[1]) if len(sys.argv)>1 else [('N',0,0),('N',1.0,0),('N',2.2,0),('N',-2.2,0),('N',0,1),('J',0,0)]
car=sys.argv[2] if len(sys.argv)>2 else 'citadine'
def go(P,k,rot,ac):
    o=f'/tmp/h_{P}_{k}.jpg'
    r=ev("""const T=__T(),G=T.G,r=T.renderer;%s G.camView=3;G.fpv=true;G.lookYaw=0;G.lookPitch=0;await window.__step(2);T.XWS.f0=performance.now()-(%d?1900:9e5);T.BRC.ok=%d;T.MNS.off=%d;for(let i=0;i<2;i++){G.wRot=%f;G.wVel=0;await window.__step(1);}r.setPixelRatio(2);r.setSize(innerWidth,innerHeight,false);T.rf();return [T.MNS.p,!!T.MNS.g,T.MNS.g&&T.MNS.g.visible,G.wRot,T.MNS.age,T.MNS.off]"""%(H,ac,ac,ac,rot),P);shot(o,P);return r
for P in (9001,9002):
    ev(INIT,P);h0=''
    for k,(h,rot,ac) in enumerate(CFG):
        if h!=h0: heure(P,h)
        if not k: voiture(P,car);dedans(P,'/tmp/z.jpg');import time;time.sleep(3)
        h0=h;print(P,k,go(P,k,rot,ac))
    print([l for l in errs(P).split('\n') if 'hader' in l or 'PE' in l or 'mains' in l or 'habit' in l][:4])
n=len(CFG);im=Image.new('RGB',(1500,((n+1)//2)*347+520*0+ 560))
for k in range(n):
    im.paste(Image.open(f'/tmp/h_9001_{k}.jpg').resize((745,344)),(750*(k%2),347*(k//2)));im.paste(Image.open(f'/tmp/h_9002_{k}.jpg').resize((248,537)),(250*k,((n+1)//2)*347+5))
im.save('/tmp/x.jpg')
