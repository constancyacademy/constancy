# bruitages avionnuit_b1 (A3, monteur 8/12 9h) : 0-1,5 s l'avion arrive au-dessus de la roue et passe au-dessus de la caméra (AP, Doppler),
# 1,5-3,9 s vol en formation (hélice proche, souffle), 3,9-6,4 s plan large (ga, avion à 60-75 m) · fête foraine lointaine, vagues, vent
import numpy as np, wave, sys
from scipy.signal import butter, sosfilt
out=sys.argv[1]; SR=48000; D=6.65; N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(23)
C1,C2=1.5,3.9
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def DAP(U):
  T=U+1/15; r=80-50*T; q=np.clip(r/80,0,1); LT=-5+(-18+5)*q; h=8+50*q
  return np.sqrt(r**2+LT**2+h**2)
def DFM(U): return np.sqrt(6**2+20**2+3**2)+0*U
def DGA(U): T=U+1/15; return np.sqrt(60**2+(44+0.4*T)**2+(22-16*T)**2)
def PL(Df,UU,f0b=84,gain=1.0):
  d=Df(UU); d2=Df(UU+1e-3); vr=-(d2-d)/1e-3; f0=f0b*343/(343-np.clip(vr,-80,80)); ph=2*np.pi*np.cumsum(f0)/SR
  eng=(np.sign(np.sin(ph))*0.35+np.sin(ph)*0.5+0.35*np.sin(2*ph+0.3)+0.25*np.sin(3*ph)+0.15*np.sin(5*ph))*(1+0.35*np.sin(ph/2))
  rough=bp(rng.standard_normal(N),300,3000,2)*0.5*(0.6+0.4*np.sign(np.sin(ph)))
  amp=np.clip(30/np.maximum(d,1),0,1.6); w=np.clip((d-30)/120,0,1)
  return (lpf(eng+rough,4500,2)*(1-w)+lpf(eng+rough,900,2)*w)*amp*0.5*gain
def ss(a): a=np.clip(a,0,1); return a*a*(3-2*a)
XF=0.08; w1=ss((t-(C1-XF/2))/XF); w2=ss((t-(C2-XF/2))/XF)
plane=PL(DAP,t)*(1-w1)+PL(DFM,t-C1,gain=0.8)*w1*(1-w2)+PL(DGA,t-C2)*w2
# souffle de passage au-dessus de la caméra (vers 1,45 s)
dap=DAP(t); whoosh=bp(rng.standard_normal(N),400,5000,2)*np.clip(25/np.maximum(dap,1),0,1.2)**2*0.25*(1-w1)
# vol en formation : vent de l'altitude
windhi=bp(rng.standard_normal(N),150,2500,2)*0.10*w1*(1-w2)
crowd=bp(rng.standard_normal(N),250,1400,2)*(0.10+0.03*np.sin(2*np.pi*0.7*t))*(1-w1+w2)
# orgue lointain de la fête foraine (accords doux, filtrés)
org=np.zeros(N)
for f,a in ((196,0.5),(247,0.35),(294,0.35),(392,0.2)): org+=a*np.sin(2*np.pi*f*t+0.3*np.sin(2*np.pi*5*t))
org=lpf(org,900,2)*0.04*(0.6+0.4*np.sin(2*np.pi*t/1.7))*(1-w1+w2)
waves=lpf(rng.standard_normal(N),500,2)*(0.5+0.5*np.sin(2*np.pi*t/2.4))*0.08*(1-w1+w2)
wind=lpf(rng.standard_normal(N),250,2)*0.06
x=plane+whoosh+windhi+crowd+org+waves+wind
L=int(0.02*SR); x[:L]*=np.linspace(0,1,L)
x=x/np.max(np.abs(x))*0.7; m=np.stack([x,x],1)
with wave.open(out,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32767).astype('<i2').tobytes())
print('ok')
