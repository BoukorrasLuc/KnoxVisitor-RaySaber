"""Génère les images et les sons du mod Ray Saber (Python standard, sans dépendance).

Usage (après make_model.py, dont il utilise les modèles 3D et l'icône du sabre) :
    python3 -I make_assets.py <dossier Contents/mods/PlasmaSaber> <dossier racine Workshop/PlasmaSaber>

Produit :
- l'icône de la cellule (media/textures/Item_PSB_SaberCell.png). Celle du sabre vient de make_model.py
  (icone.py, pixel art tiré du modèle) : ce script ne la touche pas ;
- texture 3D de la cellule (media/textures/PlasmaSaber/SaberCell.png), dessinée sur la disposition
  de la texture de la pile du jeu (textures/WorldItems/Battery.png), dont elle réutilise le maillage ;
- icon.png (64x64 : l'icône du sabre agrandie deux fois sans flou), poster.png (512x512)
  (mod/preview.png, image Workshop : bannieres du skill, voir docs/developper.md) ;
- les sons .wav (media/sound/PSB_*.wav), tous synthétisés ici (aucun son de film)."""
import math, os, random, struct, sys, wave, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # python3 -I n'ajoute pas le dossier du script
from preview_model import parse_x, read_png, render, rot, mul, apply  # noqa: E402
from rendu3d import read_png as read_rgba  # noqa: E402
from texkit import fbm3, hsh  # noqa: E402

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
HALO = (198, 184, 150)         # halo de la lame A, blanc chaud pâle (make_model.py, STYLES["A"])
CORE = (224, 216, 194)         # cœur de la lame allumée sur l'affiche : blanc chaud, jamais blanc pur
CLEAR = (0, 0, 0, 0)


def grain(x, y, seed, k=2.5):
    """Grain peint : ±k niveaux par pixel."""
    return (hsh(x, y, seed) - 0.5) * 2 * k


def rgba(c):
    return tuple(max(0, min(255, int(round(v)))) for v in c[:3]) + (255,)


def upscale(img, k):
    """Agrandit sans flou (chaque pixel devient un carré de k x k)."""
    return [[p for p in row for _ in range(k)] for row in img for _ in range(k)]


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


def saber_icon_pixels():
    """L'icône du sabre (32 x 32, pixel art), écrite par make_model.py."""
    return read_rgba(os.path.join(TEX, "Item_PSB_PlasmaSaber.png"))


# ---------------------------------------------------------------- la cellule
# Style A « verre ambré » (choisi par le joueur le 02/12/2026 parmi trois versions) : corps d'acier usé,
# bagues de caoutchouc noir, borne de laiton, fenêtre de verre ambré qui luit à peine en blanc chaud,
# comme la lame. Mêmes couleurs que la peinture A du sabre (make_model.py).
CELL_CORPS, CELL_ARETE = (110, 111, 110), (150, 150, 147)
CELL_GRIP, CELL_LAITON, CELL_CRASSE = (46, 45, 43), (116, 98, 64), (44, 39, 34)
CELL_REFLET = (212, 206, 188)


def px(c, k=1.0, g=0.0):
    return tuple(max(0, min(255, int(round(v * k + g)))) for v in c[:3]) + (255,)


def wear(img, x0, y0, x1, y1, seed, amount=0.10):
    """Crasse dans le bas et quelques éclats : jamais propre."""
    for y in range(y0, y1):
        for x in range(x0, x1):
            p = img[y][x]
            if p[3] == 0:
                continue
            t = (y - y0) / max(1, (y1 - y0))
            h = hsh(x, y, seed)
            if h < amount * (0.4 + t):
                img[y][x] = px(tuple(p[i] * 0.55 + CELL_CRASSE[i] * 0.45 for i in range(3)))
            elif h > 0.985:
                img[y][x] = px(CELL_ARETE, 1.05)


def cell_icon():
    """32x32 dessinée à la main : un cylindre d'acier usé avec une fenêtre ambrée et trois graduations."""
    img = [[CLEAR] * 32 for _ in range(32)]
    for y in range(6, 27):                                        # corps
        for x in range(10, 22):
            t = abs(x - 14.5) / 7.5
            img[y][x] = px(CELL_CORPS, 1.18 - 0.5 * t, grain(x, y, 11, 3.0))
    for y0, y1 in ((4, 7), (25, 28)):                             # bagues
        for y in range(y0, y1):
            for x in range(11, 21):
                t = abs(x - 14.5) / 6.5
                img[y][x] = px(CELL_GRIP, 1.2 - 0.4 * t, grain(x, y, 12, 2))
    for y in range(2, 4):                                         # borne
        for x in range(14, 18):
            img[y][x] = px(CELL_LAITON, 1.0 - 0.1 * (x - 14), grain(x, y, 13, 2))
    for y in range(10, 23):                                       # fenêtre de verre ambré
        for x in range(12, 20):
            t = abs(x - 15.5) / 4
            v = 1.0 - 0.28 * t - 0.12 * ((y - 10) / 12)
            img[y][x] = px(HALO, v * 0.92, grain(x, y, 12, 4))
    for y in (13, 16, 19):                                        # graduations gravées, sombres
        for x in range(12, 20):
            img[y][x] = px(CELL_CRASSE, 1.1)
    for y in range(11, 22):                                       # reflet terne
        img[y][13] = px(CELL_REFLET, 0.95)
    wear(img, 10, 6, 22, 27, 13)
    return outline(img)


def cell_texture():
    """64x128, disposition de textures/WorldItems/Battery.png : corps en haut (y 0-59),
    les deux bouts en bas (ellipses centrées en (11, 93) et (47, 93))."""
    img = [[(0, 0, 0, 255)] * 64 for _ in range(128)]
    for y in range(60):                                           # corps
        for x in range(64):
            t = abs(x - 22) / 42
            img[y][x] = px(CELL_CORPS, 1.1 - 0.42 * t, grain(x, y, 41, 4))
    for y in list(range(0, 5)) + list(range(55, 60)):             # bagues
        for x in range(64):
            img[y][x] = px(CELL_GRIP, 1.05 - 0.3 * abs(x - 22) / 42, grain(x, y, 42, 3))
    for y in range(60, 128):                                      # fond des bouts
        for x in range(64):
            img[y][x] = px(CELL_GRIP, 0.95, grain(x, y, 43, 3))
    for y in range(14, 46):                                       # fenêtre de verre ambré
        for x in range(64):
            t = abs(x - 22) / 42
            img[y][x] = px(HALO, 0.95 - 0.3 * t, grain(x, y, 42, 5))
    for y in (22, 30, 38):                                        # graduations
        for x in range(64):
            img[y][x] = px(CELL_CRASSE, 1.1)
    wear(img, 0, 0, 64, 60, 43)
    ends = ((11, 10, 23, px(CELL_ARETE, 0.8)), (11, 6.5, 15, px(CELL_ARETE, 1.05)),
            (47, 17, 33, px(CELL_ARETE, 0.8)), (47, 12, 23, px(CELL_ARETE, 1.1)), (47, 6, 12, px(CELL_LAITON)))
    for cx, rx, ry, c in ends:                                    # bouts : acier et borne de laiton
        for y in range(60, 128):
            for x in range(64):
                if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - 93) / ry) ** 2 <= 1:
                    img[y][x] = c
    return img


# ---------------------------------------------------------------- affiche et aperçu
def poster():
    """512 x 512 : nuit bleu sombre, étoiles ternes, le sabre allumé rendu depuis son modèle (texture lissée) et une
    lueur faible, blanc chaud, autour de la lame. Couleurs sourdes, sans blanc pur (esprit du jeu)."""
    N = 512
    rnd = random.Random(7)
    img = []
    for y in range(N):
        t = y / (N - 1)
        img.append([rgba((10 + 12 * t + grain(x, y, 71) + 5 * fbm3(x * 0.012, y * 0.012, 0.5, 72),
                          11 + 9 * t + grain(x, y, 71) + 5 * fbm3(x * 0.012, y * 0.012, 0.5, 72),
                          22 + 20 * t + grain(x, y, 71) * 0.9 + 5 * fbm3(x * 0.012, y * 0.012, 0.5, 72)))
                    for x in range(N)])
    for _ in range(300):
        x, y = rnd.randrange(N), rnd.randrange(N)
        b = rnd.randint(100, 180)
        img[y][x] = (b, b, min(255, b + 8), 255)
    k = 2
    sab, blade = render_pair(N * k, saber_view(angle=-40.0), fat=1.25, fill=0.9)
    sab = downscale(sab, k)
    mask = downscale_mask(blade, k)
    # lueur blanc chaud autour de la lame, faible (distance au pixel de lame le plus proche, en grille)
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
            a = glow[y][x] * 0.55
            if a > 0:
                p = img[y][x]
                img[y][x] = tuple(int(p[i] * (1 - a) + HALO[i] * a) for i in range(3)) + (255,)
    for y in range(N):
        for x in range(N):
            c = sab[y][x]
            if c[3]:
                if mask[y][x] > 0.3:   # la lame est une lumière : pas d'ombre, cœur blanc chaud (jamais blanc pur)
                    c = tuple(int(v * 0.35 + CORE[i] * 0.65) for i, v in enumerate(c[:3])) + (255,)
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
    # Item_PSB_PlasmaSaber.png : écrite par make_model.py (icone.py), pas ici.
    write_png(os.path.join(TEX, "Item_PSB_SaberCell.png"), cell_icon())
    write_png(os.path.join(TEX, "PlasmaSaber", "SaberCell.png"), cell_texture())
    write_png(os.path.join(V42, "icon.png"), upscale(saber_icon_pixels(), 2))
    big = poster()
    write_png(os.path.join(V42, "poster.png"), big)
    # mod/preview.png (image Workshop) : carré 512 x 512 au style de la série Knox (gabarit B), fait par
    # make_bannieres.swift du skill pz-mod-docs de l'auteur (CARRES=1) ; ce script ne l'écrit plus (05/12/2026).
    sounds()
    print("ok")


if __name__ == "__main__":
    main()
