"""Génère les modèles 3D du sabre à rayons : deux fichiers DirectX .x et leur texture (Python standard).
Usage : python3 -I make_model.py <dossier .../Contents/mods/PlasmaSaber/42>

  Saber.x     = la poignée seule (sabre éteint)
  SaberLit.x  = la poignée + la lame allumée
  Saber.png   = la texture commune aux deux

Repère = celui du katana du jeu (models_X/weapons/2handed/Katana.x), pour reprendre ses points
d'attache (mains, sol) sans les régler à la main :
  +Y = vers la pointe de la lame, axe de la poignée en x = 0, z = AXIS_Z. Unités : mètres.
  La poignée du katana va de y = -0.05 à y = 0.12 (les deux mains), la lame jusqu'à y = 0.58.

La texture est une palette : 8 colonnes de 16 px, une par matière. Chaque colonne est un dégradé
vertical, et chaque sommet prend la ligne qui correspond à l'orientation de sa face. Le jeu lit
v = 0 en haut de l'image (vérifié sur le Retro Ray Gun)."""
import math, os, struct, sys, zlib

AXIS_Z = 0.003    # axe de la poignée du katana
SEG = 16          # nombre de côtés des pièces rondes
EMITTER_Y = 0.150 # sortie de la lame
TIP_Y = 0.640     # pointe de la lame (katana : 0.58)
BLADE_R = 0.0105  # rayon de la lame

# ---------------------------------------------------------------- palette
MATERIALS = {
    "chrome":   [(0, (250, 252, 255)), (0.35, (206, 213, 226)), (0.5, (118, 126, 144)), (0.56, (168, 160, 150)), (1, (92, 90, 96))],
    "gunmetal": [(0, (150, 156, 172)), (0.5, (78, 84, 100)), (1, (42, 45, 56))],
    "black":    [(0, (84, 84, 96)), (1, (18, 18, 24))],
    "red":      [(0, (255, 120, 100)), (0.4, (214, 52, 44)), (1, (116, 22, 20))],
    "blade":    [(0, (215, 238, 255)), (0.22, (110, 185, 255)), (1, (25, 90, 245))],
    "glow":     [(0, (190, 230, 255)), (1, (60, 140, 255))],
    "brass":    [(0, (255, 236, 160)), (0.5, (205, 160, 70)), (1, (110, 80, 30))],
    "emitter":  [(0, (40, 44, 56)), (1, (8, 8, 12))],
}
COLUMN = {name: i for i, name in enumerate(MATERIALS)}
TEX = 128
COLW = TEX // len(MATERIALS)


def gradient(stops, t):
    for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
        if t <= t1:
            k = (t - t0) / (t1 - t0) if t1 > t0 else 0
            return tuple(round(c0[i] + (c1[i] - c0[i]) * k) for i in range(3))
    return stops[-1][1]


def texture():
    img = [[None] * TEX for _ in range(TEX)]
    for name, stops in MATERIALS.items():
        x0 = COLUMN[name] * COLW
        for y in range(TEX):
            c = gradient(stops, y / (TEX - 1)) + (255,)
            for x in range(x0, x0 + COLW):
                img[y][x] = c
    return img


# ---------------------------------------------------------------- géométrie
V, MAT, F = [], [], []  # sommets, matière de chaque sommet, triangles


def sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def centroid(pts): return tuple(sum(p[i] for p in pts) / len(pts) for i in range(3))
def same(ring): return max(math.dist(p, ring[0]) for p in ring) < 1e-9


def add(verts, tris, mat):
    """Ajoute une pièce fermée. Les faces sont retournées si besoin pour pointer vers l'extérieur
    (volume signé positif, comme le M9)."""
    tris = [t for t in tris if math.dist((0, 0, 0), cross(sub(verts[t[1]], verts[t[0]]), sub(verts[t[2]], verts[t[0]]))) > 1e-12]
    vol = sum(dot(verts[a], cross(verts[b], verts[c])) for a, b, c in tris)
    if vol < 0:
        tris = [(a, c, b) for a, b, c in tris]
    base = len(V)
    V.extend(verts)
    MAT.extend([mat] * len(verts))
    F.extend((a + base, b + base, c + base) for a, b, c in tris)


def loft(rings, mat, smooth=True, caps=(True, True)):
    """Relie des anneaux de points (même nombre de points chacun). smooth : arêtes adoucies entre
    anneaux ; sinon chaque tranche a ses propres sommets (arêtes vives). Un anneau réduit à un point
    devient un pôle. Les extrémités sont fermées par des disques plats."""
    verts, tris = [], []
    n = len(rings[0])

    def ids(ring):
        if same(ring):
            verts.append(ring[0])
            return [len(verts) - 1] * n
        verts.extend(ring)
        return list(range(len(verts) - n, len(verts)))

    if smooth:
        idx = [ids(r) for r in rings]
        bands = list(zip(idx, idx[1:]))
    else:
        bands = [(ids(rings[i]), ids(rings[i + 1])) for i in range(len(rings) - 1)]
    for A, B in bands:
        for k in range(n):
            a0, a1, b0, b1 = A[k], A[(k + 1) % n], B[k], B[(k + 1) % n]
            tris += [(a0, a1, b1), (a0, b1, b0)]
    for end, ring in ((0, rings[0]), (1, rings[-1])):
        if caps[end] and not same(ring):
            c = len(verts)
            verts.append(centroid(ring))
            verts.extend(ring)
            for k in range(n):
                p, q = c + 1 + k, c + 1 + (k + 1) % n
                tris.append((c, q, p) if end == 0 else (c, p, q))
    add(verts, tris, mat)


def ring_y(y, r, rx=1.0, cx=0.0, cz=AXIS_Z, n=SEG):
    """Anneau perpendiculaire à l'axe du canon (axe Y)."""
    return [(cx + r * rx * math.cos(2 * math.pi * k / n), y, cz + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


def revolve(profile, mat, smooth=False, rx=1.0):
    """Pièce ronde autour de l'axe du canon ; profile = [(y, rayon), ...] de l'arrière vers l'avant."""
    loft([ring_y(y, r, rx) for y, r in profile], mat, smooth)


def ellipsoid(center, ry, r, mat, rx=1.0, rings=12):
    cx, cy, cz = center
    prof = []
    for i in range(rings + 1):
        a = math.pi * i / rings
        prof.append((cy - ry * math.cos(a), r * math.sin(a)))
    loft([ring_y(y, rr, rx, cx, cz) for y, rr in prof], mat, smooth=True)


def slab(poly, half, mat, x=0.0):
    """Plaque plate (aileron, détente) : polygone dans le plan (y, z), épaisseur 2*half selon X."""
    n = len(poly)
    front = [(x + half, y, z) for y, z in poly]
    back = [(x - half, y, z) for y, z in poly]
    verts, tris = [], []
    for pts, rev in ((front, False), (back, True)):
        c = len(verts)
        verts.append(centroid(pts))
        verts.extend(pts)
        for k in range(n):
            p, q = c + 1 + k, c + 1 + (k + 1) % n
            tris.append((c, q, p) if rev else (c, p, q))
    for k in range(n):  # tranche : 4 sommets par côté pour garder l'arête vive
        f0, f1, b0, b1 = front[k], front[(k + 1) % n], back[k], back[(k + 1) % n]
        s = len(verts)
        verts += [f0, f1, b0, b1]
        tris += [(s + 1, s, s + 2), (s + 1, s + 2, s + 3)]
    add(verts, tris, mat)


def grip_ring(z, yc, hy, hx, n=SEG, p=3.0):
    """Section horizontale de la crosse : rectangle aux coins arrondis (superellipse)."""
    pts = []
    for k in range(n):
        a = 2 * math.pi * (k + 0.5) / n
        c, s = math.cos(a), math.sin(a)
        pts.append((hx * math.copysign(abs(c) ** (2 / p), c), yc + hy * math.copysign(abs(s) ** (2 / p), s), z))
    return pts


def build_hilt():
    """La poignée : pommeau, corps chromé avec bagues de prise en main, bouton, collerette de l'émetteur."""
    # pommeau arrondi
    prof = [(-0.066, 0.0), (-0.0655, 0.0060), (-0.064, 0.0105), (-0.061, 0.0140), (-0.057, 0.0148), (-0.050, 0.0148)]
    loft([ring_y(y, r) for y, r in prof], "gunmetal", smooth=True)
    revolve([(-0.051, 0.0148), (-0.049, 0.0136), (-0.047, 0.0136)], "chrome")
    # corps chromé
    revolve([(-0.048, 0.0126), (0.118, 0.0126)], "chrome", smooth=True)
    # bagues noires de prise en main (là où se posent les mains du katana)
    for k in range(9):
        y = -0.036 + k * 0.0125
        revolve([(y - 0.0045, 0.0128), (y - 0.0035, 0.0142), (y + 0.0035, 0.0142), (y + 0.0045, 0.0128)], "black")
    # bouton d'allumage, sur le dessus, entre les mains et l'émetteur
    slab([(0.084, AXIS_Z - 0.0115), (0.108, AXIS_Z - 0.0115), (0.106, AXIS_Z - 0.0172), (0.086, AXIS_Z - 0.0172)], 0.0055, "gunmetal")
    ellipsoid((0.0, 0.096, AXIS_Z - 0.0176), 0.0040, 0.0030, "red", rings=8)
    # bague dorée + collerette évasée de l'émetteur
    revolve([(0.116, 0.0128), (0.117, 0.0140), (0.122, 0.0140), (0.123, 0.0128)], "brass")
    revolve([(0.123, 0.0132), (0.140, 0.0150), (0.151, 0.0168), (0.153, 0.0160)], "chrome")
    # fond de l'émetteur (sombre), légèrement en retrait
    loft([ring_y(0.1525, 0.0158), ring_y(0.1460, 0.0100), ring_y(0.1470, 0.0)], "emitter", smooth=False, caps=(False, False))


def build_blade():
    """La lame : un long cylindre clair, pointe arrondie, avec une base plus colorée dans l'émetteur."""
    revolve([(0.146, 0.0080), (0.156, 0.0090)], "glow", smooth=True)
    prof = [(0.155, BLADE_R)]
    prof += [(TIP_Y - BLADE_R - 0.12, BLADE_R)]
    for i in range(1, 7):
        a = math.pi / 2 * i / 6
        prof.append((TIP_Y - BLADE_R + BLADE_R * math.sin(a), BLADE_R * math.cos(a)))
    loft([ring_y(y, r) for y, r in prof], "blade", smooth=True)


def reset():
    del V[:]; del MAT[:]; del F[:]


def normals():
    acc = [[0.0, 0.0, 0.0] for _ in V]
    for a, b, c in F:
        n = cross(sub(V[b], V[a]), sub(V[c], V[a]))  # longueur = 2 x aire : pondération par l'aire
        for i in (a, b, c):
            for k in range(3):
                acc[i][k] += n[k]
    out = []
    for n in acc:
        l = math.sqrt(dot(n, n))
        out.append(tuple(c / l for c in n) if l > 0 else (0.0, 0.0, -1.0))
    return out


def write_x(path, N, UV, name="Saber", texture="Saber"):
    L = ["xof 0303txt 0032"]
    L += TEMPLATES.strip("\n").split("\n")
    L += ["", f"Material {name}_Material {{", " 1.000000;1.000000;1.000000;1.000000;;", " 9.999999;",
          " 0.000000;0.000000;0.000000;;", " 0.000000;0.000000;0.000000;;", "", " TextureFilename {",
          f'  "{texture}.png";', " }", "}", "", f"Frame {name} {{", " ", "", " FrameTransformMatrix {",
          "  1.000000,0.000000,0.000000,0.000000,0.000000,1.000000,0.000000,0.000000,0.000000,0.000000,1.000000,0.000000,0.000000,0.000000,0.000000,1.000000;;",
          " }", "", f" Mesh {name} {{", f"  {len(V)};"]
    def rows(items, fmt, indent):
        return [indent + fmt(it) + (";;" if i == len(items) - 1 else ";,") for i, it in enumerate(items)]
    f6 = lambda t: ";".join(f"{c:.6f}" for c in t)
    tri = lambda t: "3;" + ",".join(str(i) for i in t)
    L += rows(V, f6, "  ")
    L += [f"  {len(F)};"] + rows(F, tri, "  ")
    L += ["", "  MeshNormals {", f"   {len(N)};"] + rows(N, f6, "   ")
    L += [f"   {len(F)};"] + rows(F, tri, "   ") + ["  }"]
    L += ["", "  MeshMaterialList {", "   1;", f"   {len(F)};"]
    L += ["   0" + (";" if i == len(F) - 1 else ",") for i in range(len(F))]
    L += [f"   {{ {name}_Material }}", "  }"]
    L += ["", "  MeshTextureCoords c1 {", f"   {len(UV)};"] + rows(UV, f6, "   ") + ["  }", " }", "}", ""]
    with open(path, "w", newline="\n") as f:
        f.write("\n".join(L))


def write_png(path, img):
    h, w = len(img), len(img[0])
    raw = b"".join(b"\x00" + bytes(c for p in row for c in p) for row in img)
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


# Définitions standard du format DirectX .x (identiques à celles des modèles du jeu).
TEMPLATES = """
template ColorRGBA {
 <35ff44e0-6c7c-11cf-8f52-0040333594a3>
 FLOAT red;
 FLOAT green;
 FLOAT blue;
 FLOAT alpha;
}

template ColorRGB {
 <d3e16e81-7835-11cf-8f52-0040333594a3>
 FLOAT red;
 FLOAT green;
 FLOAT blue;
}

template Material {
 <3d82ab4d-62da-11cf-ab39-0020af71e433>
 ColorRGBA faceColor;
 FLOAT power;
 ColorRGB specularColor;
 ColorRGB emissiveColor;
 [...]
}

template TextureFilename {
 <a42790e1-7810-11cf-8f52-0040333594a3>
 STRING filename;
}

template Frame {
 <3d82ab46-62da-11cf-ab39-0020af71e433>
 [...]
}

template Matrix4x4 {
 <f6f23f45-7686-11cf-8f52-0040333594a3>
 array FLOAT matrix[16];
}

template FrameTransformMatrix {
 <f6f23f41-7686-11cf-8f52-0040333594a3>
 Matrix4x4 frameMatrix;
}

template Vector {
 <3d82ab5e-62da-11cf-ab39-0020af71e433>
 FLOAT x;
 FLOAT y;
 FLOAT z;
}

template MeshFace {
 <3d82ab5f-62da-11cf-ab39-0020af71e433>
 DWORD nFaceVertexIndices;
 array DWORD faceVertexIndices[nFaceVertexIndices];
}

template Mesh {
 <3d82ab44-62da-11cf-ab39-0020af71e433>
 DWORD nVertices;
 array Vector vertices[nVertices];
 DWORD nFaces;
 array MeshFace faces[nFaces];
 [...]
}

template MeshNormals {
 <f6f23f43-7686-11cf-8f52-0040333594a3>
 DWORD nNormals;
 array Vector normals[nNormals];
 DWORD nFaceNormals;
 array MeshFace faceNormals[nFaceNormals];
}

template MeshMaterialList {
 <f6f23f42-7686-11cf-8f52-0040333594a3>
 DWORD nMaterials;
 DWORD nFaceIndexes;
 array DWORD faceIndexes[nFaceIndexes];
 [Material <3d82ab4d-62da-11cf-ab39-0020af71e433>]
}

template Coords2d {
 <f6f23f44-7686-11cf-8f52-0040333594a3>
 FLOAT u;
 FLOAT v;
}

template MeshTextureCoords {
 <f6f23f40-7686-11cf-8f52-0040333594a3>
 DWORD nTextureCoords;
 array Coords2d textureCoords[nTextureCoords];
}
"""


def save(path_x, name):
    N = normals()
    # u = centre de la colonne de la matière ; v = orientation (normale vers -Z = haut de la colonne)
    UV = [((COLUMN[m] + 0.5) / len(MATERIALS), 0.03 + 0.94 * (n[2] + 1) / 2) for m, n in zip(MAT, N)]
    write_x(path_x, N, UV, name=name, texture="Saber")
    ys = [p[1] for p in V]; zs = [p[2] for p in V]; xs = [p[0] for p in V]
    print(f"{name} : {len(V)} sommets, {len(F)} triangles ; x {min(xs):+.4f}..{max(xs):+.4f}  y {min(ys):+.4f}..{max(ys):+.4f}  z {min(zs):+.4f}..{max(zs):+.4f}")


def main():
    v42 = sys.argv[1]
    mdir = os.path.join(v42, "media", "models_X", "PlasmaSaber")
    tdir = os.path.join(v42, "media", "textures", "PlasmaSaber")
    os.makedirs(mdir, exist_ok=True)
    os.makedirs(tdir, exist_ok=True)
    reset(); build_hilt()
    save(os.path.join(mdir, "Saber.x"), "Saber")
    reset(); build_hilt(); build_blade()
    save(os.path.join(mdir, "SaberLit.x"), "SaberLit")
    write_png(os.path.join(tdir, "Saber.png"), texture())


if __name__ == "__main__":
    main()
