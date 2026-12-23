# planche de volutes de PVO (assets/volutes.webp) : 4 volutes en 2 x 2 · rouge épaisseur, vert lumière du haut, bleu chaleur · python3 tools/volutes_planche.py assets/volutes.webp (numpy, scipy, Pillow)
import numpy as np, sys
from scipy.ndimage import zoom, gaussian_filter
from scipy.spatial import cKDTree
from PIL import Image
N=168
ax=(np.arange(N)+.5)/N*2-1
X,Y,Z=np.meshgrid(ax,ax,ax,indexing='ij') # X droite, Y haut, Z vers l'oeil
P=np.stack([X,Y,Z],-1).reshape(-1,3).astype(np.float32)
def worley(n,seed):
    r=np.random.default_rng(seed); q=r.uniform(-1.25,1.25,(n,3)); d,_=cKDTree(q).query(P,workers=-1); return d.reshape(N,N,N).astype(np.float32)
def tile(seed):
    r=np.random.default_rng(seed)
    w1=worley(60,seed*7+1); w2=worley(420,seed*7+2); w3=worley(3000,seed*7+3); w4=worley(16000,seed*7+4)
    s1,s2,s3=[np.clip(1-w/w.max()*1.0,0,1) for w in (w1,w2,w3)]
    R=np.sqrt(X**2+(Y*1.02)**2+Z**2)
    bil=(0.36-w1)*0.62+(0.19-w2)*0.6+(0.1-w3)*0.5+(0.055-w4)*0.45   # bosses en chou-fleur
    f=0.60+bil-R                                     # >0 dedans
    den=np.clip(f*9,0,1)
    # lumière du haut (et un peu de gauche) : ombrage par accumulation vers le haut
    occ=np.cumsum(den[:,::-1,:],1)[:,::-1,:]*(2/N); L=np.exp(-occ*2.6)
    gx,gy,gz=np.gradient(gaussian_filter(f,1.2)); g=np.sqrt(gx**2+gy**2+gz**2)+1e-6; nl=np.clip((-gy*.75-gx*.35-gz*.45)/g*.5+.5,0,1)
    sh=(0.35*L+0.65*nl*(.35+.65*L))
    # lancer le long de Z depuis l'oeil
    T=np.ones((N,N)); S=np.zeros((N,N)); H=np.zeros((N,N)); k=30*(2/N)
    heat=np.clip(0.5+1.5*(w1-0.30)+1.25*(w2-0.15)+1.3*(w3-0.08)+1.1*(w4-0.045),0,1)   # chaud dans les creux entre les bosses
    for z in range(N-1,-1,-1):
        a=1-np.exp(-den[:,:,z]*k); S+=T*a*sh[:,:,z]; H+=T*a*heat[:,:,z]; T*=1-a
    A=1-T; S=np.where(A>1e-3,S/np.maximum(A,1e-3),0.5); H=np.where(A>1e-3,H/np.maximum(A,1e-3),0.5)
    # bord doux : densité par épaisseur
    thick=den.sum(2)*(2/N); D=np.clip(1-np.exp(-thick*4.2),0,1)
    rr=np.sqrt(ax[:,None]**2+ax[None,:]**2); D*=np.clip((0.985-rr)/0.12,0,1)
    return [zoom(q.T[::-1],512/N,order=3).clip(0,1) for q in (D,S,H)]
im=np.zeros((1024,1024,3),np.float32)
for i in range(4):
    D,S,H=tile(11+i*5); lo,hi=np.percentile(S[D>.3],[2,98]); S=((S-lo)/(hi-lo)).clip(0,1); lo,hi=np.percentile(H[D>.3],[2,98]); H=((H-lo)/(hi-lo)).clip(0,1)
    y,x=divmod(i,2); im[y*512:y*512+512,x*512:x*512+512]=np.stack([D,S,H],-1)
I=Image.fromarray((im*255).astype(np.uint8)); I.save(sys.argv[1] if len(sys.argv)>1 else 'volutes.webp',quality=80,method=6)
