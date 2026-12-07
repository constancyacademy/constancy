# Bilan Poki (expert jeu, 7/12) : python3 tools/bilan_pk.py sortie.json <dossier build_pk>
import json,sys,os,gzip,urllib.parse
J=json.load(open(sys.argv[1])); ROOT=sys.argv[2]
gs=J['gs']; rows=[]
def gz(path):
    try: return len(gzip.compress(open(path,'rb').read(),6))
    except: return 0
ip=os.path.join(ROOT,'index.html'); idx=os.path.getsize(ip); rows.append((idx,gz(ip),'index.html'))
for e in J['entries']:
    if e['s']>gs: continue
    u=e['n']
    if not u.startswith('http://localhost'): continue
    path=os.path.join(ROOT,u.split('/',3)[3].split('?')[0]); path=urllib.parse.unquote(path)
    sz=os.path.getsize(path) if os.path.exists(path) else e['d']
    g=gz(path) if not path.endswith(('.webp','.jpg','.png','.mp3','.ogg','.mp4','.webm','.woff2','.glb')) else sz
    rows.append((sz,g,u.split('/',3)[3]))
rows.sort(reverse=True)
print('n',len(rows),'brut',round(sum(r[0] for r in rows)/1e6,2),'Mo · compressé',round(sum(r[1] for r in rows)/1e6,2),'Mo')
for r in rows[:40]: print(round(r[0]/1e3),'Ko', round(r[1]/1e3),'Ko gz',r[2][:90])
print('après gs:',sum(1 for e in J['entries'] if e['s']>gs))
print('\n'.join(J['logs'][:8]))
