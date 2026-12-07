import sys,json
exec(open('/root/w/e3/shots.py').read().split("if __name__")[0])
sh=[MKS("x",CAMS["A"],n=1),MKS("C",CAMS["C"],n=45,pre=421)]
d={"out":"/root/w/e3/fin1c","w":1080,"h":1920,"shots":sh}
json.dump(d,open("/root/cap/jobs2/c2.json.tmp","w")); import os; os.rename("/root/cap/jobs2/c2.json.tmp","/root/cap/jobs2/c2.json"); print("ok")
