exec(open('/root/w/js/jk.py').read())
H1=-PI/2+0.06
BT="{const W7=window.__W();if(!window.__BTS){window.__BTS=[[16,7.5,0.15],[33,-8.5,-0.2],[52,8.5,0.1]].map(()=>{const b=W7.makeRide('bateau');if(b.userData.wake)b.userData.wake.visible=false;W7.scene.add(b);return b;});}}"
def BOATS(x0,z0,h,L,on=1):
  fx,fz=math.sin(h),math.cos(h); rx,rz=-fz,fx
  o="{"+BT+"const L=%s;window.__BTS.forEach((b,i)=>{const q=L[i];b.visible=!!q;if(q){b.position.set(q[0],-0.35,q[1]);b.rotation.y=q[2];}});}"%json.dumps([[x0+fx*d+rx*s,z0+fz*d+rz*s,h+a] for d,s,a in L])
  return o
def P1(): return JB(-690,470,H1,27)+'window.__J.wk=0;'+CR("2.6+3.1*(1-Math.exp(-2.4*T))+0.05*Math.sin(T*9)","1.9-1.35*(1-Math.exp(-1.6*T))","0.95+0.06*Math.sin(T*7)","14","-0.5+0.4*Math.exp(-2*T)","2.8",62), (2.25,1.62,-0.15,1.35), (-730,470), BOATS(-690,470,H1,[[13,6.5,0.15],[27,-7.5,-0.2],[43,7.0,0.1]])
def P2(): return JB(-560,490,PI-0.10,24)+CR("-3.7+2.9*T","8.6-0.9*T","0.60+0.04*Math.sin(T*8)","-0.6-2.9*T","-12","5.0",56), (1.70,1.40,0.0,1.6), (-590,460)
def P4(): return JB(-600,470,H1,26,simax=0.22)+CR("-(5.0-0.9*T)","1.5-0.9*T","0.75+0.04*Math.sin(T*8)","0.2","0.0","1.0",54), (1.95,1.75,0.0,1.1), (-600,470)
def P3(): return JB(-690,500,-PI/2+0.02,26)+CR("7.5+2.6*T","0.5+0.15*T","3.3+1.9*T","14","-2.6","0.6",62), (1.74,1.56,0.0,2.2), (-740,500)
S={"P1":P1,"P2":P2,"P3":P3,"P4":P4}
if __name__=="__main__":
  out=sys.argv[1]; Wd=int(sys.argv[2]); t0=0
  sh=[JSH("w0",JB(-690,490,H1,24)+CR(5,0,2,10,0,1,60),2,pre=3,wait=int(os.environ.get("WAIT0","2500")))]
  for a in sys.argv[3:]:
    q=a.split(':'); k=q[0]; n=int(q[1]); t0=float(q[2]) if len(q)>2 else 0.0; ev=int(q[3]) if len(q)>3 else 1
    R_=S[k](); b,d,bo=R_[:3]; ex=R_[3] if len(R_)>3 else BOATS(0,0,0,[]); sh.append(JSH(k if t0==0 else k+"t%d"%int(t0*10),b,n,t0=t0,dawn=d,every=ev,pre=int(os.environ.get("PRE","40")),extra=NOBOAT(*bo)+ex))
  print(run(sh,out,w=Wd,h=Wd*16//9))
