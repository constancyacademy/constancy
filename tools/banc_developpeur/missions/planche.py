from PIL import Image, ImageDraw, ImageFont
T=[("q00","1 · Première commande : Suis la flèche"),("q01","2 · Livrée et payée"),("q03","3 · Rejoins Iris, 30 m"),("q05","4 · Iris explique la mission"),("q06","5 · On descend, on monte dans l'autre"),("q08","6 · Le but reste écrit"),("q10","7 · Livrée sans une rayure"),("q12","8 · Iris rend les clés"),("q13","9 · Mission réussie, et la suite"),("q17","10 · On repart, commande suivante"),("q20","11 · Le but et la distance restent"),("q24","12 · Urgence : Le but reste écrit")]
F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",19)
W,H=600,277; b=Image.new("RGB",(3*W+40,4*(H+44)+10),(14,10,22)); d=ImageDraw.Draw(b)
for i,(f,t) in enumerate(T):
    im=Image.open(f"s/{f}.jpg").convert("RGB").resize((W,H),3); x=10+i%3*(W+10); y=10+i//3*(H+44); b.paste(im,(x,y+32)); d.text((x+2,y+4),t,(255,255,255),font=F)
b.save("depart.jpg",quality=88)
