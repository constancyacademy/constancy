import sys
sys.argv=['x','/root/monteur/spec_avent_b2.json']
src=open('/home/claude/rushes/outils/render60_q.py').read()
exec(src[:src.index("bandeau(work+'/band.png')")])
text_png("Chaque jour,\nce sapin donne plus.",'/root/w/n2/hook.png')
print('ok')
