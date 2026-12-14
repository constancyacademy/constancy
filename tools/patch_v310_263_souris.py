# V310.263 · Perso à la souris sur ordinateur (MODIFICATION 13.12 : « je trouve ça assez peu contrôlable, le perso avec la souris de l'ordinateur, c'est le bordel ») · le rond de la souris faisait 60 px : un petit geste de souris = virage à fond et sprint involontaire · à la souris, le rond fait 130 px (même seuils de sprint, rapportés au rond), et à pied le virage suit une courbe douce (au doigt et au clavier : rien ne change)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:90],c); s=s.replace(a,b)
rep("return; }\n  joyId = e.pointerId; joyO = { x: e.clientX, y: e.clientY }; G.joy = { x: 0, y: 0 };",
    "return; }\n  joyId = e.pointerId; joyO = { x: e.clientX, y: e.clientY }; G.joy = { x: 0, y: 0 }; G.joyM = e.pointerType === \"mouse\"; /* V310.263 */")
rep("const d = Math.hypot(dx, dy), R = 60;", "const d = Math.hypot(dx, dy), R = G.joyM && G.onFoot ? 130 : 60; /* V310.263 : rond de 130 px à la souris, à pied */")
rep("if (Math.abs(side) < 0.14) side = 0; else if (!G.onFoot) side =",
    "if (Math.abs(side) < 0.14) side = 0; else if (G.onFoot && G.joyM) side = Math.sign(side) * Math.pow(Math.min(1, (Math.abs(side) - 0.14) / 0.86), 1.6) * 0.8; /* V310.263 : à pied à la souris, virage progressif */ else if (!G.onFoot) side =")
rep("joyKnob.style.transform = `translate(${dx}px,${dy}px)`;", "joyKnob.style.transform = `translate(${dx * 60 / R}px,${dy * 60 / R}px)`;")
import re
m=re.search(r'GAME_V = "(310\.[\d.]+)"',s); s=s.replace(m.group(0),'GAME_V = "310.263"',1)
open(p,'w').write(s); print("ok")
