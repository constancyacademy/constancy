import json, re, sys, urllib.request
P=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else 'normal'
src=open('/home/user/constancy/tools/graphiste_lr2.js',encoding='utf-8').read()
def lit(name):
    m=re.search(r'const '+name+r' = `(.*?)`;', src, flags=re.S); return m.group(1)
fm=lit('LR2_FRAG_MAIN'); fh=lit('LR2_FRAG_HEAD')
if mode=='debug':
    a='float lumT = dot(texelColor.rgb, vec3(0.299, 0.587, 0.114));'
    assert fm.count(a)==1
    fm=fm.replace(a, 'diffuseColor.rgb = mix(diffuseColor.rgb, vec3(1.0, 0.0, 1.0), 0.55 * mk); if (c.x < 0.03 || c.y < 0.03) diffuseColor.rgb = vec3(1.0, 1.0, 0.0);\n    '+a+'\n    mk = 0.0;')
js="const T = __T(); T.LR2.fm = %s; T.LR2.fh = %s; T.lr2Re(); await window.__step(2); return T.LR2.rev;" % (json.dumps(fm), json.dumps(fh))
d=json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % P, data=js.encode()), timeout=300).read().decode()); print(d)
