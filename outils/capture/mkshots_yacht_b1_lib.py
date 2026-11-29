exec(open('/home/claude/rushes/outils/capture/mkshots_milliardaires_b1.py').read())
YX,YZ=-1368.4,833.0
UX,UZ=0.936,-0.352   # direction yacht -> ville
def YP(D,h,side=0): return ("(%f)-(%f)*(%s)+(%f)*(%s)"%(YX,UX,D,-UZ,side),"%s"%h,"(%f)-(%f)*(%s)+(%f)*(%s)"%(YZ,UZ,D,UX,side))
def YT(D,h,side=0): return ("(%f)+(%f)*(%s)+(%f)*(%s)"%(YX,UX,D,-UZ,side),"%s"%h,"(%f)+(%f)*(%s)+(%f)*(%s)"%(YZ,UZ,D,UX,side))
def SH(k,b,n=1,o=0):
  s=MK(k,b,n=n,o=o); s["fps"]=60; s["toff"]=o; return s
