"""Dessine un modèle DirectX .x texturé en PNG (Python standard, sans dépendance), pour vérifier
un modèle sans Blender. Trois vues : côté, dessus, trois-quarts.
Repère des armes de Project Zomboid : +Y = vers l'avant (canon), +Z = vers le bas (crosse).
Usage : python3 -I preview_model.py <modele.x> <texture.png> <sortie.png> [--flipv]
La texture est lue lissée (bilinéaire), comme le jeu la filtre : un rendu agrandi ne montre pas les texels
en gros carrés (depuis la 0.2.1, texture peinte de 128 x 128)."""
import math, re, struct, sys, zlib


def parse_x(path):
    txt = open(path, encoding="latin-1").read()
    m = re.search(r"\bMesh\s+\w+\s*\{", txt)  # le premier Mesh nommé (pas le « template Mesh »)
    body = txt[m.end():]
    num = r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?"
    it = iter(re.findall(num, body))
    nv = int(next(it))
    verts = [tuple(float(next(it)) for _ in range(3)) for _ in range(nv)]
    faces = []
    for _ in range(int(next(it))):
        k = int(next(it))
        faces.append(tuple(int(next(it)) for _ in range(k)))
    normals = nfaces = uv = None
    mn = re.search(r"MeshNormals\s*\{", body)
    if mn:
        it = iter(re.findall(num, body[mn.end():]))
        normals = [tuple(float(next(it)) for _ in range(3)) for _ in range(int(next(it)))]
        nfaces = []
        for _ in range(int(next(it))):
            k = int(next(it))
            nfaces.append(tuple(int(next(it)) for _ in range(k)))
    mt = re.search(r"MeshTextureCoords\s*\w*\s*\{", body)
    if mt:
        it = iter(re.findall(num, body[mt.end():]))
        uv = [(float(next(it)), float(next(it))) for _ in range(int(next(it)))]
    return verts, faces, normals, nfaces, uv


def read_png(path):
    d = open(path, "rb").read()
    pos, idat = 8, b""
    while pos < len(d):
        n, t = struct.unpack(">I4s", d[pos:pos + 8])
        c = d[pos + 8:pos + 8 + n]
        if t == b"IHDR":
            w, h, bd, ct, _, _, il = struct.unpack(">IIBBBBB", c)
            assert bd == 8 and ct in (2, 6) and il == 0, "PNG RGB/RGBA 8 bits non entrelacé seulement"
        elif t == b"IDAT":
            idat += c
        pos += 12 + n
    bpp = 4 if ct == 6 else 3
    raw, stride, prev, rows, p = zlib.decompress(idat), w * bpp, bytearray(w * bpp), [], 0
    for _ in range(h):
        f, line = raw[p], bytearray(raw[p + 1:p + 1 + stride])
        p += 1 + stride
        for i in range(stride):
            a = line[i - bpp] if i >= bpp else 0
            b = prev[i]
            c = prev[i - bpp] if i >= bpp else 0
            if f == 1: line[i] = (line[i] + a) & 255
            elif f == 2: line[i] = (line[i] + b) & 255
            elif f == 3: line[i] = (line[i] + (a + b) // 2) & 255
            elif f == 4:
                pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
                line[i] = (line[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        rows.append([tuple(line[x * bpp:x * bpp + 3]) for x in range(w)])
        prev = line
    return rows


def write_png(path, img):
    h, w = len(img), len(img[0])
    raw = b"".join(b"\x00" + bytes(c for px in row for c in px) for row in img)
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def rot(ax, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return {"x": ((1, 0, 0), (0, c, -s), (0, s, c)),
            "y": ((c, 0, s), (0, 1, 0), (-s, 0, c)),
            "z": ((c, -s, 0), (s, c, 0), (0, 0, 1))}[ax]


def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def apply(m, v):
    return tuple(sum(m[i][k] * v[k] for k in range(3)) for i in range(3))


def sample(tex, u, v):
    """Couleur de la texture en (u, v), lissée (bilinéaire) entre les quatre texels voisins."""
    th, tw = len(tex), len(tex[0])
    x = min(tw - 1.0, max(0.0, u * tw - 0.5)); y = min(th - 1.0, max(0.0, v * th - 0.5))
    x0, y0 = int(x), int(y); x1, y1 = min(tw - 1, x0 + 1), min(th - 1, y0 + 1)
    fx, fy = x - x0, y - y0
    a, b, c, d = tex[y0][x0], tex[y0][x1], tex[y1][x0], tex[y1][x1]
    return tuple((a[k] * (1 - fx) + b[k] * fx) * (1 - fy) + (c[k] * (1 - fx) + d[k] * fx) * fy for k in range(3))


def render(mesh, tex, view, size, extent, flipv=False, bg=(46, 48, 56)):
    """view : matrice qui envoie le repère du modèle vers (écran x→droite, écran y→bas, profondeur→vers l'œil)."""
    verts, faces, normals, nfaces, uv = mesh
    img = [[bg] * size for _ in range(size)]
    zb = [[-1e9] * size for _ in range(size)]
    pv = [apply(view, v) for v in verts]
    pn = [apply(view, n) for n in normals]
    cx, cy, sc = extent
    light = (-0.35, -0.6, 0.72)
    ln = math.sqrt(sum(c * c for c in light)); light = tuple(c / ln for c in light)
    def sx(p): return ((p[0] - cx) * sc + size / 2, (p[1] - cy) * sc + size / 2, p[2])
    for fi, f in enumerate(faces):
        nf = nfaces[fi] if nfaces else f
        for t in range(1, len(f) - 1):
            ids, nids = (f[0], f[t], f[t + 1]), (nf[0], nf[t], nf[t + 1])
            P = [sx(pv[i]) for i in ids]
            x0, x1 = max(0, int(min(p[0] for p in P))), min(size - 1, int(max(p[0] for p in P)) + 1)
            y0, y1 = max(0, int(min(p[1] for p in P))), min(size - 1, int(max(p[1] for p in P)) + 1)
            (ax, ay, az), (bx, by, bz), (qx, qy, qz) = P
            den = (by - qy) * (ax - qx) + (qx - bx) * (ay - qy)
            if abs(den) < 1e-12:
                continue
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1):
                    px, py = x + 0.5, y + 0.5
                    w0 = ((by - qy) * (px - qx) + (qx - bx) * (py - qy)) / den
                    w1 = ((qy - ay) * (px - qx) + (ax - qx) * (py - qy)) / den
                    w2 = 1 - w0 - w1
                    if w0 < 0 or w1 < 0 or w2 < 0:
                        continue
                    z = w0 * az + w1 * bz + w2 * qz
                    if z <= zb[y][x]:
                        continue
                    zb[y][x] = z
                    n = [w0 * pn[nids[0]][k] + w1 * pn[nids[1]][k] + w2 * pn[nids[2]][k] for k in range(3)]
                    l = math.sqrt(sum(c * c for c in n)) or 1
                    d = abs(sum(n[k] / l * light[k] for k in range(3)))  # les deux faces éclairées
                    shade = 0.38 + 0.62 * d
                    if uv:
                        u = w0 * uv[ids[0]][0] + w1 * uv[ids[1]][0] + w2 * uv[ids[2]][0]
                        v = w0 * uv[ids[0]][1] + w1 * uv[ids[1]][1] + w2 * uv[ids[2]][1]
                        if flipv:
                            v = 1 - v
                        col = sample(tex, u, v)
                    else:
                        col = (200, 200, 200)
                    img[y][x] = tuple(min(255, int(c * shade)) for c in col)
    return img


def main():
    path, texp, out = sys.argv[1:4]
    flipv = "--flipv" in sys.argv
    mesh = parse_x(path)
    tex = read_png(texp)
    S = 360
    # écran : x = +Y du modèle (avant à droite), y = +Z du modèle (bas en bas)
    side = ((0, 1, 0), (0, 0, 1), (1, 0, 0))     # vu de côté (œil du côté +X)
    top = ((0, 1, 0), (1, 0, 0), (0, 0, -1))     # vu de dessus (œil côté −Z)
    three = mul(mul(rot("x", 22), rot("y", -35)), side)
    views = [side, top, three]
    allp = [apply(v, p) for v in views for p in mesh[0]]
    span = max(max(p[0] for p in allp) - min(p[0] for p in allp), max(p[1] for p in allp) - min(p[1] for p in allp))
    sc = S * 0.86 / span
    imgs = []
    for v in views:
        pp = [apply(v, p) for p in mesh[0]]
        ext = ((max(p[0] for p in pp) + min(p[0] for p in pp)) / 2, (max(p[1] for p in pp) + min(p[1] for p in pp)) / 2, sc)
        imgs.append(render(mesh, tex, v, S, ext, flipv))
    sheet = [sum((im[y] for im in imgs), []) for y in range(S)]
    write_png(out, sheet)
    print("ok", out)


if __name__ == "__main__":
    main()
