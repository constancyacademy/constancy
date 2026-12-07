exec(open('/root/w/zp2/base.py').read())
WK="{const W6=window.__W();if(!window.__WK){window.__WK=1;let k=0;(W6.WALKERS||[]).forEach(w=>{if(Math.round(w.path[0][0])==-416){w.s=30+k*4.2+(k%2)*1.5;w.off=((k%3)-1)*1.1;w.v=Math.abs(w.v)*(k%3==0?1:-1);k++;}});}}"
UNHP="{const W6=window.__W();const U0=o=>{if(o&&o.__h){delete o.visible;o.visible=true;o.__h=0;}};W6.scene.traverse(o=>{const u=o.userData;if(u&&(u.q||u.lL||u.headB))U0(o);});(W6.WALKERS||[]).forEach(w=>{if(w&&w.h)U0(w.h);});}"
names=sys.argv[1].split(',') if len(sys.argv)>1 else ["w0","B","A","P"]
S=[]
NOCT2="{const H=o=>{if(o)Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});};if(window.__CTG){H(window.__CTG);(window.__PUD||[]).forEach(H);(window.__SPK||[]).forEach(H);}H(window.__PB);}"
EO=NACRE+NOPL+NOLN+NOCT2
D={}
D["w0"]=SHF("w0",CARX(-120,18,-52.4,"Math.PI/2")+"const gg=W7.GH(cx,cz);"+L(("cx+5","gg+0.5","cz-6"),("cx+0.5","gg+2.6","cz"),62),2,dt=690,me=(-110,-60),extra=UNHP+NACRE+NOPL+LN)
D["B"]=SHF("B",WK+L(("-411","0.6","197+1.5*U"),("-417","12.5","232"),52),100,dt=690,me=(-400,150),extra=UNHP+NOSUV+NOPL+NOME+NOLN)
D["A"]=SHF("A",CARX(-125,18,-52.4,"Math.PI/2")+"const gg=W7.GH(cx,cz);"+L(("cx+5-1.2*U","gg+0.5","cz-6.2+1.0*U"),("cx+0.5","gg+2.6","cz"),62),175,dt=690,me=(-110,-60),extra=EO)
D["A3"]=SHF("A3",CARX(-125,18,-52.4,"Math.PI/2")+"const gg=W7.GH(cx,cz);"+L(("cx+3.4","gg+0.5","cz-8.6+0.45*U"),("cx+0.2","gg+2.9","cz"),62),175,dt=690,me=(-110,-60),extra=EO)
D["P"]=SHF("P",CARX(-180,16,-276.4,"Math.PI/2")+"const gg=W7.GH(cx,cz);"+LNPOS("cx+6+70*U","gg+36","cz-2","Math.PI/2")+L(("cx-6","gg+0.7","cz+1.8"),("cx+25","gg+14","cz-0.5"),74),165,dt=690,me=(-170,-282),extra=NACRE+NOPL+LN)
S=[D[n] for n in names]
run(S,sys.argv[2] if len(sys.argv)>2 else "/root/w/zp2/fin",1080,1920,wait=False,name="fin_"+"_".join(names))
print("sent")
