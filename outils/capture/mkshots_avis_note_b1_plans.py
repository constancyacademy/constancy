import sys
exec(open('/root/cap/h.py').read())
NOSTAR="{const W=window.__W();try{Object.defineProperty(W.NSKY,'next',{configurable:true,get:()=>1e9,set:()=>{}});(W.NSKY.pool||[]).forEach(o=>{o.on=false;for(const k in o){if(o[k]&&o[k].isObject3D)o[k].visible=false;}});}catch(e){}}"
HP="{const W6=window.__W();const H=o=>{if(!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}};W6.scene.traverse(o=>{if(o.isSkinnedMesh&&o!==W6.meMesh)H(o);const u=o.userData;if(!u||!(u.q||u.lL||u.headB))return;if(o===W6.meMesh)return;H(o);});(W6.WALKERS||[]).forEach(w=>{if(w&&w.h)H(w.h);});(W6.peds||[]).forEach(p=>{const m=p&&(p.mesh||p.m||p.g||(p.isObject3D?p:null));if(m&&m!==W6.meMesh)H(m);});}"
EX=notraf+NOSTAR+HP
def LV(p,t,f): return "return {p:[%s,%s,%s],t:[%s,%s,%s],fov:%s};"%(tuple(p)+tuple(t)+(f,))
P={
"A":LV(("144.2-2.6*T","2.5","-72.6"),("141.8-1.6*T","2.1","-86.4"),54),
"B":LV(("-1","70+4*T","20-8*T"),("-1","0","-130-8*T"),60),
"B2":LV(("2","10+2.5*T","-30-2*T"),("7.5","8+2*T","-70-2*T"),58),
"C":LV(("22-6*T","3.6","-50.5"),("-28-6*T","4.2","-54"),55),
"E":LV(("128+2*T","3.2","-54"),("140","3.6","-68"),55),
"E2":LV(("152-2*T","3.0","-55"),("136","3.8","-68"),55),
"D":LV(("141.5+0.5*T","7.2-0.45*T","-72.5-0.9*T"),("141.5","1.4","-86.4"),52),
}
sel=sys.argv[2].split(','); ns=[int(x) for x in sys.argv[3].split(',')]; w=int(sys.argv[4])
shots=[shot("x",P[sel[0]],n=1,wait=4000,js=EX)]; shots[0]["fps"]=60
for k,n in zip(sel,ns):
  sh=shot(k,P[k],n=n,wait=3000,js=EX); sh["fps"]=60; shots.append(sh)
print(run(shots,sys.argv[1],w=w,h=w*16//9))
