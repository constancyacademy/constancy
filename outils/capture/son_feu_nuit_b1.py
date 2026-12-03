# son de l'incendie : grondement du feu, crépitements, sirène deux tons lointaine qui approche, souffle sur les coupes, musique dessous
import numpy as np, wave, sys, subprocess
from scipy.signal import butter, sosfilt
SR=48000; D=float(sys.argv[1]); CUTS=[float(x) for x in sys.argv[2].split(',')]; MUS=sys.argv[3]; MS=float(sys.argv[4]); OUT=sys.argv[5]; S0=float(sys.argv[6]) if len(sys.argv)>6 else 1.0
N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(5)
def lpf(x,f,o=4): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
wn=rng.standard_normal(N)
roar=lpf(wn,260)*2.2*(0.75+0.25*np.abs(np.sin(2*np.pi*1.3*t))*np.sin(2*np.pi*0.7*t+1))
roar+=bp(rng.standard_normal(N),300,1400)*0.12*(0.6+0.4*np.sin(2*np.pi*2.2*t)**2)
cr=np.zeros(N); k=0
while k<N-2000:
  L=int(rng.uniform(0.002,0.01)*SR); cr[k:k+L]+=rng.standard_normal(L)*np.exp(-np.arange(L)/(L/4))*rng.uniform(0.1,0.6); k+=int(rng.exponential(0.035)*SR)
cr=bp(cr,800,7000)
# sirène deux tons (435/580 Hz), lointaine qui approche
f=np.where((t%1.0)<0.5,435.0,580.0); ph=2*np.pi*np.cumsum(f)/SR
sir=(np.sin(ph)+0.35*np.sin(2*ph)+0.15*np.sin(3*ph))
sir=lpf(sir,2500,2)*np.clip((t-S0)/2.5,0,1)**1.5*0.16*(t>S0)
wh=np.zeros(N)
for c in CUTS:
  a=int((c-0.35)*SR); b=int((c+0.25)*SR); a=max(a,0); b=min(b,N)
  if b>a: u=np.linspace(0,1,b-a); env=np.where(u<0.58,(u/0.58)**2,np.exp(-(u-0.58)*9)); wh[a:b]+=bp(rng.standard_normal(b-a),400,3000)*env*0.35
sfx=roar*0.8+cr*0.7+sir+wh
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(MS),'-t',str(D+0.2),'-i',MUS,'-ac','1','-ar',str(SR),'/root/w/fe/a/mus.wav'],check=True)
w=wave.open('/root/w/fe/a/mus.wav'); m=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32768; m=np.pad(m,(0,max(0,N-len(m))))[:N]
mix=sfx+m*0.45
st=np.stack([mix,mix],1); st[:int(0.02*SR)]*=np.linspace(0,1,int(0.02*SR))[:,None]; st=st/np.abs(st).max()*0.9
w=wave.open(OUT,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close()
