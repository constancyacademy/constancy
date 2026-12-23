import numpy as np, json
from PIL import Image, ImageDraw
A='/home/user/c322/assets/'
# nom, colonnes, rangées, vitre = 'sombre' | 'clair' | 'plein'
P=[('fac_res1','fac_res1_day',12,8,'clair'),('fac_res2','fac_res2_day',6,6,'sombre'),('fac_art1','fac_art1_day',4,4,'sombre'),('fac_wgold','fac_wgold_day',4,4,'sombre'),('fac_coral','fac_coral_day',4,4,'sombre'),
   ('fac_day1','fac_day1',8,10,'plein'),('fac_day2','fac_day2',8,10,'plein'),('fac_day3','fac_day3',8,8,'plein'),('fac_glass2','fac_glass2_day',4,6,'plein'),('fac_bronze','fac_bronze_day',6,6,'plein'),('fac_graphite','fac_graphite_day',6,6,'sombre')]
def fold(prof, n, B=96):
    N=len(prof); acc=np.zeros(B); cnt=np.zeros(B)
    for i in range(N):
        f=((i+0.5)/N*n)%1.0; b=int(f*B)%B; acc[b]+=prof[i]; cnt[b]+=1
    return acc/np.maximum(cnt,1)
def interval(p, dark=True):
    # plus long intervalle circulaire où p est du côté vitre ; renvoie (a, b) en fraction, bord du mur g
    B=len(p); lo,hi=np.percentile(p,10),np.percentile(p,90); th=(lo+hi)/2; m=(p<th) if dark else (p>th)
    if m.all() or (~m).all(): return 0.05,0.95,0.0
    best=(0,0,0); 
    for s in range(B):
        if m[s] and not m[(s-1)%B]:
            L=0
            while m[(s+L)%B] and L<B: L+=1
            if L>best[0]: best=(L,s,(s+L)%B)
    L,s,e=best; a=s/B; b=(s+L)/B; g=((b+ (1-(b-a))/2))%1.0
    return a,b,g
S=420; sheet=Image.new('RGB',(S*6+7*6,S*2+3*6+44),(18,18,22)); d=ImageDraw.Draw(sheet); T={}
for i,(k,f,cx,cy,mode) in enumerate(P):
    im=Image.open(A+f+'.jpg').convert('RGB'); g=np.asarray(im.convert('L'),dtype=np.float32)/255; H,W=g.shape
    if mode=='plein': x0,x1,gx=0.04,0.96,0.0; y0,y1,gy=0.04,0.96,0.0; offx=offy=0.0
    else:
        dark=(mode=='sombre')
        # profils : on ne garde que les lignes ou colonnes qui traversent des vitres (2 passes)
        px=fold(g.mean(axis=0),cx); a,b,gx=interval(px,dark)
        py=fold(g[::-1].mean(axis=1),cy); c,e,gy=interval(py,dark)
        # 2e passe : profil x sur les seules lignes de vitres, profil y sur les seules colonnes de vitres
        ys=np.array([ (c<= (((H-1-r+0.5)/H*cy)%1.0) <=e) if c<e else True for r in range(H)]); xs=np.array([ (a<= (((q+0.5)/W*cx)%1.0) <=b) if a<b else True for q in range(W)])
        if ys.sum()>8 and xs.sum()>8:
            px=fold(g[ys].mean(axis=0),cx); a,b,gx=interval(px,dark); py=fold(g[::-1][:,xs].mean(axis=1),cy); c,e,gy=interval(py,dark)
        offx=(1.0-gx)%1.0; offy=(1.0-gy)%1.0
        x0=(a+offx)%1.0; x1=x0+(b-a); y0=(c+offy)%1.0; y1=y0+(e-c)
    T[k]={'G':[cx,cy,round(offx,4),round(offy,4)],'W':[round(x0,4),round(y0,4),round(x1,4),round(y1,4)],'mode':mode}
    t=im.resize((S,S),Image.LANCZOS); x=6+(i%6)*(S+6); y=6+(i//6)*(S+28); sheet.paste(t,(x,y))
    for ix in range(-1,cx+1):
        for iy in range(-1,cy+1):
            # cellule : vUv*G+off = n -> u = (n-off)/G ; v idem (bas vers haut)
            u0=(ix-offx+x0)/cx; u1=(ix-offx+x1)/cx; v0=(iy-offy+y0)/cy; v1=(iy-offy+y1)/cy
            d.rectangle([x+u0*S, y+(1-v1)*S, x+u1*S, y+(1-v0)*S], outline=(255,40,40))
            ub=(ix-offx)/cx; vb=(iy-offy)/cy
            d.line([x+ub*S,y,x+ub*S,y+S],fill=(255,230,0)); d.line([x,y+(1-vb)*S,x+S,y+(1-vb)*S],fill=(255,230,0))
    d.rectangle([x-1,y-1,x+S,y+S],outline=(18,18,22)); d.text((x+4,y+S+6),'%s G=%s W=%s'%(k,T[k]['G'],T[k]['W']),fill=(255,255,255))
# masque hors cadre
sheet.save('/tmp/l2_cal.jpg',quality=90); json.dump(T,open('table.json','w'),indent=1); print(json.dumps(T))
