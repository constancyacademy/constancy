# 02.01 · 7h : « Voilà pourquoi ils reculaient. » (situation étrange, la réponse) · rue x=56, T-Rex du jeu qui marche vers +z
# vrai jeu V310.324, T-Rex, taxis et conducteurs du jeu, placés pour la prise (mise en scène)
exec(open('/root/rushes/outils/serie/ep43.py').read().rsplit('if __name__',1)[0])
os.environ.setdefault('EM','0.42')
_LI=0
SHF=SHD.replace('__SHY','__SHX')
def RXS(x,z,ry="0",roar="-99",li=E_("LI4","14"),em=E_("EM4","0.8"),LP=E_("LP4","x+7,25,z+12")): # lampe haute et courte : elle touche la tête et le torse, jamais le sol
  b="{const X9=%s,Z9=%s;"%(x,z)+REX("X9","Z9",ry,roar).replace("L.intensity=1.0","L.intensity=%s"%li).replace("emissiveIntensity=0.3","emissiveIntensity=%s"%em).replace("if(!d)return;","").replace("L.distance=95","L.distance=%s"%E_("LD","24")).replace("x+4,16,z+16",LP)
  return "if(window.__VOI)window.__VOI();if(W.REX.d&&!W.REX.light){W.REX.light=new THREE.PointLight(0xfff0d8,0,30);W.scene.add(W.REX.light);}if(W.REX.d)"+b+SHF%("X9","W.GH(X9,Z9)+.06","Z9+1","11","15")+"}"
# deux halos géants du spectacle au loin passent devant tout (pas de profondeur) et voilent le ciel en rouge par pulsations
NOB="window.__VOI=()=>{const v=new THREE.Vector3();window.__W().scene.traverseVisible(o=>{if(o.isSprite&&o.layers.mask&&o.getWorldScale(v).x>300)o.layers.mask=0;});};"
if not E_('BAL',''): R0=R0+NOB
HQ="(window.__Hq=W.REX.d.mi.getObjectByName('Head').getWorldPosition(new THREE.Vector3()))"
def PAS(x,v,z0): return "if(W.REX.d&&window.__rl==null&&window.__T0){const d=W.REX.d,g=d.g;g.scale.setScalar(3.9);d.mi.position.y=0;d.r4x=null;d.r4v=%s;const N=%s;for(let k=0;k<N;k++){const z=%s-(N-k)*(%s)/60;g.position.set(%s,W.GH(%s,z)-0.15,z);W.rexStep(d,1/60);}window.__rl=0;}"%(v,E_("NPAS","150"),z0,v,x,x)
def PIEDS(): return "".join("{const q=W.REX.d&&W.REX.d.mi.getObjectByName('%s_ToeBase');if(q){const p=q.getWorldPosition(new THREE.Vector3()),hp=Math.max(0,p.y-1.2);%swindow.%s.material.uniforms.uA.value=0.9*Math.max(0,1-hp/5);}}"%(k,SHD.replace('__SHY',n)%("p.x","W.GH(p.x,p.z)+.07","p.z+0.6","6.5","8.5"),n) for k,n in (('L','__SHL'),('R','__SHR')))
# pied planté : tant qu'une patte est au sol, le corps est recalé pour que ses doigts ne glissent pas
LOCK="if(W.REX.d){const d=W.REX.d,g=d.g;g.updateMatrixWorld(true);const P={};for(const k of ['L','R']){const q=d.mi.getObjectByName(k+'_ToeBase');P[k]=q.getWorldPosition(new THREE.Vector3());}let f=window.__pf;const o=f=='L'?'R':'L';if(!f||P[o].y<P[f].y-0.05){f=f?o:(P.L.y<P.R.y?'L':'R');window.__pf=f;window.__lk=P[f].clone();}const dx=window.__lk.x-P[f].x,dz=window.__lk.z-P[f].z;window.__ax+=dx;window.__az+=dz;g.position.x+=dx;g.position.z+=dz;g.updateMatrixWorld(true);(window.__PL||(window.__PL=[])).push([+T.toFixed(3),f,+(P[f].x+dx).toFixed(2),+(P[f].z+dz).toFixed(2),+P[f].y.toFixed(2),+P[o=='L'&&f!='L'?'L':(f=='L'?'R':'L')].y.toFixed(2),+g.position.z.toFixed(2)]);}"
S={}
GX=E_("GX","56.6"); VV=E_("VV","6.5")      # T-Rex : ligne et allure
# A : derrière ma voiture, les taxis reculent vers nous, le T-Rex les suit
VA4=[(TX,"52.3","-14+15*T","-15",HR),(TX,"55.6","-25+14*T","-14",HR),("car_police3","52.0","-36+14*T","-14",HR)]
S["A"]=lambda n,ev:Z43("A",(60,8,PI),0,VA4,T_(E_("P","c.x-2.3,1.75,c.z+9.5"),E_("T","c.x-2.6,6.6,c.z-26"),E_("F","66")),n,ev,keys="[[0,99,0,0,1]]",vt=8,extra=R0,body=RXS(GX,"-40+%s*T"%VV))
# A2 : autre ouverture, au ras du sol, taxi qui recule plein cadre et pattes derrière
S["A2"]=lambda n,ev:Z43("A2",(60,60,PI),0,[(TX,"54.6","-12+9*T","-9",HR),(TX,"58.2","-20+9*T","-9",HR)],T_(E_("P","56.4,2.6,4+6*T"),E_("T","56.2,8.2,-28+6*T"),E_("F","64")),n,ev,keys="[[0,99,0,0,1]]",vt=8,extra=R0,body=RXS("56.4","-43+7.5*T"))
# B : je recule, lui avance
S["B"]=lambda n,ev:Z43("B",(60,8,PI),-3,[(TX,"52.3","6+12*T","-12",HR)],T_(E_("P","c.x-2.5,1.7,c.z+9.6"),E_("T","c.x-2.1,7.4,c.z-20"),E_("F","70")),n,ev,keys="[[0,99,0,-1,0]]",vt=8,wps=[[60,-900]],extra=R0,body=RXS("56.6","-34+13*T"))
# C : il se penche et crie
S["C"]=lambda n,ev:Z43("C",(60,8,PI),0,[],HDP+"const sk=0.07*Math.sin(T*71)*Math.exp(-Math.pow((T-1.5)/0.6,2));"+T_(E_("P","53.2+sk,6.5,c.z+13"),E_("T","Hd.x+1.5+sk,Hd.y*0.68,Hd.z"),E_("F","64")),n,ev,keys="[[0,99,0,0,1]]",vt=8,extra=R0,body=PAS("57.6",E_("CV","2.4"),"-17")+RXS(E_("CX","57.6"),"-17+%s*T"%E_("CV","2.4"),"%s*(u=>1-u*u*(3-2*u))(Math.max(0,Math.min(1,(T-0.1)/1.1)))+%s"%(E_("R1","0.7"),E_("R2","0.4")),E_("RO","1.75"),li=E_("LC","10"),em=E_("EMC","1.0"),LP=E_("LPC",HQ+".x-5,window.__Hq.y+1,window.__Hq.z+9"))+PIEDS())
# D : il enjambe la voiture
S["D"]=lambda n,ev:Z43("D",(60,8,PI),0,[],T_(E_("P","c.x-11.0,3.6,c.z+13.0"),E_("T","c.x+0.2,4.4,c.z-2"),E_("F","56")),n,ev,keys="[[0,99,0,0,1]]",vt=8,extra=R0,body="if(window.__rl==null){window.__ax=window.__az=0;window.__pf=null;window.__PL=[];}"+PAS(E_("DX","60.0"),E_("DV","6.5"),E_("DZ","-3"))+RXS(E_("DX","60.0")+"+(window.__ax||0)","%s+%s*T+(window.__az||0)"%(E_("DZ","-3"),E_("DV","6.5")),li=E_("LDD","1.3"),em=E_("EMD","1.6"),LP=E_("LPD","c.x-9,5.5,c.z+15"))+LOCK+PIEDS())
# E : tout le monde le suit, cap +z
VE=[(TX,"55.4","c.z+9+0*T","6.5","0"),("car_police3","59.4","c.z+17","6.5","0"),(TX,"52.2","c.z+14","6.5","0")]
S["E"]=lambda n,ev:Z43("E",(59.6,-60,0),6.5,VE,T_(E_("P","c.x-1.3,3.0+0.15*T,c.z-10"),E_("T","c.x-2.6,6.4,c.z+26"),E_("F","62")),n,ev,keys="[]",wps=[[59.6,900]],vt=6.5,extra=R0,body=RXS("56.4","-60+50+6.5*T",li="5"))
_SD=S["D"]
def _D(n,ev):
  s=_SD(n,ev); s["fps"]=float(E_("FPSD","80")); return s   # pas lourd : vraies images à 80 par seconde, lues à 60
S["D"]=_D
if __name__=="__main__" and len(sys.argv)>2:
  run([S[a.split(':')[0]](int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
