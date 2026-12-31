# 01.01 · 17h : « Ils reculent tous. » (situation étrange, 1re partie) · rue x=56, tous les taxis passent en marche arrière
# vrai jeu V310.324, taxis et conducteurs du jeu, placés pour la prise (mise en scène) · la réponse (T-Rex) = 2.1 à 7h
exec(open('/root/rushes/outils/serie/ep37.py').read().rsplit('if __name__',1)[0])
SEC="if(window.__WX){window.__WX.rain=0;window.__WX.target=0;window.__WX.wet=0;}W.G.wxForce=0;"
PHC="{const m=%s;if(m&&!m.__phc){m.__phc=1;m.traverse(q=>{if(q.isSprite&&q.position.z>1){q.position.y=0.89;q.position.z=1.84;q.scale.set(0.75,0.6,1);q.material.color.setHex(0xffe2b8);}});}}"%ME
LOOKS=["{shirt:0x2f6a4a,print:0x2f6a4a,pants:0x20242e,shoes:0x101014,hair:0x1a1a1a,skin:0xc68a5e,full:true}","{shirt:0xd8a21a,print:0xd8a21a,pants:0x20242e,shoes:0x101014,hair:0x3a2015,skin:0xe0b08a,full:true}",
 "{shirt:0x8a2f3a,print:0x8a2f3a,pants:0x20242e,shoes:0x101014,hair:0x55555c,skin:0xf0c8a4,full:true}","{shirt:0x2b4a8c,print:0x2b4a8c,pants:0x20242e,shoes:0x101014,hair:0x1a1a1a,skin:0x8a5a3a,full:true}"]
# flotte : V[i] = [modèle, x(T), z(T), vitesse, cap] ; conducteur assis, feux de recul blancs et feux rouges à l'arrière, phares à l'avant
def FLOTTE(V,seat="[0.4,-0.18,0.1]"):
  init="{const W9=window.__W();window.__FLT=window.__FLT||{};for(const k in window.__FLT){const q=window.__FLT[k];q.m.visible=false;q.h.visible=false;}"
  for i,(mod,x,z,v,h) in enumerate(V):
    key="%s_%d"%(mod,i)
    init+=("{let q=window.__FLT['%s'];if(!q){const m=W9.makeCar({id:'trafic',color:0xffffff},{model:'%s',keepPaint:true}),h=W9.makeHuman(%s);W9.scene.add(m);W9.scene.add(h);h.userData.manual=true;q=window.__FLT['%s']={m,h};h.traverse(o=>{o.frustumCulled=false;const a=o.material&&o.material.userData&&o.material.userData.u;if(a&&a.cCut)a.cCut.value.w=1;});}for(const o of [q.m,q.h]){o.__hid=1;delete o.visible;o.visible=true;if(!o.parent)W9.scene.add(o);}W9.setClip(q.h,'Driving_Loop',1);}"%(key,mod,LOOKS[i%4],key))
  init+="}"
  body=""
  for i,(mod,x,z,v,h) in enumerate(V):
    c="window.__FLT['%s_%d'].m"%(mod,i)
    body+=("{const q=window.__FLT['%s_%d'],m=q.m,x=%s,z=%s,h=%s;m.position.set(x,Math.max(0,W.GH(x,z)),z);m.rotation.set(0,h,0);m.traverse(o=>{if(!o.layers.mask)o.layers.set(0);});try{W.spinWheels(m,%s,0,1/60);}catch(e){}"
     "const s=%s;q.h.position.set(x+s[0]*Math.cos(h)+s[2]*Math.sin(h),m.position.y+s[1],z-s[0]*Math.sin(h)+s[2]*Math.cos(h));q.h.rotation.set(0,h,0);}")%(mod,i,x,z,h,v,seat)
    body+=FL("__fv",c,E_("PAV","[[0.7,0.78,2.3],[-0.7,0.78,2.3]]"),"0xfff1d8","0.95")+FL("__fr",c,E_("PAR","[[0.72,0.86,-2.32],[-0.72,0.86,-2.32]]"),"0xff2a1c","0.95")+FL("__fb",c,E_("PAB","[[0.5,0.72,-2.34],[-0.5,0.72,-2.34]]"),"0xffffff","0.8")
    body+="{const m=%s,dz=(W.camera.position.z-m.position.z)*Math.cos(m.rotation.y)+(W.camera.position.x-m.position.x)*Math.sin(m.rotation.y);m.__fv.forEach(s=>{s.visible=dz>2;});m.__fr.forEach(s=>{s.visible=dz<-2;});m.__fb.forEach(s=>{s.visible=dz<-2;});}"%c
  return init,body
TX="car_taxi3"; HR="Math.PI"   # cap -z (comme nous), mais ils viennent vers nous : marche arrière
def Z43(k,st,v,V,cam,n,ev,body="",keys="[]",wps=None,vt=None,extra=""):
  i,b=FLOTTE(V); return D5(k,st,v,wps or [[st[0],st[1]-900]],cam,n,ev,vt=vt or v,keys=keys,wait=int(E_("WT","6000")),pre=int(E_("PR","6")),extra=HIDE+i+extra+EX(C9+COLG+SEC+RW+PHC+b+body))
S={}
VA=[(TX,"55.7","-15+16*T","-16",HR),(TX,"52.2","-24+17*T","-17",HR),(TX,"60.0-4.1*(u=>u*u*(3-2*u))(Math.max(0,Math.min(1,(T-0.35)/0.8)))","-31+14.5*T","-14.5",HR),(TX,"52.4","-43+17*T","-17",HR),(TX,"55.9","-50+16*T","-16",HR)]
S["A"]=lambda n,ev:Z43("A",(60,8,PI),7,VA,T_(E_("P","c.x-1.35,1.95,c.z+7.4"),E_("T","c.x-1.2,1.35,c.z-10"),E_("F","62")),n,ev)
S["A2"]=lambda n,ev:Z43("A2",(60,30,PI),7,VA,T_(E_("P","57.9,0.75,3.4-0.5*T"),E_("T","56.3,1.45,-20"),E_("F","58")),n,ev)
VB=[("car_police3","55.4","-27+16*T","-16",HR),(TX,"52.0","-31+16.5*T","-16.5",HR),(TX,"55.6","-44+16*T","-16",HR)]
S["B"]=lambda n,ev:Z43("B",(60,40,PI),6,VB,T_(E_("P","58.0,1.05,-4-0.6*T"),E_("T","56.0,1.35,-26"),E_("F","50")),n,ev)
VC=[(TX,"55.3","c.z+7+9*T","-16",HR),(TX,"52.6","c.z+20+9*T","-16",HR),(TX,"55.5","c.z-9+15*T","-16",HR)]
S["C"]=lambda n,ev:Z43("C",(60,20,PI),7,VC,T_(E_("P","c.x-1.5,1.4,c.z-5.9-0.2*T"),E_("T","c.x-0.2,1.5,c.z+3"),E_("F","54")),n,ev)
# D : trois passants arrivent en courant, il freine
RUN=lambda v,L,x,z:HUMX(v,L,E_("CLP","Jog_Fwd_Loop"),x,"0.02",z,"0")
S["D"]=lambda n,ev:Z43("D",(60,14,PI),7,[(TX,"52.4","-60+17*T","-17",HR)],T_(E_("P","c.x-1.35,2.0,c.z+7.4"),E_("T","c.x-1.15,1.3,c.z-10"),E_("F","61")),n,ev,keys="[[%s,99,0,-1,0]]"%E_("KB","1.0"),
  extra=RUN("__HU2",LOOKS[0],"56.4","-8")+RUN("__LI2",LOOKS[2],"57.6","-14")+RUN("__HUM",LOOKS[3],"54.4","-11"),body="window.__HU2.position.set(56.3,0.02,-10+5.4*T);window.__LI2.position.set(57.5,0.02,-17+5.6*T);window.__HUM.position.set(54.2,0.02,-13+5.2*T);if(c.v<0)c.v=0;")
# E : vu d'en haut, quelque chose s'approche pas à pas
S["E"]=lambda n,ev:Z43("E",(60,0,PI),0,[],"const pas=T*1.35,kp=Math.floor(pas),fp=pas-kp,av=(kp+Math.min(1,fp*1.7))/1.35,ch=Math.exp(-fp*7)*0.16*Math.sin(fp*60);"+T_(E_("P","c.x-2.6+0.35*Math.sin(pas*3.14),10.2-0.95*av+ch+0.35*Math.sin(Math.min(1,fp*1.7)*3.14),c.z-15.5+2.5*av"),E_("T","c.x-0.1-0.1*av,1.6-0.2*av,c.z+5.5-1.45*av"),E_("F","60")),n,ev,keys="[[0,99,0,0,1]]",vt=8)
if __name__=="__main__" and len(sys.argv)>2:
  run([S[a.split(':')[0]](int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
