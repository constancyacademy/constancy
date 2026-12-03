import sys,json
src=open('/home/claude/rushes/outils/capture/mkshots_feu_b1.py').read().split('NEAR=""')[0].replace('DT=690','DT=840')
exec(src)
exec(open('/root/w/fe/fx.py').read())
from h import run
HP="{const W6=window.__W();const H=o=>{if(o&&o.isObject3D&&!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}};W6.scene.traverse(o=>{const u=o.userData;if(!u||!(u.q||u.lL||u.headB))return;if(o===W6.meMesh)return;H(o);});(W6.WALKERS||[]).forEach(w=>{if(w&&w.h)H(w.h);});(W6.peds||[]).forEach(p=>{H(p&&p.mesh);});try{W6.meMesh&&H(W6.meMesh);}catch(e){}}"
NOGAMEFX="{try{const W5=window.__W();const b=W5.destBeacon;if(b&&!b.__hb){b.__hb=1;Object.defineProperty(b,'visible',{configurable:true,get:()=>false,set:()=>{}});}}catch(e){}}{const W6=window.__W(),F=W6.FIRE;try{(F.smoke||[]).forEach(q=>{if(q.s&&!q.s.__h){q.s.__h=1;Object.defineProperty(q.s,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}catch(e){}}"
WIN=[[-4.0,10.4,1.3,1.0],[-0.8,10.6,1.3,1.15],[2.4,10.4,1.3,1.0],[4.8,10.6,1.2,1.1],[-2.4,7.4,1.2,0.85],[1.6,7.4,1.2,0.8]]
SMK=[[-1,12.5,6],[2,13,6],[0,14,8],[4,12.5,4]]
def FFP(o=0.0): return "window.__FFP=%s;window.__FFO=%f;"%(json.dumps({"win":WIN,"sm":SMK,"wind":1.4,"li":2.4,"z0":-0.9}),o)
def cam2(p,t,fov,tO=4.0):
  x,y,z=p; tx,ty,tz=t
  return ("const W6=window.__W(),sp=window.__SP;window.__FFU&&window.__FFU(T+(%f));return {p:[sp.dx+(%s),%s,sp.dz+sp.side*(%s)],t:[sp.dx+(%s),%s,sp.dz+sp.side*(%s)],fov:%s};")%(tO,x,y,z,tx,ty,tz,fov)
P={}
P["F1"]=(cam2(("22-7*T","3.5+0.5*T","10"),("1","10","-1"),52),setup(truck="false"))
P["F2"]=(cam2(("1.5+0.4*T","1.6","5.5-0.5*T"),("0.5","11","-1"),68),setup(truck="false"))
P["F3"]=(cam2(("34-1.5*T","3.2","10.5"),("2","9","-1"),60),setup(truck="false"))
P["F4"]=(cam2(("-16+2*T","2","14"),("0","18+2*T","-2"),60),setup())
P["F6"]=(cam2(("-9+2.2*T","3.2","12.5"),("0.5","11.5","-1"),48),setup(truck="false"))
P["F5"]=(cam2(("-30+8*T","6","13"),("0","10","-1"),56),setup())
NN={"F1":100,"F2":88,"F3":92,"F4":108,"F6":75}
if __name__=="__main__":
  sel=sys.argv[2].split(','); n=int(sys.argv[3]); w=int(sys.argv[4])
  sh=[]
  b0,j0=P['F1']; w0=shot('warm',b0,dayT=840,n=1,wait=20000,js=j0); w0['fps']=60; w0['far']=20000; sh.append(w0)
  for k in sel:
    body,j=P[k]; s=shot(k,body,dayT=840,n=(NN.get(k,n) if n>1 else n),wait=2500,js=j+HP+NOGAMEFX+FFX+FFP()); s["fps"]=60; s["far"]=20000; s["pre"]=3; sh.append(s)
  print(run(sh,sys.argv[1],w=w,h=w*16//9,wait=True))
