"""Gatti, cani e piccioni: dai modelli di Sketchfab (Modelli/animali_esterni/, CC-BY) ai file del gioco.

    python3 Tools/modelli/animali.py            # scrive Resources/Salento/animali/*.bytes e *.png
    python3 Tools/modelli/animali.py prova DIR  # in piu' un foglio di figure per ogni animale

Solo numpy e pillow, niente Blender. Gatto e cane escono con ossa e mosse (le muove Core/Animale.cs: cosi' girano la testa e passano da una
mossa all'altra senza scatti); i piccioni, che sono tanti, con una forma pronta per ogni istante (World/Piccioni.cs). Misure vere, in metri,
muso verso +z, piedi a zero, assi di Unity. Le mosse che nei modelli non c'erano (corsa, gatto sdraiato, cane che annusa, piccione che
cammina e becca) si fanno qui, muovendo le ossa. I mantelli si dipingono in tre dimensioni sul corpo e si cuociono nella texture.
"""
import heapq, io, json, math, os, struct, sys, zipfile
import numpy as np
from PIL import Image, ImageFilter

RADICE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DA = os.path.join(RADICE, "Modelli", "animali_esterni")
A = os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento", "animali")
TIPI = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
QUANTI = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


# ------------------------------------------------------------------ rotazioni
def q2m(q):
    x, y, z, w = q / np.linalg.norm(q)
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def m2q(m):
    t = np.trace(m)
    if t > 0:
        s = math.sqrt(t + 1) * 2
        q = [(m[2, 1] - m[1, 2]) / s, (m[0, 2] - m[2, 0]) / s, (m[1, 0] - m[0, 1]) / s, s / 4]
    else:
        i = int(np.argmax(np.diag(m))); j = (i + 1) % 3; k = (i + 2) % 3
        s = math.sqrt(max(1e-12, m[i, i] - m[j, j] - m[k, k] + 1)) * 2
        q = [0, 0, 0, (m[k, j] - m[j, k]) / s]; q[i] = s / 4; q[j] = (m[j, i] + m[i, j]) / s; q[k] = (m[k, i] + m[i, k]) / s
    q = np.array(q)
    return q / np.linalg.norm(q)


def rot(asse, gradi):
    a = np.array(asse, float); a /= np.linalg.norm(a); g = math.radians(gradi) / 2
    return q2m(np.r_[a * math.sin(g), math.cos(g)])


def porta(a, b):
    """La rotazione più corta che porta la direzione a su b."""
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b); v = np.cross(a, b); c = a @ b
    if np.linalg.norm(v) < 1e-8: return np.eye(3)
    return rot(v, math.degrees(math.atan2(np.linalg.norm(v), c)))


def rigida(m):
    u, _, v = np.linalg.svd(m)
    r = u @ v
    return r if np.linalg.det(r) > 0 else -r


def liscio(x):
    x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)


# ------------------------------------------------------------------ glTF
class Gltf:
    def __init__(s, nome):
        s.z = zipfile.ZipFile(os.path.join(DA, nome + ".zip")); s.g = json.loads(s.z.read("scene.gltf")); s.b = [s.z.read(b["uri"]) for b in s.g["buffers"]]
        s.N = s.g["nodes"]; s.padre = [-1] * len(s.N)
        for i, n in enumerate(s.N):
            for c in n.get("children", []): s.padre[c] = i
        s.ordine = []; da = [i for i in range(len(s.N)) if s.padre[i] < 0]
        while da: i = da.pop(); s.ordine.append(i); da += s.N[i].get("children", [])
        s.nome = {n.get("name"): i for i, n in enumerate(s.N)}
        sk = s.g["skins"][0]; s.J = sk["joints"]; s.IB = s.leggi(sk["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1).astype(float)
        s.P = {}
        for n in s.N:
            if "mesh" not in n: continue
            for p in s.g["meshes"][n["mesh"]]["primitives"]:
                a = p["attributes"]
                if "JOINTS_0" not in a: continue
                w = s.leggi(a["WEIGHTS_0"]).astype(float); w /= w.sum(1, keepdims=True).clip(1e-9)
                s.P[n["name"]] = dict(v=s.leggi(a["POSITION"]).astype(float), uv=s.leggi(a["TEXCOORD_0"]).astype(float) if "TEXCOORD_0" in a else None,
                                      t=s.leggi(p["indices"]).reshape(-1, 3).astype(int), j=s.leggi(a["JOINTS_0"]).astype(int), w=w)
        s.A = {a["name"]: a for a in s.g.get("animations", [])}; s.letti = {}

    def leggi(s, i):
        a = s.g["accessors"][i]; v = s.g["bufferViews"][a["bufferView"]]; t = TIPI[a["componentType"]]; c = QUANTI[a["type"]]
        o = v.get("byteOffset", 0) + a.get("byteOffset", 0); passo = v.get("byteStride", 0); z = np.dtype(t).itemsize * c; b = s.b[v["buffer"]]
        if passo and passo != z: r = np.stack([np.frombuffer(b, t, c, o + k * passo) for k in range(a["count"])])
        else: r = np.frombuffer(b, t, a["count"] * c, o).reshape(a["count"], c)
        if a.get("normalized"): r = r / np.iinfo(t).max
        return r if c > 1 else r[:, 0]

    def immagine(s, k): return Image.open(io.BytesIO(s.z.read(s.g["images"][k]["uri"])))

    def clip(s, pezzo): return next(a for a in s.A if pezzo in a)

    def mondo(s, a=None, t=0.0):
        """Le matrici di tutti i nodi all'istante t della mossa a."""
        L = []
        for n in s.N:
            if "matrix" in n: L.append(np.array(n["matrix"], float).reshape(4, 4).T)
            else: L.append([np.array(n.get("translation", (0, 0, 0)), float), np.array(n.get("rotation", (0, 0, 0, 1)), float), np.array(n.get("scale", (1, 1, 1)), float)])
        if a:
            if a not in s.letti:
                s.letti[a] = [(c["target"]["node"], c["target"]["path"], s.leggi(s.A[a]["samplers"][c["sampler"]]["input"]),
                               s.leggi(s.A[a]["samplers"][c["sampler"]]["output"])) for c in s.A[a]["channels"] if c["target"]["path"] != "weights"]
            for i, cosa, k, v in s.letti[a]:
                f = min(max(int(np.searchsorted(k, t, side="right")) - 1, 0), len(k) - 1); g = min(f + 1, len(k) - 1); u = 0 if g == f else min(max((t - k[f]) / (k[g] - k[f]), 0), 1)
                x, y = v[f].astype(float), v[g].astype(float)
                if cosa == "rotation" and x @ y < 0: y = -y
                if not isinstance(L[i], list): L[i] = [L[i][:3, 3], np.array([0, 0, 0, 1.0]), np.ones(3)]
                L[i][{"translation": 0, "rotation": 1, "scale": 2}[cosa]] = x * (1 - u) + y * u
        W = [None] * len(s.N)
        for i in s.ordine:
            m = L[i]
            if isinstance(m, list): M = np.eye(4); M[:3, :3] = q2m(m[1]) * m[2]; M[:3, 3] = m[0]; m = M
            W[i] = m if s.padre[i] < 0 else W[s.padre[i]] @ m
        return W

    def pelle(s, W, p):
        S = np.stack([W[j] @ b for j, b in zip(s.J, s.IB)])
        return np.einsum("vk,vkij,vj->vi", p["w"], S[p["j"]], np.c_[p["v"], np.ones(len(p["v"]))])[:, :3]


# ------------------------------------------------------------------ meno triangoli
def sfoltisci(V, T, meta, tieni=None):
    """Toglie vertici uno alla volta appoggiandoli su un vicino (errore quadratico): chi resta tiene uv e pesi suoi. Dà i triangoli nuovi."""
    _, primo, di = np.unique(np.round(V, 6), axis=0, return_index=True, return_inverse=True); di = di.ravel(); P = V[primo]; n = len(P)
    T = [list(t) for t in T if len({di[t[0]], di[t[1]], di[t[2]]}) == 3]; vivo = [True] * len(T)
    di_chi = [set() for _ in range(n)]; spigoli = {}
    Q = np.zeros((n, 4, 4))
    for k, t in enumerate(T):
        a, b, c = (di[x] for x in t); m = np.cross(P[b] - P[a], P[c] - P[a]); l = np.linalg.norm(m)
        for x in (a, b, c): di_chi[x].add(k)
        for e in ((a, b), (b, c), (c, a)): spigoli.setdefault(tuple(sorted(e)), []).append(k)
        if l < 1e-14: continue
        p = np.r_[m / l, -m @ P[a] / l]; q = np.outer(p, p) * l
        for x in (a, b, c): Q[x] += q
    for (a, b), ks in spigoli.items():
        if len(ks) != 1: continue                                       # un bordo aperto deve restare dov'è
        t = T[ks[0]]; m = np.cross(P[di[t[1]]] - P[di[t[0]]], P[di[t[2]]] - P[di[t[0]]]); e = P[b] - P[a]; m = np.cross(e, m); l = np.linalg.norm(m)
        if l > 1e-14: p = np.r_[m / l, -m @ P[a] / l]; q = np.outer(p, p) * (e @ e) * 8; Q[a] += q; Q[b] += q
    peso = np.ones(n)
    if tieni is not None:
        for i, x in enumerate(tieni): peso[di[i]] = max(peso[di[i]], x)
    versione = [0] * n

    def prova(a, b):
        h = np.r_[P[b], 1]; return float(h @ (Q[a] + Q[b]) @ h) * peso[a] + 1e-9 * float((P[a] - P[b]) @ (P[a] - P[b]))
    coda = [(prova(a, b), a, b, 0, 0) for e in spigoli for a, b in (e, e[::-1])]; heapq.heapify(coda); restano = sum(vivo)
    while restano > meta and coda:
        _, a, b, va, vb = heapq.heappop(coda)
        if versione[a] != va or versione[b] != vb or versione[a] < 0: continue
        cambi = {}; ok = True; comuni = [k for k in di_chi[a] if any(di[x] == b for x in T[k])]
        if not comuni: continue
        for k in comuni:
            t = T[k]; ia = next(x for x in t if di[x] == a); ib = next(x for x in t if di[x] == b)
            if cambi.setdefault(ia, ib) != ib: ok = False
        va_, vb_ = ({di[x] for k in di_chi[q] for x in T[k]} for q in (a, b))
        if len((va_ & vb_) - {a, b}) > len(comuni): ok = False          # non si chiude un buco
        for k in di_chi[a]:
            if not ok: break
            if k in comuni: continue
            t = T[k]; ia = next(x for x in t if di[x] == a)
            if ia not in cambi: ok = False; break
            p = [P[di[x]] for x in t]; m0 = np.cross(p[1] - p[0], p[2] - p[0]); p[t.index(ia)] = P[b]; m1 = np.cross(p[1] - p[0], p[2] - p[0])
            if m0 @ m1 < 0.2 * np.linalg.norm(m0) * np.linalg.norm(m1): ok = False
        if not ok: continue
        for k in list(di_chi[a]):
            if k in comuni:
                vivo[k] = False; restano -= 1
                for x in T[k]: di_chi[di[x]].discard(k)
            else:
                T[k] = [cambi.get(x, x) for x in T[k]]; di_chi[b].add(k)
        Q[b] += Q[a]; peso[b] = max(peso[a], peso[b]); versione[a] = -1; versione[b] += 1
        for c in {di[x] for k in di_chi[b] for x in T[k]} - {b}:
            heapq.heappush(coda, (prova(b, c), b, c, versione[b], versione[c])); heapq.heappush(coda, (prova(c, b), c, b, versione[c], versione[b]))
    return np.array([t for t, v in zip(T, vivo) if v])


def normali(V, T):
    _, di = np.unique(np.round(V, 5), axis=0, return_inverse=True); di = di.ravel()
    n = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); N = np.zeros((di.max() + 1, 3))
    for k in range(3): np.add.at(N, di[T[:, k]], n)
    N /= np.linalg.norm(N, axis=1, keepdims=True).clip(1e-12)
    return N[di]


# ------------------------------------------------------------------ corpo con le ossa
class Corpo:
    """Ossa con rotazione e posizione nel sistema del modello (metri, muso +z), e quello che serve per metterle in posa."""
    def __init__(s, nomi, padri): s.nomi, s.padri = nomi, padri; s.di = {n: i for i, n in enumerate(nomi)}; s.R = None; s.p = None

    def copia(s): c = Corpo(s.nomi, s.padri); c.R = s.R.copy(); c.p = s.p.copy(); return c

    def sotto(s, i):
        o = [i]
        for k in range(len(s.nomi)):
            if s.padri[k] in o and k not in o: o.append(k)
        return o

    def gira(s, chi, R, perno=None):
        i = s.di[chi]; c = s.p[i].copy() if perno is None else perno; o = s.sotto(i)
        s.R[o] = R @ s.R[o]; s.p[o] = (s.p[o] - c) @ R.T + c

    def sposta(s, chi, d): s.p[s.sotto(s.di[chi])] += d

    def gamba(s, coscia, stinco, piede, meta, verso):
        """Coscia e stinco piegati perché il piede arrivi alla meta, col ginocchio (o il gomito) dalla parte di verso."""
        a, b, c = (s.p[s.di[x]].copy() for x in (coscia, stinco, piede)); l1, l2 = np.linalg.norm(b - a), np.linalg.norm(c - b)
        d = meta - a; L = min(np.linalg.norm(d), (l1 + l2) * 0.999); d /= np.linalg.norm(d); meta = a + d * L
        x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); h = math.sqrt(max(0, l1 * l1 - x * x)); v = verso - d * (verso @ d); v /= np.linalg.norm(v)
        g = a + d * x + v * h; R = s.R[s.di[piede]].copy()
        s.gira(coscia, porta(b - a, g - a)); s.gira(stinco, porta(s.p[s.di[piede]] - s.p[s.di[stinco]], meta - s.p[s.di[stinco]]))
        return R

    def dritto(s, chi, R): s.gira(chi, R @ s.R[s.di[chi]].T)


class Animale:
    def __init__(s, g, uso, scala, gira_muso, base):
        """uso: [(nome del nodo, nome nostro, padre nostro)]; base: la mossa e l'istante della forma a riposo."""
        s.g, s.k = g, scala; s.M = rot((0, 1, 0), 180) if gira_muso else np.eye(3); s.terra = 0.0; s.dx = 0.0; s.dz = 0.0
        s.nodi = [g.nome[n] for n, _, _ in uso]; s.corpo = Corpo([n for _, n, _ in uso], [-1 if p is None else [x[1] for x in uso].index(p) for _, _, p in uso]); s.mosse = []; s.base = base

    def pos(s, v): return (v @ s.M.T) * s.k - np.array([s.dx, s.terra, s.dz])

    def posa(s, a, t):
        W = s.g.mondo(a, t); c = s.corpo.copia() if s.corpo.R is not None else Corpo(s.corpo.nomi, s.corpo.padri)
        c.R = np.stack([s.M @ rigida(W[i][:3, :3]) for i in s.nodi]); c.p = np.stack([s.pos(W[i][:3, 3]) for i in s.nodi]); return c

    def monta(s, pezzi):
        """pezzi: [(nome, triangoli voluti, materiale)] -> una forma sola, coi pesi sulle ossa nostre."""
        W = s.g.mondo(*s.base); Jn = [n for n in s.g.J]; V = []; UV = []; B = []; P = []; T = []; M = []; o = 0
        suo = {}
        for k, j in enumerate(Jn):
            i = j
            while i >= 0 and i not in s.nodi: i = s.g.padre[i]
            suo[k] = s.nodi.index(i) if i >= 0 else 0
        for nome, meta, mat in pezzi:
            p = s.g.P[nome]; v = s.pos(s.g.pelle(W, p)); t = p["t"]
            if meta and meta < len(t): t = sfoltisci(v, t, meta)
            usati = np.unique(t); nuovo = -np.ones(len(v), int); nuovo[usati] = np.arange(len(usati)); w = np.zeros((len(usati), len(s.nodi)))
            for q in range(p["j"].shape[1]): np.add.at(w, (np.arange(len(usati)), [suo[x] for x in p["j"][usati, q]]), p["w"][usati, q])
            i4 = np.argsort(-w, axis=1)[:, :4]; w4 = np.take_along_axis(w, i4, 1); w4 /= w4.sum(1, keepdims=True)
            V.append(v[usati]); UV.append(p["uv"][usati] if p["uv"] is not None else np.zeros((len(usati), 2))); B.append(i4); P.append(w4); T.append(nuovo[t] + o); M.append((nome, mat, o, o + len(usati))); o += len(usati)
        s.V, s.UV, s.B, s.P, s.T, s.pezzi = np.vstack(V), np.vstack(UV) % 1.0000001, np.vstack(B), np.vstack(P), T, M; s.rif = s.posa(*s.base)

    def pelle(s, c):
        R = np.einsum("bij,bkj->bik", c.R, s.rif.R); q = np.einsum("vk,vkij->vij", s.P, R[s.B]); t = c.p - np.einsum("bij,bj->bi", R, s.rif.p)
        return np.einsum("vij,vj->vi", q, s.V) + np.einsum("vk,vki->vi", s.P, t[s.B])

    def mossa(s, nome, pose, al_secondo, gira=True, piedi=None):
        """piedi: le ossa che toccano terra; la velocità è quella dei piedi appoggiati."""
        v = 0.0
        if piedi:
            z = np.array([[c.p[c.di[x]] for x in piedi] for c in pose]); n = len(pose); vel = []
            for q in range(len(piedi)):
                giu = z[:, q, 1] < z[:, q, 1].min() + 0.035 * (z[:, q, 1].max() - z[:, q, 1].min()) + 0.004
                for i in range(n):
                    if giu[i] and giu[(i + 1) % n]: vel.append((z[i, q, 2] - z[(i + 1) % n, q, 2]) * al_secondo)
            v = float(np.median(vel))
        s.mosse.append((nome, pose, al_secondo, gira, v))

    def scrivi(s, nome, punto):
        os.makedirs(A, exist_ok=True); f = io.BytesIO(); w = f.write
        S = np.array([-1, 1, 1.0]); Sm = np.diag(S)                     # da mano destra a mano sinistra

        def testo(x): b = x.encode(); w(bytes([len(b)]) + b)
        w(b"ANIM"); w(struct.pack("<B", len(s.corpo.nomi)))
        for n, p in zip(s.corpo.nomi, s.corpo.padri): testo(n); w(struct.pack("<b", p))

        def locali(c):
            r = []
            for i, p in enumerate(c.padri):
                R, q = (c.R[i], c.p[i]) if p < 0 else (c.R[p].T @ c.R[i], c.p[i] @ c.R[p] - c.p[p] @ c.R[p])
                r.append((m2q(Sm @ R @ Sm), q * S))
            return r
        for q, p in locali(s.rif): w(struct.pack("<7f", *q, *p))
        w(struct.pack("<H", len(s.V))); N = np.zeros_like(s.V)
        for (_, _, a, b), t in zip(s.pezzi, s.T): N[a:b] = normali(s.V, np.vstack(s.T))[a:b]
        for v, n, uv, b, p in zip(s.V * S, N * S, s.UV, s.B, s.P):
            q = np.round(p * 255).astype(int); q[0] += 255 - q.sum(); w(struct.pack("<8f", *v, *n, uv[0], 1 - uv[1])); w(bytes(int(x) for x in b)); w(bytes(int(x) for x in q))
        materiali = sorted({m for _, m, _, _ in s.pezzi}); w(struct.pack("<B", len(materiali)))
        for m in materiali:
            t = np.vstack([t for (_, mm, _, _), t in zip(s.pezzi, s.T) if mm == m])[:, ::-1]; w(struct.pack("<H", len(t))); w(t.astype("<u2").tobytes())
        testo(punto[0]); i = s.rif.di[punto[0]]; w(struct.pack("<3f", *((punto[1] - s.rif.p[i]) @ s.rif.R[i] * S)))
        w(struct.pack("<B", len(s.mosse)))
        for n, pose, fps, gira, vel in s.mosse:
            testo(n); w(struct.pack("<BffH", gira, fps, vel, len(pose)))
            for c in pose:
                for q, p in locali(c): w(struct.pack("<4h3h", *(int(round(x * 32767)) for x in q), *(int(round(x * 10000)) for x in p)))
        with open(os.path.join(A, nome + ".bytes"), "wb") as o: o.write(f.getvalue())
        print(f"{nome}: {len(s.V)} vertici, {sum(len(t) for t in s.T)} triangoli, {len(s.corpo.nomi)} ossa, {f.tell() // 1024} KB; " + ", ".join(f"{n} {len(p) / fps:.2f}s {v:.2f} m/s" for n, p, fps, _, v in s.mosse))


# ------------------------------------------------------------------ corsa
def corsa(a, ferma, n, per, davanti, dietro, schiena, collo, coda, passo, alza, salto, flette, avanti=0.40, muso=9):
    """Il galoppo: le zampe davanti insieme, poi quelle dietro, con la schiena che si chiude e si stende. ferma: la posa in piedi."""
    pose = []
    for k in range(n):
        f = k / n; g = math.tau * f; c = ferma.copia(); stesa = math.cos(g)                          # 1: tutto disteso
        R0 = {x: c.R[c.di[x[2]]].copy() for x in davanti + dietro}; orma = {x: c.p[c.di[x[2]]].copy() for x in davanti + dietro}
        c.sposta(c.nomi[0], np.array([0, salto * (0.5 - 0.5 * math.cos(2 * g)) - salto * 0.6, 0]))
        c.gira(schiena[0], rot((1, 0, 0), flette * (-stesa * 0.9 + 0.25))); c.gira(schiena[1], rot((1, 0, 0), flette * (stesa * 0.55 - 0.1)))
        for x, q in zip(collo, (0.5, 0.5)): c.gira(x, rot((1, 0, 0), flette * q * (-stesa * 0.45) + muso))
        for h, x in enumerate(coda): c.gira(x, rot((1, 0, 0), [16, 8, 4, 2][min(h, 3)] * math.sin(g - 0.7 * h)))
        for lista, fase, fuori in ((davanti, 0.0, avanti), (dietro, 0.5, -0.20)):
            for q, x in enumerate(lista):
                u = (f + fase + q * 0.07) % 1.0                                                        # 0: appena appoggiata davanti
                sta = 0.27
                if u < sta: z = 1 - 2 * u / sta; y = 0.0
                else: h = (u - sta) / (1 - sta); z = -math.cos(math.pi * h); y = math.sin(math.pi * h) ** 0.8
                meta = orma[x] + np.array([-orma[x][0] * 0.35, y * alza, z * passo + fuori * passo])
                c.gamba(*x[:3], meta, np.array([0, 0, x[3]])); c.dritto(x[2], rot((1, 0, 0), (40 * y * (1 if u < 0.8 else -0.3))) @ R0[x])
        c.p[:, 1] -= min(0, min(c.p[c.di[x[2]], 1] - orma[x][1] for x in davanti + dietro)); pose.append(c)
    return pose


# ------------------------------------------------------------------ mantelli
def sfondo(V, UV, T, lato):
    """Per ogni punto della texture, dove sta sul corpo (e se c'è corpo)."""
    M = np.zeros((lato, lato, 3)); C = np.zeros((lato, lato), bool); X = UV[:, 0] * lato; Y = UV[:, 1] * lato
    for a, b, c in T:
        x0, x1 = int(max(0, math.floor(min(X[a], X[b], X[c])))), int(min(lato - 1, math.ceil(max(X[a], X[b], X[c])))); y0, y1 = int(max(0, math.floor(min(Y[a], Y[b], Y[c])))), int(min(lato - 1, math.ceil(max(Y[a], Y[b], Y[c]))))
        d = (X[b] - X[a]) * (Y[c] - Y[a]) - (X[c] - X[a]) * (Y[b] - Y[a])
        if x1 < x0 or y1 < y0 or abs(d) < 1e-9: continue
        g = np.arange(x0, x1 + 1) + 0.5; e = (np.arange(y0, y1 + 1) + 0.5)[:, None]; p = ((g - X[a]) * (Y[c] - Y[a]) - (X[c] - X[a]) * (e - Y[a])) / d; q = ((X[b] - X[a]) * (e - Y[a]) - (g - X[a]) * (Y[b] - Y[a])) / d
        k = (p > -0.02) & (q > -0.02) & (p + q < 1.02); z = V[a] + p[..., None] * (V[b] - V[a]) + q[..., None] * (V[c] - V[a]); M[y0:y1 + 1, x0:x1 + 1][k] = z[k]; C[y0:y1 + 1, x0:x1 + 1] |= k
    return M, C


def allarga(im, C, volte):
    """Riempie attorno ai pezzi col loro colore: di lontano non si vede il nero fra un pezzo e l'altro."""
    im = im.copy(); C = C.copy()
    for _ in range(volte):
        s = np.zeros_like(im); n = np.zeros(C.shape)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): r = np.roll(C, (dx, dy), (0, 1)); s += np.roll(im, (dx, dy), (0, 1)) * r[..., None]; n += r
        k = ~C & (n > 0); im[k] = s[k] / n[k][:, None]; C |= k
    im[~C] = im[C].mean(0); return im


def rumore(P, passo, seme):
    """Rumore liscio in tre dimensioni, da -1 a 1."""
    G = np.random.default_rng(seme).uniform(-1, 1, (32, 32, 32)); q = P / passo + 7.3; i = np.floor(q).astype(int); u = liscio(q - i); r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): r = r + G[(i[..., 0] + a) % 32, (i[..., 1] + b) % 32, (i[..., 2] + c) % 32] * np.abs(1 - a - u[..., 0]) * np.abs(1 - b - u[..., 1]) * np.abs(1 - c - u[..., 2])
    return r


def misto(a, b, k): k = np.clip(k, 0, 1)[..., None]; return a * (1 - k) + np.array(b, float) * k


def png(im, nome, lato=None):
    i = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8))
    if lato and lato != i.size[0]: i = i.resize((lato, lato), Image.LANCZOS)
    i.save(os.path.join(A, nome + ".png"))


# ------------------------------------------------------------------ gatto
def gatto():
    g = Gltf("gatto_somalo"); uso = [("Root_31", "corpo", None), ("SpineRoot_30", "schiena", "corpo"), ("LowerSpine_13", "lombi", "schiena"), ("Butt_12", "bacino", "lombi")]
    for l, s in (("L", "s"), ("R", "d")): n = {"L": ("Hip.L_4", "Thigh.L_3", "Heel.L_2", "Foot.L_33"), "R": ("Hip.R_7", "Thigh.R_6", "Heel.R_5", "Foot.R_34")}[l]; uso += [(n[0], "coscia_" + s, "bacino"), (n[1], "stinco_" + s, "coscia_" + s), (n[2], "garretto_" + s, "stinco_" + s), (n[3], "piede_" + s, "garretto_" + s)]
    uso += [("TailBase_11", "coda1", "bacino"), ("TailBaseMiddle_10", "coda2", "coda1"), ("TailTipMiddle_9", "coda3", "coda2"), ("TailTip_8", "coda4", "coda3"), ("UpperSpine_29", "torace", "schiena"), ("Collarbone_28", "petto", "torace")]
    for l, s, n in (("L", "s", ("UpperArm.L_25", "Arm.L_24", "Paw.L_32")), ("R", "d", ("UpperArm.R_27", "Arm.R_26", "Paw.R_35"))): uso += [(n[0], "braccio_" + s, "petto"), (n[1], "avambraccio_" + s, "braccio_" + s), (n[2], "mano_" + s, "avambraccio_" + s)]
    uso += [("Neck_23", "collo", "petto"), ("Head_22", "testa", "collo"), ("Ear.L_15", "orecchia_s", "testa"), ("Ear.R_17", "orecchia_d", "testa"), ("Eye.L_18", "occhio_s", "testa"), ("Eye.R_19", "occhio_d", "testa")]
    a = Animale(g, uso, 0.143, True, (g.clip("Idle"), 0.0)); W = g.mondo(*a.base); corpo = a.pos(g.pelle(W, g.P["Object_15"]))
    a.terra = corpo[:, 1].min(); a.dz = (a.pos(W[g.nome["Foot.L_33"]][:3, 3])[2] + a.pos(W[g.nome["Paw.L_32"]][:3, 3])[2]) / 2; a.dx = a.pos(W[g.nome["Collarbone_28"]][:3, 3])[0]
    occhi = [("Object_8", 110, 0), ("Object_9", 24, 0), ("Object_12", 110, 0), ("Object_13", 24, 0)]; a.monta([("Object_15", 1900, 0), ("Object_18", 90, 0)] + occhi)
    # coda da gatto di strada, non da somalo: più sottile
    c = a.rif; coda = [c.p[c.di[f"coda{i}"]] for i in (1, 2, 3, 4)]; coda.append(coda[-1] * 2 - coda[-2])
    w = sum((a.P * (a.B == c.di[f"coda{i}"])).sum(1) for i in (1, 2, 3, 4)); q = a.V.copy(); d = np.full(len(q), 1e9); vicino = q.copy()
    for p0, p1 in zip(coda, coda[1:]):
        u = np.clip((q - p0) @ (p1 - p0) / ((p1 - p0) @ (p1 - p0)), 0, 1.6 if p1 is coda[-1] else 1)[:, None]; r = p0 + u * (p1 - p0); e = np.linalg.norm(q - r, axis=1); k = e < d; d[k] = e[k]; vicino[k] = r[k]
    a.V = q + (vicino - q) * (w * 0.45)[:, None]
    tutte = {k: next(x for x in g.A if x.endswith(k) or k in x) for k in ("WalkClean", "SitDown", "SittingIdle", "StandUp")}; tutte["Idle"] = next(x for x in g.A if x.endswith("Idle") and "Sitting" not in x)
    dur = lambda k: max(float(g.leggi(x["input"]).max()) for x in g.A[tutte[k]]["samplers"])

    def clip(k, fps, gira): D = dur(k); n = max(2, round(D * fps)); return [a.posa(tutte[k], D * i / (n if gira else n - 1)) for i in range(n)], (n if gira else n - 1) / D
    zampe = ["mano_s", "mano_d", "piede_s", "piede_d"]
    p, f = clip("Idle", 8, True); ferma = p[0]; a.mossa("fermo", p, f)
    p, f = clip("WalkClean", 15, True); a.mossa("passo", p, f, piedi=zampe)
    D1 = [("braccio_s", "avambraccio_s", "mano_s", -1), ("braccio_d", "avambraccio_d", "mano_d", -1)]; D2 = [("stinco_s", "garretto_s", "piede_s", -1), ("stinco_d", "garretto_d", "piede_d", -1)]
    base = ferma.copia()
    for x, q in (("coda1", -62), ("coda2", -38), ("coda3", -22), ("coda4", 18)): base.gira(x, rot((1, 0, 0), q))
    a.mossa("corsa", corsa(a, base, 12, 1, D1, D2, ("lombi", "torace"), ("collo", "testa"), ("coda1", "coda2", "coda3", "coda4"), 0.15, 0.07, 0.035, 20), 12 / 0.34, piedi=zampe)
    p, f = clip("SitDown", 15, False); a.mossa("siede", p, f, False)
    p, f = clip("SittingIdle", 8, True); a.mossa("seduto", p, f)
    p, f = clip("StandUp", 15, False); a.mossa("alza", p, f, False)
    a.ferma, a.zampe = ferma, (D1, D2)
    sdraia = []
    for i in range(16):
        r = math.sin(math.tau * i / 16); c = ferma.copia(); orma = {x: c.p[c.di[x[2]]].copy() for x in D1 + D2}; R0 = {x: c.R[c.di[x[2]]].copy() for x in D1 + D2}
        c.sposta("corpo", np.array([0, -0.128 + r * 0.0012, 0])); c.gira("lombi", rot((1, 0, 0), -12)); c.gira("bacino", rot((1, 0, 0), -14)); c.gira("torace", rot((1, 0, 0), -4 + r * 0.5)); c.gira("collo", rot((1, 0, 0), 24)); c.gira("testa", rot((1, 0, 0), -12))
        tronco = sum((a.P * (a.B == c.di[x])).sum(1) for x in ("schiena", "lombi", "bacino", "torace")) > 0.75
        c.sposta("corpo", np.array([0, 0.004 + 0.0012 * r - a.pelle(c)[tronco, 1].min(), 0]))
        for x in D1: z = orma[x]; c.gamba(*x[:3], np.array([z[0] * 0.7, z[1] + 0.004, z[2] + 0.055]), np.array([0, 0.15, -1])); c.dritto(x[2], R0[x])
        for q, x in zip("sd", D2):
            z = orma[x]; l = math.copysign(1, z[0]); c.gira("coscia_" + q, rot((1, 0, 0), -58)); c.gamba(*x[:3], np.array([z[0] + l * 0.022, z[1] + 0.004, z[2] + 0.085]), np.array([0, 0.1, -1])); c.dritto(x[2], R0[x])
        b0 = c.p[c.di["coda1"]]; via = [b0 + [0.01, -0.035, -0.055], b0 * [0, 0, 1] + [0.085, 0.022, -0.06], b0 * [0, 0, 1] + [0.125, 0.020, 0.04], b0 * [0, 0, 1] + [0.118 + 0.006 * r, 0.022, 0.13]]
        for h, x in enumerate(("coda1", "coda2", "coda3", "coda4")):                                  # la coda gira attorno al fianco, per terra
            k = c.di[x]; ora = (c.p[c.di[f"coda{h + 2}"]] - c.p[k]) if h < 3 else c.p[k] - c.p[c.di["coda3"]]; c.gira(x, porta(ora, via[h] - c.p[k]))
        sdraia.append(c)
    a.mossa("sdraiato", sdraia, 16 / 3.2)
    return a


def mantelli_gatto(a):
    lato = 512; im = np.asarray(a.g.immagine(0).convert("RGB").resize((lato, lato), Image.LANCZOS), float); n = a.pezzi[1][3]; T = np.vstack(a.T[:2]); M, C = sfondo(a.V, a.UV, T, lato)
    L = im @ [0.3, 0.59, 0.11]; scuro = 1 - liscio((L - 25) / 90); chiaro = liscio((L - 120) / 90)                    # il disegno del somalo: muso, schiena, punte
    c = a.rif; testa, petto, bacino = (c.p[c.di[x]] for x in ("testa", "petto", "bacino")); x, y, z = M[..., 0], M[..., 1], M[..., 2]; onda = rumore(M, 0.03, 1); fine = rumore(M, 0.006, 2)
    muso = liscio((z - testa[2] - 0.02) / 0.03); pancia = liscio((0.155 - y + np.abs(onda) * 0.01) / 0.03) * (np.abs(x) < 0.07) * (z < testa[2] - 0.01) * (y > 0.10)
    w = np.zeros((lato, lato))
    coda = [c.p[c.di[f"coda{i}"]] for i in (1, 2, 3, 4)]; lungo = np.full((lato, lato), 1e9); dcoda = lungo.copy(); s = 0
    for p0, p1 in zip(coda, coda[1:] + [coda[-1] * 2 - coda[-2]]):
        u = np.clip((M - p0) @ (p1 - p0) / ((p1 - p0) @ (p1 - p0)), 0, 1.6); d = np.linalg.norm(M - p0 - u[..., None] * (p1 - p0), axis=2); k = d < dcoda; dcoda[k] = d[k]; l = np.linalg.norm(p1 - p0); lungo[k] = (s + u * l)[k]; s += l
    e_coda = (z < bacino[2] - 0.05) & (y > 0.16); zampa = y < 0.13
    grana = 1 + 0.07 * fine + 0.05 * onda
    strisce = np.where(e_coda, np.sin(lungo / 0.021 * math.tau), np.where(zampa, np.sin(y / 0.026 * math.tau + onda), np.sin((z + 0.25 * np.abs(x)) / 0.033 * math.tau + onda * 2.6)))
    strisce = liscio((strisce + 0.1) / 1.0) * np.clip(0.72 + 0.55 * rumore(M, 0.022, 9), 0.15, 1) * (1 - muso) * np.where(zampa | e_coda, 0.75, liscio((y - 0.12) / 0.05)); dorso = liscio((0.014 - np.abs(x + 0.004 * onda)) / 0.01) * (y > 0.2) * (z < testa[2])
    segni = np.clip(strisce + dorso + scuro * muso * 0.8, 0, 1)
    punte = liscio((0.028 - y) / 0.01)                                                                                # calzini
    rosa = np.array([196, 138, 128.0]); naso = (z > testa[2] + 0.085) & (np.abs(x) < 0.008) & (np.abs(y - testa[1] + 0.012) < 0.010); orecchio = np.zeros((lato, lato), bool)
    fogli = {}
    b = misto(np.broadcast_to([142, 124, 100.0], im.shape), [70, 60, 50], segni * 0.85); b = misto(b, [205, 196, 182], np.maximum(pancia * 0.8, chiaro * muso)); fogli["soriano"] = (b, (126, 140, 62))
    b = misto(np.broadcast_to([206, 138, 78.0], im.shape), [160, 88, 42], segni * 0.85); b = misto(b, [238, 226, 208], np.maximum.reduce([pancia, punte, chiaro * muso])); fogli["rosso"] = (b, (176, 132, 48))
    fogli["nero"] = (misto(np.broadcast_to([34, 32, 33.0], im.shape), [52, 46, 42], onda * 0.5 + 0.2), (182, 160, 50))
    k = liscio((onda * 0.02 + y - 0.205 - 0.03 * (z > testa[2] + 0.055)) / 0.006) * (1 - liscio((0.012 - np.abs(x)) / 0.006) * (z > testa[2] + 0.03)); k = np.maximum(k, e_coda); fogli["bianco_nero"] = (misto(np.broadcast_to([232, 228, 220.0], im.shape), [38, 36, 38], k), (120, 150, 88))
    for nome, (b, occhio) in fogli.items():
        b = b * grana[..., None]; b = misto(b, rosa, naso * 0.9); b = allarga(b, C, 12)
        b[-24:, :24] = occhio; b[-24:, 24:48] = (18, 16, 16); png(b, "gatto_" + nome, 256)
    for nome, _, p, q in a.pezzi[2:]: a.UV[p:q] = ((36 if nome in ("Object_9", "Object_13") else 12) / lato, 1 - 12 / lato)


# ------------------------------------------------------------------ cane
NUCA = (0.560, 0.390)                       # dove il collare dipinto passa in cima al collo: y e z. Da qui in su la pelle segue solo l'osso "collo"
ANELLO = (0.011, 0.0018)                    # raggio, e mezzo spessore del filo
METALLO = 24                                # lato del quadratino di metallo nella texture da 512


def anello(a):
    """L'anello di metallo in cima al collare, dove si aggancia il guinzaglio: ritto, attraverso la fettuccia."""
    r, f = ANELLO; n = 10; V = []; T = []
    for i in range(n):
        g = math.tau * i / n; su = np.array([math.sin(g), math.cos(g), 0]); c = np.array([0, NUCA[0] + r - 0.003, NUCA[1]]) + su * r
        for x, z in ((1, 0), (0, 1), (-1, 0), (0, -1)): V.append(c + su * f * x + np.array([0, 0, f * z]))
        for q in range(4): j, k = (i + 1) % n * 4, (q + 1) % 4; T += [(i * 4 + q, i * 4 + k, j + q), (i * 4 + k, j + k, j + q)]
    V, T = np.array(V), np.array(T); c0 = np.array([0, NUCA[0] + r - 0.003, NUCA[1]]); t = T[0]; m = np.cross(V[t[1]] - V[t[0]], V[t[2]] - V[t[0]])
    if m @ (V[t].mean(0) - c0 - (V[0] - c0) * r / np.linalg.norm(V[0] - c0)) < 0: T = T[:, ::-1]
    o = len(a.V); B = np.zeros((len(V), 4), int); B[:] = a.corpo.di["collo"]; P = np.zeros((len(V), 4)); P[:, 0] = 1
    a.V = np.vstack([a.V, V]); a.UV = np.vstack([a.UV, np.full((len(V), 2), -1.0)]); a.B = np.vstack([a.B, B]); a.P = np.vstack([a.P, P]); a.T.append(T + o); a.pezzi.append(("anello", 0, o, o + len(V)))


def cane():
    g = Gltf("cane_lamps"); uso = [("Bone_01", "corpo", None), ("Pelvis_02", "bacino", "corpo"), ("Spine_03", "schiena", "bacino"), ("Chest_04", "petto", "schiena"), ("Neck_05", "collo", "petto"), ("Head_06", "testa", "collo"), ("Jaw_07", "bocca", "testa"), ("Ear.L_08", "orecchia_s", "testa"), ("Ear.R_09", "orecchia_d", "testa")]
    for s, n in (("s", ("UpperArm.L_010", "LowerArm.L_011", "Hand.L_012", "Finger.L_013")), ("d", ("UpperArm.R_014", "LowerArm.R_015", "Hand.R_00", "Finger.R_016"))): uso += [(n[0], "braccio_" + s, "petto"), (n[1], "avambraccio_" + s, "braccio_" + s), (n[2], "polso_" + s, "avambraccio_" + s), (n[3], "mano_" + s, "polso_" + s)]
    for s, n in (("s", ("Thigh.L_020", "Calf.L_021", "Foot.L_022", "Toes.L_023")), ("d", ("Thigh.R_024", "Calf.R_025", "Foot.R_026", "Toes.R_027"))): uso += [(n[0], "coscia_" + s, "bacino"), (n[1], "stinco_" + s, "coscia_" + s), (n[2], "garretto_" + s, "stinco_" + s), (n[3], "piede_" + s, "garretto_" + s)]
    uso += [("Tail1_017", "coda1", "bacino"), ("Tail2_018", "coda2", "coda1"), ("Tail3_019", "coda3", "coda2")]
    m = list(g.A)[0]; a = Animale(g, uso, 0.335, False, (m, 6.0)); W = g.mondo(*a.base); v = a.pos(g.pelle(W, g.P["Object_9"])); a.terra = v[:, 1].min(); a.dz = a.pos(W[g.nome["Spine_03"]][:3, 3])[2]
    a.monta([("Object_9", 2600, 0), ("Object_10", 0, 1)])
    anello(a)
    def clip(t0, t1, fps, gira): n = max(2, round((t1 - t0) * fps)); return [a.posa(m, t0 + (t1 - t0) * i / (n if gira else n - 1)) for i in range(n)], (n if gira else n - 1) / (t1 - t0)
    zampe = ["mano_s", "mano_d", "piede_s", "piede_d"]
    p, f = clip(5.70, 8.20, 10, True); a.mossa("fermo", p, f); ferma = p[0]
    p, f = clip(8.333, 9.708, 15, True); a.mossa("passo", p, f, piedi=zampe)
    p, f = clip(9.792, 11.167, 15, True); a.mossa("trotto", p, f, piedi=zampe)
    p, f = clip(0.30, 5.30, 10, True); a.mossa("seduto", p, f)
    annusa = []
    for i in range(18):
        t = math.tau * i / 18; c = ferma.copia(); D1 = [("braccio_s", "avambraccio_s", "polso_s"), ("braccio_d", "avambraccio_d", "polso_d")]; orma = [c.p[c.di[x[2]]].copy() for x in D1]; R0 = [c.R[c.di[x[2]]].copy() for x in D1]
        c.gira("petto", rot((1, 0, 0), 20)); c.gira("collo", rot((0, 1, 0), 9 * math.sin(t)) @ rot((1, 0, 0), 48 + 3 * math.sin(2 * t))); c.gira("testa", rot((1, 0, 0), 4 + 4 * math.sin(3 * t)))
        for x, o, r in zip(D1, orma, R0): c.gamba(*x, o, np.array([0, 0, -1.0])); c.dritto(x[2], r)
        c.gira("coda1", rot((0, 1, 0), 12 * math.sin(3 * t))); annusa.append(c)
    a.mossa("annusa", annusa, 18 / 2.4)
    D1 = [("braccio_s", "avambraccio_s", "polso_s", -1), ("braccio_d", "avambraccio_d", "polso_d", -1)]; D2 = [("coscia_s", "stinco_s", "garretto_s", 1), ("coscia_d", "stinco_d", "garretto_d", 1)]
    base = ferma.copia()
    for x, q in (("coda1", 55), ("coda2", 10), ("coda3", 10)): base.gira(x, rot((1, 0, 0), q))
    a.mossa("corsa", corsa(a, base, 12, 1, D1, D2, ("bacino", "petto"), ("collo", "testa"), ("coda1", "coda2", "coda3"), 0.19, 0.10, 0.045, 10, 0.75, -4), 12 / 0.40, piedi=["polso_s", "polso_d", "garretto_s", "garretto_d"])
    return a


def mantelli_cane(a):
    lato = 512; im = np.asarray(a.g.immagine(0).convert("RGB").resize((lato, lato), Image.LANCZOS), float); M, C = sfondo(a.V, a.UV, a.T[0], lato); L = im @ [0.3, 0.59, 0.11]
    q = METALLO; libero = next((x, y) for y in range(0, lato - q, 4) for x in range(0, lato - q, 4) if not C[y:y + q, x:x + q].any()); k = a.pezzi[-1]; a.UV[k[2]:k[3]] = (np.array(libero) + q / 2) / lato
    pelo = (np.abs(im - [180, 150, 103]).max(2) < 62)   # non naso, collare, bocca, zampe sotto
    pelo = np.asarray(Image.fromarray((pelo * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), float) / 255; ombra = np.clip(L / 150, 0.55, 1.25)
    c = a.rif; testa, petto, bacino = (c.p[c.di[x]] for x in ("testa", "petto", "bacino")); x, y, z = M[..., 0], M[..., 1], M[..., 2]; onda = rumore(M, 0.09, 3); fine = rumore(M, 0.012, 4)
    grana = (ombra * (1 + 0.06 * fine))[..., None]; fogli = {}
    collare = (im[..., 0] > im[..., 1] * 1.6) & (im[..., 1] < 62) & (im[..., 0] > 40) & (np.abs(z - c.p[c.di["collo"]][2]) < 0.16); tinte = dict(miele=(168, 30, 28), macchiato=(40, 74, 150), nero_focato=(176, 120, 34))
    sotto = liscio((0.20 - y + onda * 0.03) / 0.05) * (z < petto[2] + 0.05); calzini = liscio((0.09 - y + onda * 0.02) / 0.02)
    b = np.broadcast_to([196, 152, 98.0], im.shape); b = misto(b, [226, 200, 160], np.maximum(sotto, calzini) * 0.8); b = misto(b, [162, 112, 66], liscio((y - 0.40 + onda * 0.04) / 0.08) * 0.6); fogli["miele"] = (b, (196, 156, 104), None)
    macchia = liscio((rumore(M * [0.6, 1, 1], 0.16, 11) + 0.05) / 0.05); macchia = np.where(z > testa[2] - 0.03, liscio((np.abs(x) - 0.02 - 0.01 * onda) / 0.01) * liscio((testa[2] + 0.13 - z) / 0.02), macchia * liscio((y - 0.14) / 0.05))
    fogli["macchiato"] = (misto(np.broadcast_to([226, 220, 208.0], im.shape), [72, 50, 38], macchia), (214, 206, 194), None)
    focato = np.maximum.reduce([liscio((0.13 - y + 0.02 * onda) / 0.03), liscio((z - testa[2] - 0.09) / 0.03) * (y < testa[1] + 0.02), liscio((0.03 - np.hypot(np.abs(x) - 0.05, y - petto[1] + 0.05)) / 0.02) * (z > petto[2] + 0.06)])
    fogli["nero_focato"] = (misto(np.broadcast_to([44, 40, 40.0], im.shape), [152, 96, 54], focato), (46, 42, 42), None)
    for nome, (b, carta, _) in fogli.items():
        b = misto(im, [0, 0, 0], np.zeros(pelo.shape)) * (1 - pelo[..., None]) + b * grana * pelo[..., None]; b[collare] = np.array(tinte[nome]) * (L[collare] / L[collare].mean())[:, None].clip(0.6, 1.5); b = allarga(b, C, 10); b[libero[1]:libero[1] + q, libero[0]:libero[0] + q] = (172, 172, 168); png(b, "cane_" + nome, 256)
    f = np.asarray(a.g.immagine(2).convert("RGBA").resize((128, 128), Image.LANCZOS), float).copy(); f[..., :3] = 255 * (0.82 + 0.18 * f[..., 3:] / 255); Image.fromarray(f.clip(0, 255).astype(np.uint8)).save(os.path.join(A, "cane_ciuffi.png"))


# ------------------------------------------------------------------ piccione
def piccione():
    """Due modelli: uno bello da vedere a terra, uno con le ali che battono. Ogni istante è una forma intera."""
    t = Gltf("piccione_terra"); v = Gltf("piccione_volo"); pt, pv = t.P["Object_7"], v.P["Object_144"]; at = list(t.A)[0]
    lungo = lambda V: V[:, 2].max() - V[:, 2].min()
    W = t.mondo(at, 0); V0 = t.pelle(W, pt); k = 0.335 / lungo(V0); T = sfoltisci(V0 * k, pt["t"], 760); us = np.unique(T); nuovo = -np.ones(len(V0), int); nuovo[us] = np.arange(len(us)); T = nuovo[T]
    q = dict(v=pt["v"][us], uv=pt["uv"][us], j=pt["j"][us], w=pt["w"][us]); nomi = {n.split("SHJnt")[0]: i for n, i in t.nome.items() if n and "SHJnt" in n and "_end" not in n}
    terra = V0[:, 1].min() * k; mosse = []

    def posa(beccata=0.0, avanti=0.0, passi=None):
        """beccata 0-1: il becco a terra; avanti: di quanto la testa sta davanti al corpo (il cenno dei piccioni)."""
        W = [None if w is None else w.copy() for w in t.mondo(at, 0)]; figli = {}
        for i, p in enumerate(t.padre): figli.setdefault(p, []).append(i)

        def sotto(i): o = [i]; [o.extend(sotto(c)) for c in figli.get(i, [])]; return o

        def gira(i, R, perno=None):
            c = W[i][:3, 3].copy() if perno is None else perno
            for o in sotto(i): W[o][:3, :3] = R @ W[o][:3, :3]; W[o][:3, 3] = R @ (W[o][:3, 3] - c) + c
        r = nomi["Chicken_ROOT"]; anche = (W[nomi["Chicken_l_Leg_Hip"]][:3, 3] + W[nomi["Chicken_r_Leg_Hip"]][:3, 3]) / 2
        zampe = [nomi["Chicken_l_Leg_Hip"], nomi["Chicken_r_Leg_Hip"]]; tieni = {o: W[o].copy() for z in zampe for o in sotto(z)}
        if beccata: gira(r, rot((1, 0, 0), 40 * beccata), anche)
        for o, w in tieni.items(): W[o] = w
        collo = [nomi[x] for x in ("Chicken_Chest_01_03", "Chicken_Neck_01_01", "Chicken_Neck_01_02", "Chicken_Neck_01_03")]
        for i, a_ in zip(collo, (30, 28, 24, -24)): gira(i, rot((1, 0, 0), a_ * beccata))
        for i, a_ in zip(collo, (16, 8, -6, -18)): gira(i, rot((1, 0, 0), a_ * avanti))
        for z, lato in zip(zampe, "lr"):
            if passi is None: continue
            s, su = passi[lato]; gira(z, rot((1, 0, 0), -s * 30)); c = nomi[f"Chicken_{lato}_Leg_Ankle"]; gira(nomi[f"Chicken_{lato}_Leg_Knee"], rot((1, 0, 0), su * 48)); gira(c, rot((1, 0, 0), s * 30 - su * 48 + su * 35))
        V = t.pelle(W, q) * k; V[:, 1] -= terra
        if passi is not None: V[:, 1] -= V[:, 1].min()
        return V
    mosse.append(("fermo", [posa(0, 0.0)], 1, True, 0.0)); pose = []
    for i in range(12):
        f = i / 12; zampe = {}
        for lato, d in (("l", 0.0), ("r", 0.5)):
            u = (f + d) % 1; zampe[lato] = (1 - 2 * u / 0.6, 0.0) if u < 0.6 else (-math.cos(math.pi * (u - 0.6) / 0.4), math.sin(math.pi * (u - 0.6) / 0.4))
        m = (2 * f) % 1; pose.append(posa(0.06, -0.5 + 1.5 * (liscio(m / 0.3) if m < 0.3 else 1 - (m - 0.3) / 0.7), zampe))
    gamba = (W[nomi["Chicken_l_Leg_Hip"]][1, 3] * k - terra); passo = 2 * math.sin(math.radians(30)) * gamba / 0.6; mosse.append(("passo", pose, 12 / 0.52, True, passo / 0.52))
    b = [0, 0.35, 0.8, 1, 0.82, 1, 0.9, 0.55, 0.2, 0.0]; mosse.append(("becca", [posa(x, 0.0) for x in b], 14, False, 0.0))
    # volo
    V0 = v.pelle(v.mondo(v.clip("Gliding"), 0), pv); kv = 0.34 / lungo(V0); Tv = pv["t"]; giu = v.pelle(v.mondo(v.clip("Idle"), 0), pv)[:, 1].min() * kv
    def vola(c, ts): a_ = v.clip(c); r = [v.pelle(v.mondo(a_, x), pv) * kv for x in ts]; return [x - [0, giu, 0] for x in r]
    volo = [("batte", vola("Flapping", np.arange(10) * 0.04), 25, True, 0.0), ("plana", vola("Gliding", [0.0]), 1, True, 0.0), ("parte", vola("Takeoff", np.arange(0.12, 1.0, 0.055)), 24, False, 0.0), ("posa", vola("Landing", np.arange(0.75, 1.72, 0.065)), 20, False, 0.0)]
    im = np.asarray(t.immagine(0).convert("RGB").resize((512, 512), Image.LANCZOS), float); L = im @ [0.3, 0.59, 0.11]; C = L > 6; g = im.max(2) - im.min(2); rosse = (im[..., 0] > im[..., 1] * 1.7) & (im[..., 0] > 45)
    im[rosse] = im[rosse] * [1.5, 1.25, 1.25] + [14, 8, 8]; vivo = np.maximum(liscio((g - 45) / 40), rosse)[..., None]; grigio = np.clip(L * 1.45 + 12, 0, 255)[..., None] * np.array([0.93, 0.98, 1.06]); png(allarga(grigio * (1 - vivo) + im * 1.15 * vivo, C, 14), "piccione_grigio", 256)
    scuro = np.clip(L * 0.85 + 10, 0, 255)[..., None] * np.array([0.98, 0.98, 1.04]); png(allarga(scuro * (1 - vivo) + im * vivo, C, 14), "piccione_scuro", 256)
    iv = np.asarray(v.immagine(0).convert("RGB").resize((256, 256), Image.LANCZOS), float); vv = liscio((iv.max(2) - iv.min(2) - 45) / 40)[..., None]; lv = iv @ [0.3, 0.59, 0.11]
    for n, m, o in (("grigio", 0.66, 4), ("scuro", 0.38, 10)): png((lv * m + o)[..., None] * np.array([0.93, 0.98, 1.06]) * (1 - vv) + iv * vv, "piccione_volo_" + n, 256)
    f = io.BytesIO(); w = f.write; S = np.array([-1, 1, 1.0]); w(b"PICC"); forme = [(q["uv"], T, mosse), (pv["uv"], Tv, volo)]; w(struct.pack("<B", len(forme)))
    for uv, tr, mm in forme:
        w(struct.pack("<HH", len(uv), len(tr))); u = uv % 1.0000001; w(np.c_[u[:, 0], 1 - u[:, 1]].astype("<f4").tobytes()); w(tr[:, ::-1].astype("<u2").tobytes()); w(struct.pack("<B", len(mm)))
        for n, pose, fps, gira, vel in mm:
            w(bytes([len(n)]) + n.encode()); w(struct.pack("<BffH", gira, fps, vel, len(pose)))
            for V in pose: w(np.round(V * S * 10000).astype("<i2").tobytes()); w(np.round(normali(V, tr) * S * 127).astype("i1").tobytes())
    with open(os.path.join(A, "piccione.bytes"), "wb") as o: o.write(f.getvalue())
    print(f"piccione: a terra {len(T)} triangoli, in volo {len(Tv)}, {sum(len(x[1]) for _, _, mm in forme for x in mm)} forme, {f.tell() // 1024} KB; passo {mosse[1][4]:.2f} m/s")
    return forme


if __name__ == "__main__":
    os.makedirs(A, exist_ok=True); g = gatto(); mantelli_gatto(g); g.scrivi("gatto", ("collo", g.rif.p[g.rif.di["collo"]]))
    c = cane(); mantelli_cane(c); c.scrivi("cane", ("collo", np.array([0, NUCA[0] + 2 * ANELLO[0] - 0.003, NUCA[1]])))
    p = piccione()
    if len(sys.argv) > 2 and sys.argv[1] == "prova":
        import pickle
        with open(os.path.join(sys.argv[2], "animali.pkl"), "wb") as o: pickle.dump(dict(gatto=[g.UV, g.T, [(n, [g.pelle(x) for x in pp], f, v) for n, pp, f, _, v in g.mosse]], cane=[c.UV, c.T, [(n, [c.pelle(x) for x in pp], f, v) for n, pp, f, _, v in c.mosse]], piccione=p), o)
