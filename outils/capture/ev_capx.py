import json,os,time,sys
name=sys.argv[1]; ev=sys.argv[2]
j={'out':'/root/jobs/'+name,'w':270,'h':480,'shots':[],'eval':ev}
f='/root/jobs/%s.json'%name; json.dump(j,open(f+'.tmp','w')); os.rename(f+'.tmp',f)
t=time.time()
while not os.path.exists(f+'.done') and time.time()-t<300: time.sleep(2)
for s in ('.res','.err'):
  if os.path.exists(f+s): print(open(f+s).read()[:3000])
