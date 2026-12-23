# Rendu « film » de la série La dernière livraison : clips bout à bout, étalonnage neige, sous-titres, son du jeu, coupe nette
import json,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=json.load(open(sys.argv[1])); W,H=1080,1920; SRC='/root/monteur/src/'; wk='/root/monteur/tmp_'+S['id']; os.makedirs(wk,exist_ok=True)
F=ImageFont.truetype('/tmp/fnt/inter600.ttf',S.get('fsz',50))
def png(t,p):
    t=t.replace(' :','\u00a0:').replace(' ?','\u00a0?').replace(' !','\u00a0!'); im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); L=t.split('\n'); y=int(H*S.get('cy',0.63))-len(L)*33
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh)
    for i,l in enumerate(L): x=(W-d.textlength(l,font=F))/2; ds.text((x,y+i*66+2),l,font=F,fill=(0,0,0,255),stroke_width=5,stroke_fill=(0,0,0,255))
    im=Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)),im); im=Image.alpha_composite(im,Image.new('RGBA',(W,H),(0,0,0,0))); d=ImageDraw.Draw(im)
    for i,l in enumerate(L): x=(W-d.textlength(l,font=F))/2; d.text((x,y+i*66),l,font=F,fill=(255,255,255,255),stroke_width=2,stroke_fill=(20,20,34,230))
    im.save(p)
G=S.get('grade',''); inp=[]; fc=[]; n=len(S['segs'])
for i,(c,a,b,*r) in enumerate(S['segs']):
    inp+=['-ss',str(a),'-t',str(b-a),'-i',SRC+c+'.mp4']; cr=(','+r[0]) if r and r[0] else ''
    fc.append(f'[{i}:v]setpts=PTS-STARTPTS{cr},scale={W}:{H}:flags=lanczos,setsar=1,fps=60'+(','+G if G else '')+f'[s{i}]')
fc.append(''.join(f'[s{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[c0]'); last='c0'; tot=sum(b-a for _,a,b,*_r in S['segs'])
for j,(a,b,t) in enumerate(S['texts']):
    p=f'{wk}/t{j}.png'; png(t,p); inp+=['-i',p]; fc.append(f"[{last}][{n+j}:v]overlay=0:0:enable='between(t,{a},{b})'[o{j}]"); last=f'o{j}'
k=n+len(S['texts']); inp+=['-i',S['audio']]; fc.append(f'[{last}]format=yuv420p[v]')
out=f"/root/monteur/out/reel_{S['id']}_{S['ver']}_q.mp4"
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map','[v]','-map',f'{k}:a','-t',f'{tot:.4f}','-c:v','libx264','-preset','medium','-crf','18','-maxrate','11M','-bufsize','14M','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
for v in('jeu','yt'): subprocess.run(['cp',out,out.replace('_q.mp4',f'_{v}.mp4')])
print(out,round(tot,3))
