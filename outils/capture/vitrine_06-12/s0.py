import sys
exec(open('/root/w/vi/tr.py').read().split("names=sys.argv")[0])
def MK(cid,key): return ("if(!window.%s){const g=W9.makeCar(W9.CARS.find(c=>c.id=='%s'));try{if(g.userData.nacre){g.userData.nacre.em=[];['pool','beams','halo','haloS','under'].forEach(k=>{const o=g.userData.nacre[k];if(o&&o.isObject3D)Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});});}}catch(e){}W9.scene.add(g);window.%s=g;}{const g=window.%s;if(!g.parent)W9.scene.add(g);delete g.visible;g.visible=true;}")%(key,cid,key,key)
TRIO="{const W9=window.__W();"+MK("nacre","__CN")+MK("or","__CO")+MK("minuit","__CM")+"window.__SUVG=window.__CN;window.__lt=null;}"
NOT="{const W5d=window.__W();const K=[window.__CN,window.__CO,window.__CM];W5d.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&!K.includes(o)&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});(W5d.traffic||[]).forEach(a=>{const m=a&&a.mesh;if(m&&!K.includes(m)&&!m.__hid){m.__hid=1;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
V=float(sys.argv[5]) if len(sys.argv)>5 else 6
def POS(key,x0,z):
  return ("{const g=window.%s;const x=(%s)+%f*U,z=%s;g.position.set(x,W7.GH(x,z),z);g.rotation.order='YXZ';g.rotation.y=Math.PI/2;if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%f,0,T-window.__lt);}}")%(key,x0,V,z,V)
BODY="const W7=window.__W();"+POS("__CN",-22,-56.0)+POS("__CO",-29,-52.5)+POS("__CM",-29,-59.5)+"window.__lt=T;"
def S0(n,fov,cam=("-12+%f*U"%V,"1.05","-56"),tgt=("-33+%f*U"%V,"1.8","-56")):
  return SHF("S0",NOT+BODY+L(cam,tgt,fov),n,pre=6,me=(-30,-62),extra=NOSUVA+TRIO+NOME+NOT)
mode=sys.argv[1]
if mode=="cover":
  for nm,(w,h,fov) in {"cl":(2880,1620,40),"cp":(1600,2400,62),"cs":(2000,2000,48)}.items():
    s=S0(1,fov); s["name"]="cov_"+nm
    run([SHF("x0",L(("0","200","0"),("0","0","-100"),60),1,pre=2,me=(-30,-62)),s],"/root/w/vi/cov",w,h,name="cv_"+nm,wait=False)
else:
  run([SHF("x0",L(("0","200","0"),("0","0","-100"),60),1,pre=2,me=(-30,-62)),S0(int(sys.argv[2]),float(sys.argv[3]))],sys.argv[4],1600,1600,name="cv_s0",wait=False)
print("queued")
