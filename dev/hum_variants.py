"""Prototypes du bourdonnement (v0.1.3) : génère, mesure (pulsation, raccord de boucle, bandes) et écrit
des fichiers d'écoute. Le timbre A est celui retenu dans make_assets.py.
Usage : python3 -I -B dev/hum_variants.py essais_sons mod/Contents/mods/PlasmaSaber/42/media/sound/PSB_Hum.wav"""
import math, random, struct, sys, wave
SR = 44100

def harmonics(f0, kmax, amp, seed=7):
    rnd = random.Random(seed)
    return [(k, amp(k, k * f0), rnd.uniform(0, 2 * math.pi)) for k in range(1, kmax + 1) if k * f0 < 8000]

def lowpass(f, fc): return 1 / math.sqrt(1 + (f / fc) ** 4)

VARIANTS = {
    # fondamentale présente (profondeur au casque), mais l'essentiel entre 150 et 600 Hz (haut-parleurs d'ordinateur)
    "A_classique": dict(f0=90.0, kmax=40, am=0.03, hiss=0.0,
        amp=lambda k, f: (0.55 if k == 1 else 0.0) + 0.9 * math.exp(-((f - 300) / 260) ** 2)
                         + (0.25 * lowpass(f, 1000) / k if k > 1 else 0.0) + 0.04 * math.exp(-((f - 1800) / 600) ** 2)),
    "B_grave_doux": dict(f0=80.0, kmax=12, am=0.03, hiss=0.0,
        amp=lambda k, f: (0.6 if k == 1 else 0.0) + 0.8 * math.exp(-((f - 240) / 160) ** 2)),
    "C_electrique": dict(f0=100.0, kmax=45, am=0.04, hiss=0.035,
        amp=lambda k, f: (0.45 if k == 1 else 0.0) + 0.85 * math.exp(-((f - 350) / 300) ** 2)
                         + (0.3 * lowpass(f, 1400) / k if k > 1 else 0.0) + 0.08 * math.exp(-((f - 2200) / 800) ** 2)),
}

def seamless_noise(n, seed, smooth=0.6, fade=2205):
    rnd = random.Random(seed); x, v = [], 0.0
    for _ in range(n + fade):
        v = smooth * v + (1 - smooth) * rnd.uniform(-1, 1); x.append(v)
    y = x[:n]
    for i in range(fade):
        w = i / fade
        y[i] = x[i] * w + x[i + n] * (1 - w)
    p = max(abs(t) for t in y); return [t / p for t in y]

def loop(v, dur=2.0):
    n = int(SR * dur); H = harmonics(v["f0"], v["kmax"], v["amp"])
    tot = sum(a for _, a, _ in H)
    hiss = seamless_noise(n, 11) if v["hiss"] else None
    out = []
    w0 = 2 * math.pi * v["f0"] / SR
    for i in range(n):
        s = sum(a * math.sin(k * w0 * i + p) for k, a, p in H) / tot
        s *= 1 + v["am"] * math.sin(2 * math.pi * 0.5 * i / SR)
        if hiss: s += v["hiss"] * hiss[i]
        out.append(s)
    return out

def read_wav(path):
    w = wave.open(path); n = w.getnframes(); d = w.readframes(n)
    return [struct.unpack_from("<h", d, 2 * i)[0] / 32768 for i in range(n)]

def analyse(name, y):
    win = int(SR * 0.05)
    rms = [math.sqrt(sum(t * t for t in y[i:i + win]) / win) for i in range(0, len(y) - win, win)]
    swing = 20 * math.log10(max(rms) / min(rms))
    d = [abs(y[i + 1] - y[i]) for i in range(len(y) - 1)]
    seam = abs(y[0] - y[-1]) / (sum(d) / len(d))
    def band(lo, hi):
        e = 0.0
        for f in range(int(lo), int(hi), 10):
            c = s = 0.0; w = 2 * math.pi * f / SR
            for i in range(0, 22050):
                c += y[i] * math.cos(w * i); s += y[i] * math.sin(w * i)
            e += c * c + s * s
        return e
    bands = [band(40, 150), band(150, 600), band(600, 2000), band(2000, 5000)]
    tot = sum(bands)
    print(f"{name:14s} pulsation {swing:4.1f} dB  raccord {seam:4.2f}x  bandes <150:{bands[0]/tot:4.0%} 150-600:{bands[1]/tot:4.0%} 600-2k:{bands[2]/tot:4.0%} >2k:{bands[3]/tot:4.0%}")

def write(path, y, gain=0.7, repeats=3):
    z = y * repeats; n = len(z); fi, fo = int(SR * 0.3), int(SR * 0.5)
    z = [t * min(1, i / fi) * min(1, (n - i) / fo) for i, t in enumerate(z)]
    p = max(abs(t) for t in z)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(t / p * gain * 32767)) for t in z))

if __name__ == "__main__":
    out = sys.argv[1]; old = read_wav(sys.argv[2])
    analyse("ancien", old); write(f"{out}/0_ancien.wav", old)
    for name, v in VARIANTS.items():
        y = loop(v); analyse(name, y); write(f"{out}/{name}.wav", y)
