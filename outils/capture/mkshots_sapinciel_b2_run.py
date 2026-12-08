import sys,os,json
exec(open('/root/w/e3/shots_b2.py').read().split("if __name__")[0])
exec(open('/root/w/e3/shots_b2.py').read().split("print(\"ok\")",1)[1])
out=sys.argv[1]; w=int(sys.argv[2]); pre=int(sys.argv[3]); n=int(sys.argv[4]); ev=int(sys.argv[5])
run([MKS2("x",CAMS2["A"],n=1),MKS3("M",n,pre,ev)],out,w,w*16//9,name=os.path.basename(out),wait=True); print("ok")
