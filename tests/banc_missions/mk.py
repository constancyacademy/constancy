import sys
s=open(sys.argv[1]).read()
s=s.replace('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js','node_modules/three/build/three.min.js').replace('https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/','node_modules/three/examples/js/')
s=s.replace('const GFORM = "https://docs.google.com/forms/','const GFORM = "" && "https://docs.google.com/forms/').replace('const GFORM_SCORES = "https://','const GFORM_SCORES = "" && "https://')
a='window.__W = () => ({'; assert s.count(a)==1
s=s.replace(a,'window.__EV = (s) => eval(s);\n'+a); open(sys.argv[2],'w').write(s)
