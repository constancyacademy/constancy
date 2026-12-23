A=open('/home/claude/constancy/index_cap.html').read(); s=open('/home/claude/c320/index.html').read()
i=A.index('window.__SETCM'); j=A.index('SHUT, WALKERS',i); ins=A[i:j]
def rep(a,b,req=True):
    global s
    c=s.count(a); print(c,a[:70]); 
    if c==1: s=s.replace(a,b)
    elif req: raise SystemExit('MANQUE')
rep('window.__W = () => ({',ins.replace('window.__W = () => ({','window.__W = () => ({',1) if ins.count('window.__W = () => ({')==1 else 0)
a='valeurs neutres */\n  renderFrame();'
rep(a,a.replace('renderFrame();','try { window.__PRE && window.__PRE(); } catch (e) { console.log("LOG PRE "+e.message); } renderFrame();'))
rep('const R = LIGHT ? 85 : 135','const R = window.__TR || (LIGHT ? 85 : 135)',0)
rep('new THREE.InstancedMesh(g, m, LIGHT ? 90 : 220); im.count = 0;','new THREE.InstancedMesh(g, m, 2600); im.count = 0;',0)
rep('n >= (LIGHT ? 90 : 220)','n >= 2600',0)
rep('R = was.has(k) ? (PALMX.R || 80) + 15 : (PALMX.R || 80);','R0 = window.__TR || PALMX.R || 80, R = was.has(k) ? R0 + 15 : R0;',0)
rep('PALMX.N = (typeof PHONE !== "undefined" && PHONE) ? 36 : 140;','PALMX.N = 2600;',0)
k='window.__W = () => ({'
extra='get %s(){try{return %s;}catch(e){return undefined;}},'
for n in 'XM SNC SNW MKN SNOW SKID sncBurst sncTick updateXmas xmasDay G6 LOD distCull snowOn renneMesh renneAnim deckPt ACT actStart actClean actEnd giftBox agent stepAgent FW fwBurst startParachute carDef rc hourNow GH updateSkid SKID snowFree camera scene me carMesh NCK keys sfx SND lampPos rentals'.split():
    if ('get %s()'%n) not in s: s=s.replace(k,k+extra%(n,n),1)
open('/home/claude/c320/index_cap.html','w').write(s)
