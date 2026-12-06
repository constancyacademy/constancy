import numpy as np, wave, subprocess, sys
from scipy.signal import butter, sosfilt
SR=48000; D=float(sys.argv[1]); OUT=sys.argv[2]; cuts=[float(v) for v in sys.argv[3].split(',')]; imp=float(sys.argv[4])
N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(5)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
subprocess.run(['ffmpeg','-v','error','-y','-t',str(D+0.5),'-i','/root/monteur/mus/mus_01_phonk_drift.mp3','-ac','1','-ar',str(SR),'-f','f32le','/root/w/jo4/m.raw'],check=True)
m=np.fromfile('/root/w/jo4/m.raw',dtype=np.float32)[:N].astype(np.float64); m=np.pad(m,(0,N-len(m))); m/=np.sqrt(np.mean(m**2))+1e-9
x=m*0.17
# moteur de la supercar sur le plan 1 et sur la fin (régime qui monte)
def eng(a,b,f0,f1):
  e=np.clip((t-a)/0.05,0,1)*np.clip((b-t)/0.08,0,1); f=f0+(f1-f0)*np.clip((t-a)/(b-a),0,1); ph=2*np.pi*np.cumsum(f)/SR
  s=np.sign(np.sin(ph))*0.5+np.sin(2*ph)*0.3; return lpf(s,900,2)*e*0.08
x+=eng(0,cuts[0],95,140)+eng(cuts[-1],D,90,120)
# tic du compteur (0-1,25 s, de plus en plus lent)
for k in range(14):
  tt=1.05*(1-(1-k/13)**0.5) if k<13 else 1.05
  i=int(tt*SR); L=int(0.03*SR); u=np.arange(L)/SR
  if i+L<N: x[i:i+L]+=np.sin(2*np.pi*2400*u)*np.exp(-u*160)*0.10
# impact de la surprise
i=int(imp*SR); L=int(1.2*SR); u=np.arange(L)/SR
s=np.sin(2*np.pi*(48+60*np.exp(-u*20))*u)*np.exp(-u*5)*0.9+lpf(rng.standard_normal(L),2500)*np.exp(-u*9)*0.4
x[i:i+L]+=s[:max(0,min(L,N-i))]*0.6
for c in cuts:
  k=int((c-0.18)*SR); L=int(0.36*SR); u=np.arange(L)/SR
  w=bp(rng.standard_normal(L),500,6000)*np.sin(np.pi*u/0.36)**2*0.18
  x[k:k+L]+=w[:max(0,min(L,N-k))]
x*=np.clip(t/0.005,0,1); x=x/np.max(np.abs(x))*0.8
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close(); print('ok')
