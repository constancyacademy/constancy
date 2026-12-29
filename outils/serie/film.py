# Rendu « film » de la série La dernière livraison : clips bout à bout, étalonnage neige, sous-titres, son du jeu, coupe nette
import json,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from marges import couper,verifier,HT,BAS
S=json.load(open(sys.argv[1])); W,H=1080,1920; SRC='/root/monteur/src/'; wk='/root/monteur/tmp_'+S['id']; os.makedirs(wk,exist_ok=True)
F=ImageFont.truetype('/tmp/fnt/inter600.ttf',S.get('fsz',50))
def png(t,p,cy=None):
    t=t.replace(' :','\u00a0:').replace(' ?','\u00a0?').replace(' !','\u00a0!'); im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); L=couper(t,F); I=max(66,int(F.size*1.2)); y=int(H*(cy or S.get('cy',0.63)))-len(L)*I//2; y=max(HT+6,min(y,BAS-len(L)*I-6))  # marges du 28.12
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh)
    for i,l in enumerate(L): x=(W-d.textlength(l,font=F))/2; ds.text((x,y+i*I+2),l,font=F,fill=(0,0,0,255),stroke_width=5,stroke_fill=(0,0,0,255))
    im=Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)),im); im=Image.alpha_composite(im,Image.new('RGBA',(W,H),(0,0,0,0))); d=ImageDraw.Draw(im)
    for i,l in enumerate(L): x=(W-d.textlength(l,font=F))/2; d.text((x,y+i*I),l,font=F,fill=(255,255,255,255),stroke_width=2,stroke_fill=(20,20,34,230))
    im.save(p); verifier(im,t)
# habillage « caméra de rue » : cam = [[début, fin, nom, date, 'HH:MM:SS' de départ, décalage de l'image dans le plan]…]
CF=ImageFont.truetype('/tmp/fnt/mono.ttf',40) if S.get('cam') else None
def campng(nom,date,h,m,s,rec,p):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); o=dict(font=CF,fill=(255,255,255,235),stroke_width=2,stroke_fill=(10,10,24,200)); x0,y0,x1,y1=58,250,W-150,1500; L=54
    for (x,y,a,b) in ((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)): d.line([(x,y+b*L),(x,y),(x+a*L,y)],fill=(255,255,255,190),width=4)
    d.text((x0+34,y0+30),nom,**o); t=f'{date}  {h:02d}:{m:02d}:{s:02d}'; d.text((x0+34,y0+84),t,**o)
    if rec: d.ellipse((x1-150,y0+40,x1-124,y0+66),fill=(255,60,70,255))
    d.text((x1-112,y0+30),'REC',**o); im.save(p)
G=S.get('grade',''); inp=[]; fc=[]; n=len(S['segs'])
for i,(c,a,b,*r) in enumerate(S['segs']):
    inp+=['-ss',str(a),'-t',str(b-a),'-i',SRC+c+'.mp4']; cr=(','+r[0]) if r and r[0] else ''
    fc.append(f'[{i}:v]setpts=PTS-STARTPTS{cr},scale={W}:{H}:flags=lanczos,setsar=1,fps=60'+(','+G if G else '')+f'[s{i}]')
fc.append(''.join(f'[s{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[c0]'); last='c0'; tot=sum(b-a for _,a,b,*_r in S['segs'])
for j,(a,b,t,*cy) in enumerate(S['texts']):  # 4e valeur facultative : hauteur du texte pour ce plan
    p=f'{wk}/t{j}.png'; png(t,p,*cy); inp+=['-i',p]; fc.append(f"[{last}][{n+j}:v]overlay=0:0:enable='between(t,{a},{b})'[o{j}]"); last=f'o{j}'
nx=n+len(S['texts'])
for q,(a,b,nom,date,hms) in enumerate(S.get('cam',[])):
    h,m,s=map(int,hms.split(':')); u=0
    while a+u/2<b-1e-6:  # une image par demi-seconde, le point REC clignote
        t=a+u/2; e=min(b,t+.5); z=h*3600+m*60+s+u//2; p=f'{wk}/c{q}_{u}.png'; campng(nom,date,z//3600,z//60%60,z%60,u%2==0,p); inp+=['-i',p]; fc.append(f"[{last}][{nx}:v]overlay=0:0:enable='gte(t,{t:.4f})*lt(t,{e:.4f})'[x{nx}]"); last=f'x{nx}'; nx+=1; u+=1
for q,(t,d) in enumerate(S.get('parasites',[])):  # brève coupure d'image
    fc.append(f"[{last}]noise=alls=70:allf=t:enable='between(t,{t},{t+d})',rgbashift=rh=22:bh=-22:enable='between(t,{t},{t+d})',eq=brightness=0.06:enable='between(t,{t},{t+d})'[g{q}]"); last=f'g{q}'
k=nx; inp+=['-i',S['audio']]; fc.append(f'[{last}]format=yuv420p[v]')
out=f"/root/monteur/out/reel_{S['id']}_{S['ver']}_q.mp4"
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map','[v]','-map',f'{k}:a','-t',f'{tot:.4f}','-c:v','libx264','-preset','medium','-crf','18','-maxrate','11M','-bufsize','14M','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
for v in('jeu','yt'): subprocess.run(['cp',out,out.replace('_q.mp4',f'_{v}.mp4')])
print(out,round(tot,3))
