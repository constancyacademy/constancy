"""Ambiance F « aube » (création originale) : piano clair et nappe, Dmaj9 Bm9 Gmaj9 A6sus, sans batterie ni tic-tac, sans cassette.
Ancienne base : Ambiance E « cassette » (création originale) : piano électrique lo-fi, accords Ebmaj9 Cm9 Abmaj7 Bb7sus4, wow/flutter,
souffle de bande, craquements, tic-tac d'horloge doux (contre la montre), batterie feutrée 84 BPM.
Usage : python3 lofi.py <durée> <sortie.wav> [tic 1|0] [batterie 1|0]"""
import sys, numpy as np, wave
SR=48000
dur=float(sys.argv[1]); out=sys.argv[2]; tic=len(sys.argv)<=3 or sys.argv[3]=='1'; drum=len(sys.argv)<=4 or sys.argv[4]=='1'
rng=np.random.default_rng(11)
N=int((dur+2)*SR); t=np.arange(N)/SR
mf=lambda m:440*2**((m-69)/12)
CH=[(38,[62,66,69,73,76]),(35,[62,66,69,73]),(43,[62,66,71,74]),(45,[61,64,66,69])]  # Ebmaj9 Cm9 Abmaj7 Bb7sus4
L=np.zeros(N); R=np.zeros(N)
seg=dur/4
wow=1+0.0006*np.sin(2*np.pi*0.3*t)
ph_cache={}
def tone(f,st,ln,dec,amp,pan):
  s0=int(st*SR); n=min(int(ln*SR),N-s0)
  if n<=0: return
  tt=np.arange(n)/SR; w=wow[s0:s0+n]
  ph=2*np.pi*f*np.cumsum(w)/SR
  x=(np.sin(ph)+0.32*np.sin(2*ph)*np.exp(-tt*5)+0.12*np.sin(3*ph)*np.exp(-tt*9))*np.exp(-tt*dec)
  x*=np.minimum(1,tt/0.006)*amp
  L[s0:s0+n]+=x*(1-pan); R[s0:s0+n]+=x*pan
for i,(root,notes) in enumerate(CH):
  st=i*seg
  for j,m in enumerate(notes):
    tone(mf(m),st+0.012*j,seg+1.2,1.1,0.075,0.35+0.08*j)
    tone(mf(m),st+seg/2+0.01*j,seg/2+0.9,1.6,0.04,0.6-0.06*j)
  tone(mf(root),st,seg+0.6,0.9,0.22,0.5)
  tone(mf(root-12)*1.0,st,seg+0.6,0.7,0.16,0.5)
  # petite mélodie égrenée
  for k,m in enumerate((notes[-1]+12,notes[-2]+12)):
    tone(mf(m),st+0.25+k*seg/2,1.2,3.0,0.05,0.7)
if drum:
  b=60/84.0; tk=np.arange(int(0.4*SR))/SR
  kick=np.sin(2*np.pi*(48+50*np.exp(-tk*28))*tk)*np.exp(-tk*9)*0.42
  nz=rng.standard_normal(int(0.2*SR)); snare=np.convolve(nz,np.ones(10)/10,'same')*np.exp(-np.arange(len(nz))/SR*22)*0.10
  x=0.0
  while x<dur+1:
    for off,s in ((0,kick),(1,snare),(1.75,kick*0.55),(2,kick*0.8),(3,snare)):
      p=int((x+off*b)*SR)
      if p+len(s)<N: L[p:p+len(s)]+=s; R[p:p+len(s)]+=s
    x+=4*b
if tic:
  tk=np.arange(int(0.05*SR))/SR
  for k in range(int(dur*2)+2):
    p=int((0.0+k*0.5)*SR); hi=(k%2==0)
    s=np.sin(2*np.pi*(3200 if hi else 2600)*tk)*np.exp(-tk*140)*(0.07 if hi else 0.05)
    s+=np.convolve(rng.standard_normal(len(tk)),np.ones(3)/3,'same')*np.exp(-tk*300)*0.03
    if p+len(s)<N: L[p:p+len(s)]+=s*0.8; R[p:p+len(s)]+=s
# réverbération courte
irn=int(1.4*SR); ir=rng.standard_normal(irn)*np.exp(-np.arange(irn)/SR*4.0); ir=np.convolve(ir,np.ones(20)/20,'same'); ir/=np.sqrt((ir**2).sum())
def conv(x):
  n=len(x)+irn; nf=1<<(n-1).bit_length(); return np.fft.irfft(np.fft.rfft(x,nf)*np.fft.rfft(ir,nf),nf)[:len(x)]
L=L+0.55*conv(L); R=R+0.55*conv(R)
# couleur cassette : passe-bas doux ~5,5 kHz, saturation, souffle, craquements
def lp(x,fc):
  a=np.exp(-2*np.pi*fc/SR); y=np.zeros_like(x); acc=0.0
  # filtre 1 pôle vectorisé par scipy si dispo
  try:
    from scipy.signal import lfilter; return lfilter([1-a],[1,-a],x)
  except Exception:
    for i in range(len(x)): acc=(1-a)*x[i]+a*acc; y[i]=acc
    return y
L=lp(L,12000); R=lp(R,12000)
hiss=0*t
crk=np.zeros(N); idx=rng.integers(0,N,int(dur*7)); crk[idx]=0*rng.choice([-1,1],len(idx)); crk=np.convolve(crk,np.exp(-np.arange(60)/8),'same')*0.5
L+=hiss+crk; R+=hiss*0.9+crk
st=np.stack([L,R],1)[:int(dur*SR)]
st=np.tanh(st*1.6)/1.6
fi=int(0.02*SR); st[:fi]*=np.linspace(0,1,fi)[:,None]
st/=np.abs(st).max()/0.6
with wave.open(out,'wb') as w:
  w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print(out)
