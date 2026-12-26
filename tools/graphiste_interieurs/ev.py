import json, urllib.request, urllib.parse
def ev(js, P=9001, t=400):
    d=json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval"%P,data=js.encode()),timeout=t).read().decode())
    if 'err' in d: raise RuntimeError(d['err'][:1500])
    return d.get('ok')
def shot(path,P=9001): urllib.request.urlopen("http://localhost:%s/shot?path=%s&q=92"%(P,urllib.parse.quote(path)),timeout=150).read()
def errs(P=9001): return urllib.request.urlopen("http://localhost:%s/errs"%P,timeout=30).read().decode()
