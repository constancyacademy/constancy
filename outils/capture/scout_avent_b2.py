import sys,os,json
sys.argv=[sys.argv[0]]+sys.argv[1:]
exec(open('/root/w/n2/shots.py').read().split("if __name__")[0])
out=sys.argv[1]; jobs=json.loads(sys.argv[2])  # [[name,day,V,kw]] ; kw "top" = vue de dessus
sh=[S("xs",1,0,1,ORB(),pre=2)]
for nm,day,V,kw in jobs:
  if kw=="top":
    body=L(("140","95","28.01"),("140","0","28"),70)
  else:
    body=ORB(**kw)
  s=S(nm,day,V,1,body,pre=2)
  sh.append(s)
run(sh,out,1080,1920,name=os.path.basename(out),wait=True); print("done")
