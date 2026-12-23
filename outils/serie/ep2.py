exec(open('/root/w/n24/nlib.py').read())
Y=21.0
DK_="{const W=window.__W();W.G.car.jy=%f;}"%Y
# init : la voiture démarre sur le tablier de la Freeway F10
def D2(name,z0,v0,wps,camb,n,ren,keys="[]",ev=1,vt=15,pre=12):
  ex=("{const W9=window.__W();if(!window.__REN){window.__REN=W9.renneMesh();W9.scene.add(window.__REN);}window.__REN.visible=true;const I0=window.__INIT;window.__INIT=()=>{I0();W9.G.car.jy=%f;W9.G.car.pg=%f;window.__rl=null;};window.__INIT();"
      "window.__EX=()=>{const W=window.__W(),r=window.__REN;if(!window.__T0)return;const T=(performance.now()-window.__T0)/1000;const dt=window.__rl==null?0:Math.max(0,T-window.__rl);window.__rl=T;const c=W.G.car;%s;const bob=W.renneAnim(r,rv,dt);r.position.set(rx_,(c.jy||%f)+0.12+bob,rz_);r.rotation.y=Math.PI/2+(rh||0);if(r.userData.glow)r.userData.glow.material.opacity=0.65+0.35*Math.sin(T*6);};}")%(Y,Y,ren,Y)
  return DSHOT(name,"citadine",(-120,z0,PI/2),v0,wps,camb,n,vt=vt,wait=6000,every=ev,extra=ex,keys=keys,pre=pre)
BEHIND="return {p:[c.x-vx*7.4+rx*1.7,cy+1.95-0.05*T,c.z-vz*7.4+rz*1.7],t:[c.x+vx*13,cy+1.5,c.z+vz*13+1.1],fov:58};"
SIDE="return {p:[c.x+1.2-0.25*T,cy+1.55,815.6],t:[c.x+1.2,cy+1.35,804],fov:52};"
def S2(k,n,ev=1):
  if k=="A": return D2("A2",804,15.5,[[700,804]],BEHIND,n,"const rv=15.5,rx_=c.x+9.5-0.25*T,rz_=805.8+1.3*Math.sin(T*1.15+0.6),rh=-0.12*Math.cos(T*1.15+0.6)",ev=ev,vt=15.5)
  if k=="B": return D2("B2",802.6,17,[[700,802.6]],SIDE,n,"const rv=17,rx_=c.x+3.4-1.0*T,rz_=808.2,rh=0",ev=ev,vt=17)
  if k=="C": return D2("C2",804,17,[[700,804]],BEHIND.replace('cy+1.95-0.05*T','cy+1.6'),n,"const rv=17+Math.max(0,T-0.5)*16,rx_=c.x+4.5+8*Math.pow(Math.max(0,T-0.5),2),rz_=807.2-1.6*Math.min(1,Math.max(0,T-0.5)/1.5),rh=0",ev=ev,vt=20)
if __name__=="__main__":
  run([S2(a.split(':')[0],int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],sys.argv[1],w=1080,h=1920)
