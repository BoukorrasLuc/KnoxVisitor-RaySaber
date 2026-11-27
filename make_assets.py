"""Génère les images et les sons du mod Plasma Saber (Python standard, sans dépendance).

Usage (après make_model.py, dont il utilise les modèles 3D) :
    python3 -I make_assets.py <dossier Contents/mods/PlasmaSaber> <dossier racine Workshop/PlasmaSaber>

Produit :
- icônes (media/textures/Item_PSB_*.png) : le sabre est rendu depuis son modèle 3D, avec une lueur ;
- texture 3D de la cellule (media/textures/PlasmaSaber/SaberCell.png), dessinée sur la disposition
  de la texture de la pile du jeu (textures/WorldItems/Battery.png), dont elle réutilise le maillage ;
- icon.png (64x64), poster.png (512x512), preview.png (256x256) ;
- les sons .wav (media/sound/PSB_*.wav), tous synthétisés ici (aucun son de film)."""
import math, os, random, struct, sys, wave, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # python3 -I n'ajoute pas le dossier du script
from preview_model import parse_x, read_png, render, rot, mul, apply  # noqa: E402

MOD, ROOT = sys.argv[1], sys.argv[2]
V42 = os.path.join(MOD, "42")
MEDIA = os.path.join(V42, "media")
TEX = os.path.join(MEDIA, "textures")
SND = os.path.join(MEDIA, "sound")
MODELS = os.path.join(MEDIA, "models_X", "PlasmaSaber")


def write_png(path, img):
    """img : lignes de pixels RGBA."""
    h, w = len(img), len(img[0])
    raw = b"".join(b"\x00" + bytes(c for p in row for c in p) for row in img)
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    data = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(data)


# ---------------------------------------------------------------- couleurs et dessin
OUT = (40, 44, 58, 255)        # contour des icônes (gris-bleu foncé, comme les icônes B42)
GLOW = (90, 170, 255)          # lueur de la lame
CLEAR = (0, 0, 0, 0)


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c[:3]) + (255,)


def rect(img, x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(len(img), y1)):
        for x in range(max(0, x0), min(len(img[0]), x1)):
            img[y][x] = c


def ellipse(img, cx, cy, rx, ry, c):
    for y in range(len(img)):
        for x in range(len(img[0])):
            if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1:
                img[y][x] = c


def outline(img, color=OUT):
    h, w = len(img), len(img[0])
    out = [row[:] for row in img]
    for y in range(h):
        for x in range(w):
            if img[y][x][3] == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < w and 0 <= yy < h and img[yy][xx][3] == 255:
                        out[y][x] = color
                        break
    return out


# ---------------------------------------------------------------- rendu du sabre
SENTINEL = (255, 0, 254)


def saber_view(angle=-45.0, pitch=24.0):
    """Vue de côté inclinée : lame vers le haut à droite, un peu de dessus."""
    side = ((0, 1, 0), (0, 0, 1), (1, 0, 0))   # écran x = avant (Y), écran y = bas (Z)
    return mul(rot("z", angle), mul(side, rot("y", pitch)))


def load(name, fat=1.0):
    """Charge un modèle ; fat > 1 grossit le sabre en largeur (lisible sur une petite icône)."""
    verts, faces, normals, nfaces, uv = parse_x(os.path.join(MODELS, name + ".x"))
    if fat != 1.0:
        verts = [(x * fat, y, 0.003 + (z - 0.003) * fat) for x, y, z in verts]
    return (verts, faces, normals, nfaces, uv)


def render_pair(size, view, fat, fill):
    """Rend la poignée seule et le sabre allumé avec le même cadrage. Renvoie (allumé, masque lame)."""
    tex = read_png(os.path.join(TEX, "PlasmaSaber", "Saber.png"))
    lit, hilt = load("SaberLit", fat), load("Saber", fat)
    pts = [apply(view, p) for p in lit[0]]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    span = max(max(xs) - min(xs), max(ys) - min(ys))
    ext = ((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2, size * fill / span)
    a = render(lit, tex, view, size, ext, bg=SENTINEL)
    b = render(hilt, tex, view, size, ext, bg=SENTINEL)
    img = [[CLEAR if c == SENTINEL else c + (255,) for c in row] for row in a]
    blade = [[1.0 if (a[y][x] != SENTINEL and b[y][x] == SENTINEL) else 0.0 for x in range(size)] for y in range(size)]
    return img, blade


def downscale(img, k):
    """Réduction par k avec moyenne pondérée par l'opacité."""
    n = len(img) // k
    out = []
    for y in range(n):
        row = []
        for x in range(n):
            acc = [0, 0, 0]; a = 0
            for j in range(k):
                for i in range(k):
                    p = img[y * k + j][x * k + i]
                    if p[3]:
                        a += p[3]
                        for c in range(3):
                            acc[c] += p[c] * p[3]
            if a == 0:
                row.append(CLEAR)
            else:
                alpha = a // (k * k)
                row.append(tuple(acc[c] // a for c in range(3)) + ((255 if alpha > 100 else 0),))
        out.append(row)
    return out


def downscale_mask(m, k):
    n = len(m) // k
    return [[sum(m[y * k + j][x * k + i] for j in range(k) for i in range(k)) / (k * k) for x in range(n)] for y in range(n)]


def add_glow(img, blade, radius, strength):
    """Lueur bleue autour de la lame : sur les pixels vides proches, et un peu sur la lame."""
    h, w = len(img), len(img[0])
    src = [(x, y) for y in range(h) for x in range(w) if blade[y][x] > 0.3]
    near = [[0.0] * w for _ in range(h)]
    r = int(math.ceil(radius))
    for x0, y0 in src:
        for y in range(max(0, y0 - r), min(h, y0 + r + 1)):
            for x in range(max(0, x0 - r), min(w, x0 + r + 1)):
                d = math.hypot(x - x0, y - y0)
                if d <= radius:
                    near[y][x] = max(near[y][x], (1 - d / (radius + 0.5)) ** 1.6)
    out = [row[:] for row in img]
    for y in range(h):
        for x in range(w):
            g = near[y][x] * strength
            if g <= 0:
                continue
            p = img[y][x]
            if p[3] == 0:
                out[y][x] = GLOW + (int(min(255, 255 * g)),)
    return out


def saber_icon(size):
    k = 4
    img, blade = render_pair(size * k, saber_view(), fat=1.9, fill=0.86)
    small = downscale(img, k)
    mask = downscale_mask(blade, k)
    # contour sombre autour de la poignée seulement, lueur autour de la lame
    hilt_only = [[p if mask[y][x] < 0.3 else CLEAR for x, p in enumerate(row)] for y, row in enumerate(small)]
    lined = outline(hilt_only)
    for y in range(size):
        for x in range(size):
            if small[y][x][3]:
                lined[y][x] = small[y][x]
    return add_glow(lined, mask, radius=max(1.6, size / 22), strength=0.75)


# ---------------------------------------------------------------- la cellule
def cell_icon():
    """32x32 dessinée à la main : un cylindre métallique avec une fenêtre bleue lumineuse."""
    img = [[CLEAR] * 32 for _ in range(32)]
    for y in range(6, 27):
        for x in range(10, 22):
            t = abs(x - 14.5) / 7.5
            img[y][x] = shade((96, 104, 124), 1.25 - 0.55 * t)
    for y0, y1 in ((4, 7), (25, 28)):
        for y in range(y0, y1):
            for x in range(11, 21):
                t = abs(x - 14.5) / 6.5
                img[y][x] = shade((200, 206, 220), 1.15 - 0.4 * t)
    rect(img, 14, 2, 18, 4, shade((200, 206, 220), 1.0))          # borne
    for y in range(10, 23):                                       # fenêtre lumineuse
        for x in range(12, 20):
            t = abs(x - 15.5) / 4
            img[y][x] = shade((120, 200, 255), 1.15 - 0.35 * t)
    for y in (13, 16, 19):                                        # graduations
        rect(img, 12, y, 20, y + 1, shade((40, 110, 230), 1.0))
    rect(img, 13, 10, 14, 23, (235, 248, 255, 255))               # reflet
    return outline(img)


def cell_texture():
    """64x128, disposition de textures/WorldItems/Battery.png : corps en haut (y 0-59),
    les deux bouts en bas (ellipses centrées en (11, 93) et (47, 93))."""
    img = [[(0, 0, 0, 255)] * 64 for _ in range(128)]
    for y in range(60):
        for x in range(64):
            t = abs(x - 22) / 42
            img[y][x] = shade((96, 104, 124), 1.15 - 0.45 * t)
    for y in range(14, 46):                                       # fenêtre lumineuse
        for x in range(64):
            t = abs(x - 22) / 42
            img[y][x] = shade((120, 200, 255), 1.1 - 0.3 * t)
    for y in (22, 30, 38):
        rect(img, 0, y, 64, y + 1, (40, 110, 230, 255))
    rect(img, 0, 0, 64, 4, (200, 206, 220, 255)); rect(img, 0, 56, 64, 60, (200, 206, 220, 255))
    rect(img, 8, 14, 12, 46, (235, 248, 255, 255))               # reflet
    rect(img, 0, 60, 64, 128, (200, 205, 215, 255))               # bouts : métal clair
    ellipse(img, 11, 93, 10, 23, (96, 104, 124, 255))
    ellipse(img, 11, 93, 6.5, 15, (170, 176, 190, 255))
    ellipse(img, 47, 93, 17, 33, (96, 104, 124, 255))
    ellipse(img, 47, 93, 12, 23, (220, 226, 236, 255))
    ellipse(img, 47, 93, 6, 12, (120, 200, 255, 255))
    return img


# ---------------------------------------------------------------- affiche et aperçu
def poster():
    N = 512
    rnd = random.Random(7)
    img = []
    for y in range(N):
        t = y / (N - 1)
        img.append([(int(6 + 14 * t), int(8 + 10 * t), int(22 + 26 * t), 255)] * N)
    for _ in range(300):
        x, y = rnd.randrange(N), rnd.randrange(N)
        b = rnd.randint(120, 255)
        img[y][x] = (b, b, min(255, b + 20), 255)
    k = 2
    sab, blade = render_pair(N * k, saber_view(angle=-40.0), fat=1.25, fill=0.9)
    sab = downscale(sab, k)
    mask = downscale_mask(blade, k)
    # grande lueur bleue autour de la lame (distance au pixel de lame le plus proche, en grille)
    pts = [(x, y) for y in range(0, N, 3) for x in range(0, N, 3) if mask[y][x] > 0.3]
    R = 46
    glow = [[0.0] * N for _ in range(N)]
    for x0, y0 in pts:
        for y in range(max(0, y0 - R), min(N, y0 + R + 1), 1):
            dy = y - y0
            for x in range(max(0, x0 - R), min(N, x0 + R + 1)):
                d = math.hypot(x - x0, dy)
                if d < R:
                    v = (1 - d / R) ** 2.2
                    if v > glow[y][x]:
                        glow[y][x] = v
    for y in range(N):
        for x in range(N):
            a = glow[y][x] * 0.85
            if a > 0:
                p = img[y][x]
                img[y][x] = tuple(int(p[i] * (1 - a) + (70, 150, 255)[i] * a) for i in range(3)) + (255,)
    for y in range(N):
        for x in range(N):
            c = sab[y][x]
            if c[3]:
                if mask[y][x] > 0.3:   # cœur de la lame presque blanc
                    c = tuple(min(255, int(v * 0.45 + 255 * 0.55)) for v in c[:3]) + (255,)
                img[y][x] = c
    return img


def downscale2(img):
    n = len(img) // 2
    return [[tuple(sum(img[2 * y + j][2 * x + i][k] for i in (0, 1) for j in (0, 1)) // 4 for k in range(4))
             for x in range(n)] for y in range(n)]


# ---------------------------------------------------------------- sons
SR = 44100


def save_wav(name, samples, gain=0.85):
    peak = max(1e-9, max(abs(v) for v in samples))
    with wave.open(os.path.join(SND, name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(v / peak * gain * 32767)) for v in samples))


HUM_F0 = 90.0


def _hum_harmonics():
    """Le timbre de la lame (v0.1.3) : une seule note (90 Hz) et ses harmoniques, sans deuxième note
    proche (avant : 90 + 91 Hz, qui faisaient « wa-wa » deux fois par seconde) ni onde carrée.
    - fondamentale à 90 Hz : la profondeur, au casque ou sur de bonnes enceintes ;
    - l'essentiel entre 150 et 600 Hz (bosse vers 300 Hz) : les petits haut-parleurs d'ordinateur
      rendent mal les sons sous ~150 Hz, ce sont ces harmoniques qui font entendre le bourdonnement ;
    - une traîne douce vers les aigus et un léger grésillement électrique vers 1800 Hz ;
    - phases tirées au hasard (graine fixe) : son plus rond qu'avec des phases alignées."""
    rnd = random.Random(7)
    out = []
    for k in range(1, 41):
        f = k * HUM_F0
        a = 0.9 * math.exp(-((f - 300) / 260) ** 2) + 0.04 * math.exp(-((f - 1800) / 600) ** 2)
        a += 0.55 if k == 1 else 0.25 / k / math.sqrt(1 + (f / 1000) ** 4)
        out.append((k, a, rnd.uniform(0, 2 * math.pi)))
    total = sum(a for _, a, _ in out)
    return [(k, a / total, p) for k, a, p in out]


HUM_HARMONICS = _hum_harmonics()


def hum_sample(ph):
    """Un échantillon du timbre de la lame ; ph = phase de la note (2π par période)."""
    return sum(a * math.sin(k * ph + p) for k, a, p in HUM_HARMONICS)


def noise(n, seed, smooth=0.85):
    """Souffle : bruit blanc adouci (filtre passe-bas simple)."""
    rnd = random.Random(seed)
    out, v = [], 0.0
    for _ in range(n):
        v = smooth * v + (1 - smooth) * rnd.uniform(-1, 1)
        out.append(v)
    peak = max(1e-9, max(abs(x) for x in out))
    return [x / peak for x in out]


def crackle(dur, density, seed, decay=3.0):
    rnd = random.Random(seed)
    out = [0.0] * int(SR * dur)
    i = 0
    while i < len(out):
        i += int(rnd.expovariate(density) * SR) + 1
        amp = rnd.uniform(0.3, 1.0)
        for j in range(rnd.randint(40, 160)):
            if i + j < len(out):
                out[i + j] += amp * rnd.uniform(-1, 1) * math.exp(-j / 40)
    return [v * math.exp(-decay * k / SR) for k, v in enumerate(out)]


def mix(*parts):
    n = max(len(p) for p, _ in parts)
    return [sum(k * (p[i] if i < len(p) else 0.0) for p, k in parts) for i in range(n)]


def hum_loop(dur=2.0, f=HUM_F0):
    """Bourdonnement qui boucle sans à-coup : toutes ses fréquences (90 Hz et multiples, respiration
    à 0,5 Hz) font un nombre entier de périodes en 2 s. Respiration très légère (± 3 %, moins de 1 dB)."""
    n = int(SR * dur)
    return [hum_sample(2 * math.pi * f * i / SR) * (1 + 0.03 * math.sin(2 * math.pi * 0.5 * i / SR))
            for i in range(n)]


def ignite():
    dur = 0.9
    n = int(SR * dur)
    out, ph = [], 0.0
    hiss = noise(n, 3, smooth=0.6)
    for i in range(n):
        t = i / SR
        f = HUM_F0 * (0.45 + 0.55 * min(1.0, t / 0.22) ** 0.7) * (1 + 0.25 * math.exp(-t * 9))
        ph += 2 * math.pi * f / SR
        amp = min(1.0, t / 0.03) * (1 - 0.35 * min(1.0, max(0.0, (t - 0.5) / 0.4)))
        snap = hiss[i] * math.exp(-t * 14) * 0.9
        sweep = math.sin(2 * math.pi * (1800 * t - 1500 * t * t)) * math.exp(-t * 10) * 0.25
        out.append(hum_sample(ph) * amp + snap + sweep)
    return mix((out, 1.0), (crackle(0.25, 200, 5, decay=12), 0.5))


def retract():
    dur = 0.7
    n = int(SR * dur)
    out, ph = [], 0.0
    for i in range(n):
        t = i / SR
        f = HUM_F0 * (1 - 0.6 * (t / dur) ** 0.8) * (1 + 0.15 * math.exp(-t * 12))
        ph += 2 * math.pi * f / SR
        amp = min(1.0, t / 0.01) * (1 - t / dur) ** 1.3
        suck = math.sin(2 * math.pi * (300 * t + 900 * t * t)) * 0.15 * (1 - t / dur)
        out.append(hum_sample(ph) * amp + suck)
    return out


def swing(peak_t, width, rise, seed):
    """Effet de passage : la hauteur monte puis redescend pendant que le volume gonfle."""
    dur = 0.55
    n = int(SR * dur)
    air = noise(n, seed, smooth=0.75)
    out, ph = [], 0.0
    for i in range(n):
        t = i / SR
        bell = math.exp(-((t - peak_t) / width) ** 2)
        f = HUM_F0 * (1 + rise * bell)
        ph += 2 * math.pi * f / SR
        env = 0.25 + 0.75 * bell
        out.append((hum_sample(ph) * env + air[i] * 0.35 * bell) * min(1.0, (dur - t) / 0.05))
    return out


def hit(seed, length=0.45, thump=60.0):
    n = int(SR * length)
    out, ph = [], 0.0
    for i in range(n):
        t = i / SR
        ph += 2 * math.pi * (110 + 60 * math.exp(-t * 20)) / SR
        buzz = math.tanh(6 * math.sin(ph)) * math.exp(-t * 9) * 0.6
        low = math.sin(2 * math.pi * thump * t) * math.exp(-t * 16) * 0.7
        out.append(buzz + low)
    return mix((out, 1.0), (crackle(length, 160, seed, decay=7), 0.9))


def fizzle():
    dur = 0.4
    n = int(SR * dur)
    rnd = random.Random(9)
    gates = [1.0 if rnd.random() < 0.5 else 0.15 for _ in range(12)]
    out, ph = [], 0.0
    for i in range(n):
        t = i / SR
        ph += 2 * math.pi * 70 / SR
        g = gates[min(11, int(t / dur * 12))]
        out.append(math.tanh(3 * math.sin(ph)) * 0.35 * g * math.exp(-t * 4))
    return mix((out, 1.0), (crackle(dur, 70, 4, decay=5), 0.8))


def tone(f, dur, decay=8.0):
    return [math.sin(2 * math.pi * f * i / SR) * min(1.0, i / SR / 0.002) * min(1.0, (dur - i / SR) / 0.01) * math.exp(-decay * i / SR)
            for i in range(int(SR * dur))]


def click(dur=0.012, seed=1, ring=2200.0):
    rnd = random.Random(seed)
    return [(rnd.uniform(-1, 1) * 0.7 + 0.5 * math.sin(2 * math.pi * ring * i / SR)) * math.exp(-i / SR * 380)
            for i in range(int(SR * dur))]


def concat(*parts, gap=0.0):
    out = []
    for p in parts:
        out += p + [0.0] * int(SR * gap)
    return out


def sounds():
    os.makedirs(SND, exist_ok=True)
    save_wav("PSB_Ignite.wav", ignite(), 0.85)
    save_wav("PSB_Retract.wav", retract(), 0.8)
    save_wav("PSB_Hum.wav", hum_loop(), 0.58)   # même volume moyen que l'ancien timbre (plus de crête)
    for k, (pt, w, r) in enumerate(((0.22, 0.08, 0.55), (0.26, 0.10, 0.45), (0.20, 0.07, 0.65)), 1):
        save_wav(f"PSB_Swing{k}.wav", swing(pt, w, r, 20 + k), 0.85)
    save_wav("PSB_Hit1.wav", hit(31), 0.9)
    save_wav("PSB_Hit2.wav", hit(32, thump=52.0), 0.9)
    save_wav("PSB_HitHard.wav", hit(33, length=0.6, thump=45.0), 0.95)
    save_wav("PSB_Fizzle.wav", fizzle(), 0.75)
    save_wav("PSB_LowCell.wav", concat(tone(1320, 0.08, 10), tone(990, 0.1, 10), gap=0.06), 0.6)
    save_wav("PSB_CellIn.wav", concat(click(seed=8, ring=2400), tone(660, 0.05, 25), tone(990, 0.07, 25), gap=0.01), 0.75)
    save_wav("PSB_CellOut.wav", concat(click(seed=9, ring=2000), tone(990, 0.05, 25), tone(660, 0.07, 25), gap=0.01), 0.75)


# ---------------------------------------------------------------- tout générer
def main():
    os.makedirs(os.path.join(TEX, "PlasmaSaber"), exist_ok=True)
    write_png(os.path.join(TEX, "Item_PSB_PlasmaSaber.png"), saber_icon(32))
    write_png(os.path.join(TEX, "Item_PSB_SaberCell.png"), cell_icon())
    write_png(os.path.join(TEX, "PlasmaSaber", "SaberCell.png"), cell_texture())
    write_png(os.path.join(V42, "icon.png"), saber_icon(64))
    big = poster()
    write_png(os.path.join(V42, "poster.png"), big)
    write_png(os.path.join(ROOT, "preview.png"), downscale2(big))
    sounds()
    print("ok")


if __name__ == "__main__":
    main()
