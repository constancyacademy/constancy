import sys
exec(open('/root/w/dp/lib.py').read())
which=sys.argv[1].split(',') if len(sys.argv)>1 else None
EO="const u=Math.min(1,Math.max(0,T-0.517)/2.2),e=u*u*(3-2*u),s=Math.max(0,(e-0.30)/0.70);"
P={
 "A":lambda:EXT("A",L(("-45","30+60*T","55"),("28","190+40*T","-28"),70),n=102,t="T"),
 "B":lambda:EXT("B",L(("-20","215+40*T","30"),("28","270+30*T","-28"),62),n=90,t="T"),
 "E":lambda:INT("E",EO+LLT(("2","1.6-3.6*e","-3+30*e"),("2","1.2-170*s*s","10+40*e"),66),n=96,t="T+0.9"),
 "J1":lambda:INT("J1",LLT(("10.2+1.4*T","1.0","4.2+1.4*T"),("24","0.0","18"),66),n=75,t="T"),
 "J2":lambda:INT("J2",LLT(("13.2-0.6*T","0.85","2.6+0.5*T"),("12.4-0.6*T","0.35","15.3"),62),n=75,t="T"),
 "P":lambda:EXT("P",L(("-260+25*T","120+4*T","220-10*T"),("28","170","-28"),45),n=120,t="T"),
}
S=[P[k]() for k in (which or P.keys())]
run(S,"/root/w/dp/fin",1080,1920,name="dpfin_"+"".join(which or P.keys()),wait=False); print("queued",[s["name"] for s in S])
