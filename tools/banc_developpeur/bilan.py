# bilan d'un trajet : python3 bilan.py NOM [NOM2 ...] · calcul par image, pires images, à-coups, dessins, envois à la carte graphique
import json, sys
def q(a, p):
    a = sorted(a); return a[min(len(a) - 1, int(len(a) * p))] if a else 0
def bilan(nom, detail=True):
    D = json.load(open(f'/home/user/t/r_{nom}.json')); F = D['F']; tp = D['tp']
    # colonnes : i, t, js, d, tri, pg, tx, txp, bb, np, ng, nt, x, z
    iv = [0] + [F[k][1] - F[k - 1][1] for k in range(1, len(F))]
    tele = [any(-200 <= f[1] - t < 2500 for t in tp) for f in F]   # 2,5 s après chaque téléportation : hors compte des à-coups
    R = [(f, iv[k]) for k, f in enumerate(F) if not tele[k]]
    js = [f[2] for f, _ in R]; ivr = [v for _, v in R][1:]; dur = sum(ivr) / 1000
    out = dict(nom=nom, etal=D['etal'], images=len(R), duree=round(dur, 1), ips=round(len(ivr) / dur, 1) if dur else 0,
               js_moy=round(sum(js) / len(js), 2), js_med=round(q(js, .5), 2), js_p95=round(q(js, .95), 2), js_p99=round(q(js, .99), 2), js_max=round(max(js), 1),
               js_sup16=sum(1 for v in js if v > 16.7), js_sup33=sum(1 for v in js if v > 33.3), js_sup50=sum(1 for v in js if v > 50), js_sup100=sum(1 for v in js if v > 100),
               iv_sup34=sum(1 for v in ivr if v > 34), iv_sup50=sum(1 for v in ivr if v > 50.5), iv_sup100=sum(1 for v in ivr if v > 100.5), iv_max=round(max(ivr), 1) if ivr else 0,
               dessins=round(sum(f[3] for f, _ in R) / len(R)), dessins_max=max(f[3] for f, _ in R), ktri=round(sum(f[4] for f, _ in R) / len(R) / 1000),
               prog=sum(f[5] for f, _ in R), tex=sum(f[6] for f, _ in R), texMpx=round(sum(f[7] for f, _ in R) / 1e6, 2), bufMo=round(sum(f[8] for f, _ in R) / 1e6, 2),
               compil_bloq=sum(f[14] for f, _ in R if len(f) > 14), attente_ms=round(sum(f[15] for f, _ in R if len(f) > 15)), chf=D.get('chf'), geo=(F[0][10], F[-1][10]), textures=(F[0][11], F[-1][11]), progs=(F[0][9], F[-1][9]), longues=len([1 for s, d in D['lt'] if s > D['t00']]))
    print(json.dumps(out, ensure_ascii=False))
    if detail:
        W = sorted(R, key=lambda r: -r[0][2])[:14]
        print('  pires images (calcul) : i | calcul ms | intervalle | x,z | dessins | prog | tex n/Mpx | tampons ko | géo Δ')
        idx = {f[0]: k for k, f in enumerate(F)}
        for f, v in W:
            k = idx[f[0]]; dg = f[10] - F[k - 1][10] if k else 0
            print(f'   {f[0]:5d} | {f[2]:6.1f} | {v:6.1f} | {f[12]:6.0f},{f[13]:6.0f} | {f[3]:4d} | {f[5]} | {f[6]}/{f[7] / 1e6:.2f} | {f[8] / 1000:.0f} | {dg}')
    return out
if __name__ == '__main__':
    for n in sys.argv[1:]: bilan(n)
