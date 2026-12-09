# Bruitages du jeu pour chrono_b1 : moteur (snd_v8 du jeu) selon la vitesse, ville la nuit, freinage, réussite (sfx.win du jeu : arpège carré + snd_cheer)
# usage : python3 son_chrono.py <durée> <sortie.wav> <json [[r0,r1,v0,v1],...] vitesses par segment> <t_arret> <t_reussite>
import sys,json,subprocess,numpy as np,wave
SR=48000; D=float(sys.argv[1]); out=sys.argv[2]; SEG=json.loads(sys.argv[3]); TST=float(sys.argv[4]); TW=float(sys.argv[5])
A='/home/claude/constancy/assets/'
def dec(p,ch=1):
  a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
  return a
N=int(D*SR); t=np.arange(N)/SR
eng=dec(A+'snd_v8.mp3'); city=dec(A+'amb_city.mp3'); cheer=dec(A+'snd_cheer.mp3')
# vitesse par instant (m/s), 0 hors segments
v=np.zeros(N)
for r0,r1,v0,v1 in SEG:
  i0,i1=int(r0*SR),int(r1*SR); v[i0:i1]=np.linspace(v0,v1,i1-i0)
# moteur : lecture à vitesse variable (hauteur liée à la vitesse), phase continue par segment
rate=0.75+0.028*v
ph=np.cumsum(rate)
e=np.interp(ph%(len(eng)-1),np.arange(len(eng)),eng)
gain=np.clip(0.45+v/30,0,1.2)*(v>0.3)
# fondus de 12 ms aux coupes (pas de clac)
fade=np.ones(N)
for r0,r1,_,_ in SEG:
  for c in (r0,r1):
    i=int(c*SR); k=int(0.012*SR)
    if 0<i<N: fade[max(0,i-k):i]*=np.linspace(1,0.2,min(k,i)); fade[i:i+k]*=np.linspace(0.2,1,len(fade[i:i+k]))
eng_t=e*gain*fade
# ville la nuit, constante
c=city[int(3*SR):int(3*SR)+N]
if len(c)<N: c=np.pad(c,(0,N-len(c)))
c=c*0.35
# freinage : souffle filtré qui descend avant l'arrêt
br=np.zeros(N); i0=int((TST-0.55)*SR); i1=int((TST+0.05)*SR)
rng=np.random.default_rng(7); nz=rng.standard_normal(i1-i0)
nz=np.convolve(nz,np.ones(18)/18,'same')*np.linspace(1,0,i1-i0)**1.5*0.9
br[i0:i1]=nz
# réussite du jeu : arpège carré 523/659/784/1046 + snd_cheer
win=np.zeros(N); tt=int(TW*SR)
for f,d in [(523,.12),(659,.12),(784,.12),(1046,.25)]:
  n=int(d*SR); x=np.arange(n)/SR; s=np.sign(np.sin(2*np.pi*f*x))*np.exp(np.log(0.0001/1)*x/d)*0.5
  win[tt:tt+n]+=s[:max(0,N-tt)]; tt+=int(d*0.8*SR)
ch=cheer[:int(1.1*SR)]*0.55; ch[-int(0.5*SR):]*=np.linspace(1,0,int(0.5*SR)); j=int((TW+0.02)*SR); m=min(len(ch),N-j); win[j:j+m]+=ch[:m]
import os
wh=np.zeros(N)
for c0 in [float(x) for x in os.environ.get('WH','').split(',') if x]:
  n=int(0.45*SR); i0=int((c0-0.3)*SR); x=np.random.default_rng(int(c0*100)).standard_normal(n)
  x=np.convolve(x,np.ones(10)/10,'same'); e=np.sin(np.linspace(0,np.pi,n))**2; wh[i0:i0+n]+=x*e*0.3
# sortie de 0,25 s pour la boucle
mix=eng_t*0.55+c+br*0.5+win*0.6+wh
fo=int(0.25*SR); mix[-fo:]*=np.linspace(1,0.6,fo)
st=np.stack([mix,mix],1)
st=st/np.abs(st).max()*0.6
with wave.open(out,'wb') as w:
  w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st,-1,1)*32767).astype('<i2').tobytes())
print('ok')
