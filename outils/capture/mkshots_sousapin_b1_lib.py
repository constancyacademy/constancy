exec(open('/root/cap/h.py').read())
exec(open('/root/w/ca/lib.py').read())
exec(open('/root/w/ca2/common.py').read())
SAP9="{const W6=window.__W();const X=W6.XM;if(X){X.off=false;if(X.day!==9){X.day=9;if(X.g){W6.scene.remove(X.g);X.g=null;}X.built=false;}if(!X.built){try{W6.xmasBuild();}catch(e){console.log('LOG xm '+e.message);}}if(!X.lampsDone){try{W6.xmasLamps();}catch(e){}}}}"
NACRE="{const g=window.__SUVG;if(g&&g.userData&&g.userData.nacre){g.userData.nacre.em=[];}}"
def SP(name,body,n,dt=690,car=True,pre=30,extra=""):
  ex=SAP9+NOME+NOCAR2+(CARJ("nacre")+NACRE if car else NOSUV)+extra
  return SHF(name,SAP9+NOCAR2+(NACRE if car else "")+body,n,pre=pre,dt=dt,me=(60,200),people=False,extra=ex)
