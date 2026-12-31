# « Le même test, en série » épisode 2 (01.01 · 7h) : « Elle part en dernier. » · avenue des arches, 5 voitures, 400 m, départs décalés
# 1) phys <dossier> : chaque voiture roule seule, plein gaz, vraie physique du jeu → lg_<voiture>.json
# 2) prise : les cinq trajets enregistrés sont rejoués ensemble, chacun avec son retard
exec(open('/root/rushes/outils/serie/ep41.py').read().split('\nif __name__')[0])
import time
KS=["citadine","coupe","gt","hyper","nacre"]; LX={"citadine":2.7,"coupe":5.5,"gt":-5.5,"hyper":-2.7,"nacre":0.0}
ZA,ZF=float(E_("ZA","-316")),float(E_("ZF","84"))
FULLG="window.__auto=(G)=>{if(!window.__T0){G.car.v=0;return {fwd:0,side:0};}return {fwd:1,side:0};};"
LOGP="if(window.__lT!==window.__T0){window.__lT=window.__T0;window.__LT=[];}if(window.__T0){const m=window.__CARS[window.__W().P.car];window.__LT.push([+((performance.now()-window.__T0)/1000).toFixed(4),+c.x.toFixed(3),+c.z.toFixed(3),+c.v.toFixed(3),+c.h.toFixed(4),+m.position.y.toFixed(4),+m.rotation.x.toFixed(4),+m.rotation.z.toFixed(4)]);}"
def PHYS(k,n): return DSHOT("P_"+k,k,(LX[k],ZA,0),0,[[LX[k],9000]],LOGP+T_("c.x+3,2.2,c.z-8","c.x,1,c.z+6","60"),n,vt=999,wait=3000,every=999999,extra=OFF+KO+FULLG,pre=1,look=5)
if __name__=="__main__" and sys.argv[1]=="phys":
  O=sys.argv[2]
  for k in (sys.argv[3].split(',') if len(sys.argv)>3 else KS):
    run([PHYS(k,int(E_("N","1000")))],O,w=540,h=960); L=run([],O,w=540,h=960,ev="(()=>window.__LT)()",name="zz_l%d"%time.time_ns()); json.dump(L,open(O+"/lg_%s.json"%k,"w"))
    f=[q for q in L if q[2]>=ZF]; print(k,len(L),L[0],L[-1],"ligne",f and f[0],flush=True)
if __name__=="__main__" and sys.argv[1]=="vue": # repérage : vue <dossier> px,py,pz tx,ty,tz fov
  p,t,f=sys.argv[3:6]; run([DSHOT("vue%s"%E_("NM","0"),"citadine",(LX["citadine"],float(E_("VZ","-300")),0),0,[[LX["citadine"],9000]],T_(p,t,f),1,vt=999,wait=int(E_("W9","5000")),every=1,extra=OFF+KO,pre=6,look=5)],sys.argv[2],w=540,h=960)

# ---------- la course : R = temps de course, chaque voiture avance de son trajet enregistré, décalé de son retard
RET=json.loads(E_("RET",'{"citadine":0,"coupe":1.8,"gt":3.0,"hyper":3.8,"nacre":5.7}')); PD=E_("PD","/root/w/t42/p")
def RACE():
  D={k:[[q[2],q[3],q[5],q[6],q[7]] for q in json.load(open(PD+"/lg_%s.json"%k)) if q[2]<ZF+float(E_('APRES','260'))] for k in KS}
  return ("window.__RC=%s;window.__RET=%s;window.__RLX=%s;"%(json.dumps(D,separators=(',',':')),json.dumps(RET),json.dumps(LX))
   +"window.__RP=(k,R)=>{const L=window.__RC[k],u=(R-window.__RET[k])*60-1;if(u<=0)return L[0].map((a,i)=>i==0?%g:(i==1?0:a));const i=Math.min(L.length-2,Math.floor(u)),f=Math.min(1,u-i);return L[i].map((a,j)=>a+(L[i+1][j]-a)*f);};"%ZA)
ADD="{const W=window.__W();for(const k of ['coupe','gt','hyper','nacre']){let m=window.__CARS[k];if(!m){m=W.makeCar(W.CARS.find(c=>c.id==k));window.__CARS[k]=m;}if(!m.parent)W.scene.add(m);m.__hid=1;delete m.visible;m.visible=true;m.traverse(o=>{o.frustumCulled=false;});}}"
NAC="{const U=window.__CARS.nacre;U.traverse(q=>{const u=q.userData&&q.userData.nacre;if(u){if(u.trail)u.trail.mesh.material.visible=false;if(u.bm)u.bm.forEach(b=>{b.visible=false;});if(u.halo)u.halo.visible=false;if(u.pool)u.pool.visible=false;}});}"
def COURSE(name,cam_,n,ev,r0,body=""):
  pose=("const R=T+%g,Q={};for(const k in window.__RET){const q=window.__RP(k,R);Q[k]={x:window.__RLX[k],z:q[0],v:q[1]};if(k==='citadine')continue;const m=window.__CARS[k];m.position.set(window.__RLX[k],q[2],q[0]);m.rotation.set(q[3]*(k==='nacre'?0:%s),0,q[4]*0.1);"
   "const a=(q[0]-(%g));m.traverse(o=>{if(!o.layers.mask)o.layers.set(0);if(/^wheel/.test(o.name||''))o.rotation.x=a/(o.userData.r||0.38);});}")%(r0,E_("RX","1"),ZA)
  aut="window.__auto=(G)=>{const c=G.car;if(!window.__T0){c.v=0;return {fwd:0,side:0};}const T=(performance.now()-window.__T0)/1000,q=window.__RP('citadine',T+%g-1/60);c.x=window.__RLX.citadine;c.z=q[0];c.v=q[1];c.h=c.vh=0;return {fwd:q[1]>0?1:0,side:0};};"%r0
  z0=ZA
  lab="if(window.__lB!==window.__T0){window.__lB=window.__T0;window.__LB=[];}const SS=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u);},tn=R-window.__RET.nacre;"
  cam_=cam_.replace("return {","const RR={",1)+"if(window.__T0)window.__LB.push([+R.toFixed(4),RR.p.map(a=>+a.toFixed(3)),RR.t.map(a=>+a.toFixed(3)),+RR.fov.toFixed(2),window.__RET&&Object.keys(Q).map(k=>+Q[k].z.toFixed(2))]);return RR;"
  js=RACE()+ADD+CGTM+aut
  s=DSHOT(name,"citadine",(LX["citadine"],z0,0),0,[[LX["citadine"],9000]],pose+PHC41+MIR+PNE+CGTM+COLG+NAC+body+lab+cam_,n,vt=999,wait=int(E_("W9","8000")),every=ev,extra=OFF+js,pre=int(E_("PRE","6")),look=5)
  if E_('FPS'): s['fps']=float(E_('FPS'))
  return s
N_="Q.nacre"
COLG="window.__W().meMesh.traverse(q=>{const a=q.material&&q.material.userData&&q.material.userData.u;if(a&&a.cCut)a.cCut.value.w=1;});"
CGTM=CGT.replace("W.meMesh.visible=false;","W.meMesh.visible=true;")  # le conducteur de la voiture à 0 $ reste visible (refus du • Marketeur, V1)
CAMC={
 # derrière la dernière partie : recule au démarrage, se rapproche dans la remontée
 "A":"const dd=10.6-2.9*SS(R/5.2)+2.2*SS(tn/1.1)-3.4*SS((tn-2)/4.4);"+T_("Q.nacre.x+2.1-1.4*SS(R/5.4)+0.35*Math.sin(R*0.55),2.35-0.35*SS((tn-1)/4),Q.nacre.z-dd","Q.nacre.x+0.5-0.35*SS(R/5.4),1.35,Q.nacre.z+8","62+13*SS(tn/4.5)"),
 "B":T_(E_("BP","0.9,0.8,%g"%(ZA+17)),E_("BT","0.15,1.5,%g"%ZA),E_("BF","58")),                    # de face, au ras de la neige
 "G":T_(E_("GP","-0.3,1.05,Q.hyper.z+9.6-1.1*T"),E_("GT","-1.5,2.0,Q.hyper.z-14"),E_("GF","50")),   # de face devant la 180 000 $, la dernière arrive derrière
 "R":T_(E_("RP","1.5-0.9*SS(T/3.4),0.95+0.25*SS(T/3.4),Q.nacre.z+7.2+2.6*SS(T/3.4)"),E_("RT","0.35,3.0,Q.nacre.z-9"),E_("RF","56")),   # après la ligne, de face, les autres disparaissent derrière
 "T":T_(E_("TP","0.9,1.7+0.25*T,86"),E_("TT","0,3.6,130"),E_("TF","58")),
 "L":T_(E_("LP","1.5,1.05,119"),E_("LT","0.25,3.0,84"),E_("LF","41"))}
if __name__=="__main__" and sys.argv[1]=="prise": # prise <dossier> cam:n:every:r0 …
  O=sys.argv[2]
  for a in sys.argv[3:]:
    c,n,ev,r0=a.split(':'); run([COURSE("C%s%s_%s"%(c,E_("SX",""),r0),CAMC[c],int(n),int(ev),float(r0))],O,w=int(E_("W","1080")),h=int(E_("H","1920")))
    json.dump(run([],O,w=int(E_("W","1080")),h=int(E_("H","1920")),ev="(()=>window.__LB)()",name="zz_b%d"%time.time_ns()),open(O+"/cam_%s%s_%s.json"%(c,E_("SX",""),r0),"w"))
