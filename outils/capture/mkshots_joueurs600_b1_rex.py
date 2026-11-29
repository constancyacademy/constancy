exec(open('/root/w/jo/lib.py').read())
V={"R1":(LC2(camR(1.3,"26","-10","1.0+5*T","EYES",0.5,0.55,62)),108),
"R2":(LC2(camA(1.0,"1.25+0.10*T","40-4*T","(2+3*T)","EYES",0.5,0.50,60)),84),
"R3":(LC2(camR(1.0,"18","8","0.8+4*T","EYES",0.5,0.52,68)),60),
"R5":(LC2(camA(1.0,"2.0-0.12*T",52,10,"L_Foot",0.5,0.58,"(84+3*T)")),84)}
sel=sys.argv[1].split(',')
sh=[MKJ("x",V["R1"][0],light=1.6)]+[MKJ(k,V[k][0],n=V[k][1],light=1.6) for k in sel]
print(run(sh,'/root/w/jo/fin',w=1080,h=1920,name=sys.argv[2],wait=False))
