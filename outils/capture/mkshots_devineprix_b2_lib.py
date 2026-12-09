exec(open('/root/w/lx/plans.py').read())
F=FL("0x5a5560","0.05")
def AT(inner,t): return "return ((T)=>{"+inner+"})(T*0+(%s));"%t
def EXT(name,inner,n=1,t=None,pre=30,wait=2500,extra=""):
  body=AT(inner,t) if t is not None else inner
  return SHX(name,body,n,pre=pre,car=False,wait=wait,extra=extra)
def INT(name,inner,n=1,t=None,pre=30,wait=2500):
  body=F+(AT(inner,t) if t is not None else inner)
  return SHX(name,body,n,pre=pre,car=False,wait=wait)
SNOWFIX="{const X=window.__SNW().XM;if(X&&X.snow){X.snow.material.sizeAttenuation=false;X.snow.material.size=4.5;X.snow.material.needsUpdate=true;}}"
HIDEAPT="if(window.__APG)window.__APG.visible=false;"
SHOWAPT="if(window.__APG)window.__APG.visible=true;"
def EXT(name,inner,n=1,t=None,pre=30,wait=2500,extra=""):
  inner=HIDEAPT+inner
  body=AT(inner,t) if t is not None else inner
  return SHX(name,body,n,pre=pre,car=False,wait=wait,extra=SNOWFIX+extra)
def INT(name,inner,n=1,t=None,pre=30,wait=2500,extra=""):
  inner=SHOWAPT+inner
  body=F+(AT(inner,t) if t is not None else inner)
  return SHX(name,body,n,pre=pre,car=False,wait=wait,extra=SNOWFIX+extra)
