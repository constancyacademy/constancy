# Père Noël, traîneau et 5 rennes : modèle fait main, couleurs et lumière cuites dans les sommets
import bpy, bmesh, math, random, json, struct, sys
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
random.seed(4)
def B(p): return Vector((p[0], -p[2], p[1]))          # repère du jeu (x, haut, avant) -> Blender
V, F, C, U, BP = [], [], [], [], []
CUR=[1.0]                            # sommets, faces, couleur, (phase, poids)
def hexc(h): return tuple((int(h[i:i+2],16)/255)**2.2 for i in (1,3,5))
def emit(vs, fs, col, uv):
    o=len(V)
    for i,v in enumerate(vs): V.append(Vector(v)); C.append(col(i,v) if callable(col) else col); U.append(uv(i,v) if callable(uv) else uv); BP.append(CUR[0])
    for f in fs: F.append(tuple(o+i for i in f))
def grab(bm):
    bm.verts.ensure_lookup_table(); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.verts.index_update()
    vs=[(v.co.x, v.co.z, -v.co.y) for v in bm.verts]; fs=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); return vs, fs
def hull(caps, sub=2):                                  # union de capsules coniques
    bm=bmesh.new()
    for p0,r0,p1,r1 in caps:
        b=bmesh.new()
        for p,r in ((p0,r0),(p1,r1)):
            r3=r if isinstance(r,tuple) else (r,r,r)
            m=Matrix.Translation(B(p)) @ Matrix.Diagonal((r3[0],r3[2],r3[1],1))
            bmesh.ops.create_icosphere(b, subdivisions=sub, radius=1, matrix=m)
        h=bmesh.ops.convex_hull(b, input=b.verts[:]); bmesh.ops.delete(b, geom=[g for g in h['geom_interior'] if isinstance(g,bmesh.types.BMVert)]+[g for g in h['geom_unused'] if isinstance(g,bmesh.types.BMVert)], context='VERTS')
        me=bpy.data.meshes.new('t'); b.to_mesh(me); b.free(); bm.from_mesh(me)
    return bm
def organic(caps, vox, tris, smooth=4, sub=2):
    bm=hull(caps, sub); me=bpy.data.meshes.new('o'); bm.to_mesh(me); bm.free(); ob=bpy.data.objects.new('o',me); bpy.context.collection.objects.link(ob)
    m=ob.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=vox
    s=ob.modifiers.new('s','SMOOTH'); s.factor=0.5; s.iterations=smooth
    ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); n=len(ev.data.polygons)*2
    d=ob.modifiers.new('d','DECIMATE'); d.ratio=min(1,tris/n)
    bpy.context.view_layer.update(); ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); b=bmesh.new(); b.from_mesh(ev.data); bpy.data.objects.remove(ob); return grab(b)
def tube(pts, rs, n=5, closed=False, sm=0):
    P=[Vector(p) for p in pts]
    if not isinstance(rs,(list,tuple)): rs=[rs]*len(P)
    if sm:                                             # Catmull-Rom
        Q=[];R=[];m=len(P)
        for i in range(m if closed else m-1):
            g=(lambda k:P[k%m]) if closed else (lambda k:P[max(0,min(m-1,k))])
            a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
            for k in range(sm):
                t=k/sm; Q.append(0.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)); R.append(rs[i]*(1-t)+rs[(i+1)%m]*t)
        if not closed: Q.append(P[-1]); R.append(rs[-1])
        P,rs=Q,R
    vs,fs=[],[]; m=len(P); up=None
    for i,p in enumerate(P):
        t=((P[(i+1)%m]-P[i-1]) if closed else (P[min(i+1,m-1)]-P[max(i-1,0)])).normalized()
        if up is None: up=Vector((0,1,0)) if abs(t.y)<0.9 else Vector((1,0,0))
        a=t.cross(up).normalized(); up=a.cross(t).normalized()
        for k in range(n): w=2*math.pi*k/n; vs.append(p+(a*math.cos(w)+up*math.sin(w))*rs[i])
    for i in range(m if closed else m-1):
        for k in range(n):
            a=i*n+k;b=i*n+(k+1)%n;c=((i+1)%m)*n+k;d=((i+1)%m)*n+(k+1)%n; fs+=[(a,b,c),(b,d,c)]
    if not closed:
        for i0,flip in ((0,0),((m-1)*n,1)):
            for k in range(1,n-1): f=(i0,i0+k,i0+k+1); fs.append(f if flip else f[::-1])
    return vs,[f[::-1] for f in fs]
def ball(p,r,sub=1):
    b=bmesh.new(); r3=r if isinstance(r,tuple) else (r,r,r); bmesh.ops.create_icosphere(b,subdivisions=sub,radius=1,matrix=Matrix.Translation(B(p))@Matrix.Diagonal((r3[0],r3[2],r3[1],1))); return grab(b)
def box(p,s,ry=0,rx=0):
    b=bmesh.new(); bmesh.ops.create_cube(b,size=1,matrix=Matrix.Translation(B(p))@Matrix.Rotation(ry,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Diagonal((s[0],s[2],s[1],1))); return grab(b)
RED,DRED,GOLD,WHITE,CREAM=map(hexc,('#d3141c','#8d0c14','#ffc23a','#fff8ee','#e9d6b4'))
BRUN,DBR,HOOF,ANT,BLK,SKIN=map(hexc,('#8a5a34','#5a3820','#1d1512','#d6b98c','#15110f','#f0b28c'))
mix=lambda a,b,t:tuple(a[i]*(1-t)+b[i]*t for i in range(3))
# ---- un renne (pieds à y=0, avant = +z)
def leg(s,hip,knee,foot,ph): return dict(s=s,hip=hip,knee=knee,foot=foot,ph=ph)
def renne(ox,oy,oz,ph,nose=False):
    T=lambda vs:[(v[0]+ox,v[1]+oy,v[2]+oz) for v in vs]
    L=[((.14,.95,.46),(.15,.76,.92),(.15,.60,1.27),0.0),((-.14,.95,.46),(-.15,.66,.84),(-.15,.42,.72),.12),((.13,.98,-.52),(.15,.68,-.88),(.15,.50,-1.27),.5),((-.13,.98,-.52),(-.15,.60,-.76),(-.15,.30,-1.04),.62)]
    caps=[((0,1.0,.42),(.225,.27,.25),(0,.98,0),(.22,.25,.25)),((0,.98,0),(.22,.25,.25),(0,1.03,-.5),(.2,.235,.23)),
      ((0,1.08,.55),.19,(0,1.36,.84),.125),((0,1.36,.84),.125,(0,1.55,.98),.115),((0,1.0,.62),.16,(0,1.3,.88),.11),
      ((0,1.57,1.0),.108,(0,1.47,1.25),.066),((0,1.47,1.25),.066,(0,1.44,1.33),.062),((0,1.12,-.7),.06,(0,1.2,-.83),.045)]
    for s in (1,-1): caps.append(((s*.09,1.63,.95),.035,(s*.23,1.68,.87),.03))
    for h,k,f,_ in L: caps+=[(h,.125 if h[2]>0 else .155,k,.058),(k,.058,f,.048)]
    vs,fs=organic(caps,.03,700,2)
    def info(v):
        best=(9,None)
        for i,(h,k,f,p) in enumerate(L):
            if v[0]*h[0]<0: continue
            for a,b,o in ((h,k,0),(k,f,.5)):
                a_,b_=Vector(a),Vector(b); q=Vector(v); t=max(0,min(1,(q-a_).dot(b_-a_)/(b_-a_).length_squared)); d=(q-(a_+(b_-a_)*t)).length
                if d<best[0]: best=(d,(i,o+t*.5))
        return best
    def col(i,v):
        d,(k,t)=info(v); c=BRUN
        if v[1]<.86 and abs(v[2])<.42: c=mix(BRUN,CREAM,.55)
        c=mix(c,DBR,max(0,min(1,(v[1]-1.1)*2.5))*.35) if v[2]<.4 else c
        if .5<v[2]<1.02 and v[1]<1.48 and v[1]>.8 and abs(v[0])<.17 and v[2]>.42+.55*max(0,v[1]-1.0)+.1: c=mix(BRUN,CREAM,.8)
        if v[2]<-.66 and v[1]>1.05: c=CREAM
        if d<.09 and t>.42: c=mix(BRUN,DBR,min(1,(t-.42)*3))
        if d<.09 and t>.93: c=HOOF
        if v[2]>1.27 and v[1]>1.3: c=mix(CREAM,DBR,.35)
        return c
    def uv(i,v):
        d,(k,t)=info(v)
        w=0 if (t<.12 or d>.12 or (v[1]>.92)) else min(1,(t-.12)/.88)
        return ((ph+L[k][3])%1 if w>0 else ph, w)
    emit_l=lambda vs,fs,c: emit(T(vs),fs,c,(ph,0))
    cc=[col(i,v) for i,v in enumerate(vs)]; uu=[uv(i,v) for i,v in enumerate(vs)]
    emit(T(vs),fs,lambda i,v:cc[i],lambda i,v:uu[i])
    for s in (1,-1):
        beam=[(s*.055,1.65,.97),(s*.17,1.86,.84),(s*.31,2.08,.84),(s*.33,2.33,1.0),(s*.24,2.5,1.16)]
        emit_l(*tube(beam,[.036,.032,.028,.022,.012],4,sm=2),ANT)
        for a,b,c in (((s*.09,1.72,.93),(s*.09,1.84,1.1),(s*.07,1.95,1.2)),((s*.24,1.98,.84),(s*.3,2.12,.68),(s*.32,2.26,.6)),((s*.33,2.2,.92),(s*.44,2.36,.86),(s*.47,2.5,.88)),((s*.32,2.36,1.03),(s*.36,2.5,1.05),(s*.37,2.6,1.1))):
            emit_l(*tube([a,b,c],[.024,.019,.008],3),ANT)
        emit_l(*ball((s*.088,1.575,1.08),.021),BLK)
    emit_l(*ball((0,1.485,1.385),.055 if nose else .036),(1.6,.10,.06) if nose else BLK)
    def ring(z0,y0,rx,ry,tilt,r,c,n=14):
        pts=[(rx*math.cos(a),y0+ry*math.sin(a),z0+tilt*math.sin(a)) for a in (2*math.pi*k/n for k in range(n))]; emit_l(*tube(pts,r,4,closed=True),c); return pts
    ring(.2,.99,.262,.288,0,.03,RED); col1=ring(.6,1.12,.215,.25,-.12,.04,RED)
    for k in (8,10,12): p=col1[k]; emit_l(*ball((p[0]*1.08,p[1]-.03,p[2]+.03),.045),GOLD)
    for s in (1,-1): emit_l(*tube([(s*.23,1.08,.62),(s*.275,1.04,.2),(s*.25,1.06,-.35),(s*.2,1.02,-.78)],.018,4),RED)
rows=[(.62,.18,3.7,.0),(-.62,.18,3.7,.27),(.60,.42,6.35,.5),(-.60,.42,6.35,.78),(0,.7,8.85,.15)]
for i,(x,y,z,p) in enumerate(rows): CUR[0]=p; renne(x,y,z,p,i==4)
CUR[0]=1.0
nd=len(F)
# ---- traîneau
S=(1.0,0.0)
ST=[-1.38,-1.25,-1.0,-.7,-.3,.1,.5,.8,1.02,1.16]; TOP=[1.62,1.6,1.42,1.16,.98,.95,1.04,1.2,1.38,1.46]; BOT=[1.0,.7,.5,.42,.38,.38,.42,.55,.78,1.05]; HW=[.5,.54,.57,.58,.58,.57,.55,.52,.48,.45]
sec=[]
for z,t,b,w in zip(ST,TOP,BOT,HW): sec.append([(-w*1.03,t,z),(-w,(t*.6+b*.4),z),(-w*.86,b+.06,z),(-w*.6,b,z),(w*.6,b,z),(w*.86,b+.06,z),(w,(t*.6+b*.4),z),(w*1.03,t,z)])
def shell(sec,ins):
    vs,fs=[],[];n=len(sec[0])
    for s in sec:
        for (x,y,z) in s: vs.append((x*(1-ins*1.7),y+(ins if y<s[0][1]-.01 else 0),z*(1-ins*.6)))
    for i in range(len(sec)-1):
        for k in range(n-1): a=i*n+k;b=a+1;c=a+n;d=c+1; fs+=[(a,c,b),(b,c,d)] if ins else [(a,b,c),(b,d,c)]
    for i0,fl in ((0,0),((len(sec)-1)*n,1)):
        for k in range(1,n-1): f=(i0,i0+k,i0+k+1); fs.append(f if (fl^(ins>0)) else f[::-1])
    return vs,fs
vs,fs=shell(sec,0); emit(vs,fs,lambda i,v:mix(RED,DRED,max(0,min(1,(.75-v[1])*1.6))),S); vs,fs=shell(sec,.05); emit(vs,fs,DRED,S)
for s in (1,-1):
    emit(*tube([(s*w*1.03,t+.02,z) for z,t,w in zip(ST,TOP,HW)],.04,6,sm=2),GOLD,S)
    emit(*tube([(s*w*.9,b+.04,z) for z,b,w in zip(ST,BOT,HW)][1:-1],.022,4,sm=1),GOLD,S)
    sp=[(s*.597,.80+.17*(1-k/13)*math.sin(k*.75),-.62+.24*(1-k/13)*math.cos(k*.75)) for k in range(12)]; emit(*tube(sp,.02,4),GOLD,S)
    sp=[(s*.585,.76+.13*(1-k/13)*math.sin(k*.75+3.14),.42+.22*(1-k/13)*math.cos(k*.75+3.14)) for k in range(12)]; emit(*tube(sp,.02,4),GOLD,S)
    emit(*tube([(s*.6,.68,-.42),(s*.603,.72,-.1),(s*.595,.66,.2)],.018,4,sm=3),GOLD,S)
    run=[(s*.44,.2,-1.75),(s*.44,.06,-1.5),(s*.44,.02,-.9),(s*.44,.02,.4),(s*.44,.08,1.1),(s*.44,.34,1.62),(s*.44,.74,1.82),(s*.44,1.04,1.66),(s*.44,1.07,1.42),(s*.44,.92,1.36),(s*.44,.88,1.48)]
    emit(*tube(run,.036,6,sm=3),GOLD,S)
    for z,b in ((-1.0,.52),(-.1,.4),(.75,.55)): emit(*tube([(s*.44,.03,z-.05),(s*.47,b*.55,z+.03),(s*.42,b+.03,z)],.026,5),GOLD,S)
    emit(*tube([(s*.5,1.42,1.14),(s*.5,1.72,1.16)],.018,4),GOLD,S); emit(*ball((s*.5,1.8,1.16),(.075,.1,.075)),(1.7,1.15,.45),S)
emit(*tube([(-.45,1.48,1.17),(0,1.52,1.2),(.45,1.48,1.17)],.04,5,sm=2),GOLD,S); emit(*tube([(-.5,1.64,-1.39),(0,1.74,-1.42),(.5,1.64,-1.39)],.045,5,sm=2),GOLD,S)
emit(*box((0,.88,-.32),(1.0,.14,.42)),DRED,S)
# sac et cadeaux
vs,fs=organic([((0,1.2,-.85),(.42,.42,.36),(0,1.62,-.88),(.36,.3,.32)),((0,1.7,-.88),(.3,.2,.27),(0,1.98,-.86),(.2,.08,.18))],.045,420,3); emit(vs,fs,lambda i,v:mix(hexc('#6d4a2a'),hexc('#a57a48'),max(0,min(1,(v[1]-1.0)))),S)
for p,s_,ry,rx,c,r in (((.2,2.08,-.8),(.3,.3,.3),.5,.3,'#1f8f4a',WHITE),((-.2,2.1,-.95),(.28,.36,.28),-.3,-.2,'#e8e2f5',RED),((.02,2.28,-.82),(.24,.24,.24),.9,.35,'#2b62c9',GOLD),((.34,1.72,-1.12),(.24,.24,.24),.2,.4,'#ff4fa3',GOLD),((-.36,1.66,-.62),(.22,.26,.22),.7,0,'#f0b020',RED)):
    emit(*box(p,s_,ry,rx),hexc(c),S); emit(*box(p,(s_[0]*1.04,s_[1]*1.04,s_[2]*.2),ry,rx),r,S); emit(*box(p,(s_[0]*.2,s_[1]*1.04,s_[2]*1.04),ry,rx),r,S)
# Père Noël
vs,fs=organic([((0,1.05,-.22),(.34,.26,.32),(0,1.33,-.22),(.29,.3,.27)),((0,1.5,-.24),(.24,.14,.2),(0,1.5,-.24),(.24,.14,.2)),((.17,1.02,-.05),.16,(.2,1.04,.36),.13),((-.17,1.02,-.05),.16,(-.2,1.04,.36),.13),((.25,1.5,-.22),.12,(.36,1.26,.05),.1),((.36,1.26,.05),.1,(.24,1.24,.36),.08),((-.25,1.5,-.22),.12,(-.47,1.68,-.12),.1),((-.47,1.68,-.12),.1,(-.52,1.98,-.02),.08)],.035,900,2)
def cs(i,v):
    if abs(v[1]-1.16)<.045 and v[2]<.2 and abs(v[0])<.36: return BLK
    if abs(v[0])<.05 and v[2]>-.1 and v[1]>1.0: return WHITE
    return RED
emit(vs,fs,cs,S); emit(*box((0,1.16,.115),(.13,.11,.04)),GOLD,S)
emit(*tube([(.34*math.cos(a),.0+1.16,-.22+.325*math.sin(a)) for a in (2*math.pi*k/14 for k in range(14))],.042,4,closed=True),BLK,S)
for p,q in (((.25,1.24,.33),(.23,1.235,.40)),((-.515,1.93,-.03),(-.525,2.0,-.015))): emit(*tube([p,q],.1,8),WHITE,S)
emit(*ball((.21,1.23,.47),(.075,.075,.085)),hexc('#1c5a33'),S); emit(*ball((-.535,2.09,0),(.085,.1,.06)),hexc('#1c5a33'),S)
emit(*ball((0,1.73,-.17),(.165,.185,.17),2),SKIN,S)
vs,fs=organic([((0,1.62,-.06),(.15,.09,.1),(0,1.42,.02),(.11,.1,.08)),((0,1.42,.02),(.11,.1,.08),(0,1.3,.03),(.04,.04,.04)),((.13,1.72,-.12),(.05,.09,.07),(.1,1.58,-.05),(.07,.07,.07)),((-.13,1.72,-.12),(.05,.09,.07),(-.1,1.58,-.05),(.07,.07,.07)),((.02,1.67,.04),.035,(.12,1.63,0),.022),((-.02,1.67,.04),.035,(-.12,1.63,0),.022)],.022,460,1); emit(vs,fs,WHITE,S)
emit(*ball((0,1.715,.01),.035),hexc('#e07a62'),S)
for s in (1,-1): emit(*ball((s*.062,1.765,-.022),.016),BLK,S); emit(*ball((s*.095,1.715,-.03),(.035,.025,.02)),hexc('#e8836c'),S); emit(*tube([(s*.03,1.80,-.012),(s*.095,1.80,-.03)],.014,4),WHITE,S)
emit(*tube([(.175*math.cos(a),1.85+.012*math.sin(a),-.18+.18*math.sin(a)) for a in (2*math.pi*k/12 for k in range(12))],.05,5,closed=True),WHITE,S)
emit(*tube([(0,1.84,-.18),(0,1.98,-.22),(.02,2.08,-.34),(.05,2.06,-.5),(.07,1.93,-.6)],[.175,.14,.09,.055,.03],8,sm=2),RED,S); emit(*ball((.075,1.88,-.62),.065),WHITE,S)
# rênes
for s in (1,-1): emit(*tube([(.21 if s>0 else .17,1.23,.5),(s*.25,1.25,1.7),(s*.5,1.32,2.9),(s*.42,1.46,6.0),(s*.22,1.75,8.1)],.016,3,sm=3),RED,(1.0,0.0))
U0=BP
# ---- normales et lumière cuite
P=np.array([tuple(v) for v in V]); Fa=np.array(F); print('triangles',len(F),'rennes',nd,'sommets',len(V))
fn=np.cross(P[Fa[:,1]]-P[Fa[:,0]],P[Fa[:,2]]-P[Fa[:,0]]); N=np.zeros_like(P)
for k in range(3): np.add.at(N,Fa[:,k],fn)
N/=np.maximum(1e-9,np.linalg.norm(N,axis=1,keepdims=True))
bvh=BVHTree.FromPolygons([Vector(p) for p in P],[tuple(f) for f in F],epsilon=0)
rays=[];g=(1+5**.5)/2
for i in range(48): z=1-2*(i+.5)/48; r=math.sqrt(1-z*z); a=2*math.pi*i/g; rays.append(Vector((r*math.cos(a),z,r*math.sin(a))))
out=np.zeros((len(V),3)); C=np.array(C)
KEY=[Vector((.62,.62,.35)).normalized(),Vector((-.62,.62,.35)).normalized()]   # deux clés latérales : juste vu des deux côtés
for i,(p,n) in enumerate(zip(P,N)):
    p=Vector(p);n=Vector(n);o=p+n*.012; amb=0;tot=0
    for r in rays:
        d=n.dot(r)
        if d<=0.02: continue
        tot+=d
        if bvh.ray_cast(o,r,1.6)[0] is None: amb+=d*(.62+.38*r.y)
    amb=.3+.7*amb/max(tot,1e-6); k=0
    for q in KEY:
        d=n.dot(q)
        if d>0 and bvh.ray_cast(o,q,4)[0] is None: k+=d
    e=C[i].max()>1
    if 1.6<p.y<1.9 and p.z<.1 and p.z>-.4 and abs(p.x)<.17 and C[i][0]>.6 and C[i][1]>.05: amb=.9; k=max(k,.5)   # le visage n'est jamais noir sous le bonnet
    out[i]=np.minimum(1,C[i]) if e else C[i]*(np.array((.60,.62,.72))*amb+np.array((.78,.72,.60))*k)
out=np.clip(out,0,1)**(1/2.2)
np.savez('pere.npz',P=P,F=Fa,N=N,C=out,U=np.array(U))
# ---- GLB
pos=P.astype('<f4');col=np.concatenate([np.round(out*255),np.round(np.array(U0)[:,None]*255)],1).astype('u1');uv=np.array(U).astype('<f4');idx=Fa.astype('<u2').ravel() if len(P)<65536 else None
bl=[idx.tobytes(),pos.tobytes(),col.tobytes(),uv.tobytes()];views=[];off=0;data=b''
for i,b in enumerate(bl):
    pad=(-len(b))%4; views.append({'buffer':0,'byteOffset':off,'byteLength':len(b),'target':34963 if i==0 else 34962}); data+=b+b'\0'*pad; off+=len(b)+pad
J={'asset':{'version':'2.0','generator':'Constancy'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0,'name':'pere_noel'}],'materials':[{'name':'pere_noel','pbrMetallicRoughness':{'metallicFactor':0}}],
 'meshes':[{'primitives':[{'attributes':{'POSITION':1,'COLOR_0':2,'TEXCOORD_0':3},'indices':0,'material':0}]}],'buffers':[{'byteLength':len(data)}],'bufferViews':views,
 'accessors':[{'bufferView':0,'componentType':5123,'count':len(idx),'type':'SCALAR'},{'bufferView':1,'componentType':5126,'count':len(P),'type':'VEC3','min':pos.min(0).tolist(),'max':pos.max(0).tolist()},{'bufferView':2,'componentType':5121,'normalized':True,'count':len(P),'type':'VEC4'},{'bufferView':3,'componentType':5126,'count':len(P),'type':'VEC2'}]}
j=json.dumps(J).encode(); j+=b' '*((-len(j))%4)
open('pere_noel_brut.glb','wb').write(struct.pack('<4sII',b'glTF',2,12+8+len(j)+8+len(data))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(data),b'BIN\0')+data)
print(pos.min(0),pos.max(0))
# ---- image de contrôle (peintre simple par Blender Workbench absent : rendu logiciel numpy)
