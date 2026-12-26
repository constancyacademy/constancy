# imite l'hébergement : gzip sur texte, glb/jpg tels quels, cache 10 min · gzsrv.py dossier port [page]
import http.server,os,sys,gzip,mimetypes
R=sys.argv[1]; C={}
class H(http.server.BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def do_GET(s):
        p=s.path.split('?')[0]; p=p if p!='/' else '/index.html'
        f='/home/user/nm/node_modules'+p[4:] if p.startswith('/cdn/') else (sys.argv[3] if p=='/index.html' and len(sys.argv)>3 else R+p)
        try: m=os.path.getmtime(f); k=(f,m)
        except OSError: s.send_response(404); s.send_header('Content-Length','0'); s.end_headers(); return
        ct=mimetypes.guess_type(f)[0] or 'application/octet-stream'; z=ct.startswith('text') or 'javascript' in ct or 'json' in ct or f.endswith('.html')
        if k not in C: b=open(f,'rb').read(); C[k]=gzip.compress(b,6) if z else b
        b=C[k]; s.send_response(200); s.send_header('Content-Type',ct+('; charset=utf-8' if z else '')); s.send_header('Content-Length',str(len(b))); s.send_header('Cache-Control','max-age=600'); s.send_header('Access-Control-Allow-Origin','*'); s.send_header('Timing-Allow-Origin','*')
        if z: s.send_header('Content-Encoding','gzip')
        s.end_headers(); 
        try: s.wfile.write(b)
        except Exception: pass
    def log_message(s,*a): pass
http.server.ThreadingHTTPServer.daemon_threads=True
http.server.ThreadingHTTPServer(('',int(sys.argv[2])),H).serve_forever()
