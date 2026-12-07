# BANDE-ANNONCE HORIZONTALE V2 (ordre de Thomas du 7/12 16h14)
# 16:9, 60 i/s, ~24 s · coupes sur les mesures de la musique rock du jeu (132 BPM) · transition « hblur » de 4 images à chaque coupe
# fin : CONSTANCY sur fond noir + constancy.fr (1,8 s) · bruitages : sacs « Trailer » de Thomas (impacts, souffles), rugissement synthétisé
# Usage : python3 tools/bande_annonce_h.py <dossier sons> <sortie> <plan:dossier/prefixe:nimages:bruitage[,bruitage]>...
import sys, os, subprocess, numpy as np, scipy.io.wavfile as wv
from scipy.signal import butter, sosfilt
M, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
FPS = 60; SR = 48000; BPM = 131.98; BEAT = 60 / BPM; BAR = 4 * BEAT; M0 = 0.435  # 1er temps de la musique
XF = 4  # images de transition
PL = []
for a in sys.argv[3:]:
    p = a.split(":"); PL.append((p[0], int(p[1]), p[2].split(",") if len(p) > 2 and p[2] else [], float(p[3]) if len(p) > 3 else 1.0, int(p[4]) if len(p) > 4 else 0))
# durée de chaque plan = nombre de mesures (dernier champ), coupes exactement sur les temps
LEN = [max(1, round(b * BAR * FPS)) for _, _, _, b, _o in PL]
CUT = np.cumsum([0] + LEN)  # image de début de chaque plan dans le montage
TOT = CUT[-1]; END = round(2 * BAR * FPS / 2)  # carton de fin : 2 temps... (1,82 s)
END = round(BAR * FPS)
VERT = os.environ.get("VERT") == "1"; VX = {int(a): int(b) for a, b in (x.split("=") for x in os.environ.get("VX", "").split(",") if x)}  # VX="0=300" : décalage du cadrage vertical par plan
# ---------- image : chaque plan rendu en clip ffv1, puis xfade hblur ----------
clips = []
for i, (pre, n, fx, b, o0) in enumerate(PL):
    need = LEN[i] + (XF if i < len(PL) - 1 else 0)
    lst = os.path.join(OUT, "c%02d.txt" % i)
    with open(lst, "w") as f:  # décalage o0 sans assez d'images derrière : on étire un peu (pas d'image figée)
        for k in range(need):
            j = min(k + o0, n - 1) if o0 + need <= n else o0 + round(k * (n - 1 - o0) / max(1, need - 1)); f.write("file '%s_%03d.jpg'\nduration %f\n" % (pre, j, 1 / FPS))
        f.write("file '%s_%03d.jpg'\n" % (pre, min(need - 1 + o0, n - 1)))
    c = os.path.join(OUT, "c%02d.mkv" % i)
    ex = ""
    if any(f.startswith(("volcan", "roar")) for f in fx):  # secousse à l'explosion / au rugissement (0,8 s), puis image stable
        ex += ",crop=1840:1035:x='40+if(lt(t\\,0.8)\\,22*sin(t*95)*(0.8-t)/0.8\\,0)':y='22+if(lt(t\\,0.8)\\,16*cos(t*83)*(0.8-t)/0.8\\,0)',scale=1920:1080"
    if any(f.startswith("volcan") for f in fx):  # éclair orange de l'explosion
        ex += ",eq=brightness='0.32*exp(-pow((t-0.12)/0.10\\,2))':saturation='1+0.5*exp(-pow((t-0.12)/0.2\\,2))':eval=frame"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-vf", "fps=%d,scale=1920:1080:flags=lanczos%s%s,format=yuv420p" % (FPS, ex, (",crop=608:1080:%d:0,scale=1080:1920:flags=lanczos,setsar=1" % max(0, min(1312, 656 + VX.get(i, 0)))) if VERT else ""), "-frames:v", str(need), "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", c], check=True)
    clips.append((c, need))
# carton de fin · charte Constancy (logo « Plateformes · Logo Constancy ») : « Constancy » en EB Garamond, blanc cassé #F2F0EC sur noir,
# « constancy.fr » en EB Garamond SemiBold blanc (charte des réels du 17/11) · VERT=1 : version verticale 1080x1920 pour les Shorts
VERT = os.environ.get("VERT") == "1"; WW, HH = (1080, 1920) if VERT else (1920, 1080)
endc = os.path.join(OUT, "fin.mkv")
# mise en page au pixel (Thomas 7/12 18h32 : « aligné parfaitement à l'horizontale et à la verticale ») : on mesure l'encre réelle des deux lignes,
# chaque ligne centrée sur sa propre encre, et le bloc entier (haut du C → bas du y de constancy.fr) centré dans l'image
from PIL import Image, ImageDraw, ImageFont
FR = "/home/claude/constancy/tools/fonts/EBGaramond-400.ttf"; FS = "/home/claude/constancy/tools/fonts/EBGaramond-600.ttf"
fd = END / FPS; big = 200 if VERT else 210; small = 64 if VERT else 60; GAP = 46 if VERT else 44  # bas de « Constancy » (hors queue du y) → haut de « constancy.fr »
f1 = ImageFont.truetype(FR, big); f2 = ImageFont.truetype(FS, small)
def ink(t, f):
    im = Image.new("L", (WW * 2, HH)); d = ImageDraw.Draw(im); d.text((0, 0), t, font=f, fill=255); return im.getbbox()
b1 = ink("Constancy", f1); b1n = ink("Constanc", f1); b2 = ink("constancy.fr", f2)  # b1n : sans la queue du y pour la base
y1 = round((HH - ((b1n[3] - b1[1]) + GAP + (b2[3] - b2[1]))) / 2); y2 = y1 + (b1n[3] - b1[1]) + GAP
x1 = round((WW - (b1[2] - b1[0])) / 2) - b1[0]; x2 = round((WW - (b2[2] - b2[0])) / 2) - b2[0]
L1 = Image.new("RGBA", (WW, HH), (0, 0, 0, 0)); ImageDraw.Draw(L1).text((x1, y1 - b1[1]), "Constancy", font=f1, fill=(0xF2, 0xF0, 0xEC, 255))
L2 = Image.new("RGBA", (WW, HH), (0, 0, 0, 0)); ImageDraw.Draw(L2).text((x2, y2 - b2[1]), "constancy.fr", font=f2, fill=(255, 255, 255, 255))
p1, p2 = os.path.join(OUT, "fin1.png"), os.path.join(OUT, "fin2.png"); L1.save(p1); L2.save(p2)
fc_ = "[1:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1[a];[2:v]format=rgba,fade=t=in:st=0.25:d=0.3:alpha=1[b];[0:v][a]overlay=0:0[c];[c][b]overlay=0:0,format=yuv420p[v]"
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=%dx%d:r=%d:d=%f" % (WW, HH, FPS, fd), "-loop", "1", "-r", str(FPS), "-t", str(fd), "-i", p1, "-loop", "1", "-r", str(FPS), "-t", str(fd), "-i", p2, "-filter_complex", fc_, "-map", "[v]", "-t", str(fd), "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", endc], check=True)
# assemblage : xfade hblur centré sur chaque coupe (la coupe tombe sur le temps)
inp = []; fc = []; cur = "[0:v]"; acc = clips[0][1] / FPS
for c, n in clips: inp += ["-i", c]
for i in range(1, len(clips)):
    off = (CUT[i] - XF / 2) / FPS
    fc.append("%s[%d:v]xfade=transition=hblur:duration=%f:offset=%f[x%d]" % (cur, i, XF / FPS, off, i)); cur = "[x%d]" % i
inp += ["-i", endc]
fc.append("%s[%d:v]concat=n=2:v=1:a=0[v]" % (cur, len(clips)))
# flash orange sur l'éruption (plan marqué « volcan »)
vid = os.path.join(OUT, "img.mkv")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc), "-map", "[v]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", vid], check=True)
TV = (TOT - XF / 2 + END) / FPS
# ---------- son ----------
rng = np.random.default_rng(3)
def rd(n):
    r, x = wv.read(os.path.join(M, n + ".wav")); x = x.astype(np.float32) / 32768
    if x.ndim > 1: x = x.mean(1)
    if r != SR: x = np.interp(np.arange(int(len(x) * SR / r)) * r / SR, np.arange(len(x)), x).astype(np.float32)
    return x
def norm(x, p=1.0): return x / (np.abs(x).max() + 1e-9) * p
def lp(x, f): return sosfilt(butter(2, f, "lowpass", fs=SR, output="sos"), x)
def hp(x, f): return sosfilt(butter(2, f, "highpass", fs=SR, output="sos"), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], "bandpass", fs=SR, output="sos"), x)
def seg(x, a, d, fo=.05): y = x[int(a * SR):int((a + d) * SR)].copy(); k = int(fo * SR); y[-k:] *= np.linspace(1, 0, k); return y
def slow(x, k): return np.interp(np.arange(int(len(x) / k)) * k, np.arange(len(x)), x).astype(np.float32)
HITS, SFXP = rd("sfx_Trailer_Sound_Effects_mp3"), rd("sfx_Trailer_Hits_sound_effects_mp3")
SW = rd("sfx_Fast_Swish"); CYR = rd("sfx_Cymbal_Reverse_SFX_Producer_")
GULL = rd("gull"); ENG = rd("v8"); STORM = rd("storm"); WAV = rd("waves")
def roar(sec=1.7):
    # rugissement agressif : mouette ralentie ×0,33 (cri) + grondement en dents de scie à 70-95 Hz + saturation
    n = int(sec * SR); t = np.arange(n) / SR
    g = slow(GULL[int(2.55 * SR):int(3.3 * SR)], .30); g = np.pad(g, (0, max(0, n - len(g))))[:n]
    f = 72 + 22 * np.sin(2 * np.pi * 2.2 * t) + 40 * np.exp(-t / .25); ph = 2 * np.pi * np.cumsum(f) / SR
    saw = sum(np.sin(k * ph) / k for k in range(1, 24)); nz = rng.standard_normal(n).astype(np.float32)
    growl = bp(saw * (1 + .5 * np.sin(2 * np.pi * 27 * t)) + norm(nz) * .5, 90, 1800) + lp(saw, 140) * 1.2
    e = np.minimum(1, t / .06) * np.minimum(1, (sec - t) / .45)
    y = norm(norm(bp(g, 150, 3500)) * .8 + norm(growl) * 1.0) * e
    return np.tanh(y * 2.6) / np.tanh(2.6)
FX = {
 "moteur": lambda: norm(seg(ENG, 0.1, 2.2)) * .8,
 "boom": lambda: norm(seg(HITS, 178.94, 2.5)),        # impact grave
 "boom2": lambda: norm(seg(HITS, 183.92, 3.4)),       # impact très grave (fin)
 "hit": lambda: norm(seg(HITS, 42.40, 2.2)) * .8,
 "hit2": lambda: norm(seg(HITS, 37.42, 2.0)) * .8,
 "hit3": lambda: norm(seg(HITS, 13.44, 2.4)) * .8,
 "roar": lambda: norm(roar()),
 "tornade": lambda: norm(seg(STORM, 89.3, 2.0)) * .9,
 "vagues": lambda: norm(seg(WAV, 3, 2.0)) * .5,
 "volcan": lambda: norm(norm(seg(HITS, 183.92, 3.0)) + norm(seg(STORM, 89.5, 3.0)) * .6),
 "meteore": lambda: norm(seg(SFXP, 99.32, 2.0)) * .9,
}
N = int((TV + 2) * SR); mix = np.zeros(N, np.float32); mus = np.zeros(N, np.float32)
MUS = rd("mus_rock")
t_end = TOT / FPS - XF / 2 / FPS  # début du carton noir
m = MUS[int(M0 * SR):int((M0 + t_end) * SR)]; m = m.copy(); k = int(.03 * SR); m[-k:] *= np.linspace(1, 0, k)
mus[:len(m)] = m
for i, (pre, n, fx, b, o0) in enumerate(PL):
    a = CUT[i] / FPS
    for nm in fx:
        o = 0.0
        if "@" in nm: nm, o = nm.split("@"); o = float(o)
        x = np.asarray(FX[nm](), np.float32); s = int((a + o) * SR); x = x[:N - s]; mix[s:s + len(x)] += x * (.9 if nm != "roar" else 1.1)
    if i: w = norm(SW) * .35; s = max(0, int((a - .18) * SR)); mix[s:s + len(w)] += w[:N - s]
# montée avant la fin (cymbale inversée qui culmine sur le carton) + impact final
cr = norm(CYR); pk = np.argmax(np.abs(cr)); s = int(t_end * SR) - pk
if s > 0: mix[s:s + len(cr)] += cr[:N - s] * .45
b2 = FX["boom2"](); s = int(t_end * SR); mix[s:s + len(b2)] += b2[:N - s] * 1.0
out = mus * .62 + mix * .75
out = out[:int(TV * SR)]; fo = int(.25 * SR); out[-fo:] *= np.linspace(1, 0, fo)
out = np.tanh(out * 1.3) / np.tanh(1.3); out = out / np.abs(out).max() * .93
wv.write(os.path.join(OUT, "son.wav"), SR, (out * 32767).astype(np.int16))
fin = os.path.join(OUT, "bande_annonce_verticale.mp4" if VERT else "bande_annonce.mp4")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", vid, "-i", os.path.join(OUT, "son.wav"), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", fin], check=True)
print("plans", len(PL), "durée", round(TV, 2), "s", fin)
