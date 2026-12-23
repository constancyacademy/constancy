import sys,re
s=open('/home/user/constancy/index.html',encoding='utf-8').read().split('\n')
pat=re.compile(sys.argv[1]); n=int(sys.argv[2]) if len(sys.argv)>2 else 30; a=int(sys.argv[3]) if len(sys.argv)>3 else 60; b=int(sys.argv[4]) if len(sys.argv)>4 else 120
k=0;last=(-1,-999)
for i,l in enumerate(s,1):
    if len(l)>200000: continue
    for m in pat.finditer(l):
        if last[0]==i and m.start()<last[1]: continue
        last=(i,m.end()+b); print(i,'…',l[max(0,m.start()-a):m.end()+b]); k+=1
        if k>=n: sys.exit()
