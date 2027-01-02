# bal.py état roue sortie : planche du balayage (haut : caméra basse, bas : caméra haute)
import sys
from PIL import Image, ImageDraw
e,r,o=sys.argv[1:4]; im=Image.new('RGB',(13*300,2*330))
for j,h in enumerate(('bas','haut')):
  for i,a in enumerate(range(-60,70,10)):
    q=Image.open(f'/tmp/bal_{e}_{r}_{a}_{h}.jpg'); w,H=q.size; y=int(H*.25); q=q.crop((0,y,w,y+int(w*1.1))).resize((300,330)); ImageDraw.Draw(q).text((4,4),str(a),fill=(0,255,0)); im.paste(q,(i*300,j*330))
im.save(o)
