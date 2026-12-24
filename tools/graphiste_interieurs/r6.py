import sys;sys.path.insert(0,'/home/user/t')
from in_ import *
H="T.scene.traverse(o=>{if(o.isMesh&&o.renderOrder===999&&o.material.depthTest===false&&o.material.map)o.material.opacity=0;});"
HQ="const T=__T(),r=T.renderer;r.setPixelRatio(2);r.setSize(innerWidth,innerHeight,false);"
CL="const T=__T(),G=T.G,v=new T.cam.position.constructor;if(G.parked&&G.parked.mesh)G.parked.mesh.visible=false;const cm=new Set();T.carMesh.traverse(o=>cm.add(o));T.scene.traverse(o=>{if(cm.has(o)||!(o.isMesh||o.isSprite)||o.isInstancedMesh)return;const m=o.material;if(!m||!m.transparent)return;o.getWorldPosition(v);if(Math.hypot(v.x-G.car.x,v.z-G.car.z)<7&&v.lengthSq()>1)o.visible=false;});return 1"
def hd(P,o): ev(HQ+"T.rf();return 1",P);shot(o,P)
for P,n in ((9001,'l'),(9002,'p')):
    ev(INIT,P);heure(P,'N');voiture(P,'citadine');print(n,dedans(P,f'/tmp/{n}_i.jpg',0,0,H));hd(P,f'/tmp/{n}_i.jpg')
    if n!='o':
        ev(CL,P);dehors(P,f'/tmp/{n}_e.jpg',0.62,6.0 if n=='l' else 6.6,1.6,38 if n=='l' else 58);
        ev(CL,P);ev(HQ+"const c=T.cam,o=c.fov;c.fov=%d;c.updateProjectionMatrix();T.rf();c.fov=o;return 1"%(38 if n=='l' else 58),P);shot(f'/tmp/{n}_e.jpg',P)
    print([l for l in errs(P).split('\n') if 'hader' in l or 'PE' in l][:3])

    if n=='l': print(ev("""const T=__T(),K=0;return (T.HAB.cur.userData.m.geometry.attributes.position.count)""",P)); dedans(P,'/tmp/l_d.jpg',-0.6,-0.2,H);hd(P,'/tmp/l_d.jpg')
