import numpy as np, wave, sys
sr=48000; T=6.05; n=int(sr*T); rng=np.random.default_rng(7)
out=np.zeros(n)
def bp(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/sr); X[(f<lo)|(f>hi)]=0; return np.fft.irfft(X,len(x))
# essuie-glaces : trajets aller/retour (vidéo t = T_jeu - 0,067) · balayages de 0,55 s
for t0 in [0.0,0.48,1.03]:
    d=0.5; m=int(d*sr); x=rng.standard_normal(m); x=bp(x,900,5200)
    e=np.sin(np.linspace(0,np.pi,m))**1.5; s=x*e; s/=np.abs(s).max()
    a=int(t0*sr); b=min(n,a+m); out[a:b]+=0.22*s[:b-a]
    # petit choc caoutchouc en butée
    k=int(0.06*sr); th=bp(rng.standard_normal(k),120,700)*np.exp(-np.linspace(0,6,k)); th/=np.abs(th).max()
    a2=min(n-k,a+m-int(0.02*sr)); out[a2:a2+k]+=0.12*th
w=wave.open('swish.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes()); w.close()
