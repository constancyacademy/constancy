import sys,json
o={}
for l in open(sys.argv[1],encoding='utf-8'):
    l=l.rstrip('\n')
    if not l: continue
    a=l.split('|'); assert len(a)==6,l
    fr=a[0].replace('# $','#\u202f$'); 
    o[fr]=dict(zip(['en','de','es','pt','ru'],[x.replace('# $','#\u202f$') for x in a[1:]]))
json.dump(o,open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False,indent=0); print(len(o))
