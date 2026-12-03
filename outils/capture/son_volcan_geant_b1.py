import numpy as np, wave, sys, subprocess
from scipy.signal import butter, sosfilt
SR=48000; D=float(sys.argv[1]); CUTS=[float(x) for x in sys.argv[2].split(',')]; MUS=sys.argv[3]; OUT=sys.argv[4]
N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(21)
def lpf(x,f,o=4): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
rum=lpf(rng.standard_normal(N),60)*3.0*(0.8+0.2*np.sin(2*np.pi*0.5*t))+np.sin(2*np.pi*np.cumsum(32+4*np.sin(2*np.pi*0.3*t))/SR)*0.25
boom=np.zeros(N)
for c in list(np.arange(0.15,D,0.85))+CUTS:
  k=int(c*SR); L=min(int(1.4*SR),N-k)
  if L<=0: continue
  u=np.arange(L)/SR; f=30+70*np.exp(-u*7)
  boom[k:k+L]+=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-u*2.5)*0.8+lpf(rng.standard_normal(L),500,2)*np.exp(-u*5)*0.6
hiss=bp(rng.standard_normal(N),1500,7000)*0.04*(0.6+0.4*np.sin(2*np.pi*1.7*t)**2)
cr=np.zeros(N); k=0
while k<N-2000:
  L=int(rng.uniform(0.002,0.008)*SR); cr[k:k+L]+=rng.standard_normal(L)*np.exp(-np.arange(L)/(L/4))*rng.uniform(0.05,0.3); k+=int(rng.exponential(0.06)*SR)
sfx=rum*0.8+boom*0.7+hiss+bp(cr,900,6000)*0.6
subprocess.run(['ffmpeg','-v','error','-y','-t',str(D+0.2),'-i',MUS,'-ac','1','-ar',str(SR),'/root/w/vo/a/mus.wav'],check=True)
w=wave.open('/root/w/vo/a/mus.wav'); m=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32768; m=np.pad(m,(0,max(0,N-len(m))))[:N]
mix=sfx+m*0.45; st=np.stack([mix,mix],1); st[:960]*=np.linspace(0,1,960)[:,None]; st=st/np.abs(st).max()*0.9
w=wave.open(OUT,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close()
