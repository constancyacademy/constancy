# V310.257.1 · Texte français après l'achat ou la livraison d'un véhicule dans les versions anglaises (Expert 14/12 13h30) · phrases entières dans en.json (outil à part) + repère « Ton yacht » en anglais
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:90],c); s=s.replace(a,b)
rep('l = label((/^(Yacht|Jet|Avion|Hydravion)/.test(nm) ? "Ton " : "Ta ") + nm.toLowerCase(), "#ffffff");',
    'l = label(LANG === "en" ? "Your " + (() => { try { return trText(v.name); } catch (e) { return v.name; } })() : (/^(Yacht|Jet|Avion|Hydravion)/.test(nm) ? "Ton " : "Ta ") + nm.toLowerCase(), "#ffffff"); /* V310.257.1 */')
import re
m=re.search(r'GAME_V = "(310\.\d+)"',s); old=m.group(1); new=sys.argv[2]
s=s.replace(f'GAME_V = "{old}"',f'GAME_V = "{new}"',1)
open(p,'w').write(s); print("ok", old, "→", new)
