import sys,json; sys.path.insert(0,'/root/cap'); exec(open('/root/cap/lib212.py').read())
# devinelieu_b2 : gros plan des nacelles et des rayons de la grande roue qui tourne, dézoom rapide (1,2-2,0 s) vers la roue entière vue d'au-dessus du moyeu (WHEEL lisible), puis orbite lente · nuit, neige cachée
out=sys.argv[1]; n=int(sys.argv[2]); Wd=int(sys.argv[3])
NOSNOW="{const X5=window.__W().XM;if(X5&&X5.snow&&!X5.snow.__h){X5.snow.__h=1;Object.defineProperty(X5.snow,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
cam=("const U=T-61/60;const u=Math.min(1,Math.max(0,(U-1.2)/0.8));const s=u<0.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;"
     "const a=[-561,40+0.6*U,-30-1.2*U],b=[-507-1.5*(U-2.0),78-1.0*(U-2.0),-62+3.0*(U-2.0)];"
     "const ta=[-575,52+0.6*U,-28-1.2*U],tb=[-575,36,-56];const L=(i)=>a[i]+(b[i]-a[i])*s,M=(i)=>ta[i]+(tb[i]-ta[i])*s;"
     "return {p:[L(0),L(1),L(2)],t:[M(0),M(1),M(2)],fov:35+(62-35)*s};")
s=mk("D2",NOSNOW+"{const g=window.__GT;if(g)g.position.set(0,-500,0);}"+cam,n=n,dt=840); s["pre"]=60; s["fps"]=60
w=mk("warm",NOSNOW+"{const g=window.__GT;if(g)g.position.set(0,-500,0);}"+lk([-561,40,-30],[-575,52,-28],35),n=1,dt=840); w["pre"]=5; w["fps"]=60
print(run([w,s],out,w=Wd,h=Wd*16//9))
