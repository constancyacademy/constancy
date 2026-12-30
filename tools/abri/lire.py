import json,struct,numpy as np
def lire(f):
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);B=b[20+n+8:]
    def acc(i):
        a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);t={5126:'f4',5125:'u4',5123:'u2',5121:'u1'}[a['componentType']];c={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']];s=v.get('byteStride')or np.dtype(t).itemsize*c
        return np.array([np.frombuffer(B,t,c,o+k*s) for k in range(a['count'])])
    p=j['meshes'][0]['primitives'][0];V=acc(p['attributes']['POSITION']).astype(float);C=acc(p['attributes']['COLOR_0']);I=acc(p['indices']).reshape(-1,3).astype(int)
    return np.stack([V[:,2],V[:,1],-V[:,0]],1),C,I
