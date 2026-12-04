import numpy as np, wave, subprocess, sys
from scipy.signal import butter, sosfilt
SR=48000; D=float(sys.argv[1]); OUT=sys.argv[2]
c1,c2,c3,c4=[float(v) for v in sys.argv[3].split(',')]
N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(11)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def env(a,b,fi=0.05,fo=0.08): return np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1)
subprocess.run(['ffmpeg','-v','error','-y','-ss','0','-t',str(D+0.5),'-i','/root/monteur/mus/mus_05_synthwave_punch.mp3','-ac','1','-ar',str(SR),'-f','f32le','/root/w/ov/a/m.raw'],check=True)
m=np.fromfile('/root/w/ov/a/m.raw',dtype=np.float32)[:N].astype(np.float64); m=np.pad(m,(0,N-len(m)))
m/=np.sqrt(np.mean(m**2))+1e-9; m*=0.15
# temps du trajet (R.t) sur chaque plan : A = 3.6 + t, fin de boucle = 2.4 + (t - c4)*...
Rt=np.where(t<c1,3.6+t,np.where(t>=c4,3.6-(D-t),0))
# sifflement d'arrivée (comme le jeu : 1150 -> 240 Hz en 5,2 s, vibrato 6,5 Hz)
arr=(t<c1)|(t>=c4)
f=1150*(240/1150)**(np.clip(Rt,0,5.2)/5.2)+38*np.sin(2*np.pi*6.5*t)
ph=2*np.pi*np.cumsum(f)/SR
wl=np.sin(ph)*np.clip(Rt/1.2,0,1)*0.9*arr*np.where(Rt>5.0,np.clip(1-(Rt-5.0)/0.4,0,1),1)
# bourdonnement de la soucoupe
lfo=9*np.sin(2*np.pi*5.5*t); h1=2*np.pi*np.cumsum(62+lfo)/SR; h2=2*np.pi*np.cumsum(124.7+lfo)/SR
hum=lpf((2*((h1/(2*np.pi))%1)-1)*0.6+np.sin(h2),420,2)
hl=np.where(arr,0.4+0.6*np.clip(Rt/5,0,1),np.where((t>=c1)&(t<c2),1.0,np.where((t>=c3)&(t<c4),1.0,0.5)))
hum*=lpf(hl,6,1)*0.55
# rayon : scintillement aigu + souffle filtré qui monte
on=env(c1-0.3,c2,0.12,0.1)+env(c3,c4,0.1,0.1)
sh=sum(np.sin(2*np.pi*fr*t+i)*0.25 for i,fr in enumerate((1760,2217,2637,3520)))*(0.6+0.4*np.sin(2*np.pi*8*t))
up=np.clip((t-c1)/(c2-c1),0,1); dn=np.clip((t-c3)/(c4-c3),0,1)
sweep=np.where((t>=c1)&(t<c2),300+900*up,np.where((t>=c3)&(t<c4),1100-700*dn,300))
sw=np.sin(2*np.pi*np.cumsum(sweep)/SR)
air=bp(rng.standard_normal(N),900,7000)*0.5
beam=(sh*0.25+sw*0.35+air*0.5)*on*0.35
# vol : souffle qui monte puis passe
fl=env(c2-0.1,c3+0.1,0.15,0.2)
ws=bp(rng.standard_normal(N),300,4000)*fl*np.sin(np.pi*np.clip((t-c2+0.1)/(c3-c2+0.2),0,1))**1.5*0.8
saw_f=90*(1400/90)**np.clip((t-c2)/(c3-c2),0,1); saw=lpf(2*((np.cumsum(saw_f)/SR)%1)-1,2500,2)*fl*0.12
# souffles sur les coupes
cuts=np.zeros(N)
for c in (c1,c2,c3,c4):
  k=int((c-0.15)*SR); L=int(0.4*SR); u=np.arange(L)/SR
  x=bp(rng.standard_normal(L),500,6000)*np.sin(np.pi*u/0.4)**2*0.25; cuts[k:k+L]+=x[:max(0,min(L,N-k))]
x=m+wl*0.10+hum*0.22+beam+ws+saw+cuts
x*=np.clip(t/0.01,0,1)
x=x/np.max(np.abs(x))*0.8
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
