import sys,os,json
exec(open('/root/w/e3/lib.py').read())
# GLOW : silhouette d'un joueur qui a progressé (glow-up final du jeu, P.glowOverride = 1), plus de « bouée »
GLOW="{const W6=window.__W();try{if(W6.P){W6.P.glowOverride=1;} if(W6.meMesh){W6.applyMuscle(W6.meMesh);}}catch(e){console.log('LOG glow '+e.message);}}"
def CF2(code,fov,nm):
  return POS.replace("%%","%")+("window.__shotN='%s';if(u<0){return {p:[140,300,28],t:[140,0,28.1],fov:60};}"%nm)+code+"return {p:[cx,cy,cz],t:[tx,ty,tz],fov:(%s)};"%fov
OX=float(os.environ.get("OX","4.5")); FA=os.environ.get("FA","56")
CAMS2={
 # A : piqué, caméra derrière et sur le côté (perso décalé, jamais centré de dos), champ plus serré = sapin plus gros dès l'image 1
 "A":CF2("const cx=mx+%s,cy=my+7.5,cz=mz+13;const dx=139.5-cx,dz=18-cz,L=Math.hypot(dx,dz);const tx=cx+dx/L*10,ty=cy-5.8,tz=cz+dz/L*10;"%OX,FA,"A"),
 # B : atterrissage vu de l'est, caméra basse et loin : la voile se détache sur le ciel, à droite de la pointe du sapin
 "B":CF2("const cx=mx+30,cy=Math.max(2.5,my*0.3+2.5),cz=Math.min(mz+22,80);const tx=mx*0.62+140*0.38,ty=my*0.55+6,tz=mz*0.62+28*0.38;","64","B"),
 # C : après l'atterrissage, la caméra tourne autour du sapin et des cadeaux puis remonte vers le ciel
 "C":CF2("const s=Math.max(0,T-3.77);const a=0.66-0.11*s,R=36+1.5*s;const cx=140+R*Math.cos(a),cy=2.6+0.55*s*s,cz=28+R*Math.sin(a);const k=Math.min(1,s/3.6),e=k*k*(3-2*k);const tx=137.5*(1-e)+140*e,ty=5+e*42,tz=38*(1-e)+28*e;","62","C"),
}
def MKS2(name,cam,n=1,pre=1,fps=60):
  s=MKS(name,cam,n=n,pre=pre,extra=GLOW); s["fps"]=fps; return s
if __name__=='__main__':
  out=sys.argv[1]; w=int(sys.argv[2]); spec=json.loads(sys.argv[3]); fps=int(sys.argv[4]) if len(sys.argv)>4 else 60
  sh=[MKS2("x",CAMS2["A"],n=1)]
  for nm,c,pre,n in spec: sh.append(MKS2(nm,CAMS2[c],n=n,pre=pre,fps=fps))
  run(sh,out,w,w*16//9,name=os.path.basename(out),wait=True); print("ok")
# M3 (sapinciel_b3) : une seule prise. A = piqué vu de derrière et au-dessus, voile entière dans le cadre · B = ouest-arrière bas jusqu'au contact · C = COUPE au contact (angle qui saute) puis orbite qui monte
TAB=float(os.environ.get("TAB","2.85")); HY=os.environ.get("HY","9"); BZ=os.environ.get("BZ","18"); KA=os.environ.get("KA","0.55"); JUMP=os.environ.get("JUMP","0.55"); DA=os.environ.get("DA","0.5")
NOBUB="{const W6=window.__W();W6.scene.children.forEach(o=>{if(o.isSprite&&o.userData&&o.userData.c&&o.userData.c.width===640&&o.userData.c.height===240&&!o.__nb){o.__nb=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
CODE_M=(NOBUB+"let cx,cy,cz,tx,ty,tz,fv;"
 "if(window.__TL==null&&TJ!=null&&!g.para&&g.onFoot&&u>0.5){window.__TL=T;}"
 "if(T<%f){cx=mx+2.5;cy=my+9;cz=mz+18;const K=0.15;tx=mx*(1-K)+139.5*K;ty=(my+4)*(1-K)+4*K;tz=mz*(1-K)+28*K;fv=60;}"
 "else if(window.__TL==null){cx=mx-7;cz=mz+9;cy=Math.max(my+14,22);tx=mx*0.62+140*0.38;ty=(my+2)*0.62+3*0.38;tz=mz*0.62+28*0.38;fv=60;}"
 "else{const s=T-window.__TL;const k=Math.min(1,s/3.95),e=1-Math.pow(1-k,1.6);"
 "const a=1.4+0.11*e,R=26+(46-26)*e;"
 "cx=140+R*Math.cos(a);cz=28+R*Math.sin(a);cy=24+(52-24)*Math.pow(e,1.15);"
 "tx=138.5+(140-138.5)*e;ty=3;tz=40+(29-40)*e;fv=60-4*e;}")%(TAB,)
CAMS2["M"]=POS.replace("%%","%")+"window.__shotN='M';if(u<0){return {p:[140,300,28],t:[140,0,28.1],fov:60};}"+CODE_M+"return {p:[cx,cy,cz],t:[tx,ty,tz],fov:fv};"
def MKS3(name,n,pre,every=0):
  s=MKS(name,CAMS2["M"],n=n,pre=pre,extra=GLOW+"window.__TL=null;window.__LB=null;")
  if every: s["every"]=every
  return s
