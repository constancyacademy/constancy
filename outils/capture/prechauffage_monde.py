exec(open('/root/w/pa/shots.py').read().split('if __name__')[0])
sh=[]
for i,k in enumerate(["B","B","B","E","D","B"]):
  b,d=S[k](); s=PSH("w%d%s"%(i,k),b,2,pre=3,dt=d,wait=(45000 if i<4 else 3000)); sh.append(s)
print(run(sh,"/root/w/pa/warm",w=270,h=480))
