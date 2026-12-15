# son avionpont_b1 : moteur à hélice (distances vraies avion-caméra), résonance sous le tablier, gerbe d'eau, montée, virage, vent, rumeur de la ville · sans musique ni voix
import numpy as np, wave, subprocess, sys
from scipy.signal import butter, sosfilt, fftconvolve
OUT=sys.argv[1]; D=float(sys.argv[2]); C1=float(sys.argv[3])
SR=48000; N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(5)
bp=lambda x,lo,hi,o=2: sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
lp=lambda x,f,o=2: sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
ss=lambda a,b,x: (lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
# régime : pleins gaz au ras de l'eau, effort dans la montée, détente après le virage
rpm=84+6*ss(0.0,1.3,t)+9*ss(2.45,3.3,t)-5*ss(4.3,5.3,t)+1.2*np.sin(2*np.pi*0.9*t)
ph=2*np.pi*np.cumsum(rpm)/SR
eng=(np.sign(np.sin(ph))*0.35+np.sin(ph)*0.5+0.35*np.sin(2*ph+0.3)+0.28*np.sin(3*ph)+0.18*np.sin(5*ph))*(1+0.35*np.sin(ph/2))
eng=0.55*eng+sum(0.42/k**0.62*np.sin(k*ph+rng.uniform(0,6.28)) for k in range(3,19))*(1+0.3*np.sin(ph/2+1))
rough=bp(rng.standard_normal(N),300,3800)*0.95*(0.6+0.4*np.sign(np.sin(ph)))
near=lp(eng+rough,5200)
amp=0.72+0.22*ss(0.1,1.3,t)+0.22*ss(1.5,1.75,t)*(1-ss(2.15,2.55,t))-0.10*ss(2.6,3.3,t)-0.08*ss(4.2,5.4,t)
x=near*amp*0.5
# sous le pont (1,50 à 2,00 s) : écho court du béton, bosse grave
g=ss(1.38,1.62,t)*(1-ss(2.15,2.45,t))
n=int(0.9*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*6.5)
for d,a in ((0.021,9),(0.034,7),(0.055,5),(0.083,3.5)): ir[int(d*SR)]+=a*6
ir=lp(ir,2600); ir/=np.sqrt((ir**2).sum())
wet=fftconvolve(x*g,ir)[:N]
x=x+1.25*wet+0.45*g*lp(x,150)*1.6
# coup d'air quand le tablier passe au-dessus de la caméra
x+=bp(rng.standard_normal(N),120,1800)*np.exp(-((t-1.42)/0.13)**2)*0.42
# gerbe d'eau au ras de la mer
x+=bp(rng.standard_normal(N),1500,9000)*(1-ss(0.25,0.7,t))*0.10+lp(rng.standard_normal(N),500)*(1-ss(0.4,0.9,t))*0.16
# vent (plus fort dans le virage) et ville
x+=bp(rng.standard_normal(N),250,1600)*(0.05+0.10*ss(3.0,3.7,t)*(1-ss(4.9,5.5,t)))+lp(rng.standard_normal(N),240)*0.05*ss(4.3,5.4,t)
f=int(.012*SR); x[:f]*=np.linspace(0,1,f); f=int(.28*SR); x[-f:]*=np.sin(np.linspace(np.pi/2,0,f))
x=x/np.abs(x).max()*.8
w=wave.open('/tmp/av.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/av.wav','-af','highpass=f=62,acompressor=threshold=-20dB:ratio=3:attack=12:release=160:makeup=2,loudnorm=I=-17:TP=-3:LRA=7,aresample=48000','-ac','2',OUT],check=True)
