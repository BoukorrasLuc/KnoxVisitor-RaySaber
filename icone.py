"""Icônes 32 x 32 pixel art à la manière du jeu, rendues depuis le modèle 3D et sa texture (méthode de l'icône de la
Lame du Visiteur, KnoxVisitor v0.1/style docs/outils/lame/icone_lame.py) : passe d'identifiants de matière à 4x,
vote par pixel, 3 ou 4 tons par matière pris dans la texture peinte, liseré clair en haut à gauche, contour sombre de
1 px, alpha tout ou rien. Règles : pz-mod-docs/references/style-pz.md § 6. Python standard.

    python3 -I -B icone.py pistolet <RayGun.x> <RayGun.png> <_ids.png> <sortie.png>
    python3 -I -B icone.py sabre <SaberLit.x> <Saber.png> <_ids.png> <sortie.png>
    python3 -I -B icone.py cellule <A|B|C> <sortie.png>
"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)          # rendu3d.py (petit moteur de rendu, Python standard) est à côté
from rendu3d import Mesh, render, rot, mul, apply, read_png, write_png  # noqa: E402

NPX, KS = 32, 4
OUTLINE = (34, 28, 23, 255)          # contour brun-gris très foncé (#221c17), comme les icônes du jeu


def lum(c):
    return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]


def gun_view(angle=-32.0, pitch=18.0, yaw=-14.0):
    """La vue de l'icône actuelle (make_assets.py) : de côté, canon vers le haut à droite, un peu de dessus."""
    side = ((0, 1, 0), (0, 0, 1), (1, 0, 0))
    return mul(rot("z", angle), mul(side, mul(rot("y", pitch), rot("z", yaw))))


def saber_view():
    """Diagonale : pommeau en bas à gauche, pointe en haut à droite, le dessus (bouton) un peu tourné vers l'œil."""
    side = ((0, 1, 0), (0, 0, 1), (1, 0, 0))
    return mul(rot("z", -45.0), mul(rot("x", 24.0), side))


def tones_from(tex, ids, k=4):
    """Tons de chaque matière : quantiles de luminance des texels de cette matière dans la texture peinte."""
    by = {}
    for row_t, row_i in zip(tex, ids):
        for c, i in zip(row_t, row_i):
            if i[0]:
                by.setdefault(i[0], []).append(c[:3])
    out = {}
    for m, cs in by.items():
        cs.sort(key=lum)
        qs = (0.28, 0.50, 0.70, 0.92) if k == 4 else (0.3, 0.6, 0.9)   # sans la crasse des faces cachées
        out[m] = [cs[min(len(cs) - 1, int(q * len(cs)))] for q in qs][::-1]     # du plus clair au plus sombre
    return out


def make_icon(xpath, png, idpng, view, fat=None, fill=0.92, priority=None, lisere=(1,), boost=None, lumk=1.10):
    mesh = Mesh.from_x(xpath, png)
    if fat:
        mesh = Mesh([fat(p) for p in mesh.P], mesh.N, mesh.T, mesh.UV, mesh.tex)
    tex = mesh.tex
    ids = read_png(idpng) if isinstance(idpng, str) else idpng      # chemin ou lignes de pixels
    tones = tones_from(tex, ids)
    if boost:
        for m, f in boost.items():
            if m in tones:
                tones[m] = [tuple(min(255, int(v * f)) for v in c) for c in tones[m]]
    S = NPX * KS
    pts = [apply(view, p) for p in mesh.P]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    span = max(max(xs) - min(xs), max(ys) - min(ys))
    sc = S * fill / span
    center = ((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2, 0)
    col = render([mesh], view, S, S, sc, center, ss=1, flat=False)
    idm = render([Mesh(mesh.P, mesh.N, mesh.T, mesh.UV, ids)], view, S, S, sc, center, ss=1, flat=True)
    img = [[(0, 0, 0, 0)] * NPX for _ in range(NPX)]
    mats = [[None] * NPX for _ in range(NPX)]
    pr = priority or {}
    for y in range(NPX):
        for x in range(NPX):
            votes, cover, lsum, cnt = {}, 0, {}, {}
            for j in range(KS):
                for i in range(KS):
                    c = idm[y * KS + j][x * KS + i]
                    if c is None:
                        continue
                    cover += 1
                    m = int(c[0])
                    if m == 0:
                        continue
                    votes[m] = votes.get(m, 0) + pr.get(m, 1.0)
                    lsum[m] = lsum.get(m, 0) + lum(col[y * KS + j][x * KS + i][:3])
                    cnt[m] = cnt.get(m, 0) + 1
            if cover < 6 or not votes:
                continue
            m = max(votes, key=votes.get)
            L = lsum[m] / cnt[m] * lumk
            t = tones[m]
            best = min(range(len(t)), key=lambda q: abs(lum(t[q]) - L))
            img[y][x] = tuple(t[best]) + (255,)
            mats[y][x] = m
    # liseré : bord haut-gauche clair, bord bas-droit sombre (lumière en haut à gauche)
    for y in range(NPX):
        for x in range(NPX):
            m = mats[y][x]
            if m is None or m not in lisere:
                continue
            ul = (x == 0 or mats[y][x - 1] is None) or (y == 0 or mats[y - 1][x] is None)
            dr = (x == NPX - 1 or mats[y][x + 1] is None) or (y == NPX - 1 or mats[y + 1][x] is None)
            if ul and not dr:
                img[y][x] = tuple(tones[m][0]) + (255,)
            elif dr and not ul:
                img[y][x] = tuple(tones[m][-1]) + (255,)
    out = [row[:] for row in img]
    for y in range(NPX):
        for x in range(NPX):
            if img[y][x][3] == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < NPX and 0 <= yy < NPX and img[yy][xx][3]:
                        out[y][x] = OUTLINE
                        break
    return out


def gun_icon(xpath, png, idpng):
    # 1 peint, 2 bague, 3 métal, 4 sombre, 5 verre
    return make_icon(xpath, png, idpng, gun_view(), fill=0.92, priority={2: 1.3, 4: 1.6, 5: 2.4}, lisere=(1, 3),
                     boost={3: 1.12}, lumk=1.22)


def saber_icon(xpath, png, idpng, axis_z=0.003, emit=0.150):
    def fat(p):
        k = 1.85 if p[1] > emit + 0.004 else 2.4
        return (p[0] * k, p[1], axis_z + (p[2] - axis_z) * k)
    # 1 corps, 2 pommeau, 3 manchon, 4 socle, 5 bouton, 6 bague, 7 lame, 8 pied de lame
    return make_icon(xpath, png, idpng, saber_view(), fat=fat, fill=0.94,
                     priority={5: 2.6, 6: 2.2, 4: 1.4, 2: 1.2, 8: 1.4}, lisere=(1, 7))


# ---------------------------------------------------------------- cellule d'énergie (dessinée)
CELL = {
    # bouchons (3 tons), contact métal (3 tons), verre (bord), liquide (3 tons)
    "A": dict(cap=[(150, 74, 62), (124, 46, 38), (88, 32, 28)], met=[(150, 150, 146), (112, 112, 108), (78, 78, 76)]),
    "B": dict(cap=[(142, 76, 58), (112, 52, 40), (84, 52, 38)], met=[(136, 132, 124), (104, 98, 90), (92, 62, 42)]),
    "C": dict(cap=[(104, 60, 48), (72, 36, 30), (50, 28, 25)], met=[(160, 160, 155), (126, 127, 122), (90, 90, 87)]),
}
GLASS = [(150, 164, 146), (112, 132, 112), (84, 104, 88), (60, 74, 64)]      # verre terne, liquide vert pâle


def cell_icon(st):
    P = CELL[st]
    g = [[None] * 32 for _ in range(32)]
    def p(x, y, c):
        g[y][x] = c
    for x in range(14, 18):                     # contact
        for y in range(3, 6):
            p(x, y, P["met"][0] if x == 14 else P["met"][2] if x == 17 else P["met"][1])
    for y in list(range(6, 10)) + list(range(24, 28)):    # bouchons
        for x in range(12, 20):
            p(x, y, P["cap"][0] if x <= 13 else P["cap"][2] if x >= 18 else P["cap"][1])
    for y in range(10, 24):                     # verre et liquide
        for x in range(12, 20):
            if y in (10, 23):
                c = P["met"][2]
            elif x == 13:
                c = GLASS[0]
            elif x in (12, 19):
                c = GLASS[3]
            elif x >= 17:
                c = GLASS[2]
            else:
                c = GLASS[1]
            p(x, y, c)
    for y in (14, 19):                          # spires vues à travers le verre
        for x in range(14, 19):
            p(x, y, GLASS[3])
    p(15, 12, GLASS[2]); p(16, 21, GLASS[2])     # bulles, crasse
    out = [[(0, 0, 0, 0)] * 32 for _ in range(32)]
    for y in range(32):
        for x in range(32):
            if g[y][x]:
                out[y][x] = g[y][x] + (255,)
            else:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < 32 and 0 <= yy < 32 and g[yy][xx]:
                        out[y][x] = OUTLINE
                        break
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "pistolet":
        write_png(a[4], gun_icon(a[1], a[2], a[3]))
    elif a[0] == "sabre":
        write_png(a[4], saber_icon(a[1], a[2], a[3]))
    else:
        write_png(a[2], cell_icon(a[1]))
    print("icône :", a[-1])
