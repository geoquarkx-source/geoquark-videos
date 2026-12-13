"""Generador de música original por video: cada semilla da otro estilo, tonalidad, tempo y patrón."""
import numpy as np
from scipy.signal import butter, lfilter

SR = 44100
STYLES = {
    "electro":   dict(bpm=(118, 128), kick="four", hat="8th", bass="pulse", lead="saw_arp", pad=0.5, swing=0.0),
    "trap":      dict(bpm=(136, 148), kick="trap", hat="roll", bass="808", lead="bell", pad=0.6, swing=0.0),
    "cinematic": dict(bpm=(84, 96), kick="epic", hat="none", bass="sub", lead="pluck", pad=1.0, swing=0.0),
    "lofi":      dict(bpm=(78, 90), kick="boom", hat="swing", bass="round", lead="keys", pad=0.7, swing=0.18),
    "synthwave": dict(bpm=(100, 112), kick="four", hat="16th", bass="octave", lead="saw_arp", pad=0.8, swing=0.0),
    "afro":      dict(bpm=(104, 112), kick="afro", hat="shaker", bass="round", lead="pluck", pad=0.5, swing=0.08),
}
PROGS = {"minor": [[0, 3, 7], [8, 12, 15], [3, 7, 10], [10, 14, 17]], "minor2": [[0, 3, 7], [5, 8, 12], [10, 14, 17], [7, 11, 14]],
         "major": [[0, 4, 7], [7, 11, 14], [9, 12, 16], [5, 9, 12]], "dorian": [[0, 3, 7], [5, 9, 12], [0, 3, 7], [10, 14, 17]],
         "epic": [[0, 3, 7], [8, 12, 15], [5, 8, 12], [7, 11, 14]]}

def hz(m): return 440 * 2 ** ((m - 69) / 12)
def lp(x, fc):
    b, a = butter(2, min(0.99, fc / (SR / 2))); return lfilter(b, a, x)
def hp(x, fc):
    b, a = butter(2, min(0.99, fc / (SR / 2)), btype="high"); return lfilter(b, a, x)

def osc(kind, f, n, rng):
    t = np.arange(n) / SR
    if kind == "saw":
        o = sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 9)) * 0.6
    elif kind == "square":
        o = sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 10, 2)) * 0.8
    elif kind == "tri":
        o = sum(((-1) ** ((k - 1) // 2)) * np.sin(2 * np.pi * f * k * t) / k ** 2 for k in range(1, 10, 2))
    else:
        o = np.sin(2 * np.pi * f * t)
    return o

def make_music(T, seed, style=None, mood=None):
    rng = np.random.default_rng(seed)
    style = style or rng.choice(list(STYLES)); st = STYLES[style]
    bpm = rng.uniform(*st["bpm"]); beat = 60 / bpm; bar = beat * 4
    root = 45 + int(rng.integers(0, 10))  # A2..F#3
    prog = PROGS[mood] if mood in PROGS else PROGS[rng.choice(list(PROGS))]
    if rng.random() < 0.5: prog = prog[::-1] if rng.random() < 0.3 else prog
    N = int(T * SR) + SR; out = {k: np.zeros(N) for k in ("drums", "bass", "pad", "lead")}
    def add(track, s0, x, g=1.0):
        s0 = int(s0 * SR)
        if s0 >= N: return
        n = min(len(x), N - s0); out[track][s0:s0 + n] += x[:n] * g
    def kick(at, g=1.0, hard=False):
        n = int(0.35 * SR); t = np.arange(n) / SR
        x = np.sin(2 * np.pi * (45 + (140 if hard else 100) * np.exp(-t * 28)) * t) * np.exp(-t * (7 if hard else 9)); add("drums", at, x, 0.9 * g)
    def snare(at, g=1.0):
        n = int(0.25 * SR); t = np.arange(n) / SR
        x = hp(rng.standard_normal(n), 1500) * np.exp(-t * 18) * 0.5 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25) * 0.4; add("drums", at, x, 0.55 * g)
    def clap(at, g=1.0):
        n = int(0.2 * SR); t = np.arange(n) / SR; e = np.exp(-t * 30) + 0.6 * np.exp(-np.maximum(t - 0.012, 0) * 30) * (t > 0.012)
        add("drums", at, hp(rng.standard_normal(n), 1000) * e * 0.4, g)
    def hat(at, g=1.0, open_=False):
        n = int((0.18 if open_ else 0.05) * SR); t = np.arange(n) / SR
        add("drums", at, hp(rng.standard_normal(n), 7000) * np.exp(-t * (12 if open_ else 70)) * 0.22, g)
    def shaker(at, g=1.0):
        n = int(0.08 * SR); t = np.arange(n) / SR; add("drums", at, hp(rng.standard_normal(n), 5000) * np.sin(np.pi * t / t[-1]) * 0.12, g)
    nbars = int(T / bar) + 2
    intro_bars = 1
    for b in range(nbars):
        t0 = b * bar; ch = prog[b % 4]; full = b >= intro_bars
        # pad
        n = int(bar * SR) + int(0.5 * SR); tt = np.arange(n) / SR; env = np.minimum(1, tt / 0.4) * np.clip((bar + 0.5 - tt) / 0.5, 0, 1)
        p = sum(osc("saw" if style in ("synthwave", "electro") else "tri", hz(root + 12 + i), n, rng) for i in ch) / 3
        add("pad", t0, lp(p, 1800 if style != "cinematic" else 1200) * env, 0.16 * st["pad"])
        # bass
        bnote = hz(root + ch[0] - 12 if ch[0] < 12 else root + ch[0] - 24)
        if st["bass"] in ("pulse", "octave"):
            for k in range(8):
                f = bnote * (2 if (st["bass"] == "octave" and k % 2) else 1); nn = int(beat / 2 * SR * 0.9); te = np.arange(nn) / SR
                add("bass", t0 + k * beat / 2, lp(osc("saw", f, nn, rng), 600) * np.exp(-te * 6), 0.22 if full else 0.1)
        elif st["bass"] == "808":
            for k in (0, 2.5, 3):
                nn = int(beat * 1.4 * SR); te = np.arange(nn) / SR
                add("bass", t0 + k * beat, np.tanh(2 * np.sin(2 * np.pi * bnote * te)) * np.exp(-te * 2.2), 0.28 if full else 0.1)
        else:
            for k in (0, 1.5, 2, 3) if st["bass"] == "round" else (0, 2):
                nn = int(beat * 0.9 * SR); te = np.arange(nn) / SR
                add("bass", t0 + k * beat, osc("sine", bnote, nn, rng) * np.exp(-te * 3) + 0.3 * osc("sine", bnote * 2, nn, rng) * np.exp(-te * 6), 0.3 if full else 0.12)
        # lead / arp
        pat = rng.permutation([0, 1, 2, 1, 2, 0, 2, 1])
        steps = 8 if st["lead"] != "saw_arp" else 16
        for k in range(steps):
            if st["lead"] in ("pluck", "keys", "bell") and rng.random() < 0.35: continue
            note = root + 24 + ch[pat[k % 8]] + (12 if (k // 8) % 2 and st["lead"] == "saw_arp" else 0)
            dur = bar / steps; nn = int(dur * SR * 1.6); te = np.arange(nn) / SR
            sw = st["swing"] * dur if k % 2 else 0
            if st["lead"] == "saw_arp": x = lp(osc("saw", hz(note), nn, rng), 3500) * np.exp(-te * 10)
            elif st["lead"] == "bell": x = (osc("sine", hz(note), nn, rng) + 0.5 * osc("sine", hz(note) * 2.76, nn, rng) * np.exp(-te * 6)) * np.exp(-te * 4)
            elif st["lead"] == "keys": x = lp(osc("tri", hz(note), nn, rng), 2500) * np.exp(-te * 5)
            else: x = osc("tri", hz(note), nn, rng) * np.exp(-te * 9)
            add("lead", t0 + k * dur + sw, x, (0.07 if full else 0.05))
        if not full: continue
        # drums
        for k in range(4):
            bt = t0 + k * beat
            if st["kick"] in ("four",) or (st["kick"] == "epic" and k in (0, 2)) or (st["kick"] == "boom" and k in (0, 2)) or (st["kick"] == "afro" and k in (0, 2)):
                kick(bt, hard=st["kick"] == "epic")
            if st["kick"] == "trap" and k == 0: kick(bt); kick(bt + beat * 0.75, 0.7)
            if st["kick"] == "afro" and k == 3: kick(bt + beat / 2, 0.7)
            if k in (1, 3):
                (clap if style in ("trap", "electro", "synthwave") else snare)(bt, 0.9 if style != "lofi" else 0.6)
            if st["hat"] == "8th": hat(bt + beat / 2, open_=(k == 3))
            elif st["hat"] == "16th":
                for q in range(4): hat(bt + q * beat / 4, 0.6 + 0.4 * (q == 2))
            elif st["hat"] == "roll":
                reps = 6 if (k == 3 and b % 2) else 2
                for q in range(reps): hat(bt + q * beat / reps, 0.7)
            elif st["hat"] == "swing":
                hat(bt, 0.5); hat(bt + beat * 0.66, 0.4)
            elif st["hat"] == "shaker":
                for q in range(4): shaker(bt + q * beat / 4, 0.8 if q % 2 else 0.5)
        if b % 4 == 3:  # fill
            for q in range(4): snare(t0 + 3 * beat + q * beat / 4, 0.35 + 0.15 * q)
    mix = out["drums"] * 0.9 + out["bass"] + out["pad"] + out["lead"]
    mix = lp(mix, 9000); mix = np.tanh(mix * 1.3) * 0.8
    return mix[:int(T * SR)], dict(style=style, bpm=round(bpm), root=root)
