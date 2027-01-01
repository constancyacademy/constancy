# preuve.py : monte dv/ en vidéo de preuve (30 i/s, sans son, mention à l'écran)
import glob, json, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'; b=ImageFont.truetype(F+'Inter-SemiBold.otf',26); m=ImageFont.truetype(F+'Inter-Medium.otf',20)
J=json.load(open('dv/journal.json')); N=len(J)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-an','-c:v','libx264','-crf','17','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
for i in range(2,N):
    im=Image.open(f'dv/{i:04d}.jpg').convert('RGB'); L=Image.new('RGBA',im.size); d=ImageDraw.Draw(L)
    d.rounded_rectangle((24,24,640,104),16,fill=(8,8,18,165)); d.text((44,58),'Rendu fabriqué image par image, pas encore jouable',font=m,fill='white',anchor='ls')
    d.text((44,90),f'Ultra conduit dans la page d\'essai · {abs(J[i][2])*3.6:.0f} km/h',font=m,fill='white',anchor='ls')
    im.paste(L,(0,0),L); p.stdin.write(im.tobytes())
p.stdin.close(); p.wait(); print(N-2,'images',p.returncode)
