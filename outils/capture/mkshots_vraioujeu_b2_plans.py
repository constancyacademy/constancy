exec(open('/root/w/vj/lib.py').read())
# FH : fête foraine plus large et plus haute, sous la pluie, visée haute (dallage sous 15 %)
def FH(): return HL(("-405-2.5*U","9.5","-47"),("-575","30","-58"),60).replace("T*","U*")
# C2 : grue de révélation prolongée, elle continue à avancer au-dessus de la Constancy City
def C2():
  return (CARXT("-80",24,"-52.4",tv="U")+"const k=Math.min(1,U/1.2),e=k*k*(3-2*k);const q=Math.max(0,U-1.2);"
          +L(("-30+4*e+16*q","1.25+42*e+3*q","-49.2-6.5*e"),("-60+14*e+24*q","5.5-5.5*e","-55.5"),"52+10*e"))
# TR : travelling latéral le long des vitrines sous la pluie
def TR(x0=-30,z=-53.5,tz=-66,v=3.2,h=1.5): return HL(("%f+%f*U"%(x0,v),"%f"%h,"%f"%z),("%f+%f*U+6"%(x0,v),"2.8","%f"%tz),56).replace("T*","U*")
def TR2(): return HL(("-12+3.2*U","1.5","-58.5"),("-6+3.2*U","2.8","-46"),56).replace("T*","U*")
# LG : au ras de la chaussée mouillée, la caméra avance dans la rue néon
def LG(h=0.35,x0=-20,z=-56.0,v=-4.0,ty=2.5): return HL(("%f+%f*U"%(x0,v),"%f"%h,"%f"%z),("%f+%f*U-60"%(x0,v),"%f"%ty,"-56"),58,ap=0.006,at=0.03).replace("T*","U*")
