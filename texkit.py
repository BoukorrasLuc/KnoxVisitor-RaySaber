"""texkit : maillages à uv vraiment dépliées et peinture procédurale de leur texture (Python standard seulement).

Sert aux constructeurs make_model.py du pistolet (Retro Ray Gun) et du sabre (Ray Saber), version « esprit du jeu »
(2026-12-01). Chaque pièce (révolution, anneaux, plaque) a sa propre carte d'uv à l'échelle réelle ; les cartes sont
rangées dans l'atlas (128 x 128) à densité égale. La texture est peinte texel par texel à partir de ce que le texel
représente sur l'objet : matière, position 3D, normale, distance à l'arête, occlusion ambiante (grille de voxels).
Règles de style : ~/.claude/skills/pz-mod-docs/references/style-pz.md.
"""
import math, struct, zlib
from collections import deque


# ---------------------------------------------------------------- vecteurs
def sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def add3(a, b): return (a[0] + b[0], a[1] + b[1], a[2] + b[2])
def mul3(a, k): return (a[0] * k, a[1] * k, a[2] * k)
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def unit(v):
    l = math.sqrt(dot(v, v))
    return (v[0] / l, v[1] / l, v[2] / l) if l > 0 else (0.0, 0.0, 1.0)


def centroid(pts): return tuple(sum(p[i] for p in pts) / len(pts) for i in range(3))


# ---------------------------------------------------------------- bruit
def hsh(*a):
    """Hachage entier -> [0, 1)."""
    x = 0x9E3779B1
    for v in a:
        x = (x ^ (int(v) & 0xffffffff)) * 0x85EBCA6B & 0xffffffff
        x ^= x >> 13
        x = x * 0xC2B2AE35 & 0xffffffff
        x ^= x >> 16
    return x / 4294967296.0


def _s(t): return t * t * (3 - 2 * t)


def vnoise3(x, y, z, seed=0):
    ix, iy, iz = math.floor(x), math.floor(y), math.floor(z)
    fx, fy, fz = _s(x - ix), _s(y - iy), _s(z - iz)
    def h(a, b, c): return hsh(ix + a, iy + b, iz + c, seed)
    x00 = h(0, 0, 0) + (h(1, 0, 0) - h(0, 0, 0)) * fx
    x10 = h(0, 1, 0) + (h(1, 1, 0) - h(0, 1, 0)) * fx
    x01 = h(0, 0, 1) + (h(1, 0, 1) - h(0, 0, 1)) * fx
    x11 = h(0, 1, 1) + (h(1, 1, 1) - h(0, 1, 1)) * fx
    y0 = x00 + (x10 - x00) * fy; y1 = x01 + (x11 - x01) * fy
    return y0 + (y1 - y0) * fz


def fbm3(x, y, z, seed=0, octaves=3):
    a, s, n = 0.0, 0.5, 0.0
    for o in range(octaves):
        a += vnoise3(x, y, z, seed + 31 * o) * s
        n += s; s *= 0.5; x *= 2.03; y *= 2.03; z *= 2.03
    return a / n


def mix(a, b, t):
    t = 0.0 if t < 0 else 1.0 if t > 1 else t
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t)


def scale(c, k): return (c[0] * k, c[1] * k, c[2] * k)


def lum(c): return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def smoothstep(e0, e1, x):
    t = (x - e0) / (e1 - e0) if e1 != e0 else 0.0
    t = 0.0 if t < 0 else 1.0 if t > 1 else t
    return t * t * (3 - 2 * t)


def hexc(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


# ---------------------------------------------------------------- maillage à cartes d'uv
class Chart:
    """Une carte d'uv : sommets (position, coordonnées locales en mètres, groupe de lissage) et triangles."""
    def __init__(self, mat, part, dens=1.0, edges=None, kind="", keep=True):
        self.mat, self.part, self.dens, self.kind, self.keep = mat, part, dens, kind, keep
        self.edges = edges            # fonction (s, t) -> distance à l'arête la plus proche (m)
        self.P, self.L, self.G, self.T = [], [], [], []
        self.place = None             # (x0, y0, échelle px/m, smin, tmin) une fois rangée

    def v(self, p, l, g):
        self.P.append(tuple(p)); self.L.append(tuple(l)); self.G.append(g)
        return len(self.P) - 1

    def size(self):
        ss = [l[0] for l in self.L]; ts = [l[1] for l in self.L]
        return min(ss), max(ss), min(ts), max(ts)


class Model:
    def __init__(self):
        self.charts = []
        self.pid = 0

    # -------------------------------------------------- pièces
    def piece(self, charts):
        """Ajoute une pièce fermée : oriente toutes ses faces vers l'extérieur (volume signé positif, comme le M9 et le
        katana du jeu), puis ne garde que les cartes keep=True (les bouchons cachés dans une autre pièce partent)."""
        self.pid += 1
        vol = 0.0
        for c in charts:
            good = []
            for a, b, d in c.T:
                A, B, D = c.P[a], c.P[b], c.P[d]
                if math.sqrt(dot(cross(sub(B, A), sub(D, A)), cross(sub(B, A), sub(D, A)))) > 1e-12:
                    good.append((a, b, d))
                    vol += dot(A, cross(B, D))
            c.T = good
        for c in charts:
            if vol < 0:
                c.T = [(a, d, b) for a, b, d in c.T]
            c.G = [(self.pid, g) for g in c.G]
            if c.keep and c.T:
                self.charts.append(c)

    def revolve(self, profile, mat, part, axis=(0.0, 0.0), n=12, smooth=False, caps=(True, True), keep_caps=(True, True),
                rx=1.0, dens=1.0, cap_dens=None, edges_at=None, seam=0.0):
        """Pièce de révolution autour de l'axe Y (x = axis[0], z = axis[1]) ; profile = [(y, r), ...] de l'arrière
        vers l'avant. Carte : s = tour (angle x rayon maximal), t = longueur le long du profil. smooth=False : chaque
        tranche a ses sommets (arête vive entre tranches). Un rayon nul fait un pôle."""
        cx, cz = axis
        rmax = max(r for _, r in profile)
        circ = 2 * math.pi * rmax * (1 + rx) / 2
        tl = [0.0]
        for (y0, r0), (y1, r1) in zip(profile, profile[1:]):
            tl.append(tl[-1] + math.hypot(y1 - y0, r1 - r0))
        # arêtes : bouts gardés et angles vifs du profil
        sharp = []
        if edges_at is None:
            if caps[0] and keep_caps[0] and profile[0][1] > 1e-6:
                sharp.append(tl[0])
            if caps[1] and keep_caps[1] and profile[-1][1] > 1e-6:
                sharp.append(tl[-1])
            for i in range(1, len(profile) - 1):
                d0 = (profile[i][0] - profile[i - 1][0], profile[i][1] - profile[i - 1][1])
                d1 = (profile[i + 1][0] - profile[i][0], profile[i + 1][1] - profile[i][1])
                l0, l1 = math.hypot(*d0), math.hypot(*d1)
                if l0 > 0 and l1 > 0:
                    ca = (d0[0] * d1[0] + d0[1] * d1[1]) / (l0 * l1)
                    if ca < math.cos(math.radians(35)) and not smooth:
                        sharp.append(tl[i])
        else:
            sharp = [tl[i] for i in edges_at]
        ed = (lambda s, t, E=tuple(sharp): min((abs(t - e) for e in E), default=1.0))
        body = Chart(mat, part, dens, ed, "revolution")

        def ring_pts(y, r):
            return [(cx + r * rx * math.cos(2 * math.pi * k / n + seam), y, cz + r * math.sin(2 * math.pi * k / n + seam))
                    for k in range(n)]

        def ring_ids(i, g):
            y, r = profile[i]
            pts = ring_pts(y, r)
            ids = []
            for k in range(n + 1):
                ids.append(body.v(pts[k % n], (circ * k / n, tl[i]), g))
            return ids
        if smooth:
            rows = [ring_ids(i, "s") for i in range(len(profile))]
            bands = list(zip(rows, rows[1:]))
        else:
            bands = [(ring_ids(i, ("b", i)), ring_ids(i + 1, ("b", i))) for i in range(len(profile) - 1)]
        for A, B in bands:
            for k in range(n):
                body.T += [(A[k], A[k + 1], B[k + 1]), (A[k], B[k + 1], B[k])]
        charts = [body]
        for end in (0, 1):
            y, r = profile[0 if end == 0 else -1]
            if not caps[end] or r < 1e-6:
                continue
            R = r * max(rx, 1.0)
            cap = Chart(mat, part, dens if cap_dens is None else cap_dens,
                        (lambda s, t, R=R: R - math.hypot(s - R, t - R)), "bouchon", keep=keep_caps[end])
            pts = ring_pts(y, r)
            c0 = cap.v((cx, y, cz), (R, R), "c")
            ids = [cap.v(p, (p[0] - cx + R, p[2] - cz + R), "c") for p in pts]
            for k in range(n):
                p, q = ids[k], ids[(k + 1) % n]
                cap.T.append((c0, q, p) if end == 0 else (c0, p, q))
            charts.append(cap)
        self.piece(charts)
        return body

    def ellipsoid(self, center, ry, r, mat, part, rings=8, n=12, rx=1.0, dens=1.0):
        cx, cy, cz = center
        prof = [(cy - ry * math.cos(math.pi * i / rings), r * math.sin(math.pi * i / rings)) for i in range(rings + 1)]
        prof[0] = (prof[0][0], 0.0); prof[-1] = (prof[-1][0], 0.0)
        return self.revolve(prof, mat, part, axis=(cx, cz), n=n, smooth=True, caps=(False, False), rx=rx, dens=dens,
                            edges_at=[])

    def loft(self, rings, mat, part, smooth=True, caps=(True, True), keep_caps=(True, True), dens=1.0):
        """Anneaux quelconques (même nombre de points). Carte : s = abscisse le long de l'anneau (ramenée au plus grand
        périmètre), t = distance entre centres d'anneaux."""
        n = len(rings[0])
        per = []
        for ring in rings:
            acc = [0.0]
            for k in range(n):
                acc.append(acc[-1] + math.dist(ring[k], ring[(k + 1) % n]))
            per.append(acc)
        pmax = max(a[-1] for a in per)
        tl = [0.0]
        for r0, r1 in zip(rings, rings[1:]):
            tl.append(tl[-1] + math.dist(centroid(r0), centroid(r1)))
        sharp = []
        if caps[0] and keep_caps[0]:
            sharp.append(0.0)
        if caps[1] and keep_caps[1]:
            sharp.append(tl[-1])
        body = Chart(mat, part, dens, (lambda s, t, E=tuple(sharp): min((abs(t - e) for e in E), default=1.0)), "loft")

        def ring_ids(i, g):
            return [body.v(rings[i][k % n], (pmax * per[i][k] / per[i][-1], tl[i]), g) for k in range(n + 1)]
        if smooth:
            rows = [ring_ids(i, "s") for i in range(len(rings))]
            bands = list(zip(rows, rows[1:]))
        else:
            bands = [(ring_ids(i, ("b", i)), ring_ids(i + 1, ("b", i))) for i in range(len(rings) - 1)]
        for A, B in bands:
            for k in range(n):
                body.T += [(A[k], A[k + 1], B[k + 1]), (A[k], B[k + 1], B[k])]
        charts = [body]
        for end in (0, 1):
            ring = rings[0 if end == 0 else -1]
            if not caps[end]:
                continue
            c = centroid(ring)
            # repère du plan de l'anneau
            e1 = unit(sub(ring[0], c)); nn = unit(cross(sub(ring[0], c), sub(ring[n // 4], c))); e2 = cross(nn, e1)
            loc = [(dot(sub(p, c), e1), dot(sub(p, c), e2)) for p in ring]
            m0 = min(l[0] for l in loc); m1 = min(l[1] for l in loc)
            R = max(math.hypot(*l) for l in loc)
            cap = Chart(mat, part, dens, (lambda s, t, R=R, m0=m0, m1=m1: R - math.hypot(s + m0, t + m1)), "bouchon",
                        keep=keep_caps[end])
            c0 = cap.v(c, (-m0, -m1), "c")
            ids = [cap.v(p, (l[0] - m0, l[1] - m1), "c") for p, l in zip(ring, loc)]
            for k in range(n):
                p, q = ids[k], ids[(k + 1) % n]
                cap.T.append((c0, q, p) if end == 0 else (c0, p, q))
            charts.append(cap)
        self.piece(charts)
        return body

    def slab(self, poly, half, mat, part, x=0.0, dens=1.0, edge_dens=0.5):
        """Plaque (aileron, détente) : polygone dans le plan (y, z), épaisseur 2 x half selon X. Les deux faces
        partagent la même carte (comme les armes du jeu) ; la tranche a sa carte à part."""
        n = len(poly)
        y0 = min(p[0] for p in poly); z0 = min(p[1] for p in poly)

        def edist(s, t, poly=poly, y0=y0, z0=z0):
            py, pz = s + y0, t + z0
            best = 1.0
            for k in range(n):
                ay, az = poly[k]; by, bz = poly[(k + 1) % n]
                dy, dz = by - ay, bz - az
                L2 = dy * dy + dz * dz
                u = max(0.0, min(1.0, ((py - ay) * dy + (pz - az) * dz) / L2)) if L2 else 0.0
                best = min(best, math.hypot(py - ay - u * dy, pz - az - u * dz))
            return best
        face = Chart(mat, part, dens, edist, "plaque")
        for side, rev in ((x + half, False), (x - half, True)):
            c = centroid([(side, y, z) for y, z in poly])
            c0 = face.v(c, (c[1] - y0, c[2] - z0), ("f", side))
            ids = [face.v((side, y, z), (y - y0, z - z0), ("f", side)) for y, z in poly]
            for k in range(n):
                p, q = ids[k], ids[(k + 1) % n]
                face.T.append((c0, q, p) if rev else (c0, p, q))
        rim = Chart(mat, part, edge_dens, (lambda s, t: 0.0), "tranche")
        acc = 0.0
        for k in range(n):
            (ay, az), (by, bz) = poly[k], poly[(k + 1) % n]
            L = math.hypot(by - ay, bz - az)
            f0 = rim.v((x + half, ay, az), (acc, 2 * half), ("e", k)); f1 = rim.v((x + half, by, bz), (acc + L, 2 * half), ("e", k))
            b0 = rim.v((x - half, ay, az), (acc, 0.0), ("e", k)); b1 = rim.v((x - half, by, bz), (acc + L, 0.0), ("e", k))
            rim.T += [(f1, f0, b0), (f1, b0, b1)]
            acc += L
        self.piece([face, rim])
        return face

    # -------------------------------------------------- uv
    def pack(self, W=128, H=128, dmax=320.0, pad=2):
        """Range les cartes dans l'atlas (étagères), à la densité la plus haute possible (au plus dmax px/m)."""
        r = self._try_pack(W, H, dmax, pad)
        if r:
            best = (dmax, r)
        else:
            lo, hi, best = 10.0, dmax, None
            while hi - lo > 0.5:
                mid = (lo + hi) / 2
                r = self._try_pack(W, H, mid, pad)
                if r:
                    best = (mid, r); lo = mid
                else:
                    hi = mid
        if not best:
            raise RuntimeError("les cartes ne tiennent pas dans l'atlas")
        self.density, places = best
        for c, pl in zip(self.charts, places):
            c.place = pl
        self.W, self.H = W, H
        return self.density

    def _try_pack(self, W, H, D, pad):
        items = []
        for i, c in enumerate(self.charts):
            s0, s1, t0, t1 = c.size()
            sc = D * c.dens
            w = max(1, math.ceil((s1 - s0) * sc)); h = max(1, math.ceil((t1 - t0) * sc))
            rot = w > h and w + 2 * pad > W // 2      # carte très large : couchée en hauteur
            if rot:
                w, h = h, w
            items.append((h + 2 * pad, w + 2 * pad, i, sc, s0, t0, rot))
        items.sort(key=lambda it: (-it[0], -it[1]))
        x = y = sh = 0
        out = [None] * len(self.charts)
        for h, w, i, sc, s0, t0, rot in items:
            if w > W:
                return None
            if x + w > W:
                y += sh; x = 0; sh = 0
            if y + h > H:
                return None
            out[i] = (x + pad, y + pad, sc, s0, t0, rot)
            x += w; sh = max(sh, h)
        return out

    def uv_of(self, c, l):
        x0, y0, sc, s0, t0, rot = c.place
        a, b = (l[0] - s0) * sc, (l[1] - t0) * sc
        if rot:
            a, b = b, a
        return ((x0 + a) / self.W, (y0 + b) / self.H)

    # -------------------------------------------------- sortie
    def flatten(self):
        """Sommets, normales (lissées par groupe), uv, triangles, et la carte de chaque triangle."""
        V, UV, G, F, FC = [], [], [], [], []
        for ci, c in enumerate(self.charts):
            base = len(V)
            V += c.P; G += c.G
            UV += [self.uv_of(c, l) for l in c.L]
            for t in c.T:
                F.append((t[0] + base, t[1] + base, t[2] + base)); FC.append(ci)
        acc = {}
        for a, b, d in F:
            n = cross(sub(V[b], V[a]), sub(V[d], V[a]))
            for i in (a, b, d):
                k = (G[i], round(V[i][0], 6), round(V[i][1], 6), round(V[i][2], 6))
                s = acc.setdefault(k, [0.0, 0.0, 0.0])
                s[0] += n[0]; s[1] += n[1]; s[2] += n[2]
        N = [unit(acc[(G[i], round(V[i][0], 6), round(V[i][1], 6), round(V[i][2], 6))]) for i in range(len(V))]
        # sommets jamais utilisés (pôles) : on les garde, normale quelconque
        return V, N, UV, F, FC

    def stats(self):
        V, N, UV, F, FC = self.flatten()
        return len(V), len(F)


# ---------------------------------------------------------------- voxels : occlusion ambiante
class Voxels:
    def __init__(self, V, F, h=0.001, pad=6):
        self.h = h
        xs = [p[0] for p in V]; ys = [p[1] for p in V]; zs = [p[2] for p in V]
        self.o = (min(xs) - pad * h, min(ys) - pad * h, min(zs) - pad * h)
        self.n = (int((max(xs) - min(xs)) / h) + 2 * pad + 1, int((max(ys) - min(ys)) / h) + 2 * pad + 1,
                  int((max(zs) - min(zs)) / h) + 2 * pad + 1)
        nx, ny, nz = self.n
        surf = bytearray(nx * ny * nz)
        for a, b, d in F:
            A, B, D = V[a], V[b], V[d]
            L = max(math.dist(A, B), math.dist(A, D), math.dist(B, D))
            m = max(1, int(L / (0.45 * h)) + 1)
            for i in range(m + 1):
                for j in range(m + 1 - i):
                    u, w = i / m, j / m
                    p = (A[0] + (B[0] - A[0]) * u + (D[0] - A[0]) * w, A[1] + (B[1] - A[1]) * u + (D[1] - A[1]) * w,
                         A[2] + (B[2] - A[2]) * u + (D[2] - A[2]) * w)
                    k = self.idx(p)
                    if k is not None:
                        surf[k] = 1
        # extérieur : remplissage depuis un coin
        ext = bytearray(nx * ny * nz)
        q = deque([0]); ext[0] = 1
        sx, sy = 1, nx
        sz = nx * ny
        while q:
            k = q.popleft()
            x = k % nx; y = (k // nx) % ny; z = k // sz
            for dk, ok in ((-1, x > 0), (1, x < nx - 1), (-sy, y > 0), (sy, y < ny - 1), (-sz, z > 0), (sz, z < nz - 1)):
                if ok:
                    kk = k + dk
                    if not ext[kk] and not surf[kk]:
                        ext[kk] = 1; q.append(kk)
        self.solid = bytearray(1 - e for e in ext)
        self.dirs = self._dirs(24)

    def idx(self, p):
        i = int((p[0] - self.o[0]) / self.h); j = int((p[1] - self.o[1]) / self.h); k = int((p[2] - self.o[2]) / self.h)
        nx, ny, nz = self.n
        if 0 <= i < nx and 0 <= j < ny and 0 <= k < nz:
            return i + nx * (j + ny * k)
        return None

    def is_solid(self, p):
        k = self.idx(p)
        return bool(k is not None and self.solid[k])

    @staticmethod
    def _dirs(m):
        out = []
        ga = math.pi * (3 - math.sqrt(5))
        for i in range(m):
            z = math.sqrt(1 - (i + 0.5) / m)          # répartition en cosinus
            r = math.sqrt(max(0.0, 1 - z * z))
            out.append((r * math.cos(ga * i), r * math.sin(ga * i), z))
        return out

    def ao(self, p, n, radius=0.008, start=1.6):
        """Part des rayons de l'hémisphère bloqués à moins de radius (pondérée par la proximité) : 0 = dégagé."""
        n = unit(n)
        t = unit(cross(n, (0.0, 0.0, 1.0) if abs(n[2]) < 0.9 else (1.0, 0.0, 0.0))); b = cross(n, t)
        h = self.h
        steps = max(2, int(radius / h))
        occ = 0.0
        o = (p[0] + n[0] * start * h, p[1] + n[1] * start * h, p[2] + n[2] * start * h)   # départ décollé de la surface
        for dx, dy, dz in self.dirs:
            d = (t[0] * dx + b[0] * dy + n[0] * dz, t[1] * dx + b[1] * dy + n[1] * dz, t[2] * dx + b[2] * dy + n[2] * dz)
            for s in range(steps):
                dist = 0.5 * h + s * h
                q = (o[0] + d[0] * dist, o[1] + d[1] * dist, o[2] + d[2] * dist)
                if self.is_solid(q):
                    occ += 1.0 - 0.6 * dist / radius
                    break
        return occ / len(self.dirs)


# ---------------------------------------------------------------- texels
class Texel:
    __slots__ = ("x", "y", "chart", "mat", "part", "kind", "p", "n", "s", "t", "edge", "ao", "cav", "texm", "rnd")


def texels(model, V, N, UV, F, FC, vox=None, ao_radius=0.008, cav_radius=0.003):
    """Pour chaque pixel de l'atlas couvert par une carte : ce qu'il représente sur l'objet."""
    W, H = model.W, model.H
    grid = [None] * (W * H)
    for fi, (a, b, d) in enumerate(F):
        c = model.charts[FC[fi]]
        (u0, v0), (u1, v1), (u2, v2) = UV[a], UV[b], UV[d]
        x0, y0, x1, y1, x2, y2 = u0 * W, v0 * H, u1 * W, v1 * H, u2 * W, v2 * H
        den = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if abs(den) < 1e-12:
            continue
        xa, xb = max(0, int(math.floor(min(x0, x1, x2)))), min(W - 1, int(math.ceil(max(x0, x1, x2))))
        ya, yb = max(0, int(math.floor(min(y0, y1, y2)))), min(H - 1, int(math.ceil(max(y0, y1, y2))))
        for py in range(ya, yb + 1):
            for px in range(xa, xb + 1):
                X, Y = px + 0.5, py + 0.5
                w0 = ((y1 - y2) * (X - x2) + (x2 - x1) * (Y - y2)) / den
                w1 = ((y2 - y0) * (X - x2) + (x0 - x2) * (Y - y2)) / den
                w2 = 1 - w0 - w1
                if w0 < -1e-6 or w1 < -1e-6 or w2 < -1e-6:
                    continue
                k = py * W + px
                if grid[k] is None:
                    grid[k] = (FC[fi], fi, w0, w1, w2)
    out = []
    Lall = []
    for c in model.charts:
        Lall += c.L
    for k, g in enumerate(grid):
        if g is None:
            continue
        ci, fi, w0, w1, w2 = g
        a, b, d = F[fi]
        c = model.charts[ci]
        T = Texel()
        T.x, T.y = k % W, k // W
        T.chart, T.mat, T.part, T.kind = ci, c.mat, c.part, c.kind
        T.p = tuple(V[a][i] * w0 + V[b][i] * w1 + V[d][i] * w2 for i in range(3))
        T.n = unit(tuple(N[a][i] * w0 + N[b][i] * w1 + N[d][i] * w2 for i in range(3)))
        T.s = Lall[a][0] * w0 + Lall[b][0] * w1 + Lall[d][0] * w2
        T.t = Lall[a][1] * w0 + Lall[b][1] * w1 + Lall[d][1] * w2
        T.edge = c.edges(T.s, T.t) if c.edges else 1.0
        T.texm = 1.0 / c.place[2]
        T.rnd = hsh(T.x, T.y, 977)
        if vox is not None:
            T.ao = vox.ao(T.p, T.n, ao_radius)
            T.cav = vox.ao(T.p, T.n, cav_radius, start=1.2)
        else:
            T.ao = T.cav = 0.0
        out.append(T)
    return out


def dilate_fill(img, W, H, painted, maxd=4, fill=(38, 36, 34)):
    """Marges anti-bavure du filtrage du jeu : recopie le texel peint le plus proche sur maxd pixels autour des
    cartes ; le reste de l'atlas (inutilisé) prend une couleur unie (bourrage)."""
    dist = [-1] * (W * H)
    q = deque()
    for k in range(W * H):
        if painted[k]:
            dist[k] = 0; q.append(k)
    while q:
        k = q.popleft()
        if dist[k] >= maxd:
            continue
        x, y = k % W, k // W
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            xx, yy = x + dx, y + dy
            if 0 <= xx < W and 0 <= yy < H:
                kk = yy * W + xx
                if dist[kk] < 0:
                    dist[kk] = dist[k] + 1
                    img[kk] = img[k]
                    q.append(kk)
    for k in range(W * H):
        if dist[k] < 0:
            img[k] = fill
    return img


# ---------------------------------------------------------------- fichiers
def write_png(path, rows):
    """rows : lignes de pixels RGB ou RGBA (entiers)."""
    h, w = len(rows), len(rows[0]); ch = len(rows[0][0])
    raw = b"".join(b"\x00" + bytes(max(0, min(255, int(round(c)))) for px in row for c in px) for row in rows)

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6 if ch == 4 else 2, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def write_x(path, V, N, UV, F, name, texture):
    """Même écriture DirectX .x texte que les make_model.py des mods (un maillage, un matériau, une texture)."""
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


# Définitions standard du format DirectX .x (identiques à celles des modèles du jeu et des make_model.py des mods).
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
