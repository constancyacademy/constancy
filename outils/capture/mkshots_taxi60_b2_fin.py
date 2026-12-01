exec(open('/root/w/tx/lib.py').read())
import sys
which=sys.argv[1].split(','); out=sys.argv[2]
GAP="(10-3*Math.min(Math.max(R,0)/1.9,1)-2*(u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u);})((R-2)/3))"
SX=X0-(14*5.0+14**2/12.0)
# personne sur la chaussée : tous les personnages cachés (passants, voleur et scooter de Mamie, Mamie, voisin, cartons, moto)
HIDEH=("{const W6=window.__W();const hid=o=>{if(o&&!o.__hh){o.__hh=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}};"
 "W6.scene.traverse(o=>{const u=o.userData;if(u&&(u.q||u.lL||u.headB)&&o!==W6.meMesh)hid(o);});"
 "[window.__SC,window.__BAG,window.__MOTO,W6.mamieMesh,W6.VOIS&&W6.VOIS.man].forEach(hid);(W6.VOIS&&W6.VOIS.boxes||[]).forEach(hid);window.__CK=null;}")
S={}
S["T1"]=(sim("0",5.0,GAP)+L(("sx-6.5","sy+1.1","%f+2.2"%ZS),("sx+3","sy+0.8","%f"%ZS),46),HIDEH,0.0,132)
S["T2w"]=(sim("1.85",5.0,GAP)+L(("sx+1.5","sy+1.4","%f-8.5"%ZS),("sx+3.8","sy+0.7","%f"%ZS),54),HIDEH,0.0,96)
S["T2x"]=(sim("1.85",5.0,GAP)+L(("sx+0.6","sy+5.5","%f+7.5"%ZS),("sx-0.1","sy+0.4","%f"%ZS),66),HIDEH,0.0,96)
GAPB="(12.5-2*Math.min(Math.max(R,0)/1.9,1)-2*(u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u);})((R-2)/3))"
S["T3b"]=(sim("3.25",5.0,GAPB)+L(("sx+4","sy+15","%f+0.6"%ZS),("sx+4","sy","%f"%ZS),55),HIDEH,0.0,96)
S["T4b"]=(sim("4.65",5.0,GAPB)+L(("%f-4.0"%SX,"1.2","%f-5.2"%ZS),("sx+2","sy+0.8","%f"%ZS),46),HIDEH,0.0,108)
S["T5c"]=(sim("7.4",5.0,GAPB)+L(("sx+4.25+10*Math.cos(-0.75+0.22*T)","sy+4.5","%f+10*Math.sin(-0.75+0.22*T)"%ZS),("sx+5.0","sy+0.5","%f"%ZS),64),HIDEH,0.0,108)
S["T4c"]=(sim("4.65",5.0,GAPB)+L(("px+7.5","sy+3.6","%f-1.6"%ZS),("sx+0.5","sy+0.4","%f"%ZS),52),HIDEH,0.0,108)
S["T5d"]=(sim("7.4",5.0,GAPB)+L(("sx+4.25+12*Math.cos(-0.22+0.2*T)","sy+7.0","%f+12*Math.sin(-0.22+0.2*T)"%ZS),("sx+7.5","sy+0.3","%f"%ZS),60),HIDEH,0.0,108)
S["T3"]=(sim("3.25",5.0,GAP)+L(("sx+3","sy+15","%f+0.6"%ZS),("sx+3","sy","%f"%ZS),55),HIDEH,0.0,96)
S["T4"]=(sim("4.65",5.0,GAP)+L(("%f-4.0"%SX,"1.2","%f-5.2"%ZS),("sx+1","sy+0.8","%f"%ZS),46),HIDEH,0.0,108)
S["T5o"]=(sim("7.4",5.0,GAP)+L(("sx+3.0+7.0*Math.cos(2.2+0.32*T)","sy+1.6+0.3*T","%f+7.0*Math.sin(2.2+0.32*T)"%ZS),("sx+3.0","sy+0.7","%f"%ZS),50),HIDEH,0.0,108)
sh=[MKM("X",S["T1"][0],n=1,o=0.2,js=HIDEH,fps=60)]
for k in which:
  k,_,nn=k.partition(":"); b,js,o,n=S[k]; n=int(nn) if nn else n
  sh.append(MKM(k,b,n=n,o=o,js=js,fps=60))
print(run(sh,out,w=1080,h=1920,wait=True))
