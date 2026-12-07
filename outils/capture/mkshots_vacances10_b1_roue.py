import os,sys,json
exec(open('/root/w/fe/ex.py').read())
js=NO+NOPLANE+HB+UNFPV+notraf+HYP+NOSTAR+SETME(-300,-60)
def S(nm,body,n): 
  s=shot(nm,body,dayT=420,n=n,wait=2500,js=js); s["far"]=20000; s["fps"]=60; s["pre"]=6; return s
sh=[S("x",L((-430,4.3,-51.5),(-560,20,-58),56),1),S("roue",L(("-428-4.5*T","4.0+0.5*T","-50.5-0.6*T"),("-560","21","-58"),56),72)]
print(run(sh,sys.argv[1],w=1080,h=1920,name=os.path.basename(sys.argv[1]),wait=False))
