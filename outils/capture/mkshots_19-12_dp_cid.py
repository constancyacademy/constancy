exec(open('/root/w/po/po.py').read())
# devineprix3_b1 : la Constancy City (nacre) seule, de nuit, avenue des arches (cap +z), « Tu dis combien ? »
LX=-2.4; Z0=-70
PA={"x":LX,"z":Z0,"r":0,"g":[["L",600]]}
V=float(os.environ.get("V","15"))
MK=("{const W9=window.__W();[window.__P1,window.__P2,window.__SUV,window.__BEAM].forEach(o=>{if(o){Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});if(window.__TXI){window.__TXI.position.set(0,-80,0);}}")
SIM=("const W7=window.__W();const PA=%s;const V=%f;const nm='';"
 "const put=(g,P,s,v,brk)=>{const q=window.__PATH(P,s);const a=window.__PATH(P,s+1.35),b=window.__PATH(P,s-1.35);const y=window.__DKH(q[0],q[1],nm),ya=window.__DKH(a[0],a[1],nm),yb=window.__DKH(b[0],b[1],nm);g.rotation.order='YXZ';g.position.set(q[0],Math.max(y,(ya+yb)/2),q[1]);g.rotation.set(-Math.atan2(ya-yb,2.7),q[2],0);if(window.__lt!=null&&T>window.__lt)W7.spinWheels(g,v,0,T-window.__lt);try{W7.brakeLights(g,brk);}catch(e){}return [q[0],g.position.y,q[1],q[2]];};"
 "const sm=V*T+20;const me=put(window.__ME,PA,sm,V,false);window.__lt=T;const cx=me[0],cy=me[1],cz=me[2];")%(json.dumps(PA),V)
# A : 3/4 avant bas, caméra qui recule devant la voiture (plein cadre)
CA="return {p:[cx-2.6+0.3*T,cy+0.85,cz+5.6+0.4*T],t:[cx+0.2,cy+0.75,cz],fov:50};"
# B : caméra qui passe au-dessus (contre-plongée vers plongée) sur le côté
CB="const k=T-2.0;return {p:[cx+8.5,cy+1.1+1.8*k,cz+1.5-1.2*k],t:[cx,cy+0.55,cz+0.3],fov:64};"
# C : de dos, drone bas sous les arches, la voiture s'éloigne
CC="const k=T-3.8;return {p:[cx+0.3,cy+2.4+0.4*k,cz-7.5-1.5*k],t:[cx,cy+0.9,cz+6],fov:56};"
S_={"A":CA,"B":CB,"C":CC}
D={}
DT=int(os.environ.get("DT","840"))
HIDEFX="{const g=window.__ME;if(g&&g.userData.nacre){const U=g.userData.nacre;U.em=[];['fx','pool','beams','halo','haloS','under','trail','tr'].forEach(k=>{const o=U[k];(Array.isArray(o)?o:[o]).forEach(q=>{if(q&&q.isObject3D&&!q.__h){q.__h=1;Object.defineProperty(q,'visible',{configurable:true,get:()=>false,set:()=>{}});}});});}}"
if __name__=="__main__":
  out=sys.argv[1]; Wd=int(sys.argv[2])
  sh=[PSHOT("w0",SIM+CA,D,2,pre=3,extra=MK,dt=DT,cid=os.environ.get("CID","nacre"),wait=3000)]
  for a in sys.argv[3:]:
    q=a.split(':'); k=q[0]; t0=float(q[1]); n=int(q[2]); ev=int(q[3]) if len(q)>3 else 1
    sh.append(PSHOT(k+"_%03d"%int(round(t0*100)),SIM+S_[k],D,n,t0=t0,every=ev,extra=MK+("" if os.environ.get("FX") else HIDEFX),dt=DT,cid=os.environ.get("CID","nacre"),pre=int(os.environ.get("PRE","14"))))
  print(run(sh,out,w=Wd,h=Wd*16//9))
