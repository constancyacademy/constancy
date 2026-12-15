import os,sys,json
SRC=open('/home/claude/rushes/outils/capture/mkshots_vacances10_b1_jetski.py').read()
exec(SRC.split("sel=sys.argv[1]")[0])
COL=int(os.environ.get("COL","0"))
X0=float(os.environ.get("X0","-460")); Z0=float(os.environ.get("Z0","94")); H0=float(os.environ.get("H0",str(-3.14159265/2)))
def JSET2(side=0.0):
  s=JSET(side).replace("-460",str(X0)).replace(",94);",","+str(Z0)+");").replace("z:94","z:"+str(Z0)).replace("m.rotation.y=-Math.PI/2","m.rotation.y="+str(H0)).replace("h:-Math.PI/2","h:"+str(H0))
  return s
NEON=("{const W7=window.__W();try{W7.P.gadCol=W7.P.gadCol||{};W7.P.gadCol.g01=%d;W7.GSHOP.trial={id:'g01',until:1e15};W7.GSHOP.dirtyCar=true;"
      "W7.GSHOP.offT=1e15;}catch(e){console.log('LOG neonerr '+e.message);}}")%COL
def JS2(name,cam,n,pre=90,side=0.0,dt=None):
  js=NO+NOPLANE+HB+UNFPV+notraf+HYP+NOSTAR+JSET2()+("window.__JSIDE=%f;"%side)+NEON
  s=shot(name,cam,dayT=dt or DTJ,n=n,toff=0,wait=2500,js=js); s["far"]=20000; s["fps"]=60; s["pre"]=pre
  return s
CAMS.update({
 "L1":CJ("6-1.0*T","3.2","0.9","0","0","0.5","58"),   # devant-côté, bas sur l'eau
 "L2":CJ("4","4.5","0.7","-2","0","0.4","56"),
 "L3":CJ("-5","3.5","1.4","3","0","0.6","56"),
 "TOP":CJ("-2","2","6","2","0","0","62"),
})
if __name__=="__main__":
  sel=sys.argv[1].split(','); n=int(sys.argv[3]); every=int(os.environ.get("EVERY","1"))
  sh=[JS2("x",CAMS["F"],1,pre=10)]
  for k in sel:
    s=JS2(k,CAMS[k],n); s["pre"]=int(os.environ.get("PRE","90")); s["every"]=every; sh.append(s)
  print(run(sh,sys.argv[2],w=int(os.environ.get("WW","540")),h=int(os.environ.get("HH","960")),name=os.path.basename(sys.argv[2])))
