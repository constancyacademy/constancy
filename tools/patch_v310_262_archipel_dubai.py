# V310.262 · Archipel façon Dubaï (MODIFICATION 13.12 de Thomas : « arrêtez d'avoir du sable… au milieu et dans le centre-ville… arrêter de mettre des palmiers au milieu ») · le tronc de La Palme (le centre-ville, de la côte à la Place des Milliardaires) devient entièrement dallé de pierre claire · plus de palmiers semés au hasard sur le tronc ni dans les allées des palmes (les 2 rangées alignées de l'allée dorée, demandées par Thomas le 24/11, restent) · des gardes du corps en costume noir à l'entrée de la Place et le long de l'allée · le croissant de sable doré (demande de Thomas, V310.12) ne change pas
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:90],c); s=s.replace(a,b)
# a · sol : tout le tronc en dalles claires (avant : dalles sur 22 m seulement jusqu'à 560 m du centre, puis sable et herbe)
rep('if (dm < 13 || (Math.abs(dz) < 22 && dx > 0) || rr < 100) return [0.87, 0.85, 0.81].map(v => v * (0.95 + 0.08 * n)); } }',
    'if (dm < 13 || (Math.abs(dz) < 22 && dx > 0) || rr < 100) return [0.87, 0.85, 0.81].map(v => v * (0.95 + 0.08 * n)); } if (dx > 90 && Math.abs(dz) < 62 && h >= 0.9) return [0.87, 0.85, 0.81].map(v => v * (0.95 + 0.08 * n)); } /* V310.262a : tout le tronc (centre-ville de La Palme) dallé, plus de sable ni d\'herbe */')
# b · palmiers semés : plus sur le tronc ni dans les allées des palmes (à moins de 26 m de leur axe), seulement sur les îles et le bord de l'eau
rep('["palm", 1100 * L, (x, z, h) => h < 7 && Math.hypot(x - ARCH.C[0], z - ARCH.C[1]) > 103 && (archIsle(x, z) > 0.1 || fbm(x * 0.05, z * 0.05 + 3, 2) > 0.45)',
    '["palm", 1100 * L, (x, z, h) => h < 7 && Math.hypot(x - ARCH.C[0], z - ARCH.C[1]) > 103 && !(x > ARCH.C[0] + 90 && Math.abs(z - ARCH.C[1]) < 62) && !ARCH.fr.some(f => segD(x, z, f[0], f[1], f[2], f[3]) < 26) && (archIsle(x, z) > 0.1 || fbm(x * 0.05, z * 0.05 + 3, 2) > 0.45)')
# c · gardes du corps : costume noir, à l'entrée de la Place des Milliardaires et devant les tours de l'allée, tournés vers l'allée (vraies personnes de près, comme les foules)
rep('mg(side, stoneM); mg(gold, goldM); const il = mg(inl, inlM); ARCH.goldInl = inlM; } catch (e) { console.warn("allée dorée", e); }',
    'mg(side, stoneM); mg(gold, goldM); const il = mg(inl, inlM); ARCH.goldInl = inlM; try { const rr = mulberry(262), GD = [], blk = 0x121216; for (const sd of [-1, 1]) { GD.push(crowdPerson(C[0] + 46, y + 0.16, C[1] + sd * 8.2, sd > 0 ? Math.PI : 0, rr, { top: blk, bot: blk })); GD.push(crowdPerson(C[0] + 49, y + 0.16, C[1] + sd * 9.4, sd > 0 ? Math.PI : 0, rr, { top: blk, bot: blk })); for (let x = C[0] + 160; x < x0 - 20; x += 130) GD.push(crowdPerson(x + (sd > 0 ? 8 : 0), y + 0.16, C[1] + sd * 7.6, sd > 0 ? Math.PI : 0, rr, { top: blk, bot: blk })); } crowdGroup("stand", GD, { amp: 0.01, speed: 0.8, far: 500 }); ARCH.guards = GD.length; } catch (e) {} /* V310.262c : gardes du corps */ } catch (e) { console.warn("allée dorée", e); }')
import re
m=re.search(r'GAME_V = "(310\.[\d.]+)"',s); s=s.replace(m.group(0),'GAME_V = "310.262"',1)
open(p,'w').write(s); print("ok")
