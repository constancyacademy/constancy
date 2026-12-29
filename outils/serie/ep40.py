# Lot du 30.12 · « Elle me suit depuis trois rues. » (jeu V310.324, vraie tornade du jeu)
exec(open('/root/rushes/outils/serie/ep37.py').read().rsplit('if __name__=="__main__"',1)[0])
# TOR(x,z) : lance la vraie tornade du jeu et la pose au départ du plan ; ensuite, c'est le jeu qui la fait avancer
TOR0="{const W=window.__W();W.G.mode='play';W.G.mission=null;if(!W.CY.on||W.CY.st==='fin'){W.CY.on=false;for(let k=0;k<20&&!W.CY.on;k++)try{W.cyStart(true);}catch(e){console.log('LOG cy '+e.message);}}(W.CY.ppl||[]).forEach(q=>{if(q.b)q.b.visible=false;if(q.m)q.m.visible=false;q.ok=true;});}"
TOR=lambda x,z:"if(window.__T0&&window.__tT!==window.__T0){window.__tT=window.__T0;const g=W.CY.grp;g.position.set(%s,0,%s);W.CY.t=12;W.TORN.t=Math.max(W.TORN.t,14);}(W.CY.ppl||[]).forEach(q=>{if(q.b)q.b.visible=false;if(q.m)q.m.visible=false;});"%(x,z)
def V(k,st,v,cam,n,ev,tor,extra="",body="",vt=None,keys="[]",wps=None):
  return D5(k,st,v,wps or [[st[0],st[1]+(900 if abs(st[2])<1 else -900)]],cam,n,ev,vt=vt or v,keys=keys,wait=int(E_("WT","5000")),pre=int(E_("PR","20")),extra=HIDE+extra+TOR0+EX(C9+COLG+TOR(*tor)+body))
XT=float(E_("X","60")); ZT=float(E_("Z","40")); DT=E_("D","190")
S={}
# lueurs des phares de la citadine : remontées sur les optiques (posées sur le pare-chocs dans le modèle)
PHC="{const m=%s;if(m&&!m.__phc){m.__phc=1;m.traverse(q=>{if(q.isSprite&&q.position.z>1){q.position.y=0.89;q.position.z=1.84;q.scale.set(0.75,0.6,1);q.material.color.setHex(0xffe2b8);}});}}"%ME
ECL=lambda t:"if(window.__eT!==window.__T0&&T>%s){window.__eT=window.__T0;W.TORN.ec=0.85;}W.TORN.ne=9;"%t  # l'éclair du jeu, au moment voulu
Z=lambda k,st,v,cam,n,ev,tor,ecl="99",**q: V(k,st,v,cam,n,ev,tor,q.pop("extra","")+PHC,RW+ECL(ecl)+q.pop("body",""),**q)
# A : face à la voiture, elle est derrière · A2 : autre début, elle remplit le ciel et la voiture fuit vers nous
S["A"]=lambda n,ev:Z("A",(60,40,PI),8,T_(E_("P","c.x-1.0,1.05,c.z-7.6-0.25*T"),E_("T","c.x+0.5,5.2,c.z+12"),E_("F","62")),n,ev,("61","190"),"0.05")
S["A2"]=lambda n,ev:Z("A2",(60,62,PI),11,T_(E_("P","62.2,0.8,31"),E_("T","59.4,8.5,62"),E_("F","66")),n,ev,("59","182"),"0.05")
# B : il tourne à droite, elle est déjà au bout de cette rue
S["B"]=lambda n,ev:Z("B",(60,-41,PI),7.5,T_(E_("P","c.x>74?c.x+10.5:84.5,1.25,-53.6"),E_("T","Math.max(58,c.x-6),4.6,-52.5"),E_("F","62")),n,ev,(E_("BX","-85"),"-52"),"1.5",wps=[[60,-44],[62.5,-49.5],[68,-52.2],[80,-52.2],[400,-52.2]],vt=7.5)
# B2 [V2, refus du • Marketeur] : le virage se voit en entier, puis elle passe pile derrière la voiture · neige seule, jamais de pluie
SEC="if(window.__WX){window.__WX.rain=0;window.__WX.target=0;window.__WX.wet=0;}W.G.wxForce=0;"
ANG="((%s)*Math.PI/180)"%E_("ANG","17-14*(q=>q*q*(3-2*q))(Math.max(0,Math.min(1,(T-0.4)/1.9)))")
BPX,BPZ=E_("BPX","81"),E_("BPZ","-52.4")
S["B2"]=lambda n,ev:Z("B2",(60,float(E_("BZ","-35")),PI),7.5,T_(E_("P","%s,1.3,%s"%(BPX,BPZ)),E_("T","%s-20*Math.cos(%s),%s,%s+20*Math.sin(%s)"%(BPX,ANG,E_("TY","4.6"),BPZ,ANG)),E_("F","66")),n,ev,(E_("BX","-85"),"-52"),"1.9",wps=[[60,-44],[62.5,-49.5],[68,-52.2],[80,-52.2],[400,-52.2]],vt=7.5,body=SEC)
# C : il freine, elle reste où elle est (vue haute, la voiture petite)
S["C"]=lambda n,ev:Z("C",(4.6,-330,PI),8,T_(E_("P","-0.8,5.2-0.25*T,-354"),E_("T","3.6,8.0,-318"),E_("F","62")),n,ev,(E_("CX","14"),"-206"),"1.6",keys="[[0.5,99,0,0,1]]")
# D : il recule vers elle, elle recule (vraie règle du jeu : moins de 115 m, elle s'éloigne)
S["D"]=lambda n,ev:Z("D",(60,40,PI),0,T_(E_("P","c.x+1.6,1.2,c.z-7.4"),E_("T","c.x-0.5,5.6,c.z+12"),E_("F","62")),n,ev,("59","%s"%E_("DZ","152")),"2.0",body="if(T>.25)W.G.car.v=Math.max(W.G.car.v,-3.2);",keys="[[0,99,0,-1,0]]")
# E : arrêté, elle attend derrière
S["E"]=lambda n,ev:Z("E",(60.4,42,PI),0,T_(E_("P","57.9+0.06*T,1.25,35.2"),E_("T","60.7,4.9,52"),E_("F","62")),n,ev,("64","166"),"1.2",keys="[[0,1.9,0,0,1]]",vt=8)
if __name__=="__main__" and len(sys.argv)>2:
  run([S[a.split(':')[0]](int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
