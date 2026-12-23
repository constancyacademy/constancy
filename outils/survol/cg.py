exec(open('/root/w/n24/nlib.py').read())
CLEAN0=CLEAN
CAR=os.environ.get("CAR","gt")
RST="if(!window.__cr){window.__cr=1;const W=window.__W();const o=window.__CARS&&window.__CARS['"+CAR+"'];if(o&&o.parent)W.scene.remove(o);window.__CARS={};}{const W=window.__W();W.SNC.list.forEach(q=>{q.dead=0;if(q.g)q.g.visible=true;});for(const k of ['inst','dirt','snow']){const I=W.SKID&&W.SKID[k];if(I&&I.isInstancedMesh){const Z=W.SKID.m.clone().makeScale(0,0,0);for(let i=0;i<I.instanceMatrix.count;i++)I.setMatrixAt(i,Z);I.instanceMatrix.needsUpdate=true;}}if(W.SKID)W.SKID.last=null;}"
CLEAN=RST+CLEAN0
UI="if(window.__REN)window.__REN.visible=false;window.__EX=()=>{const W=window.__W();try{W.SNW&&W.SNW.list.forEach(q=>{const g=q.g||q.m||q;if(g&&g.isObject3D)g.visible=false;});}catch(e){}};"
CH1="return {p:[c.x-vx*7.6+rx*(2.6-0.9*T),cy+1.25+0.12*T,c.z-vz*7.6+rz*(2.6-0.9*T)],t:[c.x+vx*7,cy+1.5,c.z+vz*7],fov:62};"
P=dict
DAY=360.0
def S(k,n,ev=1):
  if k=="A": return DSHOT("A",CAR,(-2.4,-92,0),17,[[-2.4,400]],CH1,n,vt=20,wait=9000,every=ev,extra=UI,dt=DAY)
  if k=="B": return DSHOT("B",CAR,(-2.6,74,0),19,[[-2.6,96],[8,110.5],[90,114]],"const wx=Math.cos(c.vh),wz=-Math.sin(c.vh);return {p:[c.x-vx*7.6+wx*(-1.6),cy+1.45,c.z-vz*7.6+wz*(-1.6)],t:[c.x+vx*3,cy+0.95,c.z+vz*3],fov:60};",n,vt=18,look=7,wait=14000,every=ev,extra=UI,keys="[[0.95,1.25,-1,0,1],[1.25,1.6,-1,1,0],[1.6,2.3,0.6,1,0]]",dt=DAY)
  if k=="C": return DSHOT("C",CAR,(52.6,-21,0),15,[[52.0,-9],[46.4,9.7],[52.5,30],[53,200]],"return {p:[50.6,0.95,22.5],t:[47.4+0.3*T,1.15,9.0],fov:50};",n,vt=16,look=5,wait=7000,every=ev,extra=UI,dt=DAY)
  if k=="D": return DSHOT("D",CAR,(92,2.4,PI/2),13,[[125,2.4],[400,2.4]],"return {p:[c.x-fx*8.2,cy+1.5,c.z-fz*8.2-0.4],t:[c.x+9,cy+4.6-0.2*T,c.z+4.5+0.8*T],fov:66};",n,vt=13,wait=7000,every=ev,extra=UI)
  if k=="E": return DSHOT("E",CAR,(398.5,-140,0),12,[[398.5,400]],"return {p:[c.x-vx*6.6-3.4,cy+1.35,c.z-vz*6.6],t:[c.x+vx*5+3.6,cy+1.35,c.z+vz*5],fov:62};",n,vt=13,wait=14000,every=ev,extra=UI)
if __name__=="__main__":
  out=sys.argv[1]
  run([S(a.split(':')[0],int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],out,w=int(os.environ.get("W",1920)),h=int(os.environ.get("H",1080)))

