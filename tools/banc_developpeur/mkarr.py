import re,sys
s=open(sys.argv[1],encoding='utf-8').read()
s=s.replace('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js','/cdn/three/build/three.min.js').replace('https://cdn.jsdelivr.net/npm/three@0.128.0/','/cdn/three/')
open(sys.argv[2],'w',encoding='utf-8').write(s); print(s.count('/cdn/'))
