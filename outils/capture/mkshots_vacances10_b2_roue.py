import sys,os
exec(open('roue2.py').read())
C={"N1":NAC(22,"3.0","0.8","0.5","-1","4","-10","62"),
   "N2":NAC(22,"2.6","1.2","-1.0","0.5","-5","12","64"),
   "W1":WV("38","5","34","60"),
   "W2":WV("26","3","-30","58")}
sel=sys.argv[1].split(','); n=int(sys.argv[3]); fps=int(sys.argv[4]); W_=int(sys.argv[5])
sh=[S("x",C[sel[0]],1)]+[S(k,C[k],n,fps=fps) for k in sel]
print(run(sh,sys.argv[2],w=W_,h=W_*16//9,name=os.path.basename(sys.argv[2])))
