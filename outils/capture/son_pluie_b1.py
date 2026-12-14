# son de pluie_b1 : pluie (intérieur puis extérieur), essuie-glaces, moteur qui démarre à TS, pneus sur route mouillée, passage de la voiture (plan B)
# python3 son.py <durée> <TB coupe vers B> <TS démarrage> <wipers t1,t2,...> <passage B (temps réel du croisement)> <sortie.wav>
import sys,numpy as np,wave,subprocess
from scipy.signal import butter,sosfilt
D=float(sys.argv[1]);TB=float(sys.argv[2]);TS=float(sys.argv[3]);WP=[float(x) for x in sys.argv[4].split(',')];TP=float(sys.argv[5]);out=sys.argv[6]
SR=48000;N=int(D*SR);t=np.arange(N)/SR;rng=np.random.default_rng(7)
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2):return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def sm(a,b,w=0.03):return np.clip((t-a)/w,0,1)*np.clip((b-t)/w,0,1)
nz=rng.standard_normal(N)
rainO=bp(nz,900,7000)*0.30+lpf(nz,500)*0.10
dr=np.zeros(N);i=rng.integers(0,N,3000);dr[i]=rng.uniform(-1,1,len(i));dropsO=bp(dr,2000,9000)*1.5
# dans la voiture : pluie plus sourde + gouttes sur le toit et le pare-brise (clics graves, plus nombreux)
dr2=np.zeros(N);i=rng.integers(0,N,5200);dr2[i]=rng.uniform(-1,1,len(i));roof=bp(dr2,500,3500)*1.9
rainI=lpf(rainO+dropsO,2600)*0.9+roof*0.55
inside=sm(-1,TB,0.01);outside=sm(TB,D+1,0.01)
x=rainI*inside+(rainO+dropsO)*outside*1.05
# essuie-glaces : balai caoutchouc (frottement) + petit choc en butée
for w in WP:
  L=int(0.5*SR);a=int(w*SR)
  if a>=N or w>TB:continue
  u=np.arange(L)/SR;env=np.sin(np.pi*np.clip(u/0.48,0,1))**1.5
  sw=bp(rng.standard_normal(L),700,4200)*env*0.22+bp(rng.standard_normal(L),180,600)*env*0.10
  th=np.sin(2*np.pi*95*u)*np.exp(-u*40)*0.35
  seg=sw;seg[:int(0.06*SR)]+=th[:int(0.06*SR)]
  b=min(N,a+L);x[a:b]+=seg[:b-a]
# moteur (intérieur) : ralenti puis montée en régime à TS, pneus mouillés selon la vitesse
v=np.where(t<TS,0,np.minimum(16,6*(t-TS)))
f=38+np.where(t<TS,0,np.minimum(1,(t-TS)/0.25))*18+v*4.2
ph=2*np.pi*np.cumsum(f)/SR
eng=(np.sin(ph)*0.5+np.sin(2*ph)*0.35+np.sign(np.sin(0.5*ph))*0.12)
eng=lpf(eng,420)*(0.16+0.22*np.minimum(1,v/10)+0.18*np.exp(-np.clip(t-TS,0,9)*3)*(t>=TS))
hiss=bp(rng.standard_normal(N),600,5000)*(v/16)**1.2*0.55+lpf(rng.standard_normal(N),250)*(v/16)*0.25
x+=(eng+hiss)*inside
# démarrage : petit coup de gaz
k=int(TS*SR);L=int(0.35*SR);u=np.arange(L)/SR
x[k:k+L]+=lpf(rng.standard_normal(L),300)*np.exp(-u*9)*0.35*inside[k:k+L]
# plan B : la voiture passe devant la caméra (Doppler), gerbe d'eau
Ub=t-TP;d=np.sqrt((13*Ub)**2+3.4**2);vr=-13*13*Ub/d;amp=np.clip(5/d,0,1.3)
fb=60*343/(343-vr)+40;phb=2*np.pi*np.cumsum(fb)/SR
engb=lpf(np.sign(np.sin(phb))*0.4+np.sin(2*phb)*0.4,900)*0.35
splash=bp(rng.standard_normal(N),900,7500)*0.9+bp(rng.standard_normal(N),200,900)*0.35
x+=(engb+splash)*amp*outside
# fondus : même pluie au début et à la fin (boucle)
fi=int(0.012*SR);x[:fi]*=np.linspace(0,1,fi)
fo=int(0.25*SR);x[-fo:]*=np.linspace(1,0.55,fo)
y=np.stack([x,x*0.97+np.roll(x,int(0.0006*SR))*0.03],1);y/=np.abs(y).max()*1.25
with wave.open(out+'.raw.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i',out+'.raw.wav','-af','loudnorm=I=-17:TP=-3:LRA=7,aresample=48000',out],check=True)
print(subprocess.run(['ffmpeg','-i',out,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[-1])
