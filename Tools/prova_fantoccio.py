"""
Il corpo che cade per conto suo (Core/Fantoccio.Conti.cs), senza Unity: i conti veri del gioco, compilati qui, e il corpo vero di un passante.

    bash Tools/librerie_unity.sh                              # una volta per sessione
    python3 Tools/prova_fantoccio.py [uscita.npz] [scena]     # senza scena: tutte, solo i numeri

Stampa quanto la pelle entra nel suolo e nelle cose, quando si ferma, quanto trema alla fine, quanto corre al massimo. Nel file: vertici (x a destra,
y su, z avanti) e le scatole del mondo. I personaggi sono in Git LFS. FPS=20 per provare un telefono lento.
"""
import os, re, sys
from multiprocessing import Pool

import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import fbx_corpo as F
import prova_movenze as P

T = open(os.path.join(P.CORE, "Fantoccio.Conti.cs"), encoding="utf-8").read()
OSSA = re.findall(r'"(DEF-[^"]+)"', T)
OSSA, MISURE = OSSA[:14], OSSA[14:21]
# come ci si rialza: i numeri sono quelli di Core/Fantoccio.cs
NUM = {k: float(v) for k, v in re.findall(r"(\w+) = (-?[\d.]+)f", open(os.path.join(P.CORE, "Fantoccio.cs"), encoding="utf-8").read())}
FPS = int(os.environ.get("FPS", 60))


def scala(n=9, alto=0.17, lungo=0.30, da=-0.15):
    """Uno che sta in cima: i gradini scendono davanti a lui (z avanti)."""
    h = n * alto
    out = [((0, h / 2 - 5, da - 2), (3, h / 2 + 5, 2))]
    for i in range(n - 1):
        y = h - (i + 1) * alto
        out.append(((0, y / 2 - 5, da + (i + 0.5) * lungo), (3, y / 2 + 5, lungo / 2)))
    return h, out


H, GRADINI = scala()
# vel: a che velocità cammina o corre; morto; colpi: istante, che cosa, numeri
SCENE = {
    "sparo": dict(colpi=[(0, "U", (0.05, 1.3, 0.1, 0, 4, -55))]),
    "spalle": dict(vel=1.4, colpi=[(0, "U", (0.0, 1.35, -0.1, 0, 0, 60))]),
    "corsa": dict(vel=5.0, colpi=[(0, "U", (0.1, 0.9, -0.1, 0, 0, 20))]),
    "auto": dict(mondo=[((0, 0.48, -3.0), (0.85, 0.30, 2.0), (0, 0, 12)), ((0, 1.0, -3.9), (0.7, 0.42, 1.0), (0, 0, 12))], colpi=[(0, "I", (0, 0, 12, 0))], frena=True),
    "fianco": dict(giro=80, mondo=[((0, 0.48, -2.6), (0.85, 0.30, 2.0), (0, 0, 8))], colpi=[(0, "I", (0, 0, 8, 0))], frena=True),
    "scale": dict(quota=H, mondo=GRADINI, colpi=[(0, "U", (0.0, 1.35 + H, -0.1, 0, 0, 75))]),
    "muro": dict(mondo=[((0, 1.5, -0.85), (3, 1.5, 0.3))], colpi=[(0, "U", (0.0, 1.35, 0.1, 10, 0, -60))]),
    "scoppio": dict(colpi=[(0, "E", (0.7, 0.2, 1.6, 7.5))]),
    "steso": dict(morto=0, colpi=[(0, "U", (0.0, 1.5, 0.15, 25, 15, -85))]),       # una mazzata: vivo
    "prono": dict(morto=0, vel=1.0, colpi=[(0, "U", (0.0, 1.4, -0.15, -15, 5, 80))]),
}


def fra(A_, B_, u):
    """Da una rotazione all'altra, a metà strada u."""
    a, b = P.quat(A_), P.quat(B_)
    b = b if a @ b >= 0 else -b
    q = a * (1 - u) + b * u                                   # vicino a Slerp quanto basta per guardare
    return F.da_quat(q / np.linalg.norm(q))[:3, :3]


class Rialza:
    """Quello che fa Fantoccio.Rialza e Sale: la posa a terra che passa alla clip."""
    def __init__(s, u, X, su, supino, testa):
        s.u, s.su, s.supino, s.t = u, su, supino, 0.0
        avanti = np.array(testa) / np.linalg.norm(testa) * (-1 if supino else 1)
        s.giro = np.arctan2(avanti[0], avanti[1])
        s.clip, s.dura = F.Clip("LayToIdle" if supino else "Rialzati_Avanti"), NUM["TempoSupino" if supino else "TempoProno"]
        s.anche = X["DEF-hips"][0]
        q = s.anche - np.array([avanti[0], 0, avanti[1]]) * NUM["AncheSupino" if supino else "AncheProno"]
        s.posto = np.array([q[0], 0.0, q[2]])
        s.X, s.loc = X, {o: X[su[o]][1].T @ X[o][1] for o in X if su[o] in X}

    def passo(s, dt):
        s.t += dt
        u = np.clip(s.t / NUM["Passa"], 0, 1); u = u * u * (3 - 2 * u)
        r, p = s.clip.a(min(s.t, s.clip.fine))
        C, X = s.u.mondo(r, p, s.posto, s.giro), {}
        alza = np.array([0, 0.15 * (1 - min(1, s.t / NUM["TempoSupino"])) if s.supino else 0, 0])
        for o in s.u.c.ordine:
            if o not in C:
                continue
            q = s.su[o]
            if o == "DEF-hips":
                X[o] = (s.anche * (1 - u) + (C[o][0] + alza) * u, fra(s.X[o][1], C[o][1], u))
            elif q not in X or o not in s.loc:
                X[o] = C[o]
            else:
                X[o] = (X[q][0] + X[q][1] @ (C[q][1].T @ (C[o][0] - C[q][0])), X[q][1] @ fra(s.loc[o], C[q][1].T @ C[o][1], u))
        for a, m in (("DEF-upper_arm.R", "DEF-hand.R"), ("DEF-upper_arm.L", "DEF-hand.L")):       # SopraTerra
            v = X[m][0] - X[a][0]
            manca, lungo, n = NUM["ManoDaTerra"] - X[m][0][1], np.linalg.norm(v), np.hypot(v[0], v[2])
            if u >= 1 or manca <= 0 or n < 0.01:
                continue
            g = np.arcsin(np.clip((v[1] + manca) / lungo, -1, 1)) - np.arcsin(v[1] / lungo)
            k = np.array([-v[2], 0, v[0]]) / n                     # piano x su
            K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
            R, c = np.eye(3) + np.sin(g) * K + (1 - np.cos(g)) * K @ K, X[a][0]
            for o in X:
                p = o
                while p in s.su and p != a:
                    p = s.su[p]
                if p == a:
                    X[o] = (c + R @ (X[o][0] - c), R @ X[o][1])
        return X


def gira(nome, cosa, chi="folla_uomo_03", dura=6.0):
    s = SCENE[nome]
    u = P.Uccio(chi)
    vel, giro, quota = s.get("vel", 0.0), np.radians(s.get("giro", 0)), s.get("quota", 0.0)
    for _ in range(12):
        rot, pos = u.posa(vel, 1 / 30, 0)
    W = u.mondo(rot, pos, np.array([0, quota, 0.0]), giro)
    ordine, su = u.c.ordine, {o: u.c.ossa[o][0] for o in u.c.ordine}
    rel = {o: (W[su[o]][1].T @ (W[o][0] - W[su[o]][0]), W[su[o]][1].T @ W[o][1]) for o in ordine if su[o] in W}
    b = P.Banco(cosa)
    mondo = [(c, m, v[0] if v else (0, 0, 0)) for c, m, *v in s.get("mondo", [])]
    spedisci = lambda M: b("M", *[np.hstack([np.array(c, float), m, v]) for c, m, v in M]) if M else b("M", [])
    spedisci(mondo)
    b("C", s.get("morto", 1), [vel * np.sin(giro), 0, vel * np.cos(giro)], *[np.hstack([W[o][0], P.quat(W[o][1])]) for o in OSSA], *[W[o][0] for o in MISURE])
    V, vel_max, fermo, dentro, casse, t = [], 0, None, [], [], 0
    colpi = list(s["colpi"])
    su_, attesa = None, 0.5
    for n in range(int(dura * FPS)):
        t = n / FPS
        while colpi and t >= colpi[0][0]:
            b(colpi[0][1], colpi[0][2]); colpi.pop(0)
        r = b("N", 1 / FPS)
        if s.get("frena") and mondo and t < 3:                 # l'auto frena dopo l'urto
            mondo = [(tuple(np.array(c) + np.array(v) / FPS), m, tuple(np.array(v) * (np.linalg.norm(v) > 0.05) * (1 - min(1, 7.0 / FPS / max(np.linalg.norm(v), 1e-3))))) for c, m, v in mondo]
            spedisci(mondo)
        anche, q, vel_max = r[:3], r[3:59].reshape(14, 4), max(vel_max, r[60])
        if r[59] and fermo is None:
            fermo = t
        X = {}
        for o in ordine:
            p = su[o]
            if p not in X:
                X[o] = W[o]
            else:
                X[o] = (X[p][0] + X[p][1] @ rel[o][0], X[p][1] @ rel[o][1])
            if o in OSSA:
                i = OSSA.index(o)
                X[o] = (anche if i == 0 else X[o][0], F.da_quat(q[i])[:3, :3])
        if not s.get("morto", 1) and su_ is None and (r[59] or (t > 1.2 and r[60] < 0.5)):
            attesa -= 1 / FPS
            if attesa <= 0:
                su_ = Rialza(u, X, su, r[61] > 0.5, r[62:64])
        if su_ and su_.t < su_.dura + 0.6:
            X = ultimo = su_.passo(1 / FPS)
        elif su_:
            X = ultimo
        v = u.pelle(X)
        V.append(v.astype(np.float32)); casse.append([np.hstack([c, m]) for c, m, _ in mondo])
        giu = -v[:, 1]
        for c, m, _ in mondo:
            d = np.array(m) - np.abs(v - c)
            giu = np.maximum(giu, np.min(d, 1))
        dentro.append((giu.max(), np.percentile(np.maximum(giu, 0), 99)))
    b.p.stdin.close()
    V, dentro = np.array(V), np.array(dentro) * 100
    # un piede per aria quando il corpo è già a terra: quanti secondi
    aria = sum((v[:, 1].max() > 0.55 and np.median(v[:, 1]) < 0.3) for v in V) / FPS if not quota and not su_ else 0
    trema = np.abs(np.diff(V[-FPS:], axis=0)).max() * 1000
    c = V[-1].mean(0)
    print(f"{nome:8s} fermo dopo {fermo if fermo is not None else float('nan'):4.1f} s   dentro il suolo cm: da steso max {dentro[-30:, 0].mean():4.1f} 99% {dentro[-30:, 1].mean():4.1f}, cadendo max {dentro[:, 0].max():4.1f}"
          f"   gamba per aria s {aria:3.1f}   trema mm {trema:4.1f}   corre max {vel_max:4.1f} m/s   va a finire a x {c[0]:5.1f} y {c[1]:4.1f} z {c[2]:5.1f}", flush=True)
    return V, np.array(casse, np.float32)


def main():
    cosa = P.prepara("Fantoccio.Conti.cs", "prova_fantoccio.cs")
    if len(sys.argv) > 2:
        V, C = gira(sys.argv[2], cosa)
        np.savez(sys.argv[1], dopo=V, casse=C)
    elif len(sys.argv) > 1:
        sys.exit(__doc__)
    else:
        with Pool(4) as pool:
            pool.starmap(gira, [(n, cosa) for n in SCENE], chunksize=1)


if __name__ == "__main__":
    main()
