import re,glob
src=open('/home/claude/constancy/index.html').read()
names=set()
for f in glob.glob('/home/claude/rushes/outils/capture/*.py')+glob.glob('/home/claude/rushes/outils/capture/*.js')+glob.glob('/root/w/**/*.py',recursive=True):
    names|=set(re.findall(r'\bW\d*\.([A-Za-z_$][\w$]*)',open(f).read()))
names|=set("MET metStart metClean metSpot QK sqStart sqClean sqEnd updateSeisme shakeAdd FIRE fireStart fireEnd fireBurst fireTruck fireBoom fireTank fireEligible fireTex CT ctStart VOL volStart volLaunch updateVolcano CY cyStart REXE rexEscStart ARCH APTX AGENCE buildApt APT_SPEC aptSpot aptToW aptToL HYPE makeHuman TF tfStart streetSpot GH SND homeLight CAM camShake SHAKE".split())
kw=set("const let var if else for while return function new this true false null undefined class try catch typeof in of do switch case default break continue delete void with yield await async import export super extends static get set".split())
names={n for n in names if n not in kw and not n.startswith('__')}
i=src.index('window.__W = () => ({')+len('window.__W = () => ({')
ins=''.join('get %s(){try{return %s;}catch(e){return undefined;}},'%(n,n) for n in sorted(names))
open('/home/claude/constancy/index_cap.html','w').write(src[:i]+ins+src[i:])
print(len(names))
