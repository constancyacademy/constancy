# Montage de la vidéo de présentation · hvm2.py <sortie> <16x9|2x3> <crf> <liste.py> [couverture.png]
# plans rendus en 1920x1620 (recadrés) ou déjà au format · 60 i/s, sans son, couleurs BT.709
import subprocess,sys,os
from PIL import Image
F='/root/w/n24/'; out,k,crf,plf=sys.argv[1:5]; cov=sys.argv[5] if len(sys.argv)>5 else None
W,H=(1920,1080) if k=='16x9' else (1080,1620)
PL=eval(open(plf).read())[k]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,H),'-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-profile:v','high','-crf',crf,'-maxrate','22M','-bufsize','30M','-g','60','-movflags','+faststart','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-an',out],stdin=subprocess.PIPE)
n=0
YO={'6':110,'9':165,'T':235} # décalage du cadre 16:9 (parachute, feu d'artifice, étoile du sapin entiers)
XO={'2':170} # portrait : la voiture entière au carrefour
def put(im,y0=None,dx=0):
  global n
  if im.size!=(W,H): w,h=im.size; t=(h-H)//2 if y0 is None else y0; im=im.crop(((w-W)//2+dx,t,(w-W)//2+dx+W,t+H))
  p.stdin.write(im.tobytes()); n+=1
if cov: put(Image.open(cov).convert('RGB').resize((W,H),Image.LANCZOS))
for pre,a,b in PL:
  for i in range(a,b): put(Image.open(F+'%s_%03d.png'%(pre,i)).convert('RGB'),YO.get(pre.split('/')[-1]) if k=='16x9' else None,XO.get(pre.split('/')[-1],0) if k=='2x3' else 0)
p.stdin.close(); p.wait(); print(out,n,'images',round(n/60,2),'s',round(os.path.getsize(out)/1e6,1),'Mo')
