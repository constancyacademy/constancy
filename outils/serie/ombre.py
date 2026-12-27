# ombre.py <plan> [images…] : pose l'ombre douce du jeu (addBlob) sous un sujet ajouté qui n'en a pas (yéti, T-Rex, avion, tracteur, char), sur un plan déjà tourné.
# La caméra et le sujet sont connus par formule (mêmes expressions que ep36.py, T = (PRE+1+i)/60). L'ombre ne touche que la neige violette, jamais le sujet.
import numpy as np,subprocess,sys,math,os
from PIL import Image
W,H=1080,1920; PI=math.pi; SRC='/root/monteur/src/'
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def alpha_map(cam,shs,S=2):
    p,t,fov=cam; p=np.array(p,float); f=np.array(t,float)-p; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    w,h=W//S,H//S; k=math.tan(math.radians(fov)/2); X=((np.arange(w)+.5)/w*2-1)*k*W/H; Y=(1-(np.arange(h)+.5)/h*2)*k; X,Y=np.meshgrid(X.astype('f4'),Y.astype('f4'))
    dx=f[0]+X*r[0]+Y*u[0]; dy=f[1]+X*r[1]+Y*u[1]; dz=f[2]+X*r[2]+Y*u[2]; A=np.zeros((h,w),'f4')
    for x,z,y,sw,sl,ry,a in shs:
        q=np.where(dy<-1e-4,(y-p[1])/np.minimum(dy,-1e-4),0); gx=p[0]+q*dx-x; gz=p[2]+q*dz-z; c,s=math.cos(ry),math.sin(ry)
        lx=(gx*c-gz*s)/sw; lz=(gx*s+gz*c)/sl; d=np.sqrt(lx*lx+lz*lz)*2; v=1-ss(.15,1.0,d); A=1-(1-A)*(1-a*v*(q>0))
    return A
def ground(im):  # neige violette et passages cloutés, pas le sujet
    R,G,B=[im[...,i].astype('f4') for i in range(3)]; return ss(110,165,B)*ss(35,75,B-np.minimum(G,R))*ss(10,35,B-R)
def run(k,frames=None):
    fn=SHOTS[k]; src=SRC+f'l{k[:2]}_{k[2]}.mp4'; bak=SRC+f'l{k[:2]}_{k[2]}_sansombre.mp4'; s0=bak if os.path.exists(bak) else src
    r=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-i',s0,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); out=None; i=0
    if frames is None: tmp=SRC+f'../tmp_{k}.mp4'; out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','fast','-crf','12','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    while True:
        b=r.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        if frames is None or i in frames:
            im=np.frombuffer(b,np.uint8).reshape(H,W,3).copy(); T=(11+i)/60; cam,shs=fn(T); A=alpha_map(cam,shs); ys=np.where(A.max(1)>.004)[0]
            if len(ys):
                y0,y1=ys[0]*2,min(H,ys[-1]*2+2); xs=np.where(A.max(0)>.004)[0]; x0,x1=xs[0]*2,min(W,xs[-1]*2+2)
                a=np.repeat(np.repeat(A[y0//2:y1//2,x0//2:x1//2],2,0),2,1); q=im[y0:y1,x0:x1]; g=np.asarray(Image.fromarray((ground(q)*255).astype(np.uint8)).resize((q.shape[1]//2,q.shape[0]//2)).resize((q.shape[1],q.shape[0])),'f4')/255
                im[y0:y1,x0:x1]=(q*(1-a*g)[...,None]).astype(np.uint8)
            if out: out.stdin.write(im.tobytes())
            else: Image.fromarray(im).save(f'/tmp/t/om_{k}_{i:03d}.png')
        elif out is None and i>max(frames): break
        i+=1
    r.kill()
    if out: out.stdin.close(); out.wait(); os.path.exists(bak) or os.rename(src,bak); os.rename(tmp,src); print(k,i,'images')
A0=.72
rex=lambda x,z,ry:[(x,z,.05,9.5,14,ry,.62),(x,z,.05,6,8,ry,.5)]
def f15E(T): t=max(0,min(1,(T-.3)/1.9)); q=t*t*(3-2*t); return PI-q*3.03
CX,CZ=60.0,-128.5
plane=lambda x,z,ry,a=1:[(x,z,.05,3.0,10.5,ry,A0*a),(x+math.sin(ry)*1,z+math.cos(ry)*1,.05,13,3.4,ry,.34*a)]
yt=lambda x,z:[(x,z,.03,2.4,2.1,0,.85)]
def s16B(T): u=max(0,T-.8); py=2*u*u+.5*u; pz=-120+24*T; return ((60.5,1.9+.08*py,pz-16),(56,3.2+py*.75,pz),58),plane(56,pz,0,max(0,1-py/7))
def zA(T): return -95-5*T
def zG(T): return CZ+2.2*T+2.2*T*T  # marche arrière
SHOTS={
 '15G':lambda T:(((CX+3,1.2,zG(T)+10.5),(CX-1,9.8,zG(T)-14),72),rex(57.4,-150+7*T,.04)),
 '17E':lambda T:(((61.6-.2*T,1.2,28+7*T+12.5),(56.4,1.9,28+7*T),54),[(56,28+7*T,.05,5.2,9.6,0,.9)]),
 '16A':lambda T:(((59,1.25,-52),(56.4,2.2,-78+6*T),48),plane(56,-79+6.5*T,0)),
 '16D':lambda T:(((50.6,1.3,34),(56,2.6+max(0,4.5-3.6*T),8+10*T),54),plane(56,-2+18*T-2.6*T*T,0,max(0,1-max(0,7.5-5.2*T)/7))),
 '15A':lambda T:((CX-2.6,3.0,CZ+15.5),(CX-.6,8.2,CZ-26),60-.8*T) and (((CX-2.6,3.0,CZ+15.5),(CX-.6,8.2,CZ-26),60-.8*T),rex(59,-159.5,PI)),
 '15B':lambda T:(((53,1.3,-198+.5*T),(56.8,10.2,-157),60),rex(57.4,-157,PI-.28)),
 '15C':lambda T:(((59.8,2.3,-131.5),(63.2,5.4,-159),37),rex(57.4,-157,PI-.32)),
 '15E':lambda T:(((CX-2.8,2.6,CZ+15.5),(CX-.6,9.4,CZ-26),64),rex(59,-159.5,f15E(T))),
 '16B':s16B,
 '16E':lambda T:(((46.3,1.7,-67.4+.1*T),(49.2,1.75,-78),62),plane(54.6,-80.5,-.15)),
 '16F':lambda T:(((49.6,3.0+.3*T,52),(54.9,1.7,30),58),plane(57,37,-.45)),
 '17A':lambda T:(((51.4+.2*T,1.5,2+4.5*T+8.2),(56.6,1.55,2+4.5*T),50),[(56,2+4.5*T,.05,4.3,6.6,0,.9)]),
 '17B':lambda T:(((54.6,2.1,-20+4.5*T-10.5),(57.1,1.5,-20+4.5*T+6),56),[(58,-20+4.5*T,.05,4.3,6.6,0,.9)]),
 '17C':lambda T:(((50.2,1.35,60+4*T+6.4),(57.4,1.35,60+4*T+.6),50),[(58,60+4*T,.05,4.3,6.6,0,.9)]),
 '17D':lambda T:(((48.4-.1*T,1.65,-66),(47.45,1.65,-75),58),[(50.6,-80,.05,4.3,6.6,0,.9)]),
 '17F':lambda T:(((58.4,5.0,10+7*T-23),(56,1.8,10+7*T+8),56),[(56,10+7*T,.05,5.2,9.6,0,.9)]),
 '18A':lambda T:(((60.9,1.7,zA(T)+3.4),(61.7,1.75,zA(T)-14),42),yt(62.9,-112)),
 '18B':lambda T:(((65.5,2.3,-119),(60.6,1.4,-106),56),yt(63.9,-112)),
 '18D':lambda T:(((57.4,1.3,-9.5),(58.3,1.55,3),60),yt(56.4,-1.2)),
 '18E':lambda T:(((58.3,2.1,7.5),(59.4,1.4,-14),56),yt(57.4,1-6.5*T)),
}
if __name__=='__main__': run(sys.argv[1],set(map(int,sys.argv[2:])) if len(sys.argv)>2 else None)
