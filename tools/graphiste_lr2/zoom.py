import json, sys
from PIL import Image, ImageDraw
A='/home/user/c322/assets/'; T=json.load(open('table.json'))
F={'fac_res1':'fac_res1_day','fac_res2':'fac_res2_day','fac_art1':'fac_art1_day','fac_wgold':'fac_wgold_day','fac_coral':'fac_coral_day','fac_graphite':'fac_graphite_day','fac_glass2':'fac_glass2_day','fac_bronze':'fac_bronze_day','fac_day1':'fac_day1','fac_day2':'fac_day2','fac_day3':'fac_day3'}
ks=sys.argv[1].split(','); S=460
sheet=Image.new('RGB',(S*len(ks)+6*(len(ks)+1),S+12),(18,18,22)); d=ImageDraw.Draw(sheet)
for i,k in enumerate(ks):
    cx,cy,ox,oy=T[k]['G']; x0,y0,x1,y1=T[k]['W']
    im=Image.open(A+F[k]+'.jpg').convert('RGB'); W,H=im.size
    # zone montrée : 2.2 cellules en bas à gauche de la photo (u de 0 à 2.2/cx, v de 0 à 2.2/cy)
    nu=2.2/cx; nv=2.2/cy; crop=im.crop((0,int(H*(1-nv)),int(W*nu),H)).resize((S,S),Image.LANCZOS); X=6+i*(S+6); Y=6; sheet.paste(crop,(X,Y))
    def px(u,v): return X+u/nu*S, Y+(1-v/nv)*S
    for ix in range(-1,4):
        for iy in range(-1,4):
            a=px((ix-ox+x0)/cx,(iy-oy+y0)/cy); b=px((ix-ox+x1)/cx,(iy-oy+y1)/cy)
            d.rectangle([min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1])],outline=(255,30,30),width=2)
            g=px((ix-ox)/cx,(iy-oy)/cy); d.line([g[0],Y,g[0],Y+S],fill=(255,230,0)); d.line([X,g[1],X+S,g[1]],fill=(255,230,0))
    d.rectangle([X-6,0,X-1,S+12],fill=(18,18,22)); d.rectangle([X+S,0,X+S+6,S+12],fill=(18,18,22))
sheet.save('/tmp/l2_zoom.jpg',quality=90); print(sheet.size)
