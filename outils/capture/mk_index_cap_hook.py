import re,glob
src=open('/root/game/index.html').read()
names=set()
for f in glob.glob('/home/claude/rushes/outils/capture/*.py')+glob.glob('/home/claude/rushes/outils/capture/*.js')+glob.glob('/root/w/**/*.py',recursive=True):
    names|=set(re.findall(r'\bW\d*\.([A-Za-z_$][\w$]*)',open(f).read()))
names|=set("MET metStart metClean metSpot QK sqStart sqClean sqEnd updateSeisme shakeAdd FIRE fireStart fireEnd fireBurst fireTruck fireBoom fireTank fireEligible fireTex CT ctStart VOL volStart volLaunch updateVolcano CY cyStart REXE rexEscStart ARCH APTX AGENCE buildApt APT_SPEC aptSpot aptToW aptToL HYPE makeHuman TF tfStart streetSpot GH SND homeLight CAM camShake SHAKE".split())
kw=set("const let var if else for while return function new this true false null undefined class try catch typeof in of do switch case default break continue delete void with yield await async import export super extends static get set".split())
names={n for n in names if n not in kw and not n.startswith('__')}
i=src.index('window.__W = () => ({')+len('window.__W = () => ({')
ins=''.join('get %s(){try{return %s;}catch(e){return undefined;}},'%(n,n) for n in sorted(names))
open('/root/game/index_cap.html','w').write(src[:i]+ins+src[i:])
print(len(names))
p='/root/game/index_cap.html'; s=open(p).read(); k='} updateCrowds'
a='console.warn("foules", e); } } renderFrame();'
assert s.count(a)==1
s=s.replace(a,a.replace('renderFrame();','try { window.__PRE && window.__PRE(); } catch (e) { console.log("LOG PRE "+e.message); } renderFrame();'))
open(p,'w').write(s); print('hook ok')
s=open(p).read(); s=s.replace('window.__W = () => ({','window.__SETCM = m => { carMesh = m; }; window.__W = () => ({',1); open(p,'w').write(s)
s=open(p).read()
assert s.count('const R = LIGHT ? 85 : 135')==1; s=s.replace('const R = LIGHT ? 85 : 135','const R = window.__TR || (LIGHT ? 85 : 135)')
assert s.count('new THREE.InstancedMesh(g, m, LIGHT ? 90 : 220); im.count = 0;')==1; s=s.replace('new THREE.InstancedMesh(g, m, LIGHT ? 90 : 220); im.count = 0;','new THREE.InstancedMesh(g, m, 2600); im.count = 0;')
assert s.count('n >= (LIGHT ? 90 : 220)')==1; s=s.replace('n >= (LIGHT ? 90 : 220)','n >= 2600')
open(p,'w').write(s); print('arbres ok')
s=open(p).read()
a='R = was.has(k) ? (PALMX.R || 80) + 15 : (PALMX.R || 80);'; assert s.count(a)==1; s=s.replace(a,'R0 = window.__TR || PALMX.R || 80, R = was.has(k) ? R0 + 15 : R0;')
a='PALMX.N = (typeof PHONE !== "undefined" && PHONE) ? 36 : 140;'; assert s.count(a)==1; s=s.replace(a,'PALMX.N = 2600;')
open(p,'w').write(s); print('palmiers ok')
