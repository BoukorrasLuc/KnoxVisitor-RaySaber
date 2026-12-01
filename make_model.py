"""Ray Saber : modèles 3D du sabre à rayons, version « esprit du jeu » (2026-12-01). Python standard.

    python3 -I -B make_model.py <dossier .../Contents/mods/PlasmaSaber/42> [--style=A|B|C] [--sans-icones]
        écrit media/models_X/PlasmaSaber/Saber.x (éteint), SaberLit.x (allumé) et media/textures/PlasmaSaber/Saber.png,
        et l'icône media/textures/Item_PSB_PlasmaSaber.png (sauf avec --sans-icones)
    python3 -I -B make_model.py --sortie=<dossier> [--style=A|B|C]      (essais : les trois fichiers à plat)

Style A par défaut : c'est celui du mod depuis la 0.2.1 (choix du joueur du 01/12/2026).

Styles (poignée / lame) : A « acier » (acier rayé, caoutchouc noir usé ; lame blanc chaud), B « laiton » (laiton
terni et vert-de-gris, cuir brun ; lame vert pâle), C « noir » (peinture noire écaillée, caoutchouc gris ; lame bleu
pâle). La lame est une lumière : cœur clair et chaud, halo pâle (saturation ≤ 50 %), jamais de blanc pur.

Même repère que l'ancien make_model.py (celui du katana du jeu, Katana.x) : +Y vers la pointe, axe de la poignée en
x = 0, z = AXIS_Z, mètres ; mêmes pièces aux mêmes endroits, donc les points d'attache de PSB_Models.txt (world,
Bip01_Prop2) restent valables. Changements : (1) uv dépliées et texture peinte (texkit.py) au lieu de la palette de
dégradés par normale ; (2) maillage allégé : 12 côtés au lieu de 16, bouchons cachés retirés ; les neuf bagues noires
de la poignée (1,6 mm de relief, moins d'un pixel à l'écran) deviennent un manchon de caoutchouc aux nervures
peintes ; le fond de l'émetteur est peint sur le disque avant.
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import texkit as K  # noqa: E402
from texkit import mix, scale, smoothstep, fbm3, hsh, lum  # noqa: E402

AXIS_Z = 0.003    # axe de la poignée du katana
EMITTER_Y = 0.150
TIP_Y = 0.640
BLADE_R = 0.0105
N = 12
TEX = 128
RIDGES = [-0.036 + k * 0.0125 for k in range(9)]    # nervures du manchon (là où étaient les bagues noires)
BLADE_PARTS = ("lame", "lame_pied")


def geometry():
    m = K.Model()
    ax = (0.0, AXIS_Z)
    # pommeau arrondi et sa bague
    prof = [(-0.066, 0.0), (-0.0655, 0.0060), (-0.064, 0.0105), (-0.061, 0.0140), (-0.057, 0.0148), (-0.050, 0.0148)]
    m.revolve(prof, "pommeau", "pommeau", axis=ax, n=N, smooth=True, keep_caps=(False, False), edges_at=[5])
    m.revolve([(-0.051, 0.0148), (-0.049, 0.0136), (-0.047, 0.0136)], "corps", "bague_pommeau", axis=ax, n=N,
              keep_caps=(False, True), cap_dens=0.5)
    # corps : seulement les deux morceaux visibles (le reste est sous le manchon)
    m.revolve([(-0.048, 0.0126), (-0.0405, 0.0126)], "corps", "corps_arriere", axis=ax, n=N, keep_caps=(False, False))
    m.revolve([(0.0680, 0.0126), (0.117, 0.0126)], "corps", "corps", axis=ax, n=N, keep_caps=(False, False))
    # manchon de caoutchouc (nervures peintes)
    m.revolve([(-0.0405, 0.0128), (-0.0395, 0.0142), (0.0675, 0.0142), (0.0685, 0.0128)], "grip", "manchon", axis=ax,
              n=N, keep_caps=(False, False))
    # bouton d'allumage
    m.slab([(0.084, AXIS_Z - 0.0115), (0.108, AXIS_Z - 0.0115), (0.106, AXIS_Z - 0.0172), (0.086, AXIS_Z - 0.0172)], 0.0055,
           "socle", "socle")
    m.ellipsoid((0.0, 0.096, AXIS_Z - 0.0176), 0.0040, 0.0030, "bouton", "bouton", rings=4, n=8)
    # bague + collerette de l'émetteur (le disque avant porte le fond de l'émetteur, peint)
    m.revolve([(0.116, 0.0128), (0.117, 0.0140), (0.122, 0.0140), (0.123, 0.0128)], "laiton", "bague", axis=ax, n=N,
              keep_caps=(False, False))
    m.revolve([(0.123, 0.0132), (0.140, 0.0150), (0.151, 0.0168), (0.153, 0.0160)], "corps", "emetteur", axis=ax, n=N,
              keep_caps=(False, True), cap_dens=0.8)
    hilt = len(m.charts)
    # lame (modèle allumé seulement)
    m.revolve([(0.146, 0.0080), (0.156, 0.0090)], "lame_pied", "lame_pied", axis=ax, n=N, keep_caps=(False, False),
              dens=0.5)
    prof = [(0.155, BLADE_R), (TIP_Y - BLADE_R - 0.12, BLADE_R)]
    for i in range(1, 7):
        a = math.pi / 2 * i / 6
        prof.append((TIP_Y - BLADE_R + BLADE_R * math.sin(a), BLADE_R * math.cos(a)))
    m.revolve(prof, "lame", "lame", axis=ax, n=N, smooth=True, keep_caps=(False, False), dens=0.30, edges_at=[])
    return m, hilt


# ---------------------------------------------------------------- peinture
STYLES = {
    "A": dict(nom="acier / blanc chaud",
              corps=(110, 111, 110), corps2=(86, 87, 88), arete=(150, 150, 147), pommeau=(64, 66, 70),
              grip=(46, 45, 43), grip_use=(70, 68, 63), socle=(70, 71, 73), bouton=(96, 40, 34), laiton=(116, 98, 64),
              crasse=(44, 39, 34), vdg=None, peinture=None,
              coeur=(212, 206, 188), halo=(198, 184, 150)),
    "B": dict(nom="laiton / vert pale",
              corps=(122, 102, 64), corps2=(90, 76, 50), arete=(152, 132, 92), pommeau=(82, 66, 46),
              grip=(64, 45, 34), grip_use=(92, 70, 52), socle=(104, 88, 58), bouton=(42, 38, 35), laiton=(120, 78, 54),
              crasse=(48, 42, 33), vdg=(92, 112, 96), peinture=None,
              coeur=(198, 208, 186), halo=(122, 184, 130)),
    "C": dict(nom="noir / bleu pale",
              corps=(46, 46, 46), corps2=(38, 38, 39), arete=(108, 108, 106), pommeau=(42, 42, 43),
              grip=(60, 60, 57), grip_use=(84, 83, 78), socle=(48, 48, 49), bouton=(106, 44, 36), laiton=(98, 98, 96),
              crasse=(40, 37, 34), vdg=None, peinture=(100, 100, 98),
              coeur=(194, 202, 212), halo=(122, 160, 208)),
}


def scratch(T, seed, count=6, length=0.008, axial=False):
    """Rayures fines : segments au hasard dans la carte (coordonnées locales s, t), en tuiles de 6 cm."""
    best = 1.0
    for i in range(count):
        s0 = hsh(T.chart, i, seed, 1) * 0.06; t0 = hsh(T.chart, i, seed, 2) * 0.06
        a = hsh(T.chart, i, seed, 3) * math.pi
        if axial:
            a = math.pi / 2 + (a - math.pi / 2) * 0.25
        L = length * (0.4 + hsh(T.chart, i, seed, 4))
        ds, dt = math.cos(a) * L, math.sin(a) * L
        s, t = T.s % 0.06, T.t % 0.06
        u = max(0.0, min(1.0, ((s - s0) * ds + (t - t0) * dt) / (L * L)))
        best = min(best, math.hypot(s - s0 - u * ds, t - t0 - u * dt))
    return best


def sheen(n, k):
    """Reflet peint d'un métal rond : bandes claires à 45° entre le dessus et les flancs, sombres dessous."""
    hi = max(smoothstep(0.80, 0.97, (abs(n[0]) - n[2]) * 0.7071), smoothstep(0.85, 0.98, -n[2]) * 0.6)
    lo = smoothstep(0.75, 0.95, (abs(n[0]) + n[2]) * 0.7071)
    return 1.0 + k * hi - 0.7 * k * lo


def paint_blade(T, S):
    """La lame est une lumière : cœur clair sur les flancs (vus quand le sabre est couché ou tenu de côté), halo pâle
    vers l'arête ; un peu plus soutenu au pied, légères pulsations le long de la lame."""
    p = T.p
    a = math.atan2(p[2] - AXIS_Z, p[0])
    w = abs(math.cos(a)) ** 1.3
    c = mix(S["halo"], S["coeur"], smoothstep(0.30, 0.92, w))
    y = p[1]
    puls = 0.035 * (fbm3(0, y * 60, 0, 3) - 0.5) * 2
    c = scale(c, 1.0 + puls)
    if T.part == "lame_pied" or y < 0.175:
        c = mix(c, S["halo"], 0.35)
    g = (T.rnd - 0.5) * 4
    c = (c[0] + g, c[1] + g, c[2] + g)
    L = lum(c)
    if L > 198:
        c = scale(c, 198 / L)
    return c


def paint_texel(T, st):
    S = STYLES[st]
    if T.part in BLADE_PARTS:
        return paint_blade(T, S)
    p, n = T.p, T.n
    tx = T.texm
    mat = T.mat
    big = fbm3(p[0] * 110, p[1] * 110, p[2] * 110, 11)
    mid = fbm3(p[0] * 330, p[1] * 330, p[2] * 330, 23)
    edge = smoothstep(1.1 * tx, 0.15 * tx, T.edge)
    g = (T.rnd - 0.5) * 9
    # fond de l'émetteur : disque avant, centre sombre et suie
    if T.part == "emetteur" and T.kind == "bouchon":
        r = math.hypot(p[0], p[2] - AXIS_Z)
        if r < 0.0118:
            c = mix((30, 28, 27), (52, 48, 44), smoothstep(0.004, 0.0115, r))
            c = mix(c, (64, 58, 50), 0.3 * mid)
            return (c[0] + g * 0.6, c[1] + g * 0.6, c[2] + g * 0.6)
    if mat == "grip":
        # manchon : nervures en relief (dessus usé, plus clair) et creux sombres entre elles
        d = min(abs(p[1] - y) for y in RIDGES)
        top = smoothstep(0.0040, 0.0025, d)
        c = mix(scale(S["grip"], 0.78), S["grip"], top)
        c = mix(c, S["grip_use"], 0.55 * top * smoothstep(0.35, 0.75, big))
        c = scale(c, 0.92 + 0.16 * mid)
        if st == "B" and abs((T.s * 900) % 6 - 3) < 0.6 and top < 0.5:
            c = scale(c, 0.8)                        # couture du cuir dans les creux
        if T.rnd < 0.04:
            c = scale(c, 0.8)                        # craquelures
    elif mat in ("corps", "pommeau", "socle", "laiton"):
        base = S[mat] if mat != "corps" else S["corps"]
        if mat == "corps":
            c = mix(S["corps"], S["corps2"], smoothstep(0.35, 0.75, big) * 0.7)
        else:
            c = base
        c = scale(c, 0.94 + 0.12 * mid)
        if st == "C" and mat in ("corps", "pommeau", "socle"):
            # peinture noire granitée, écaillée sur les arêtes : l'acier apparaît
            v = fbm3(p[0] * 300, p[1] * 300, p[2] * 300, 41) * 0.8 + 0.2 * T.rnd
            if v > 0.80 - 0.35 * edge:
                c = mix(S["peinture"], (92, 70, 52), smoothstep(0.55, 0.8, mid))
            c = scale(c, 1.0 + 0.10 * (T.rnd - 0.5))
            c = scale(c, sheen(n, 0.10))
        else:
            c = scale(c, sheen(n, 0.20))
            c = mix(c, S["arete"], 0.5 * edge)
        if scratch(T, 8, 8, axial=True) < 0.4 * tx:
            c = mix(c, S["arete"] if st != "C" else S["peinture"], 0.45)
        if S["vdg"] and T.cav > 0.1:
            c = mix(c, S["vdg"], 0.7 * smoothstep(0.1, 0.45, T.cav) * smoothstep(0.35, 0.65, mid))
    elif mat == "bouton":
        c = scale(S["bouton"], 0.85 + 0.3 * smoothstep(-0.3, 0.9, -n[2]))
    else:
        c = (90, 90, 90)
    c = mix(c, S["crasse"], 0.8 * smoothstep(0.08, 0.55, T.ao) + 0.4 * smoothstep(0.15, 0.6, T.cav))
    c = scale(c, 1.0 + 0.04 * (-n[2]) - 0.05 * max(0.0, n[2]))
    c = (c[0] + g, c[1] + g, c[2] + g * 0.9)
    L = lum(c)
    if L > 186:
        c = scale(c, 186 / L)
    if L < 27:
        c = mix(c, (60, 56, 52), 0.35)
    return c


def build(st="A", vox=None):
    m, hilt = geometry()
    m.pack(TEX, TEX, dmax=330.0, pad=2)
    V, N_, UV, F, FC = m.flatten()
    Fh = [f for f, c in zip(F, FC) if c < hilt]
    vox = vox or K.Voxels(V, Fh, h=0.0008)
    tx = K.texels(m, V, N_, UV, F, FC, vox)
    img = [(0, 0, 0)] * (TEX * TEX)
    painted = bytearray(TEX * TEX)
    for T in tx:
        if T.part in BLADE_PARTS:
            T.ao = T.cav = 0.0
        k = T.y * TEX + T.x
        img[k] = paint_texel(T, st); painted[k] = 1
    K.dilate_fill(img, TEX, TEX, painted)
    rows = [[tuple(int(max(0, min(255, round(v)))) for v in img[y * TEX + x]) + (255,) for x in range(TEX)] for y in range(TEX)]
    return m, hilt, (V, N_, UV, F, FC), rows, vox, tx


MAT_ID = {"corps": 1, "pommeau": 2, "grip": 3, "socle": 4, "bouton": 5, "laiton": 6, "lame": 7, "lame_pied": 8}


def id_atlas(tx):
    """Atlas des matières (rouge = numéro de matière) : sert à dessiner l'icône pixel art."""
    img = [(0, 0, 0)] * (TEX * TEX); painted = bytearray(TEX * TEX)
    for T in tx:
        k = T.y * TEX + T.x
        img[k] = (MAT_ID.get(T.mat, 1), 0, 0); painted[k] = 1
    K.dilate_fill(img, TEX, TEX, painted, maxd=4, fill=(0, 0, 0))
    return [[img[y * TEX + x] + (255,) for x in range(TEX)] for y in range(TEX)]


def subset(V, N_, UV, F, keep):
    """Sous-maillage (triangles gardés), sommets renumérotés."""
    used = sorted({i for f in keep for i in f})
    re = {o: i for i, o in enumerate(used)}
    return [V[i] for i in used], [N_[i] for i in used], [UV[i] for i in used], [(re[a], re[b], re[c]) for a, b, c in keep]


def write_variant(st, folder, vox=None, plat=True):
    m, hilt, (V, N_, UV, F, FC), img, vox, tx = build(st, vox)
    os.makedirs(folder, exist_ok=True)
    tag = "" if folder.rstrip("/").endswith(st) else "_" + st
    off = subset(V, N_, UV, F, [f for f, c in zip(F, FC) if c < hilt])
    lit = subset(V, N_, UV, F, F)
    xo = os.path.join(folder, "Saber%s.x" % tag); xl = os.path.join(folder, "SaberLit%s.x" % tag)
    png = os.path.join(folder, "Saber%s.png" % tag)
    texname = os.path.splitext(os.path.basename(png))[0]
    K.write_x(xo, *off, "Saber", texname)
    K.write_x(xl, *lit, "SaberLit", texname)
    K.write_png(png, img)
    idp = os.path.join(folder, "_ids%s.png" % tag)
    K.write_png(idp, id_atlas(tx))
    return {"ids": idp, "x": xo, "x_lit": xl, "png": png, "rendu_x": xl, "vox": vox, "triangles": len(off[3]),
            "triangles_lit": len(lit[3]), "densite": m.density}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
    st = opts.get("style", "A").upper()
    m, hilt, (V, N_, UV, F, FC), img, _, tx = build(st)
    if opts.get("sortie"):
        mdir = tdir = opts["sortie"]
    else:
        mdir = os.path.join(args[0], "media", "models_X", "PlasmaSaber")
        tdir = os.path.join(args[0], "media", "textures", "PlasmaSaber")
    os.makedirs(mdir, exist_ok=True); os.makedirs(tdir, exist_ok=True)
    off = subset(V, N_, UV, F, [f for f, c in zip(F, FC) if c < hilt])
    K.write_x(os.path.join(mdir, "Saber.x"), *off, "Saber", "Saber")
    K.write_x(os.path.join(mdir, "SaberLit.x"), V, N_, UV, F, "SaberLit", "Saber")
    K.write_png(os.path.join(tdir, "Saber.png"), img)
    if not opts.get("sortie") and "sans-icones" not in opts:
        import icone      # icône 32 x 32 assortie (pixel art)
        K.write_png(os.path.join(args[0], "media", "textures", "Item_PSB_PlasmaSaber.png"),
                    icone.saber_icon(os.path.join(mdir, "SaberLit.x"), os.path.join(tdir, "Saber.png"), id_atlas(tx)))
    for name, (v, f) in (("Saber", (off[0], off[3])), ("SaberLit", (V, F))):
        xs = [p[0] for p in v]; ys = [p[1] for p in v]; zs = [p[2] for p in v]
        print(f"{name} style {st} : {len(v)} sommets, {len(f)} triangles ; x {min(xs):+.4f}..{max(xs):+.4f}"
              f"  y {min(ys):+.4f}..{max(ys):+.4f}  z {min(zs):+.4f}..{max(zs):+.4f}")
    print(f"texture {TEX} x {TEX}, {m.density:.0f} px/m")


if __name__ == "__main__":
    main()
