exec(open('/root/w/n24/nlib.py').read())
LOW="return {p:[c.x-vx*8.2+rx*1.0,cy+1.15,c.z-vz*8.2+rz*1.0],t:[c.x+vx*9,cy+2.3,c.z+vz*9],fov:60};"
TOP="return {p:[c.x-1.5,cy+58-1.2*T,c.z-26],t:[c.x,cy,c.z+7],fov:44};"
# renne du jeu (mission « renne »), devant le sapin, la tête tournée vers la voiture
REN=lambda x,z,h:("{const W9=window.__W();if(!window.__REN){window.__REN=W9.renneMesh();W9.scene.add(window.__REN);}const r=window.__REN;r.position.set(%f,Math.max(0,W9.GH(%f,%f)),%f);r.rotation.y=%f;r.visible=true;window.__EX=()=>{const g=window.__REN,t=performance.now()/1000;const hd=g.children.find(o=>o.type==='Group'&&o.position.y>1.8);if(hd){hd.rotation.y=0.10*Math.sin(t*0.9);hd.rotation.x=0.05*Math.sin(t*1.7);}};}")%(x,x,z,z,h)
NOREN="if(window.__REN)window.__REN.visible=false;window.__EX=null;"
TREE="return {p:[116-0.25*T,1.7,-6.4],t:[136.2,7.0,20],fov:66};"
FACE="return {p:[c.x-fx*6.4+rx*1.9,cy+2.05-0.05*T,c.z-fz*6.4+rz*1.9],t:[131.1,2.2,11.6],fov:42-1.5*T};"
P=os.environ.get
WT=[[116,2.0,7],[123.5,1.6,5],[128.6,8,4],[133,18,4]]
def S(k,n,ev=1):
  if k=="A": return DSHOT("A","citadine",(-2.4,-78,0),12.5,[[-2.4,400]],LOW,n,vt=12.5,wait=6000,every=ev,extra=NOREN)
  if k=="B": return DSHOT("B","citadine",(-2.4,-20,0),12.5,[[-2.4,400]],TOP,n,vt=12.5,wait=6000,every=ev,extra=NOREN)
  if k=="C": return DSHOT("C","citadine",(107.5,2.4,PI/2),8.5,WT,TREE,n,vt=4,look=4,wait=6000,every=ev,extra=NOREN,keys="[[2.45,99,0,0,1]]")
  if k=="D": return DSHOT("D","citadine",(127.3,3.2,0.42),0,[[131.7,14]],FACE,n,wait=6000,every=ev,extra=REN(130.9,10.6,0.42+PI),keys="[[0,99,0,0,1]]")
if __name__=="__main__":
  out=sys.argv[1]
  sh=[S(a.split(':')[0],int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]]
  run(sh,out,w=1080,h=1920)
