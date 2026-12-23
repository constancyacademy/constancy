#!/usr/bin/env python3
# LV3 · Station de nuit « Néon FM » : boucle synthé composée et calculée ici (aucun échantillon, aucune œuvre reprise), 100 battements par minute, 16 mesures, 38,4 s.
# Droits : création originale faite pour Constancy, libre pour l'usage commercial du jeu.
# usage : python3 tools/missions/radio_nuit.py assets/radio_nuit.mp3   (numpy et ffmpeg)
import subprocess, sys
import numpy as np

SR, BPM = 44100, 100
B = 60 / BPM
N = int(round(64 * B * SR))
rng = np.random.default_rng(7)
L, R = np.zeros(2 * N + SR * 3), np.zeros(2 * N + SR * 3)


def hz(m): return 440 * 2 ** ((m - 69) / 12)


def saw(f, n, cut):  # dent de scie adoucie : somme d'harmoniques, donc sans repliement
    t, o = np.arange(n) / SR, np.zeros(n)
    for k in range(1, int(min(28, 15000 / f)) + 1):
        o += np.sin(2 * np.pi * f * k * t) / k / np.sqrt(1 + (f * k / cut) ** 4)
    return o


def env(n, a, r):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.minimum(1, np.maximum(0, (n / SR - t) / r))


def put(x, t, g, p=0.0):
    i = int(t * SR)
    L[i:i + len(x)] += x * g * np.sqrt((1 - p) / 2)
    R[i:i + len(x)] += x * g * np.sqrt((1 + p) / 2)


CH = [(45, [57, 60, 64, 71]), (41, [57, 60, 65, 67]), (48, [55, 60, 64, 71]), (43, [55, 59, 62, 69])]  # la mineur, fa, do, sol
MEL = {8: [(0, 76, 1.5), (1.5, 74, .5), (2, 72, 2)], 9: [(0, 69, 3)], 10: [(0, 71, 1.5), (1.5, 72, .5), (2, 74, 2)], 11: [(0, 67, 3)],
       12: [(0, 76, 1), (1, 79, 1), (2, 76, 2)], 13: [(0, 72, 1.5), (1.5, 74, 2)], 14: [(0, 76, 2), (2, 74, 2)], 15: [(0, 71, 3.5)]}
n8 = int(B / 2 * SR * .92)
for tour in range(2):
    for bar in range(16):
        t0, (bass, notes) = (tour * 64 + bar * 4) * B, CH[bar % 4]
        n = int(4 * B * SR)
        for i, m in enumerate(notes):
            for d, p in ((.997, -.6), (1.003, .6)):
                put(saw(hz(m) * d, n, 900) * env(n, .35, .5), t0, .045, p)
        for k in range(8):
            put(saw(hz(bass - 12 + (12 if k % 4 == 3 else 0)), n8, 420) * env(n8, .006, .09), t0 + k * B / 2, .22)
        if bar >= 4:
            for k in range(16):
                m, q = notes[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]] + 12, int(B / 4 * SR * .9)
                x = saw(hz(m), q, 2600) * np.exp(-np.arange(q) / SR * 14)
                put(x, t0 + k * B / 4, .05, .5 if k % 2 else -.5)
                put(x, t0 + (k + 3) * B / 4, .018, -.5 if k % 2 else .5)
        for b, m, d in MEL.get(bar, []):
            q = int(d * B * SR)
            vib = np.sin(2 * np.pi * np.cumsum(hz(m) * (1 + .004 * np.sin(2 * np.pi * 5.2 * np.arange(q) / SR))) / SR)
            put((vib + .35 * np.sign(vib) * np.abs(vib) ** .5) * env(q, .03, .2), t0 + b * B, .075, .1)
        for k in range(4):
            q = int(.32 * SR); t = np.arange(q) / SR
            if bar >= 2 or tour:
                put(np.sin(2 * np.pi * (46 * t + 9 * (1 - np.exp(-t * 26)))) * np.exp(-t * 9), t0 + k * B, .42)
            if k % 2 and (bar >= 4):
                q = int(.26 * SR); t = np.arange(q) / SR
                put(rng.standard_normal(q) * np.minimum(1, (.26 - t) / .03) * (.35 + .65 * np.exp(-t * 18)) + .8 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 22), t0 + k * B, .1)
            for h in (0, .5):
                q = int(.05 * SR); w = np.diff(rng.standard_normal(q + 1))
                put(w * np.exp(-np.arange(q) / SR * 90), t0 + (k + h) * B, .022 if h else .012, .25)
# le 2e tour contient déjà la queue du 1er : la boucle se referme sans coupure
S = np.stack([L[N:2 * N], R[N:2 * N]], 1)
S = np.tanh(S / np.abs(S).max() * 1.5)
S *= 10 ** (float(sys.argv[2]) / 20 if len(sys.argv) > 2 else -14 / 20) / np.sqrt((S ** 2).mean())
S = np.clip(S, -.98, .98)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-codec:a", "libmp3lame", "-b:a", "72k", sys.argv[1]], input=S.astype("<f4").tobytes(), check=True)
