# tour.py sortie [x0 y0 x1 y1] : planche du tour de la voiture (états en lignes, angles en colonnes)
import sys, glob
from PIL import Image
E=[e for e in ('arret','accel','virage','frein') if glob.glob(f'/tmp/tour_{e}_0.jpg')]; im=Image.new('RGB',(8*240,len(E)*250))
for j,e in enumerate(E):
  for i in range(8):
    a=Image.open(f'/tmp/tour_{e}_{i}.jpg'); w,h=a.size; im.paste(a.crop((0,int(h*.34),w,int(h*.34)+int(w*250/240))).resize((240,250),Image.LANCZOS),(i*240,j*250))
im.save(sys.argv[1])
