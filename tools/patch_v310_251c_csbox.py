# V310.251c · le bouclier caméra (249b) avait repris le nom csBox de la campagne : la campagne ne se construisait plus
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:60],c); s=s.replace(a,b)
rep("function csBox(m) { let b = m.userData.csb;","function camBox(m) { let b = m.userData.csb;")
rep("const v = m.worldToLocal(CSH.v.copy(cp)), b = csBox(m),","const v = m.worldToLocal(CSH.v.copy(cp)), b = camBox(m),")
rep("m.updateMatrixWorld(); const b = csBox(m), sc =","m.updateMatrixWorld(); const b = camBox(m), sc =")
open(p,'w',encoding='utf-8').write(s)
