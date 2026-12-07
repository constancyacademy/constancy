import sys
exec(open('/root/w/zp/j4.py').read().split('if __name__')[0])
exec(open('/root/w/zp/ct.py').read())
# citerne_fuite_b3 : une seule chronologie continue (temps citerne Tc = temps du réel + OFS), fuite de gaz visible,
# feux stop, GT qui remonte la citerne par la voie du milieu, freinage vu de côté caméra fixe, fin en morceaux de 1 s qui bougent
NOPL="{if(window.__PL){const m=window.__PL.mesh;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
NOLN="{const m=window.__LN;if(m)Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}"
NOFW="{const F=window.__FW;if(F&&F.pts)F.pts.visible=false;}"
X0=-170.0; V=13.0; Z=-52.4; ZG=-56.2; RY="Math.PI/2"
OFS=2.0          # Tc = r + OFS
TS=5.3; DB=0.7   # freinage citerne (r 3,3 -> 4,0)
TSG=TS+0.15; DBG=0.75
LE=6.1           # fin de la fuite (r 4,1, « Il coupe la fuite. »)
GA=3.2; GB=5.1; O0=-17.0; O1=1.8   # la GT remonte (r 2,2 -> 3,1)
PB=("{const X5=window.__X();if(!window.__PB){const m=new THREE.Mesh(new THREE.CircleGeometry(1,28),new THREE.MeshBasicMaterial({color:0x6b5a3a,transparent:true,opacity:0.6,depthWrite:false}));m.rotation.x=-Math.PI/2;m.renderOrder=1;X5.scene.add(m);window.__PB=m;}}")
# feux stop + nuage de gaz (sprites normaux blanc-lilas)
BLG=("{const X5=window.__X();if(!window.__BLT&&window.__CTG){window.__BLT=1;const g=window.__CTG;window.__BL={m:[],s:[]};"
 "const c=document.createElement('canvas');c.width=c.height=64;const x2=c.getContext('2d');const gr=x2.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,90,80,1)');gr.addColorStop(0.35,'rgba(255,30,30,0.55)');gr.addColorStop(1,'rgba(255,0,0,0)');x2.fillStyle=gr;x2.fillRect(0,0,64,64);"
 "const tx=new THREE.CanvasTexture(c);[0.85,-0.85].forEach(x=>{const m=new THREE.Mesh(new THREE.BoxGeometry(0.38,0.24,0.06),new THREE.MeshBasicMaterial({color:0x5a0808}));m.position.set(x,1.02,-4.33);g.add(m);window.__BL.m.push(m);"
 "const s=new THREE.Sprite(new THREE.SpriteMaterial({map:tx,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));s.position.set(x,1.02,-4.5);s.scale.setScalar(1.6);g.add(s);window.__BL.s.push(s);});"
 "const c2=document.createElement('canvas');c2.width=c2.height=128;const y2=c2.getContext('2d');const g2=y2.createRadialGradient(64,64,0,64,64,64);g2.addColorStop(0,'rgba(245,240,255,0.95)');g2.addColorStop(0.45,'rgba(225,215,250,0.55)');g2.addColorStop(1,'rgba(210,200,245,0)');y2.fillStyle=g2;y2.fillRect(0,0,128,128);"
 "const gt=new THREE.CanvasTexture(c2);window.__GAS=[];for(let k=0;k<40;k++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:gt,transparent:true,depthWrite:false,color:0xe4dcff}));s.frustumCulled=false;s.renderOrder=3;X5.scene.add(s);window.__GAS.push(s);}"
 "window.__SMK=[];for(let k=0;k<16;k++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:gt,transparent:true,depthWrite:false,color:0xb8b4c0}));s.frustumCulled=false;s.renderOrder=3;X5.scene.add(s);window.__SMK.push(s);}}}")
def CT3(te):
  s=CTPOS(X0,V,Z,RY,TS=TS,DB=DB,TE=te)
  # nez qui plonge, flaque qui s'étale sous l'arrière une fois arrêtée
  s+=("{const _e=Tc-_TS;let pa=0;if(_e>0&&_e<=_DB){pa=0.05*Math.min(1,_e/0.12);}else if(_e>_DB){const r=_e-_DB;pa=0.05*Math.exp(-r*4.5)*Math.cos(r*12);}gC.rotation.x=pa;"
      "const pb=window.__PB;const ps=_e<=0?0:Math.min(3.4,0.5+1.4*Math.max(0,_e-0.15));if(ps<=0){pb.visible=false;}else{pb.visible=true;const bx=tx-_D*3.6;pb.position.set(bx,W8c.GH(bx,tz)+0.05,tz+0.2);pb.scale.set(ps,ps*0.75,1);}}")
  # feux stop : veilleuse avant le freinage, plein rouge dès le freinage
  s+=("{const B=window.__BL;const on=Tc>=_TS;B.m.forEach(m=>m.material.color.setHex(on?0xff2a2a:0x5a0808));B.s.forEach(q=>{q.material.opacity=on?1.0:0.28;q.scale.setScalar(on?2.4:1.3);});}")
  # gaz : un jet par 0,035 s à l'arrière de la cuve, jusqu'à LE
  s+=("{const G=window.__GAS;const LE=%f;const dt=0.03,life=1.15;const _vs=(u)=>u<=_TS?_V:Math.max(0,_V*(1-(u-_TS)/_DB));const k0=Math.floor(Tc/dt);"
      "G.forEach((q,j)=>{const k=k0-j;const tk=k*dt;const age=Tc-tk;if(tk<0||tk>LE||age<0||age>life){q.visible=false;return;}q.visible=true;"
      "const v0=_vs(tk)-7.5;const xb=%f+_D*_xs(tk)-_D*4.3;const dx=v0*(1-Math.exp(-age*2.6))/2.6;const sp=(_h(k*1.7)-0.5);"
      "q.position.set(xb+_D*dx,W8c.GH(xb,tz)+1.45+0.75*age+0.35*sp,tz+(_h(k*3.1)-0.5)*0.4+sp*1.6*age);q.scale.setScalar(0.8+3.4*age+0.5*_h(k));"
      "q.material.opacity=0.6*Math.pow(1-age/life,1.1)*Math.min(1,age/0.07);q.material.rotation=_h(k*5.3)*6.28;});}")%(LE,X0)
  # fumée des pneus pendant le freinage (6 roues), petite et brève
  s+=("{const S=window.__SMK;S.forEach((q,j)=>{const w=j%%4,k=Math.floor(j/4);const wz=[3.1,-0.5,-2.6,3.1][w];const tk=_TS+k*0.12+0.05;const age=Tc-tk;if(age<0||age>0.75||tk>_TS+_DB){q.visible=false;return;}q.visible=true;"
      "const bx=%f+_D*_xs(tk)+_D*wz;q.position.set(bx-_D*0.6*age,W8c.GH(bx,tz)+0.45+0.5*age,tz+1.25+0.5*age);q.scale.setScalar(0.6+2.0*age);q.material.opacity=0.45*(1-age/0.75);});}")%(X0,)
  return s
def GT3():
  # la GT suit la citerne avec un décalage O(t) (voie du milieu z=ZG), puis freine un peu après elle
  return ("const _ss=(a)=>a<=0?0:a>=1?1:a*a*(3-2*a);const _off=(u)=>(%f)+((%f)-(%f))*_ss((u-(%f))/((%f)-(%f)));"
   "const _xgb=(u)=>u<=%f?%f*u:%f*%f+%f*Math.min(u-%f,%f)-0.5*%f/%f*Math.pow(Math.min(u-%f,%f),2);"
   "const _gx=(u)=>%f+_xgb(u)+_off(Math.min(u,%f));const Tg=Tc;const g=window.__SUVG;const cx=_gx(Tg),cz=%f;g.position.set(cx,W8c.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=Math.PI/2;"
   "const _vg=Math.max(0,(_gx(Tg)-_gx(Tg-0.01))/0.01);if(window.__lt!=null&&Tg>window.__lt){W8c.spinWheels(g,_vg,0,Tg-window.__lt);}window.__lt=Tg;"
   "{const _eg=Tg-%f;let pg=0;if(_eg>0&&_eg<=%f){pg=0.035*Math.min(1,_eg/0.12);}else if(_eg>%f){const r=_eg-%f;pg=0.035*Math.exp(-r*5)*Math.cos(r*13);}g.rotation.x=pg;}"
   )%(O0,O1,O0,GA,GB,GA,TSG,V,V,TSG,V,TSG,DBG,V,DBG,TSG,DBG,X0,TSG,ZG,TSG,DBG,DBG,DBG)
NOCARS="{const W9=window.__W();W9.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&o!==window.__SUVG&&!o.__hid2){o.__hid2=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
EX=CARJ("gt")+CTB+PB+BLG+NOLN+NOPL+NOME+NOCARS
def SHC(name,r0,cam,fov,n):
  te="U+%f"%(r0+OFS)
  return SHF(name,NOFW+CT3(te)+GT3()+L(cam[0],cam[1],fov),n,dt=840,me=(-150,-70),extra=EX)
XS=X0+V*TS+V*DB/2   # x d'arrêt de la citerne
P={}
# S1 r 0-1,3 : image 1, citerne de 3/4 arrière en hauteur, GT derrière, jet de gaz
P["S1"]=lambda n,r0=0.0: SHC("S1",r0,(("tx-15.5","4.4","-60.4"),("tx-3.9","2.0","-53.4")),48,n)
# S2 r 1,3-2,2 : au ras du sol côté trottoir, roues arrière, étincelles et jet de gaz contre le ciel
P["S2"]=lambda n,r0=1.3: SHC("S2",r0,(("tx-10.5+0.9*U","0.6","-48.2"),("tx-3.6","3.2","-52.6")),64,n)
# S3 r 2,2-3,2 : drone de 3/4 avant côté voie du milieu, la GT remonte la cuve jusqu'à la cabine
P["S3"]=lambda n,r0=2.2: SHC("S3",r0,(("tx+15-1.2*U","5.5","-60.5"),("tx-1.5","1.2","-54.3")),50,n)
# S4 r 3,2-4,0 : freinage vu de côté, caméra presque fixe côté trottoir, la citerne entre et pile dans le cadre
P["S4"]=lambda n,r0=3.2: SHC("S4",r0,(("%f+5.6+0.3*U"%XS,"1.6","-45.0"),("0.6*tx+0.4*(%f)+1.9"%XS,"1.9","-52.4")),68,n)
# S5 r 4,0-5,0 : cabine de 3/4 avant côté trottoir, citerne arrêtée, caméra qui avance et tourne
P["S5"]=lambda n,r0=4.0: SHC("S5",r0,(("tx+12.8-1.6*U","2.3+0.3*U","-49.6+0.4*U"),("tx+0.6","1.8","-52.2")),58,n)
# S6 r 5,0-6,0 : en hauteur côté voie du milieu, la GT arrêtée à côté de la cabine, caméra qui tourne
P["S6"]=lambda n,r0=5.0: SHC("S6",r0,(("tx+16.5-1.5*U","6.8+0.5*U","-59.0+1.6*U"),("tx+0.8","1.0","-54.0")),56,n)
# S7 r 6,0-6,9 : grue qui monte de 3/4 arrière côté trottoir, flaque et citerne arrêtée, GT à côté
P["S7"]=lambda n,r0=6.0: SHC("S7",r0,(("tx+8.5-0.8*U","8.5+2.2*U","-46.5"),("tx-0.5","0.6","-54.2")),54,n)
if __name__=="__main__":
  names=sys.argv[1].split(','); out=sys.argv[2]; ns=[int(v) for v in sys.argv[3].split(',')]; w=int(sys.argv[4]); fps=int(sys.argv[5]) if len(sys.argv)>5 else 60
  S=[P[nm](n) for nm,n in zip(names,ns)]
  if fps!=60:
    for s in S: s["fps"]=fps; s["pre"]=1
  run(S,out,w,w*16//9,wait=True,name='j_'+out.split('/')[-1])
  print("ok")
