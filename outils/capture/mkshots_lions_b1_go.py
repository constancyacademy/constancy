exec(open('/root/w/li/plans.py').read().split('if __name__')[0])
N={"H":192,"H2":192,"P":138,"G":192,"G2":192}
sel=sys.argv[1].split(','); out=sys.argv[2]
sh=[mkplan(sel[0],n=1)]; sh[0]["name"]="warm"
for k in sel: sh.append(mkplan(k,n=N[k]))
run(sh,out,w=1080,h=1920)
