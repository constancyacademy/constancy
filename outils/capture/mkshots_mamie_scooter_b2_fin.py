import os
os.environ["X0"]=os.environ.get("X0","-200")
exec(open('/root/w/ma/lib.py').read())
import sys
which=sys.argv[1].split(','); out=sys.argv[2]
GAP="(9-3*Math.min(Math.max(R,0)/1.9,1)-1.5*(u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u);})((R-2)/3))"
HB=("{const W6=window.__W(),m=W6.mamieMesh,u=m.userData;if(!u.__hr){let b=null;m.traverse(o=>{if(!b&&o.isBone&&o.name.toLowerCase()==='hand_r')b=o;});u.__hr=b;}"
    "if(u.__hr&&window.__BAG){const v=new THREE.Vector3();u.__hr.getWorldPosition(v);window.__BAG.position.set(v.x,v.y-0.26,v.z);}}")
LAB="{const W6=window.__W();if(!window.__NLAB){window.__NLAB=1;W6.scene.traverse(o=>{if((o.isSprite||o.isMesh)&&o.position.y>2.5&&Math.hypot(o.position.x-%f,o.position.z-(%f))<2.5&&o!==W6.mamieMesh){Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}}"%(MX,MZ)
FIXM="{const W6=window.__W();Object.defineProperty(W6.mamieMesh,'visible',{value:true,writable:true,configurable:true});window.__CK=null;(W6.VOIS.boxes||[]).forEach(b=>b.visible=false);}"
exec(open('/root/w/ma/ikm.py').read())
S={}
TB=4.2
GAP="(6+12*(1-(u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u);})(R/6.3)))"
DG="(u=>{u=Math.max(0,Math.min(1,u));return 12*6*u*(1-u)/6.3;})(R/6.3)"
def sm(off): return sim(off,TB,GAP,DG)
S["S1n"]=(sm("0")+L(("px-6.2","py+2.3","%f-0.25"%ZS),("sx","sy+0.5","%f"%ZS),48),"",0.0,132)
S["S2n"]=(sm("1.85")+L(("px-7+0.6*T","py+7","%f-6"%ZS),("(sx+px)/2-3","sy","%f"%ZS),54),"",0.0,96)
S["S3n"]=(sm("3.25")+L(("(sx+px)/2-7","18","%f-3"%ZS),("(sx+px)/2+1","0","%f"%ZS),60),"",0.0,96)
S["S4n"]=(sm("5.0")+L(("px-7-0.3*T","py+2.2","%f-3.0"%ZS),("(sx+px)/2+1","sy+0.5","%f"%ZS),46),"",0.0,108)
S["S6n"]=(sm("7.0")+L(("(sx+px)/2-12*Math.cos(0.9+0.22*T)","9-0.8*T","%f+12*Math.sin(0.9+0.22*T)"%ZS),("(sx+px)/2","0.4","%f"%ZS),52),"",0.0,108)
for _i,(_cx,_cz) in enumerate([(0.65,-3.8),(4.2,1.0),(-3.6,1.2)]):
  S["S5m%d"%_i]=(HB+L(("%f+%f"%(MX,_cx),"1.6","%f+%f"%(MZ,_cz)),("%f+0.65"%MX,"1.15","%f+0.15"%MZ),52),FIXM+MAMSET(mh=math.pi/2,px=MX+1.35,pz=MZ+0.15,ph=-math.pi/2)+LAB,0.2,108)
BAGF="{const b=window.__BAG;if(b){b.position.set(%f,1.18,%f);b.rotation.y=0;}}"%(MX+0.6,MZ+0.05)
S["S5f"]=(BAGF+L(("%f+0.7+0.3*T"%MX,"1.6","%f-3.8+0.2*T"%MZ),("%f+0.65"%MX,"1.15","%f+0.15"%MZ),52),FIXM+MAMSET(mh=math.pi/2,px=MX+1.35,pz=MZ+0.15,ph=-math.pi/2)+LAB,0.2,108)
S["S5g"]=(HB+L(("%f-0.5-0.3*T"%MX,"1.6","%f-4.6+0.2*T"%MZ),("%f-0.5"%MX,"1.2","%f+0.15"%MZ),52),FIXM+MAMSET(mh=-math.pi/2,px=MX-1.35,pz=MZ+0.15,ph=math.pi/2).replace("Idle_Talking_Loop","Idle_Loop")+LAB,0.2,108)
UNSC="{const W6=window.__W();[window.__SC,window.__PC].forEach(o=>{if(o)Object.defineProperty(o,'visible',{value:true,writable:true,configurable:true});});window.__SC&&window.__SC.traverse(o=>{if(o.__hh||Object.getOwnPropertyDescriptor(o,'visible')&&Object.getOwnPropertyDescriptor(o,'visible').get){Object.defineProperty(o,'visible',{value:true,writable:true,configurable:true});}});if(window.__BAG)Object.defineProperty(window.__BAG,'visible',{value:true,writable:true,configurable:true});window.__MK=null;}"
S["S6p"]=(sm("7.0")+L(("(sx+px)/2-10*Math.cos(-0.35+0.22*T)","7-0.6*T","%f+10*Math.sin(-0.35+0.22*T)"%ZS),("(sx+px)/2+1","0.4","%f"%ZS),52),UNSC,0.0,108)
GAP1="(13-0.6*Math.max(R,0))"
S["S1m"]=(sim("0",TB,GAP1,"0.6")+L(("px-2.8","py+1.05","%f-1.8"%ZS),("sx","sy+0.9","%f"%ZS),34),UNSC,0.0,132)
S["S4m"]=(sm("5.0")+L(("px-7.5+0.8*T","py+2.0","%f-3.0+0.5*T"%ZS),("(sx+px)/2+1","sy+0.5","%f"%ZS),46),UNSC,0.0,108)
S["S5h"]=(L(("%f-0.5-0.3*T"%MX,"1.6","%f-4.6+0.2*T"%MZ),("%f-0.5"%MX,"1.2","%f+0.15"%MZ),52),FIXM+MAMSET(mh=-math.pi/2,px=MX-1.35,pz=MZ+0.15,ph=math.pi/2).replace("Idle_Talking_Loop","Idle_Loop")+LAB+IKM+MKP(),0.2,108)
S["S5k"]=(L(("%f+7.6-0.35*T"%MX,"2.3","%f-4.4+0.25*T"%MZ),("%f-0.6"%MX,"1.25","%f+0.15"%MZ),44),FIXM+MAMSET(mh=-math.pi/2,px=MX-1.35,pz=MZ+0.15,ph=math.pi/2).replace("Idle_Talking_Loop","Idle_Loop")+LAB+IKM+MKP(F=0.28,D=0.40,S=0.6,L=0.15,HU=0.02),0.2,108)
S["S6q"]=(S["S6p"][0],UNSC,0.0,200)
BAGG="window.__SC.userData.bag.visible=false;const _bb=window.__BAG;_bb.visible=true;_bb.scale.setScalar(1);_bb.position.set(px+0.4,W7.GH(px+0.4,%f-1.55)+0.2,%f-1.55);_bb.rotation.set(0,0.35,0);"%(ZS,ZS)
S["S2p"]=(sim("1.85",TB,GAP1,"0.6")+"window.__SC.userData.bag.visible=true;window.__BAG.visible=false;"+L(("px+1+0.5*T","py+4.0","%f-1.2"%ZS),("sx","sy+0.6","%f"%ZS),48),UNSC,0.0,96)
S["S6r"]=(sm("7.0")+BAGG+L(("(sx+px)/2-10*Math.cos(-0.35+0.22*T)","7-0.6*T","%f+10*Math.sin(-0.35+0.22*T)"%ZS),("(sx+px)/2+1","0.4","%f"%ZS),52),UNSC,0.0,108)
S["S7r"]=(sm("7.0")+BAGG+L(("px-6.5+0.2*T","py+1.2","%f-2.6"%ZS),("sx","sy+0.1","%f-0.3"%ZS),40),UNSC,0.0,108)
S["S5b"]=(HB+L(("%f+0.65+0.25*T"%MX,"1.55","%f+4.0"%MZ),("%f+0.65"%MX,"1.15","%f+0.2"%MZ),52),FIXM+MAMSET(mh=math.pi/2,px=MX+1.35,pz=MZ+0.15,ph=-math.pi/2)+LAB,0.2,108)
sh=[MKM("X",S["S1n"][0],n=1,o=0.2,fps=60)]
for k in which:
  k,_,nn=k.partition(":")
  b,js,o,n=S[k]
  n=int(nn) if nn else n; x=MKM(k,b,n=n,o=o,js=js,fps=60); x['pre']=12 if k.startswith('S5') else 3; sh.append(x)
print(run(sh,out,w=1080,h=1920,wait=True))
