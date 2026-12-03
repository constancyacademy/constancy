import sys,os,json
sys.path.insert(0,'/root/cap'); exec(open('/root/cap/lib212.py').read())
from h import shot,run,notraf
DT=int(os.environ.get("DT","840"))
IX,IY,IZ=798.8,27.18,-2806.0
HX,HZ=130.0,-2705.0
HYP="{const W9=window.__W();try{const H=W9.HYPE;if(H){H.on=false;H.done=true;if(H.im&&!H.im.__h){H.im.__h=1;Object.defineProperty(H.im,'visible',{configurable:true,get:()=>false,set:()=>{}});}}}catch(e){}}"
NOSTAR="{const W=window.__W();try{Object.defineProperty(W.NSKY,'next',{configurable:true,get:()=>1e9,set:()=>{}});(W.NSKY.pool||[]).forEach(o=>{o.on=false;for(const k in o){if(o[k]&&o[k].isObject3D)o[k].visible=false;}});}catch(e){}}"
SETUP=("{const W6=window.__W(),G=W6.G;G.mode='play';if(!G.onFoot){G.car.v=0;W6.toggleCar();}G.me.x=%f;G.me.z=%f;G.me.v=0;W6.meMesh.visible=false;window.__auto=(g)=>({fwd:0,side:0});"
       "try{if(W6.MET&&W6.MET.on){W6.metClean&&W6.metClean();}W6.MET.on=false;}catch(e){console.log('LOG mc '+e.message)}window.__MS=0;}")%(IX-220,IZ+60)
# démarrage du météore à la 1re image figée, hasard figé (même trajectoire à chaque plan)
START=("const W=window.__W(),M=W.MET;if(!window.__MS&&window.__T0!=null){window.__MS=1;const r0=Math.random;let s=12345;Math.random=()=>{s=(s*16807)%%2147483647;return s/2147483647;};"
       "try{const ok=W.metStart(true);console.log('LOG met '+ok+' '+W.MET.p0.x.toFixed(0)+' '+W.MET.p0.z.toFixed(0));}catch(e){console.log('LOG meterr '+e.message);}Math.random=r0;W.MET.t=window.__MOFF||0;}"
       "const I=[%f,%f,%f];let bx=I[0],by=I[1]+900,bz=I[2],ux=1,uz=0;if(M&&M.p0){bx=M.ball?M.ball.position.x:I[0];by=M.ball?M.ball.position.y:I[1];bz=M.ball?M.ball.position.z:I[2];const dx=M.p0.x-I[0],dz=M.p0.z-I[2],L=Math.hypot(dx,dz);ux=dx/L;uz=dz/L;}const px=-uz,pz=ux;")%(IX,IY,IZ)
def C(body): return START+body
PW=("if(T<5.6){const d=620,cx=I[0]+px*d-ux*150,cz=I[2]+pz*d-uz*150;return {p:[cx,I[1]+50,cz],t:[bx*0.8+I[0]*0.2,by*0.8+(I[1]+60)*0.2,bz*0.8+I[2]*0.2],fov:62};}"
    "if(T<8.4){const d=280-10*(T-6),cx=I[0]+px*d-ux*40,cz=I[2]+pz*d-uz*40;return {p:[cx,I[1]+32,cz],t:[I[0],I[1]+45,I[2]],fov:58};}"
    "if(T<10.8){const a=0.6+0.12*(T-9),cx=I[0]+Math.cos(a)*115,cz=I[2]+Math.sin(a)*115;return {p:[cx,I[1]+58,cz],t:[I[0],I[1]+12,I[2]],fov:56};}"
    "{const k=0.72+0.01*(T-11),cx=I[0]+(%f-I[0])*k,cz=I[2]+(%f-I[2])*k;return {p:[cx,I[1]+70-1.5*(T-11),cz],t:[I[0],I[1]+70,I[2]],fov:52};}")%(HX,HZ)
S={}
# 1 : boule de feu qui fonce vers le parc, caméra au sol de l'autre côté de l'impact
S["PW"]=C(PW)
S["A"]=C("const d=640,cx=I[0]+px*d-ux*250,cz=I[2]+pz*d-uz*250;return {p:[cx,I[1]+60,cz],t:[bx*0.9+I[0]*0.1,by*0.9+(I[1]+60)*0.1,bz*0.9+I[2]*0.1],fov:50};")
S["B"]=C("const d=230-8*T,cx=I[0]+px*d-ux*60,cz=I[2]+pz*d-uz*60;return {p:[cx,I[1]+85,cz],t:[I[0],I[1]+25,I[2]],fov:60};")
S["Cc"]=C("const a=0.6+0.14*T,cx=I[0]+Math.cos(a)*95,cz=I[2]+Math.sin(a)*95;return {p:[cx,I[1]+55,cz],t:[I[0],I[1]+10,I[2]],fov:56};")
S["D"]=C("const k=0.70+0.012*T,cx=I[0]+(%f-I[0])*k,cz=I[2]+(%f-I[2])*k;return {p:[cx,I[1]+90-2*T,cz],t:[I[0],I[1]+60,I[2]],fov:54};"%(HX,HZ))
S["M1"]=C("const cx=I[0]-ux*(190-8*T),cz=I[2]-uz*(190-8*T),cy=I[1]+30;return {p:[cx,cy,cz],t:[bx*0.72+I[0]*0.28,by*0.72+(I[1]+40)*0.28,bz*0.72+I[2]*0.28],fov:72};")
S["M1b"]=C("const cx=I[0]-ux*170+px*60,cz=I[2]-uz*170+pz*60,cy=I[1]+18;return {p:[cx,cy,cz],t:[bx*0.6+I[0]*0.4,by*0.6+(I[1]+30)*0.4,bz*0.6+I[2]*0.4],fov:74};")
# 2 : l'impact vu de côté
S["M2"]=C("const d=280-10*(T-6),cx=I[0]+px*d-ux*40,cz=I[2]+pz*d-uz*40;return {p:[cx,I[1]+32,cz],t:[I[0],I[1]+45,I[2]],fov:58};")
# 3 : le cratère qui rougeoie et fume, drone en orbite
S["M3"]=C("const a=0.6+0.12*(T-9),cx=I[0]+Math.cos(a)*115,cz=I[2]+Math.sin(a)*115;return {p:[cx,I[1]+58,cz],t:[I[0],I[1]+12,I[2]],fov:56};")
# 4 : vue large depuis le parc, colonne de fumée
S["M4"]=C("const k=0.72+0.01*(T-11),cx=I[0]+(%f-I[0])*k,cz=I[2]+(%f-I[2])*k;return {p:[cx,I[1]+70-1.5*(T-11),cz],t:[I[0],I[1]+70,I[2]],fov:52};"%(HX,HZ))
def MK(name,body,n,toff,js=""):
  s=shot(name,"const T=(performance.now()-(window.__T0||performance.now()))/1000;"+body if False else body,dayT=DT,n=n,toff=0,wait=2500,js=NO+NOPLANE+notraf+HYP+NOSTAR+SETUP+js); s["far"]=20000; s["fps"]=int(os.environ.get("FPS","60")); s["pre"]=1; s["toff"]=toff; return s
sel=sys.argv[2].split(','); toffs=[float(x) for x in sys.argv[3].split(',')]; ns=[int(x) for x in sys.argv[4].split(',')]
sh=[MK(k,S[k],n,0,js='window.__MOFF=%f;'%t) for k,t,n in zip(sel,toffs,ns)]
print(run(sh,sys.argv[1],w=1080,h=1920,wait=False,name=os.environ.get("JN")))
