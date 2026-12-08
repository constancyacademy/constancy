import numpy as np, wave, subprocess, sys
# chalets_b2 : musique 03 étouffée sur l'image 1 qui s'ouvre d'un coup sur la coupe (allumage),
# + le carillon du jeu à l'allumage (beep [[1568,.09],[1318,.09],[1568,.09],[1318,.09],[2093,.32]], triangle) à +6 dB
sr=48000; D=float(sys.argv[1]); TCUT=float(sys.argv[2]); TLIT=float(sys.argv[3]); OFF=float(sys.argv[4]) if len(sys.argv)>4 else 0.0
def rd(p):
    w=wave.open(p); n=w.getnframes(); ch=w.getnchannels()
    return (np.frombuffer(w.readframes(n),dtype=np.int16).astype(np.float64)/32768.0).reshape(-1,ch)
subprocess.run(["ffmpeg","-v","error","-y","-ss",str(OFF),"-i","/root/monteur/mus/mus_03_electro_house.mp3","-t",str(D+0.1),"-ac","2","-ar",str(sr),"/root/w/ch/a/m2.wav"],check=True)
m=rd('/root/w/ch/a/m2.wav'); N=int(D*sr); m=m[:N]; t=np.arange(N)/sr
def lp(x,fc):
    X=np.fft.rfft(x,axis=0); f=np.fft.rfftfreq(len(x),1/sr)[:,None]; return np.fft.irfft(X/np.sqrt(1+(f/fc)**4),len(x),axis=0)
muf=lp(m,420)*1.25
k=np.clip((t-TCUT+0.012)/0.024,0,1)[:,None]   # ouverture du filtre en 24 ms sur la coupe
mus=muf*(1-k)*0.5+m*k*1.0
# montée (souffle) juste avant la coupe
rng=np.random.default_rng(3); nz=rng.standard_normal(N)
X=np.fft.rfft(nz); f=np.fft.rfftfreq(N,1/sr); nz=np.fft.irfft(X*((f>600)&(f<9000)),N); nz/=np.max(np.abs(nz))
rise=nz*np.clip((t-(TCUT-0.55))/0.55,0,1)**2*(t<TCUT)*0.22
# carillon du jeu
ch=np.zeros(N); tt=TLIT
for fq,d in [(1568,.09),(1318,.09),(1568,.09),(1318,.09),(2093,.32)]:
    i0=int(tt*sr); L=int(d*sr*1.6); u=np.arange(L)/sr
    tri=2*np.abs(2*((fq*u)%1)-1)-1
    env=np.exp(np.log(0.0001)*u/d); env[:int(0.002*sr)]*=np.linspace(0,1,int(0.002*sr))
    ch[i0:i0+L]+=(tri*env)[:max(0,min(L,N-i0))]
    tt+=d*0.8
# grelots discrets dans la queue du carillon (bruit court, très aigu)
for j,tj in enumerate(np.arange(TLIT+0.05,TLIT+0.75,0.085)):
    i0=int(tj*sr); L=int(0.06*sr); u=np.arange(L)/sr
    b=np.sin(2*np.pi*(5200+300*(j%3))*u)*np.exp(-u/0.012)*0.18*np.exp(-(tj-TLIT)/0.5)
    ch[i0:i0+L]+=b[:max(0,min(L,N-i0))]
chs=np.stack([ch,ch],1)
dk=(1-0.3*np.clip((t-TLIT+0.02)/0.03,0,1)*np.clip((TLIT+0.75-t)/0.15,0,1))[:,None]
y=mus*0.55*dk+chs*2.6+np.stack([rise,rise],1)
y*=np.clip((D-t)/0.30,0,1)[:,None]
y/=np.max(np.abs(y))*1.05
w=wave.open('/root/w/ch/a/raw.wav','w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg","-v","error","-y","-i","/root/w/ch/a/raw.wav","-af","loudnorm=I=-16.5:TP=-2:LRA=11","-ar",str(sr),"/root/w/ch/a/mix.wav"],check=True)
z=rd('/root/w/ch/a/mix.wav').mean(1); hop=int(0.05*sr)
db=[20*np.log10(np.sqrt(np.mean(z[i:i+hop]**2))+1e-9) for i in range(0,len(z)-hop,hop)]
print(" ".join("%.0f"%d for d in db))
