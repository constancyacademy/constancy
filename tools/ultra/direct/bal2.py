# bal2.py état roue sortie : haut du passage de roue, de près (26 vues)
import sys
from PIL import Image, ImageDraw
e,r,o=sys.argv[1:4]; im=Image.new('RGB',(7*285,4*285)); n=0
for h in ('bas','haut'):
  for a in range(-60,70,10):
    q=Image.open(f'/tmp/bal_{e}_{r}_{a}_{h}.jpg').crop((90,230,470,610)).resize((285,285),Image.LANCZOS); ImageDraw.Draw(q).text((4,4),f'{a} {h}',fill=(0,255,0)); im.paste(q,(n%7*285,n//7*285)); n+=1
im.save(o)
