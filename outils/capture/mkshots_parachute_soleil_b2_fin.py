exec(open('/root/w/ps/lib.py').read())
import sys
NOSTAR="{const W=window.__W();try{Object.defineProperty(W.NSKY,'next',{configurable:true,get:()=>1e9,set:()=>{}});(W.NSKY.pool||[]).forEach(o=>{o.on=false;for(const k in o){if(o[k]&&o[k].isObject3D)o[k].visible=false;}});}catch(e){console.log('LOG nostar '+e.message)}}"
V={
"S2c":CAM("S2c",["px-17+2*(T-1.6)","py+7","pz+9"],["px+3","py-2","pz-2"],"60"),
"S2d":CAM("S2d",["px-15+2.4*(T-1.6)","py+9","pz+11"],["px+2","py-3","pz-3"],"62"),
"J1":P3N("6","14","4","66","2"),
"J2":P3N("9","12","3","64","3"),
"J3":P3N("5","16","5.5","68","1"),
"V1":CR("M","0.8+0.08*(T-5.4)","18","3","-1",fov="66",nm="V1"),
"V2":CR("M","1.4","17","2","-1.5",fov="64",nm="V2"),
"V3":CR("M","0.5+0.1*(T-5.4)","20","5","1",fov="66",nm="V3"),
"E1":CR("M","2.5+0.22*(T-6.6)","17","2.5","-1.0",fov="60",nm="E1"),
"E2":CR("M","2.5+0.22*(T-6.6)","17","4.5","2.0",fov="62",nm="E2"),
}
sel=sys.argv[1].split(',')
toffs=[float(x) for x in sys.argv[3].split(',')]
ns=[int(x) for x in sys.argv[4].split(',')]
sh=[MK("x",C["P1"],toff=0.05)]+[MK(k,V[k],n=n,toff=t) for k,t,n in zip(sel,toffs,ns)]
NOSHAD="{const W=window.__W();W.meMesh&&W.meMesh.traverse(o=>{const m=o.material;if(o.isMesh&&o.geometry&&o.geometry.type==='PlaneGeometry'&&Math.abs(o.position.y-0.08)<1e-3&&m&&m.transparent&&!m.depthWrite&&!o.__ns){o.__ns=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
for q in sh: q['js']=q['js']+';'+NOSTAR+';'+NOSHAD
print(run(sh,sys.argv[2],w=1080,h=1920,name=sys.argv[5] if len(sys.argv)>5 else os.path.basename(sys.argv[2]),wait=False))
