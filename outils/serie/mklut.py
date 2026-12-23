# LUT neige : la neige de nuit lilas devient blanc bleuté, voiture, sapin, guirlandes et vitrines gardent leur couleur
import numpy as np
N=33; g=np.linspace(0,1,N); b,gg,r=np.meshgrid(g,g,g,indexing='ij'); c0=np.stack([r,gg,b],-1)
cl=lambda x:np.clip(x,0,1)
def ss(x,a,b_): t=cl((x-a)/(b_-a)); return t*t*(3-2*t)
L0=(0.30*r+.59*gg+.11*b)
# balance : moins de rouge, plus de vert, surtout sur les teintes froides (les vitrines chaudes restent chaudes)
cool=ss(b-r,-.35,-.08)
c=c0.copy(); k=cool
c[...,0]=c0[...,0]*(1-.13*k); c[...,1]=c0[...,1]*(1+.13*k); c[...,2]=c0[...,2]*(1+.02*k)
hi=ss(L0,.82,.97)[...,None]; c=c*(1-hi)+c0*hi; c=cl(c); mx=c.max(-1);mn=c.min(-1);S=(mx-mn)/(mx+1e-9)
viol=ss(c[...,0]-c[...,1],-.055,.02)*k           # reste violet = rouge >= vert
w=viol*(1-ss(S,.5,.75))*ss(mx,.2,.5)
l=.3*c[...,0]+.55*c[...,1]+.15*c[...,2]
t=np.stack([l*.93,l*1.0,l*1.115],-1); c=c+(t-c)*(w*.85)[...,None]
mx=c.max(-1);S=(mx-c.min(-1))/(mx+1e-9); w2=ss(mx,.72,.92)*(1-ss(S,.16,.34)); l=.3*c[...,0]+.55*c[...,1]+.15*c[...,2]; c=c+(np.stack([l*.965,l,l*1.05],-1)-c)*(w2*.9)[...,None]
# lumière : tons moyens et clairs relevés, noirs tenus
l=cl(.3*c[...,0]+.59*c[...,1]+.11*c[...,2]); xs=[0,.12,.3,.5,.62,.75,.9,1]; ys=[0,.095,.28,.58,.765,.90,.975,1]
l2=np.interp(l,xs,ys); c=cl(c*(l2/(l+1e-6))[...,None])
with open('/root/w/n24/neige.cube','w') as f:
    f.write(f'LUT_3D_SIZE {N}\n'); np.savetxt(f,c.reshape(-1,3),fmt='%.5f')
