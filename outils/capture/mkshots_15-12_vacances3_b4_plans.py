exec(open('/root/w/pa/pa.py').read())
pl="[cx+fx*(8+24*T)+rx*(0.6+1.0*T),cy+9.0+3.4*T,cz+fz*(8+24*T)+rz*(0.6+1.0*T),h0,-0.12,0.10]"
# A : saut au coucher, l'avion repart, la voile s'ouvre, la caméra plonge avec lui
def A(): return PB(30,820,190,PI,17,10,op="0.30+T*1.5",plane=pl)+CQ("8.8-1.3*T","2.4-2.2*T","3.8-1.9*T","3","0.0","2.6-0.5*T",62),690
# B : le Mont Constanti en plein jour, la voile file devant les lettres
def B(): return PB(-30,-1330,122,PI,19,7,dive=0.2,bank="0.10+0.10*Math.sin(T*2)")+CQ("12.5-2.2*T","3.4-3.6*T","2.6","24","-1.0+1.6*T","2.4",62),420
# C : de face, ciel bleu, orbite
def C(): return PB(-1900,700,120,PI/2+0.6,15,9,bank="-0.14*Math.cos(T*2.2)")+CQ("-6.6*Math.cos(0.95-0.85*T)","6.6*Math.sin(0.95-0.85*T)","0.2+0.5*T","0","0","2.9",62),420
# D : La Palme sous ses pieds
def D_(): return PB(-1900,640,118,PI/2+0.3,18,16,dive=0.4,bank="0.16*Math.sin(T*2.4+0.4)")+CQ("8.5-1.5*T","-2.6+3.2*T","9.5","12","0","-6",66),470
# E : piqué vers le quartier, le sol se rapproche
def E_(): return PB(-390,300,112,PI/2,15,24,dive=0.75,ad=5.5,bank="0.10*Math.sin(T*2.1)")+CQ("7.5-1.2*T","1.8-1.8*T","8.6","11-3*T","0.0","-7-2*T",66),480
S={"A":A,"B":B,"C":C,"D":D_,"E":E_}
if __name__=="__main__":
  out=sys.argv[1]; Wd=int(sys.argv[2])
  b,d=S["A"](); sh=[PSH("w0",b,2,pre=3,dt=d,wait=int(os.environ.get("WAIT0","3000")))]
  for a in sys.argv[3:]:
    q=a.split(':'); k=q[0]; t0=float(q[1]); n=int(q[2]); ev=int(q[3]) if len(q)>3 else 1
    b,d=S[k](); sh.append(PSH(k+"_%03d"%int(round(t0*100)),b,n,t0=t0,dt=d,every=ev,pre=int(os.environ.get("PRE","14")),extra="window.__TR=%s;"%os.environ.get("TRR","0")+"{const W=window.__W();(W.boats||[]).forEach(b=>{if(b.mesh&&b.mesh.__bo){delete b.mesh.visible;b.mesh.visible=true;b.mesh.__bo=0;}});[window.__TXI,window.__ME].forEach(o=>{if(o)o.visible=false;});(window.__BTS||[]).forEach(o=>o.visible=false);}"))
  print(run(sh,out,w=Wd,h=Wd*16//9))
