# Vidéos de l'écran de chargement (nuit, neige) : v4 960x540 60 i/s avec bruitages, v3 540x960 30 i/s muette · boucle propre (le plan final reprend au début)
import subprocess,sys,os
from PIL import Image,ImageFilter
F='/root/w/n24/nF/'; O='/root/w/n24/load/'; os.makedirs(O,exist_ok=True)
SEG=[('9',96,166),('3',12,150),('2',12,160),('6',22,150),('T',46,126),('9',40,96)]
#        crop 16:9 (x,y,l)        crop 9:16 (x centre, y, hauteur)
C4={'9':(0,320,1920),'3':(0,500,1920),'2':(60,520,1780),'6':(0,130,1920),'T':(0,275,1920)}
C3={'9':(940,60,1500),'3':(960,300,1320),'2':(1130,300,1320),'6':(960,0,1500),'T':(960,120,1500)}
def go(k):
  W,H=(960,540) if k=='v4' else (540,960); out=[]; n=0; fr=O+k+'_src.mp4'
  p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,H),'-r','60' if k=='v4' else '30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','8','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',fr],stdin=subprocess.PIPE)
  for pre,a,b in SEG:
    for i in range(a,b):
      n+=1
      if k=='v3' and n%2==0: continue
      im=Image.open(('/root/w/n24/nH/' if pre=='9' else F)+'%s_%03d.png'%(pre,i)).convert('RGB')
      if k=='v4': x,y,w=C4[pre]; h=round(w*9/16); box=(x,min(y,1620-h),x+w,min(y,1620-h)+h)
      else: x,y,h=C3[pre]; w=round(h*9/16); box=(x-w//2,y,x-w//2+w,y+h)
      im=im.crop(box).resize((W,H),Image.LANCZOS)
      if n==1:
        for q in range(80,10,-1):
          im.filter(ImageFilter.GaussianBlur(0.6)).save(O+k+'_poster.webp',quality=q,method=6)
          if os.path.getsize(O+k+'_poster.webp')<=21800: break
        im.save('/tmp/%s_poster.png'%k)
      p.stdin.write(im.tobytes())
  p.stdin.close(); p.wait(); print(k,n,n/60)
for k in sys.argv[1:]: go(k)
