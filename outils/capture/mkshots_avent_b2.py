import sys,os,json
exec(open('/root/cap/h.py').read())
exec(open('/root/w/sa/plans.py').read())
def SAPD(d): return "{const W6=window.__W();const X=W6.XM;if(X){X.off=false;if(X.day!==%d){X.day=%d;if(X.g){W6.scene.remove(X.g);X.g=null;}X.built=false;}if(!X.built){try{W6.xmasBuild();}catch(e){console.log('LOG xm '+e.message);}}if(!X.lampsDone){try{W6.xmasLamps();}catch(e){}}}}"%(d,d)
NOHELI="{const W6=window.__W();const h=W6.life&&W6.life.heli&&W6.life.heli.mesh;if(h&&!h.__h){h.__h=1;Object.defineProperty(h,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
NOSNOW="{const W6=window.__W();const s=W6.XM&&W6.XM.snow;if(s&&!s.__h){s.__h=1;Object.defineProperty(s,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
NOSN2="{const W6=window.__W();W6.scene.traverse(o=>{if(o.isPoints&&o.parent===W6.scene&&o.geometry.attributes.position.count==1400&&Math.abs(o.material.size-0.42)<1e-3&&!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
# orbite lente côté est du sapin (-28 ; 140), du sud-est vers le nord-est, qui descend vers les cadeaux
def ORB(a0=-0.55,w=0.15,R=26,h0=13,h1=3.2,ty0=12,ty1=6,fov=58,D=6.3):
  return ("const k=Math.min(1,Math.max(0,V/%f)),e=k*k*(3-2*k);const a=%f+%f*V;const y=%f+(%f-%f)*e,ty=%f+(%f-%f)*e;"%(D,a0,w,h0,h1,h0,ty0,ty1,ty0)
          +L(("140+%f*Math.cos(a)"%R,"y","28+%f*Math.sin(a)"%R),("140","ty","28"),fov))
def S(name,day,v0,n,orb,pre=30):
  ex=SAPD(day)+NOME+NOSUV+NOCAR2+NOHELI
  return SHF(name,SAPD(day)+"const V=U+%f;"%v0+orb,n,pre=pre,dt=690,me=(60,200),people=False,extra=ex)
if __name__=='__main__':
  out=sys.argv[1]; fps=int(sys.argv[2]); w=int(sys.argv[3]); h=w*16//9
  spec=json.loads(sys.argv[4])  # [[name,day,v0,n,orbkwargs]]
  sh=[S("xs",1,0,1,ORB(),pre=2)]
  for nm,day,v0,n,kw in spec:
    s=S(nm,day,v0,n,ORB(**kw)); s["fps"]=fps
    if fps<30: s["pre"]=-1
    sh.append(s)
  run(sh,out,w,h,name=os.path.basename(out),wait=True); print("done")
