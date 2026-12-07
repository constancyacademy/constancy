# V310.203 · VIDÉO AVANT DE JOUER SANS LA VIEILLE VOITURE (ordre de Thomas du 6/12 23h19 : « il faut qu'on vire la vieille voiture »)
# Ouverture : la Constancy City qui passe de nuit sous le portique « Welcome to Constancy », caméra en mouvement dès l'image 1, son de son moteur
# puis les plans d'action (tornade, météore, T-rex, volcan, grande roue, feux d'artifice), 0,8 s chacun, un bruitage par plan, un souffle à chaque coupe
# Ordinateur 16:9 (960 × 540) ET téléphone vertical (540 × 960), mêmes bruitages · aucune image d'une autre voiture
# Usage : python3 tools/video_chargement_203.py <sons wav> <sortie> <plans : dossier/prefixe:nimages:bruitage[:décalage][+bruitage:décalage]...>
import sys, os, subprocess, numpy as np, scipy.io.wavfile as wv
from scipy.signal import butter, sosfilt
W, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
SR = 48000; rng = np.random.default_rng(7)
# chaque plan : chemin/prefixe:nombre d'images (60 i/s):bruitage:décalage[+bruitage:décalage]
PL = []
for a in sys.argv[3:]:
    p = a.split(":"); fx = []
    for q in ":".join(p[2:]).split("+"):
        r = q.split(":"); fx.append((r[0], float(r[1]) if len(r) > 1 else 0.0))
    PL.append((p[0], int(p[1]), fx))
FR = float(os.environ.get("FPS", "60"))  # cadence des images filmées (60 ordinateur, 30 téléphone)
DUR = [n / FR for _, n, _ in PL]; T0 = [sum(DUR[:i]) for i in range(len(PL))]; TOT = sum(DUR)
lst = os.path.join(OUT, "img.txt")
with open(lst, "w") as f:
    for pre, n, _ in PL:
        for i in range(n): f.write("file '%s_%03d.jpg'\nduration %f\n" % (pre, i, 1 / FR))
    f.write("file '%s_%03d.jpg'\n" % (PL[-1][0], PL[-1][1] - 1))
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-vf", "fps=%d,format=yuv420p" % FR, "-c:v", "ffv1", os.path.join(OUT, "img.mkv")], check=True)
# ---------- son ----------
def load(n):
    r, x = wv.read(os.path.join(W, n + ".wav")); x = x.astype(np.float32) / 32768; return x / (np.abs(x).max() + 1e-9)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), x)
def lp(x, f): return sosfilt(butter(2, f, "lowpass", fs=SR, output="sos"), x)
def hp(x, f): return sosfilt(butter(2, f, "highpass", fs=SR, output="sos"), x)
def env(n, a, dcy): t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / dcy)
def nz(sec): return rng.standard_normal(int(sec * SR)).astype(np.float32)
def norm(x, p=1.0): return x / (np.abs(x).max() + 1e-9) * p
def boom(sec=1.6, f0=70):
    n = int(sec * SR); t = np.arange(n) / SR
    low = lp(nz(sec), 180) * env(n, .004, .45)
    sub = np.sin(2 * np.pi * (f0 * t - 25 * t * t)) * env(n, .002, .35)
    crack = hp(nz(sec), 1500) * env(n, .001, .05)
    return norm(norm(low) * .9 + sub * .8 + norm(crack) * .5)
def whoosh(sec, f0, f1, peak=.5):
    n = int(sec * SR); x = nz(sec); out = np.zeros(n, np.float32); B = 2400
    for k in range(0, n, B):
        f = f0 + (f1 - f0) * (k / n); out[k:k + B] = bp(x[max(0, k - 2000):k + B], max(40, f * .6), min(20000, f * 1.6))[-len(out[k:k + B]):]
    t = np.arange(n) / n; e = np.sin(np.pi * np.clip(t / peak, 0, 1) * .5) * np.where(t > peak, np.cos((t - peak) / (1 - peak) * np.pi / 2), 1)
    return norm(out * e)
def tornade(sec=1.2):
    n = int(sec * SR); t = np.arange(n) / SR; x = nz(sec)
    w = bp(x, 250, 900) * (1 + .5 * np.sin(2 * np.pi * 1.7 * t)) + lp(x, 120) * 2
    return norm(w * np.minimum(1, t / .12) * np.minimum(1, (sec - t) / .25))
def fissure(sec=1.2):
    n = int(sec * SR); t = np.arange(n) / SR; x = norm(lp(nz(sec), 90)) * np.minimum(1, t / .1)
    for c in (.05, .22, .41, .58):
        i = int(c * SR); m = int(.12 * SR); x[i:i + m] += norm(hp(nz(.12), 600)) * env(m, .001, .03) * .9
    return norm(x)
def verre(sec=1.0):
    n = int(sec * SR); x = np.zeros(n, np.float32); t = np.arange(n) / SR
    for _ in range(60):
        i = int(rng.uniform(0, .75) * SR); m = int(.08 * SR); f = rng.uniform(2500, 7000)
        x[i:i + m] += (np.sin(2 * np.pi * f * np.arange(m) / SR) * .4 + norm(hp(nz(.08), 3000)) * .6) * env(m, .0005, .02) * rng.uniform(.3, 1)
    return norm(x + norm(lp(nz(sec), 200)) * .25 * np.exp(-t / .4))
def feu(sec=1.2):
    n = int(sec * SR); t = np.arange(n) / SR; x = norm(bp(nz(sec), 150, 1200)) * .5
    for _ in range(90):
        i = int(rng.uniform(0, sec - .02) * SR); m = int(.006 * SR); x[i:i + m] += norm(hp(nz(.006), 2000)) * rng.uniform(.3, 1)
    return mx((norm(x * np.minimum(1, t / .08)), .9), (whoosh(sec, 300, 900, .3), .35))
def rex(sec=1.1):
    n = int(sec * SR); t = np.arange(n) / SR; f = 85 + 25 * np.sin(2 * np.pi * 3 * t) + 30 * np.exp(-t / .3)
    ph = 2 * np.pi * np.cumsum(f) / SR; saw = sum(np.sin(k * ph) / k for k in range(1, 14))
    g = bp(saw + norm(nz(sec)) * .6, 180, 1400) + lp(saw, 160) * .8
    return norm(g * (1 + .35 * np.sin(2 * np.pi * 23 * t)) * np.minimum(1, t / .08) * np.minimum(1, (sec - t) / .3))
def ovni(sec=1.2):
    n = int(sec * SR); t = np.arange(n) / SR
    hum = np.sin(2 * np.pi * 110 * t) + .5 * np.sin(2 * np.pi * 220.7 * t); sw = np.sin(2 * np.pi * np.cumsum(400 + 900 * t / sec) / SR)
    return norm((hum * (1 + .4 * np.sin(2 * np.pi * 7 * t)) * .7 + sw * .5) * np.minimum(1, t / .1) * np.minimum(1, (sec - t) / .3))
def cut(name, a, sec): x = load(name); i = int(a * SR); return x[i:i + int(sec * SR)]
def lent(x, a, sec, k):  # ralenti (plus grave) : k < 1
    i0 = a * SR; idx = i0 + np.arange(int(sec * SR)) * k; return np.interp(idx, np.arange(len(x)), x).astype(np.float32)
def mx(*p):
    n = max(len(x) for x, g in p); o = np.zeros(n, np.float32)
    for x, g in p: o[:len(x)] += x * g
    return o
thunder = cut("474605", 89.3, 1.6); thunder = norm(thunder)
SFX = {
 "ville": lambda: mx((norm(cut("363727", 5, 1.3)), .5), (whoosh(1.3, 200, 2000, .7), .7)),
 "boom": lambda: mx((boom(), 1), (thunder, .5)), "impact": lambda: mx((boom(1.4, 60), 1), (thunder, .4)), "volcan": lambda: mx((boom(1.8, 50), 1), (thunder, .7)),
 "v8": lambda: cut("127980", 0.15, 1.2), "v8long": lambda: cut("127980", 0.15, 2.6), "passage": lambda: cut("152660", 0.9, 1.3), "tornade": tornade, "fissure": fissure, "verre": verre, "feu": feu,
 "meteore": lambda: whoosh(1.0, 3000, 250, .55), "rex": rex, "ovni": ovni,
 "jetski": lambda: mx((norm(cut("570138", 0, 1.0)), .8), (norm(cut("260131", 1.1, 1.0)), .7)),
 "ptera": lambda: mx((norm(lent(load("166710"), 2.6, 1.0, .7)), .8), (whoosh(1.0, 150, 600, .4), .6)),
}
VOL = {"ville": .8, "boom": 1, "impact": 1, "volcan": 1, "v8": .9, "v8long": .9, "passage": .95, "tornade": .85, "fissure": .9, "verre": .7, "feu": 1.0, "meteore": .8, "rex": .85, "ovni": .7, "jetski": .8, "ptera": .75}
N = int(TOT * SR); mix = np.zeros(N + SR * 3, np.float32)
VOL.update({"ville": .8, "boom": .9, "volcan": 1})
for i, (pre, n, fx) in enumerate(PL):
    for k, o in fx:
        x = np.asarray(SFX[k](), np.float32); x = norm(x) * VOL[k]
        dmax = int((DUR[i] + .35 - o) * SR); x = x[:dmax]; L = len(x); fo = int(.12 * SR)
        if L > fo: x[-fo:] *= np.linspace(1, 0, fo)
        a = int((T0[i] + o) * SR); mix[a:a + L] += x
    if i: w = whoosh(.22, 400, 3000, .8) * .22; a = int(T0[i] * SR); b0 = max(0, a - len(w) + int(.03 * SR)); mix[b0:b0 + len(w)] += w[:len(mix) - b0]
mix[:SR * 3] += mix[N:N + SR * 3]; mix = mix[:N]
mix = np.tanh(mix * 1.4) / np.tanh(1.4); mix = mix / np.abs(mix).max() * .89
wv.write(os.path.join(OUT, "sfx.wav"), SR, (mix * 32767).astype(np.int16))
print("plans", len(PL), "durée", round(TOT, 2), "s")
