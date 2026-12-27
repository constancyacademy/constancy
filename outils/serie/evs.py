import json,sys,os,time
def ev(d,js):
  J=f'/root/cap/{d}/ev{int(time.time()*1000)}.json'; json.dump({"out":"/tmp","w":int(sys.argv[3]),"h":int(sys.argv[4]),"eval":js},open(J+'.t','w')); os.rename(J+'.t',J)
  while not os.path.exists(J+'.done'): time.sleep(.5)
  return open(J+'.res').read() if os.path.exists(J+'.res') else open(J+'.err').read()
if __name__=="__main__": print(ev(sys.argv[1],sys.argv[2]))
