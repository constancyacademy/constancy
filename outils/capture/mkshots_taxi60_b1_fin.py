exec(open('/root/w/tx/lib.py').read())
import sys
which=sys.argv[1].split(','); out=sys.argv[2]
GAP="(10-3*Math.min(Math.max(R,0)/1.9,1)-2*(u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u);})((R-2)/3))"
SX=X0-(14*5.0+14**2/12.0)
S={}
S["T1"]=(sim("0",5.0,GAP)+L(("sx-6.5","sy+1.1","%f+2.2"%ZS),("sx+3","sy+0.8","%f"%ZS),46),"",0.2,120)
S["T2"]=(sim("2.0",5.0,GAP)+L(("sx-1.5","sy+1.0","%f-4.6"%ZS),("sx+3.2","sy+0.8","%f"%ZS),54),"",0.2,84)
S["T3"]=(sim("3.4",5.0,GAP)+L(("sx+3","sy+15","%f+0.6"%ZS),("sx+3","sy","%f"%ZS),55),"",0.2,84)
S["T4"]=(sim("4.6",5.0,GAP)+L(("%f-4.0"%SX,"1.2","%f-5.2"%ZS),("sx+1","sy+0.8","%f"%ZS),46),"",0.2,96)
S["T5"]=(sim("7.4",5.0,GAP)+L(("sx+3.0+4.2*Math.cos(2.4+0.3*T)","sy+1.4","%f+4.2*Math.sin(2.4+0.3*T)"%ZS),("sx+2.5","sy+0.8","%f"%ZS),50),"",0.2,96)
S["T5b"]=(sim("7.4",5.0,GAP)+L(("sx+3.0+7.5*Math.cos(2.2+0.12*T)","sy+1.5","%f+7.5*Math.sin(2.2+0.12*T)"%ZS),("sx+3.0","sy+0.8","%f"%ZS),48),"",0.2,96)
sh=[MKM("X",S["T1"][0],n=1,o=0.2,fps=60)]
for k in which:
  b,js,o,n=S[k]; sh.append(MKM(k,b,n=n,o=o,js=js,fps=60))
print(run(sh,out,w=1080,h=1920,wait=False))
