exec(open('/root/w/ps/lib.py').read())
import sys
SM=("let S=window.__C3;const fx=Math.sin(ph),fz=Math.cos(ph);let ax,ay,az;if(g.para){ax=mx;ay=g.para.alt;az=mz;}else{ax=px-fx*6;ay=py-2;az=pz-fz*6;}"
    "if(!S||window.__C3n!==window.__shotN||T<S.t){S=window.__C3={x:ax,y:ay,z:az,t:T};window.__C3n=window.__shotN;}"
    "const dt=Math.max(0,T-S.t);S.t=T;const k=1-Math.exp(-dt/0.10);S.x+=(ax-S.x)*k;S.y+=(ay-S.y)*k;S.z+=(az-S.z)*k;")
def J3(nm,dx,dy,dz,ty,fov):
  return POS.replace("%%","%")+("window.__shotN='%s';"%nm)+SM+("return {p:[S.x+(%s),S.y+(%s),S.z+(%s)],t:[S.x,S.y+(%s),S.z],fov:%s};"%(dx,dy,dz,ty,fov))
V={
"S1":CAM("S1",["px-12-2.2*T","py-2.5+0.9*T","pz-17+3.2*T"],["px","py+0.3","pz-2.5"],"52"),
"S2":CAM("S2",["px-19+2*(T-1.6)","py+6.5","pz+5"],["px+1","py-2.5","pz-4"],"55"),
"S3":P3N("4","7.5","2.4","62","8"),
"S4":CR("M","0.15","6-0.9*(T-5.4)","5","24",tf="28",fov="66",nm="S4"),
"S2b":CAM("S2b",["px-19+2*(T-1.6)","py+6.5","pz+5"],["px+4.5","py-1.5","pz-1"],"62"),
"S2c":CAM("S2c",["px-17+2*(T-1.6)","py+7","pz+9"],["px+3","py-2","pz-2"],"60"),
"S5":CR("M","2.5+0.22*(T-6.6)","17","2.5","-1.0",fov="60",nm="S5"),
}
N={"S2b":(1.6,78),"S2c":(1.6,78),"S1":(0.3,126),"S2":(1.6,90),"S3":(2.95,96),"S4":(5.4,96),"S5":(6.6,126)}
NOSTAR="{const W=window.__W();try{Object.defineProperty(W.NSKY,'next',{configurable:true,get:()=>1e9,set:()=>{}});(W.NSKY.pool||[]).forEach(o=>{o.on=false;for(const k in o){if(o[k]&&o[k].isObject3D)o[k].visible=false;}});}catch(e){console.log('LOG nostar '+e.message)}}"
sel=sys.argv[1].split(',')
sh=[MK("x",C["P1"],toff=0.05)]+[MK(k,V[k],n=int(sys.argv[3]) if len(sys.argv)>3 else N[k][1],toff=N[k][0]) for k in sel]
for q in sh: q['js']=q['js']+';'+NOSTAR
print(run(sh,sys.argv[2],w=int(os.environ.get("W","1080")),h=int(os.environ.get("H","1920")),name=os.path.basename(sys.argv[2]),wait=False))
