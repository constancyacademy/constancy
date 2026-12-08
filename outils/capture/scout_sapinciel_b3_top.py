import sys,os,json,math
exec(open('/root/w/e3/lib.py').read())
out=sys.argv[1]

sh=[]
for nm,p,t,fov in [("top",("140","95","40.01"),("140","0","40"),70),("topw",("140","60","40.01"),("140","0","40"),70)]:
  sh.append(shot(nm,SAPD(11)+NOHELI+look(p,t,fov),dayT=690,n=1,wait=4000,js=NO+NOPLANE+HB+NOSTAR+NOHELI+SAPD(11)))
run(sh,out,1080,1920,name="scout_"+os.path.basename(out),wait=True); print("ok")
