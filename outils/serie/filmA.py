# Montage « Le même saut » : prix en haut, compteur de mètres vrai (journal de la physique du jeu), coupe nette
import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920; R='/root/w/n26/'; F='/tmp/fnt/inter600.ttf'
S=json.load(open(R+'A.json')); LG=json.load(open(R+'lg.json')) # S: [[cid,prix,i0,i1],...]
f1,f2,f3=ImageFont.truetype(F,128),ImageFont.truetype(F,92),ImageFont.truetype(F,56)
def dist(cid,i):
  T=(i+7)/60; a0=None; d=0; land=False
  for t,z,jy,v,g in LG[cid]:
    if t<=0 or t>T+.004: continue
    if z>-929.6 and jy>g+.04 and not land:
      if a0 is None: a0=z
      d=z-a0
    elif a0 is not None and not land: d=z-a0; land=True
  return d,land
C={}
def ov(price,d,cap,pop):
  k=(price,d,cap,pop)
  if k in C: return C[k]
  im=Image.new('RGBA',(W,H),(0,0,0,0)); sh=im.copy(); a=ImageDraw.Draw(sh); b=ImageDraw.Draw(im); L=[]
  L.append((price,f1 if not pop else ImageFont.truetype(F,int(128*(1+pop*.05))),290))
  if d: L.append((d,f2,450))
  if cap: L+=[(l,f3,1400+i*74) for i,l in enumerate(cap.split('\n'))]
  for t,f,y in L:
    x=(W-b.textlength(t,font=f))/2; a.text((x,y+3),t,font=f,fill=(0,0,0,255),stroke_width=7,stroke_fill=(0,0,0,255)); b.text((x,y),t,font=f,fill=(255,255,255,255),stroke_width=3,stroke_fill=(20,20,34,235))
  C[k]=Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)),im); return C[k]
tot=sum(b-a for _,_,a,b in S)
if len(sys.argv)>1: # contrôle sur quelques images : filmA.py 10,90,...
  want=[int(x) for x in sys.argv[1].split(',')]
else: want=None
out='/root/monteur/out/reel_essaisaut_b1_q.mp4'; lst=R+'A.txt'; open(lst,'w').write('')
flat=[(c,p,i,i-a) for c,p,a,b in S for i in range(a,b)]
if not want:
  P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-i',R+'aA.wav','-t',f'{tot/60:.4f}','-c:v','libx264','-preset','medium','-crf','18','-maxrate','11M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
G=subprocess.Popen(['ffmpeg','-v','error','-framerate','60','-i',R+'seqA/%04d.png','-vf','lut3d=/root/w/n24/neige.cube:interp=tetrahedral','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE) if not want else None
for n,(c,p,i,k) in enumerate(flat):
  if want and n not in want: continue
  if want:
    raw=subprocess.run(['ffmpeg','-v','error','-i',R+f'f/9Q_{c}_{i:03d}.png','-vf','lut3d=/root/w/n24/neige.cube:interp=tetrahedral','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
  else: raw=G.stdout.read(W*H*3)
  im=Image.frombytes('RGB',(W,H),raw); d,l=dist(c,i); im.paste(o:=ov(p,(f'{d:.0f} m' if d>.5 else ''),"Le même saut,\nde 0 $ à 1 000 000 $." if n<96 else '',max(0,5-k) if n else 0),(0,0),o)
  if want: im.resize((360,640)).save(R+f'k_{n:04d}.jpg')
  else: P.stdin.write(im.tobytes())
if not want: P.stdin.close(); P.wait(); print(out,round(tot/60,2))
