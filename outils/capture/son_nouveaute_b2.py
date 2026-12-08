import numpy as np, wave, subprocess, sys
sr=48000; D=float(sys.argv[1]) if len(sys.argv)>1 else 5.1667
def rd(p):
    w=wave.open(p); n=w.getnframes(); ch=w.getnchannels()
    x=np.frombuffer(w.readframes(n),dtype=np.int16).astype(np.float64)/32768.0
    return x.reshape(-1,ch)
subprocess.run(["ffmpeg","-v","error","-y","-i","/root/monteur/mus/mus_02_trap_808.mp3","-ac","2","-ar",str(sr),"/root/w/fp/a/m2.wav"],check=True)
m=rd("/root/w/fp/a/m2.wav"); N=int(D*sr); m=m[:N].copy()
t=np.arange(N)/sr
rng=np.random.default_rng(7)
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/sr); y=np.zeros_like(x); s=0.0
    for i in range(len(x)): s=(1-a)*x[i]+a*s; y[i]=s
    return y
def lp_fast(x,fc,order=2):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/sr); H=1/np.sqrt(1+(f/fc)**(2*order)); return np.fft.irfft(X*H,len(x))
def bp(x,f1,f2):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/sr); H=((f>f1)&(f<f2)).astype(float); return np.fft.irfft(X*H,len(x))
# 1) grondement moteur continu (diesel au ralenti appuyé) : bruit brun passe-bas + harmoniques à 38 Hz modulées
br=np.cumsum(rng.standard_normal(N)); br-=lp_fast(br,8); br=lp_fast(br,140,3); br/=np.max(np.abs(br))+1e-9
f0=38+3*np.sin(2*np.pi*0.7*t)
ph=2*np.pi*np.cumsum(f0)/sr
harm=0.6*np.sin(ph)+0.35*np.sin(2*ph+0.3)+0.2*np.sin(3*ph+1.1)+0.12*np.sin(4*ph)
harm*=1+0.25*np.sin(2*np.pi*f0/4*t)  # pulsation des cylindres
eng=0.55*br+0.45*harm/np.max(np.abs(harm))
# passage : le moteur enfle à l'approche et retombe après (pic à 1,10 s)
env_e=0.26+0.30*np.exp(-((t-1.08)/0.30)**2)
eng*=env_e
# remplissage des creux de la musique : le moteur remonte quand la musique se tait (enveloppe lissée, pas de coupure sèche)
mm=np.abs(m).mean(1); k=int(0.06*sr); envm=np.sqrt(np.convolve(mm**2,np.ones(k)/k,'same'))
fill=np.clip(1-envm/0.12,0,1); kk=int(0.08*sr); fill=np.convolve(fill,np.ones(kk)/kk,'same')
eng*=1+2.2*fill
# 2) souffle de passage : bruit filtré qui enfle de 0,75 à 1,10 s puis s'éteint, panoramique gauche -> droite
nz=bp(rng.standard_normal(N),180,5200)
nz/=np.max(np.abs(nz))
env_w=np.where(t<1.10,np.exp(-((t-1.10)/0.22)**2),np.exp(-((t-1.10)/0.16)**2))
wh=nz*env_w*0.9
pan=np.clip((t-0.85)/0.5,0,1)
# 3) klaxon grave de camion (2 notes, accord de trompe à air) avec effet Doppler au passage
dop=np.where(t<1.10,1.035,0.955)
dop=1.035-(0.08)/(1+np.exp(-(t-1.10)/0.025))
def horn(f):
    ph=2*np.pi*np.cumsum(f*dop)/sr
    s=sum((1.0/k)*np.sin(k*ph) for k in range(1,12))
    return s
hn=horn(116.5)+0.8*horn(146.8)+0.5*horn(174.6)
hn=lp_fast(hn,1600,2); hn/=np.max(np.abs(hn))
env_h=np.clip((t-0.92)/0.03,0,1)*np.clip((1.38-t)/0.10,0,1)
hn*=env_h*1.6
# mixage
duck=1-0.35*np.clip((t-0.9)/0.05,0,1)*np.clip((1.40-t)/0.1,0,1)
L=m[:,0]*0.62*duck+eng+wh*(1-pan)*1.2+hn*0.95
R=m[:,1]*0.62*duck+eng+wh*pan*1.2+hn*0.95
y=np.stack([L,R],1)
# fondu de sortie 0,3 s
fo=np.clip((D-t)/0.30,0,1)[:,None]; y*=fo
y/=np.max(np.abs(y))*1.05
out=(np.clip(y,-1,1)*32767).astype(np.int16)
w=wave.open('/root/w/fp/a/raw.wav','w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(out.tobytes()); w.close()
subprocess.run(["ffmpeg","-v","error","-y","-i","/root/w/fp/a/raw.wav","-af","loudnorm=I=-16.5:TP=-2:LRA=11","-ar",str(sr),"/root/w/fp/a/mix.wav"],check=True)
# contrôle : niveaux par 50 ms + écart surprise / musique
z=rd('/root/w/fp/a/mix.wav').mean(1); hop=int(0.05*sr)
db=[20*np.log10(np.sqrt(np.mean(z[i:i+hop]**2))+1e-9) for i in range(0,len(z)-hop,hop)]
print(" ".join("%.0f"%d for d in db)); print("min sauf fondu", min(db[:int((D-0.35)/0.05)]))
