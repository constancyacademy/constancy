exec(open('/root/w/j6/plans.py').read().replace('if __name__=="__main__":','if False:'))
import sys
sel=sys.argv[1].split(','); n=int(sys.argv[2]); out=sys.argv[3]
for k in sel:
  s=shot("j6_"+k,P[k],dayT=840,n=n,wait=2500,js=notraf+NOPAN+SNOWFIX); s["fps"]=60; s["pre"]=20
  print(run([s],out,w=1080,h=1920,wait=False)); time.sleep(1.2)
