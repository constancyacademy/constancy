# Son devineprix_b1 : son du jeu recréé (ville la nuit, vent en hauteur, eau du jacuzzi) + pulsations du « ? $ » + souffles de coupe + impact du prix. Sans musique, sans voix.
import numpy as np, sys, subprocess
SR=48000; T=float(sys.argv[1]); c=[float(x) for x in sys.argv[2].split(',')]; land=float(sys.argv[3]); out=sys.argv[4]
n=int(T*SR); t=np.arange(n)/SR; rng=np.random.default_rng(12)
def lp(x,fc):
  a=np.exp(-2*np.pi*fc/SR); y=np.empty_like(x); s=0.0
  for i in range(len(x)): s=(1-a)*x[i]+a*s; y[i]=s
  return y
def lpf(x,fc):  # rapide via FFT
  X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(f/fc)**4),len(x))
def bpf(x,f1,f2):
  X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); H=1/(1+(f1/np.maximum(f,1))**4)/(1+(f/f2)**4); return np.fft.irfft(X*H,len(x))
def env(pts):  # [(t,val)...] linéaire
  a=np.array(pts); return np.interp(t,a[:,0],a[:,1])
def nz(): return rng.standard_normal(n)
c1,c2,c3,c4=c
# ville la nuit (grondement + rumeur), plus forte au sol (plan 1, fin)
city=bpf(nz(),45,380)*0.9+bpf(nz(),300,1800)*0.18
city*=env([(0,1.0),(c1,0.75),(c1+0.01,0.35),(c2,0.35),(c2+0.01,0.25),(c3,0.2),(c3+0.01,0.15),(c4,0.15),(c4+0.01,0.8),(T,0.85)])
# klaxons lointains (2 voitures)
hk=np.zeros(n)
for t0,f0,d in [(0.55,392,0.22),(6.15,349,0.25)]:
  m=(t>=t0)&(t<t0+d); tt=t[m]-t0; s=np.sign(np.sin(2*np.pi*f0*tt))+0.6*np.sign(np.sin(2*np.pi*f0*1.26*tt)); hk[m]+=s*np.minimum(1,tt/0.02)*np.minimum(1,(d-tt)/0.04)
hk=bpf(hk,300,2500)*0.05
# vent en hauteur : souffle large, rafales lentes, très fort sur la vue qui s'ouvre
wl=bpf(nz(),150,1400); g=1+0.35*np.sin(2*np.pi*0.7*t)+0.2*np.sin(2*np.pi*1.9*t+1)
wind=wl*g*env([(0,0.25),(c1,0.4),(c1+0.01,0.7),(c2,0.8),(c2+0.01,0.5),(c2+0.6,1.4),(c3,1.6),(c3+0.01,0.18),(c4,0.18),(c4+0.01,0.3),(T,0.3)])
whist=bpf(nz(),1800,3200)*env([(0,0),(c2+0.3,0),(c2+1.0,0.35),(c3,0.45),(c3+0.01,0),(T,0)])
# jacuzzi : bouillonnement
bub=np.zeros(n); m=(t>=c3)&(t<c4)
for k in range(140):
  t0=c3+rng.uniform(0,c4-c3); f0=rng.uniform(500,1400); d=rng.uniform(0.02,0.06); mm=(t>=t0)&(t<t0+d); tt=t[mm]-t0
  bub[mm]+=np.sin(2*np.pi*f0*(1+6*tt)*tt)*np.exp(-tt/0.015)*rng.uniform(0.3,1)
bub=bub*0.35+bpf(nz(),200,2500)*0.5*m
bub*=env([(0,0),(c3,0),(c3+0.05,1),(c4-0.05,1),(c4,0),(T,0)])
# pulsations du « ? $ » (battement grave, période 0,45 s) jusqu'au prix
puls=np.zeros(n)
for t0 in np.arange(0,c4,0.45):
  mm=(t>=t0)&(t<t0+0.3); tt=t[mm]-t0; puls[mm]+=np.sin(2*np.pi*(62+30*np.exp(-tt/0.03))*tt)*np.exp(-tt/0.09)*np.minimum(1,tt/0.004)
puls*=0.55
# souffles de coupe (montée 0,3 s avant chaque coupe)
wh=np.zeros(n)
for cc in (c1,c2,c3):
  e=np.clip((t-(cc-0.32))/0.32,0,1)**2*(t<cc)+np.exp(-np.clip(t-cc,0,None)/0.08)*(t>=cc)
  wh+=bpf(nz(),400,6000)*e*0.5
# montée avant le prix puis impact
rise=bpf(nz(),600,5000)*np.clip((t-(c4))/(land-c4),0,1)**2*(t<land)*0.6
imp=np.zeros(n); mm=t>=land; tt=t[mm]-land
imp[mm]=np.sin(2*np.pi*(38+40*np.exp(-tt/0.05))*tt)*np.exp(-tt/0.55)*1.1+bpf(rng.standard_normal(mm.sum()),80,4000)*np.exp(-tt/0.06)*0.9
ching=np.zeros(n); mm=t>=land+0.02; tt=t[mm]-land-0.02
for f0,a in [(2093,0.22),(2637,0.15),(3136,0.1),(4186,0.06)]: ching[mm]+=a*np.sin(2*np.pi*f0*tt)*np.exp(-tt/0.5)
# silence relatif juste avant l'impact (aspiration)
duck=env([(0,1),(land-0.12,1),(land-0.02,0.35),(land,1),(T,1)])
mono=(city+hk+wind+whist+bub+wh+rise)*duck+puls+imp+ching
# stéréo légère : vent et ville décorrélés
side=bpf(nz(),150,1400)*0.12*env([(0,0.3),(c2,0.8),(c3,1.2),(c3+0.01,0.2),(T,0.3)])
L=mono+side; R=mono-side
st=np.stack([L,R],1); st/=np.abs(st).max()*1.05
# fondus de boucle (entrée 0,05 s, sortie 0,08 s) sinus
fi=np.clip(t/0.05,0,1); fo=np.clip((T-t)/0.08,0,1); st*=(np.sin(fi*np.pi/2)*np.sin(fo*np.pi/2))[:,None]
st.astype(np.float32).tofile(out+'.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',out+'.f32',out+'.raw.wav'],check=True)
print('ok')
