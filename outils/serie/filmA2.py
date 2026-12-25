# Essai A [V2] : les 5 sauts de la V1 inchangés, puis le même tremplin en voiturette de golf (distance = journal de la physique du jeu)
import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920; R='/root/w/n28/'; F='/tmp/fnt/inter600.ttf'; V1='/root/monteur/out/reel_essaisaut_b1_q.mp4'; N1,NQ,NS=652,104,165
f1,f2,f3=ImageFont.truetype(F,128),ImageFont.truetype(F,92),ImageFont.truetype(F,56); LG=json.load(open(R+'lg.json'))
def dist(i):
  T=(i+31)/60; a0=None; d=0; land=False
  for t,z,jy,v,g in LG:
    if t<=0 or t>T+.004 or land: continue
    if z>-929.6 and jy>g+.04:
      if a0 is None: a0=z
      d=z-a0
    elif a0 is not None: d=z-a0; land=True
  return d,land
C={}
def ov(price,d,cap,pop):
  k=(price,d,cap,pop)
  if k in C: return C[k]
  im=Image.new('RGBA',(W,H),(0,0,0,0)); sh=im.copy(); a=ImageDraw.Draw(sh); b=ImageDraw.Draw(im); L=[(price,f1 if not pop else ImageFont.truetype(F,int(128*(1+pop*.05))),290)]
  if d: L.append((d,f2,450))
  if cap: L+=[(l,f3,1400+i*74) for i,l in enumerate(cap.split('\n'))]
  for t,f,y in L:
    x=(W-b.textlength(t,font=f))/2; a.text((x,y+3),t,font=f,fill=(0,0,0,255),stroke_width=7,stroke_fill=(0,0,0,255)); b.text((x,y),t,font=f,fill=(255,255,255,255),stroke_width=3,stroke_fill=(20,20,34,235))
  C[k]=Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)),im); return C[k]
LUT='lut3d=/root/w/n24/neige.cube:interp=tetrahedral'
def deco(im,s,i):
  d=dist(i)[0] if s=='S' else 0; k=i if s=='Q' else 99
  cap="Et en voiturette\nde golf ?" if s=='Q' or i<26 else ("Bon." if i>=100 else '')
  o=ov('0 $',f'{d:.0f} m' if d>.5 else '',cap,max(0,5-k)); im.paste(o,(0,0),o); return im
rd=lambda a:subprocess.Popen(['ffmpeg','-v','error']+a+['-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
if len(sys.argv)>1:
  for w in sys.argv[1].split(','):
    s,i=w[0],int(w[1:]); raw=rd(['-i',R+f'f/9G{s}_{i:03d}.png','-vf',LUT]).stdout.read(); deco(Image.frombytes('RGB',(W,H),raw),s,i).resize((360,640)).save(R+f'k_{s}{i:03d}.jpg')
else:
  tot=N1+NQ+NS; out='/root/monteur/out/reel_essaisaut_b2_q.mp4'
  P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-i',R+'aA2.wav','-t',f'{tot/60:.4f}','-c:v','libx264','-preset','medium','-crf','17','-maxrate','11M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
  G=rd(['-i',V1,'-frames:v',str(N1)])
  for _ in range(N1): P.stdin.write(G.stdout.read(W*H*3))
  for s,n in(('Q',NQ),('S',NS)):
    G=rd(['-framerate','60','-i',R+f'f/9G{s}_%03d.png','-frames:v',str(n),'-vf',LUT])
    for i in range(n): P.stdin.write(deco(Image.frombytes('RGB',(W,H),G.stdout.read(W*H*3)),s,i).tobytes())
  P.stdin.close(); P.wait(); print(out,round(tot/60,2))
