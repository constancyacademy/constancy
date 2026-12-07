import sys
exec(open('/root/w/e3/lib.py').read())
CAMS={
 "A":CF(("mx+0.5","my+7","mz+13"),("(mx+0.5)+(140-mx-0.5)/Math.hypot(140-mx-0.5,15-mz)*10","my+7-5.1","(mz+13)+(15-mz)/Math.hypot(140-mx-0.5,15-mz)*10"),"64","A"),
 "B":CF(("mx-6","Math.max(2.0,my*0.55+1.8)","Math.min(mz+8,63)"),("mx*0.45+139*0.55","my*0.6+4.5","mz*0.45+30*0.55"),"62","B"),
 "C":CF(("136.45+8*Math.cos(1.85-0.08*(T-3.8))","1.6+0.2*(T-3.8)","45.75+8*Math.sin(1.85-0.08*(T-3.8))"),("138","6.5","34"),"60","C"),
}
if __name__=='__main__':
  out=sys.argv[1]; w=int(sys.argv[2]); spec=json.loads(sys.argv[3])  # [[name,cam,pre,n]]
  sh=[MKS("x",CAMS["A"],n=1)]
  for nm,c,pre,n in spec: sh.append(MKS(nm,CAMS[c],n=n,pre=pre))
  run(sh,out,w,w*16//9,name=os.path.basename(out),wait=True); print("ok")
