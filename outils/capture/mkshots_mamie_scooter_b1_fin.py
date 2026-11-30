import os
os.environ["X0"]=os.environ.get("X0","-200")
exec(open('/root/w/ma/lib.py').read())
import sys
which=sys.argv[1].split(','); out=sys.argv[2]
GAP="(9-3*Math.min(Math.max(R,0)/1.9,1)-1.5*(u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u);})((R-2)/3))"
HB=("{const W6=window.__W(),m=W6.mamieMesh,u=m.userData;if(!u.__hr){let b=null;m.traverse(o=>{if(!b&&o.isBone&&o.name.toLowerCase()==='hand_r')b=o;});u.__hr=b;}"
    "if(u.__hr&&window.__BAG){const v=new THREE.Vector3();u.__hr.getWorldPosition(v);window.__BAG.position.set(v.x,v.y-0.26,v.z);}}")
S={}
S["S1"]=(sim("0",5.0,GAP)+L(("px-5.0","py+2.3","%f-0.9"%ZS),("sx+4","sy+0.8","%f"%ZS),40),"",0.2,120)
S["S1b"]=(sim("0",5.0,"(6-1.6*Math.min(Math.max(R,0)/1.9,1))")+L(("px-3.2","py+1.55","%f-1.3"%ZS),("sx","sy+0.95","%f-0.2"%ZS),30),"",0.2,120)
S["S1c"]=(sim("0",5.0,"(6-1.6*Math.min(Math.max(R,0)/1.9,1))")+L(("px-2.6","py+1.35","%f-2.4"%ZS),("sx","sy+0.9","%f-0.7"%ZS),30),"",0.2,120)
S["S2"]=(sim("2.0",5.0,GAP)+L(("sx+1.0","sy+1.0","%f-4.0"%ZS),("sx-1.2","sy+0.9","%f"%ZS),52),"",0.2,84)
S["S2b"]=(sim("2.0",5.0,GAP)+L(("sx+4.6","sy+1.05","%f-3.3"%ZS),("sx-2.4","sy+0.95","%f"%ZS),50),"",0.2,84)
S["S3"]=(sim("3.4",5.0,GAP)+L(("sx+6.5","sy+1.3","%f+0.6"%ZS),("sx-2","sy+0.9","%f"%ZS),50),"",0.2,84)
SX=X0+12.5*5.0+12.5**2/12.0
S["S4"]=(sim("4.6",5.0,GAP)+L(("%f+5.0"%SX,"1.3","%f-7.0"%ZS),("sx-1","sy+0.8","%f"%ZS),48),"",0.2,96)
S["S4b"]=(sim("4.6",5.0,GAP)+L(("%f+2.6"%SX,"1.05","%f-4.2"%ZS),("sx-1.6","sy+0.85","%f"%ZS),46),"",0.2,96)
S["S6"]=(sim("7.4",5.0,GAP)+L(("sx+3.6*Math.cos(-1.0+0.35*T)","sy+1.25","%f+3.6*Math.sin(-1.0+0.35*T)"%ZS),("sx-1.2","sy+0.85","%f"%ZS),50),"",0.2,96)
S["S5"]=(HB+L(("%f-3.5+0.4*T"%MX,"1.6","%f+0.9+0.3*T"%MZ),("%f"%MX,"1.2","%f+0.9"%MZ),54),MAMSET(),0.2,96)
LAB="{const W6=window.__W();if(!window.__NLAB){window.__NLAB=1;W6.scene.traverse(o=>{if((o.isSprite||o.isMesh)&&o.position.y>2.5&&Math.hypot(o.position.x-%f,o.position.z-(%f))<2.5&&o!==W6.mamieMesh){Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}}"%(MX,MZ)
S["S5b"]=(HB+L(("%f+0.65+0.25*T"%MX,"1.55","%f+4.0"%MZ),("%f+0.65"%MX,"1.15","%f+0.2"%MZ),52),MAMSET(mh=math.pi/2,px=MX+1.35,pz=MZ+0.15,ph=-math.pi/2)+LAB,0.2,96)
sh=[MKM("X",S["S1"][0],n=1,o=0.2,fps=60)]
for k in which:
  b,js,o,n=S[k]; x=MKM(k,b,n=n,o=o,js=js,fps=60); x['pre']=12 if k.startswith('S5') else 3; sh.append(x)
print(run(sh,out,w=1080,h=1920,wait=False))
