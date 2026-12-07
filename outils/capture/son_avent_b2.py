# Son avent_b2 : musique 05 (synthwave) coupée à la durée du réel, COUPURE de la musique de 0,25 s au moment du « +1 500 $ » et VRAI COUP SOURD (au moins 6 dB au-dessus des temps de la musique), puis la musique repart.
# usage : python3 son_avent_b2.py <sortie.wav> <durée> <t impact> <durée coupure> <gain coup> <gain musique>
import sys,subprocess,numpy as np,wave
out=sys.argv[1]; D=float(sys.argv[2]); TI=float(sys.argv[3]); CUT=float(sys.argv[4]); G=float(sys.argv[5]); GM=float(sys.argv[6])
SR=48000
raw=subprocess.run(['ffmpeg','-v','error','-i','/root/monteur/mus/mus_05_synthwave_punch.mp3','-t',str(D),'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
m=np.frombuffer(raw,dtype=np.float32).reshape(-1,2).copy()
n=int(round(D*SR)); m=np.pad(m,((0,max(0,n-len(m))),(0,0)))[:n]
t=np.arange(n)/SR
# enveloppe de la musique : sinus de 10 ms avant l'impact, silence, remontée en 30 ms
g=np.ones(n)
a0=TI-0.010; a1=TI; b0=TI+CUT; b1=TI+CUT+0.030
k=(t>=a0)&(t<a1); g[k]=np.cos((t[k]-a0)/(a1-a0)*np.pi/2)**2
g[(t>=a1)&(t<b0)]=0
k=(t>=b0)&(t<b1); g[k]=np.sin((t[k]-b0)/(b1-b0)*np.pi/2)**2
m*=g[:,None]*GM
# coup sourd : sinus qui plonge de 95 à 42 Hz + corps à 120 Hz + attaque bruitée filtrée
u=t-TI; on=u>=0; uu=np.where(on,u,0)
f=42+53*np.exp(-uu/0.06); ph=2*np.pi*np.cumsum(f)/SR
env=np.where(on,(1-np.exp(-uu/0.003))*np.exp(-uu/0.42),0)
body=np.sin(ph)*env
body+=0.45*np.sin(2*np.pi*120*uu)*np.where(on,np.exp(-uu/0.07),0)
rng=np.random.default_rng(7); nz=rng.standard_normal(n)
from numpy.fft import rfft,irfft
F=rfft(nz); fr=np.fft.rfftfreq(n,1/SR); F[fr>900]=0; F[fr<60]=0; nz=irfft(F,n); nz/=np.max(np.abs(nz))+1e-9
body+=0.35*nz*np.where(on,np.exp(-uu/0.025),0)
body/=np.max(np.abs(body))+1e-9; body=np.tanh(1.8*body)/np.tanh(1.8)  # G = crête du coup, saturation douce (plus de corps sans dépasser la crête)
mix=m+G*body[:,None]
mix=np.clip(mix,-1,1).astype(np.float32)
w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes()); w.close()
# contrôle : RMS par tranches de 0,2 s centrées sur chaque temps
def db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
for b in [0.0,0.508,1.017,1.525,2.034,2.542,3.051,3.559,4.068,4.576,5.085,5.593]:
  if b<D: i=int(b*SR); print('%.3f %.1f dB'%(b,db(mix[i:i+int(0.2*SR)])))
