from lib import *
P2_={'ga':P['ga'],'an6':AP(cx=-470,cz=-104,h=2.5,D0=80,v=50,a0=58,a1=8,lat=-5,lat0=-18,ty=46),'fm1':FM()}
items=[["w","ga",1,0,960],["an6","an6",92,0,960],["fm1","fm1",170,0.4,960],["ga","ga",165,0,960]]
job('full1','/root/w/a3/full',60,1080,items,P2_)
print('fini')
