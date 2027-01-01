"""
Salire e scendere dall'auto: le mosse si costruiscono qui, con mani e piedi agganciati a punti veri dell'auto (maniglia, soglia, pianale, bracciolo).
Senza Blender e senza Unity: scrive le clip Personaggi/Clip/Auto_*.anim e gli stati in Personaggio.controller.

    python3 Tools/sale_scende.py                         scrive le quattro clip e gli stati del controller
    python3 Tools/sale_scende.py --prova <cartella>      niente clip: solo i vertici di Uccio per guardarle su un'auto (Tools/anteprima_sale_scende.py)

L'auto di riferimento e' larga 1,64 m, guida a sinistra. Coordinate (come in Unity): x a destra, y su, z avanti, zero al centro dell'auto, a terra.
Chi sale o scende sta coi piedi in POSTO, dietro il bordo della portiera: la clip parte (o finisce) li' e porta il corpo fino al sedile.
Sulle auto piu' larghe, piu' alte o col sedile altrove la differenza la mette Core/SaleScende.cs, con gli stessi istanti di TEMPI.
"""
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import andature_100style as A
import fbx_corpo as F
import gesti_rocketbox as G

FPS = 30
CERNIERA, LUNGA, APERTA = np.array([-0.75, 0.0, 0.72]), 1.27, 64.0      # la portiera: perno, metri fino al bordo, gradi
POSTO = np.array([-1.30, 0.0, -0.68])
SEDILE = np.array([-0.35, 0.42, -0.06])                                 # il bacino di chi guida

# portiera: quando comincia ad aprirsi e quando comincia a chiudersi (gli stessi in Core/SaleScende.cs; le velocita' sono quelle di Core/CarParts.cs)
TEMPI = {"Sale": dict(porta=(0.30, 1.42), fine=1.9),
         "Scende": dict(porta=(0.10, 1.26), fine=1.75)}


def morbida(chiavi, t):
    """Passa per le chiavi (istante, valori) senza mai superarle: Hermite con pendenze monotone (Fritsch-Carlson)."""
    x = np.array([k[0] for k in chiavi], float)
    y = np.array([np.atleast_1d(np.array(k[1], float)) for k in chiavi])
    h = np.diff(x)[:, None]
    d = np.diff(y, axis=0) / h
    m = np.zeros_like(y)
    if len(x) > 2:
        con = d[:-1] * d[1:] > 0
        w1, w2 = 2 * h[1:] + h[:-1], h[1:] + 2 * h[:-1]
        m[1:-1] = np.where(con, (w1 + w2) / np.where(con, w1 / np.where(con, d[:-1], 1) + w2 / np.where(con, d[1:], 1), 1), 0)
    i = np.clip(np.searchsorted(x, t, side="right") - 1, 0, len(x) - 2)
    u = np.clip((t - x[i]) / h[i, 0], 0, 1)[:, None]
    return ((1 + 2 * u) * (1 - u) ** 2 * y[i] + u * (1 - u) ** 2 * h[i] * m[i] + u * u * (3 - 2 * u) * y[i + 1] + u * u * (u - 1) * h[i] * m[i + 1])


def porta(nome, t):
    apre, chiude = TEMPI[nome]["porta"]
    return np.minimum(np.clip((t - apre) * 240, 0, APERTA), np.clip(APERTA - (t - chiude) * 300, 0, APERTA))


def sulla_porta(gradi, r, y, dentro=0.0):
    """Il punto della portiera a r metri dal perno e ad altezza y."""
    g = np.radians(gradi)
    return CERNIERA + np.stack([-r * np.sin(g) + dentro * np.cos(g), np.full(len(g), y), -r * np.cos(g) - dentro * np.sin(g)], 1)


def unita(v):
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)


def terna(d, n):
    d = unita(d)
    n = unita(n - np.sum(n * d, -1, keepdims=True) * d)
    return np.stack([d, n, np.cross(d, n)], -1)


class Corpo:
    def __init__(self):
        self.sk = A.Scheletro()
        A.RADICE_OSSO = self.sk.riposo["root"]
        c = F.Clip("Gesto_Fermo_Loop")
        r, p = c.a(0.0)
        self.fermo = self.mondo_di(r)
        self.anca_fermo = self.sk.a_terra({o: np.repeat(R[None], 2, 0) for o, R in self.fermo.items()}, np.zeros((2, 3)), False)[0]
        P = self.sk.mondo({o: R[None] for o, R in self.fermo.items()}, self.anca_fermo[None])
        self.P = {o: v[0] for o, v in P.items()}
        T = self.sk.T
        self.lung = {}
        for s in "LR":
            for a, b, c2 in (("upper_arm", "forearm", "hand"), ("thigh", "shin", "foot")):
                k = [f"DEF-{o}.{s}" for o in (a, b, c2)]
                self.lung[a + s] = (np.linalg.norm(T[k[1]] - T[k[0]]), np.linalg.norm(T[k[2]] - T[k[1]]))

    def mondo_di(self, locali):
        W = {}
        for o in self.sk.c.ordine:
            if o not in locali:
                continue
            m = F.da_quat(locali[o])
            m = m[:3, :3]
            su = self.sk.su[o]
            W[o] = (W[su] if su in W else np.eye(3)) @ m
        return {o: R for o, R in W.items() if o.startswith("DEF-")}

    def arto(self, W, P, s, a, b, c, dove, piega):
        """Due ossa: il capo (polso o caviglia) in 'dove', gomito o ginocchio verso 'piega'. Restituisce quanto manca, se non ci arriva."""
        T, k = self.sk.T, [f"DEF-{o}.{s}" for o in (a, b, c)]
        l1, l2 = self.lung[a + s]
        S = P[k[0]]
        v = dove - S
        lontano = np.linalg.norm(v, axis=1)
        d = np.clip(lontano, abs(l1 - l2) + 0.02, (l1 + l2) * 0.997)
        n = unita(v)
        fuori = unita(piega - np.sum(piega * n, 1, keepdims=True) * n)
        x = (l1 * l1 + d * d - l2 * l2) / (2 * d)
        gomito = S + n * x[:, None] + fuori * np.sqrt(np.maximum(l1 * l1 - x * x, 0))[:, None]
        capo = S + n * d[:, None]
        braccio = a == "upper_arm"
        n0 = np.array([0, 1.0 if s == "L" else -1.0, 0]) if braccio else np.array([1.0, 0, 0])
        asse = np.cross(gomito - S, capo - gomito)
        for o, da, a_, r1, r2 in ((k[0], T[k[0]], T[k[1]], S, gomito), (k[1], T[k[1]], T[k[2]], gomito, capo)):
            W[o] = terna(r2 - r1, asse) @ terna(a_ - da, n0).T @ self.sk.riposo[o]
        P[k[1]], P[k[2]] = gomito, capo
        return np.maximum(lontano - (l1 + l2), 0).max()

    def fai(self, m, t):
        """m: chiavi di bacino (posizione), giro (gradi di busto e bacino), china, fianco, testa, piedi e mani."""
        n, sk = len(t), self.sk
        k = lambda q: m[q](t) if callable(m[q]) else morbida(m[q], t)
        Ry, Rx, Rz = (lambda g, a=a: A.asse(a, np.radians(g[:, 0])) for a in "YXZ")
        W, P = {}, {}
        giro, china, fianco = k("giro"), k("china"), k("fianco")
        base = self.fermo
        B = Ry(giro) @ Rz(k("piega_bacino")) @ Rx(k("bacino_giu"))
        P["DEF-hips"] = k("bacino")
        W["DEF-hips"] = B @ base["DEF-hips"]
        prima = B
        for i, q in ((1, 0.4), (2, 0.35), (3, 0.25)):
            o = f"DEF-spine.00{i}"
            prima = B @ Rz(fianco * sum((0.4, 0.35, 0.25)[:i])) @ Rx(china * sum((0.4, 0.35, 0.25)[:i])) @ Ry(k("torce") * i / 3)
            W[o] = prima @ base[o]
        testa = Ry(k("sguardo")) @ Rx(k("mento"))
        collo = A.matrice(A.vettore(testa @ np.swapaxes(prima, 1, 2)) * 0.45) @ prima
        W["DEF-neck"], W["DEF-head"] = collo @ base["DEF-neck"], testa @ base["DEF-head"]
        for o in sk.c.ordine:
            if o.startswith("DEF-shoulder"):
                W[o] = prima @ base[o]
        for o in sk.c.ordine:
            if o in W and o != "DEF-hips":
                P[o] = P[sk.su[o]] + W[sk.su[o]] @ sk.off[o]
        manca = {}
        for s, lato in (("L", -1), ("R", 1)):
            o = f"DEF-thigh.{s}"
            P[o] = P["DEF-hips"] + W["DEF-hips"] @ sk.off[o]
            g = k("piede" + s)                                   # x, y, z della caviglia, giro, punta giu'
            suola = Ry(g[:, 3:4]) @ Rx(g[:, 4:5])
            apre = B @ np.array([lato * 0.18, 0, 1.0]) + suola @ np.array([0, 0, 0.6])
            manca["piede" + s] = self.arto(W, P, s, "thigh", "shin", "foot", g[:, :3], apre)
            W[f"DEF-foot.{s}"] = suola @ sk.riposo[f"DEF-foot.{s}"]
            W[f"DEF-toe.{s}"] = suola @ sk.riposo[f"DEF-toe.{s}"]
            # la mano: peso 0 = appesa al busto, 1 = sul punto
            u = f"DEF-upper_arm.{s}"
            P[u] = P[f"DEF-shoulder.{s}"] + W[f"DEF-shoulder.{s}"] @ sk.off[u]
            pende = P[u] + (Ry(giro) @ (self.P[f"DEF-hand.{s}"] - self.P[u])) + np.array([0, 0.03, 0.0])
            q = m["mano" + s](t) if callable(m["mano" + s]) else k("mano" + s)
            dove = pende * (1 - q[:, 3:4]) + q[:, :3] * q[:, 3:4]
            piega = prima @ np.array([lato * 0.55, -0.6, -0.55])
            manca["mano" + s] = self.arto(W, P, s, "upper_arm", "forearm", "hand", dove, piega)
            f = f"DEF-forearm.{s}"
            sta = np.swapaxes(self.fermo[f][None], 1, 2) @ self.fermo[f"DEF-hand.{s}"]
            W[f"DEF-hand.{s}"] = W[f] @ sta
        return W, P["DEF-hips"], P, manca


def mano(*tratti):
    """tratti: (istante, punto o funzione degli istanti, peso). Fra un tratto e l'altro il punto passa morbido, il peso pure."""
    def f(t):
        xs = np.array([q[0] for q in tratti], float)
        pt = np.stack([q[1](t) if callable(q[1]) else np.repeat(np.array([q[1]], float), len(t), 0) for q in tratti])
        i = np.clip(np.searchsorted(xs, t, side="right") - 1, 0, len(xs) - 2)
        u = np.clip((t - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
        u = (u * u * (3 - 2 * u))[:, None]
        r = np.arange(len(t))
        p = np.array([q[2] for q in tratti], float)
        return np.c_[pt[i, r] * (1 - u) + pt[i + 1, r] * u, p[i][:, None] * (1 - u) + p[i + 1][:, None] * u]
    return f


def mosse(c, guida=True):
    alto = c.anca_fermo[1]
    cav = c.P["DEF-foot.L"][1]                                   # la caviglia di chi sta in piedi
    LARGO = abs(c.P["DEF-foot.L"][0])
    X, Z = POSTO[0], POSTO[2]
    volante = lambda s: (SEDILE[0] + s * 0.17, 0.86, 0.36) if guida else (SEDILE[0] + s * 0.12, 0.66, 0.24)      # il passeggero tiene le mani sulle gambe
    sed = dict(piedeL=(SEDILE[0] - 0.13, 0.27, 0.62, 0, -18), piedeR=(SEDILE[0] + 0.13, 0.27, 0.62, 0, -18))
    maniglia = lambda nome: (lambda t: sulla_porta(porta(nome, t), 1.12, 0.86, -0.07))
    bordo = lambda nome, r, y: (lambda t: sulla_porta(porta(nome, t), r, y, 0.22))
    zero = [(0, 0), (1, 0)]
    sale = dict(
        bacino=[(0, (X, alto, Z)), (0.28, (X + 0.03, alto - 0.03, Z + 0.06)), (0.62, (X + 0.14, alto - 0.03, -0.42)), (0.82, (-1.02, alto - 0.21, -0.28)),
                (1.04, (-0.70, 0.54, -0.18)), (1.28, (SEDILE[0], 0.42, SEDILE[2])), (1.9, SEDILE)],
        giro=[(0, 0), (0.25, 38), (0.6, 30), (0.9, 22), (1.2, 4), (1.4, 0), (1.9, 0)],
        bacino_giu=[(0, 0), (0.6, 4), (0.95, 14), (1.15, 0), (1.35, -16), (1.9, -18)],
        piega_bacino=zero,
        china=[(0, 0), (0.28, 14), (0.56, 14), (0.84, 72), (1.14, 68), (1.40, 18), (1.6, 8), (1.9, 2)],
        fianco=[(0, 0), (0.6, 0), (0.95, 14), (1.15, 14), (1.4, 16), (1.55, 9), (1.75, 2), (1.9, 0)],
        torce=[(0, 0), (1.3, 0), (1.5, -10), (1.75, 0), (1.9, 0)],
        sguardo=[(0, 0), (0.25, 40), (0.6, 35), (0.95, 25), (1.25, 0), (1.5, -28), (1.75, 0), (1.9, 0)],
        mento=[(0, 0), (0.28, 14), (0.56, 14), (0.84, 52), (1.14, 48), (1.40, 8), (1.9, 0)],
        piedeL=[(0, (X - LARGO, cav, Z, -5, 0)), (0.22, (X - LARGO, cav, Z, 0, 0)), (0.40, (X - 0.03, cav + 0.10, Z + 0.24, 14, 12)), (0.58, (X + 0.08, cav, -0.22, 20, 0)),
                (1.08, (X + 0.08, cav, -0.22, 20, 0)), (1.18, (-1.10, 0.30, -0.04, 12, 26)), (1.34, (-0.74, 0.46, 0.34, 4, 6)), (1.5, sed["piedeL"]), (1.9, sed["piedeL"])],
        piedeR=[(0, (X + LARGO, cav, Z, 5, 0)), (0.42, (X + LARGO, cav, Z, 14, 0)), (0.52, (X + 0.14, cav + 0.10, Z + 0.10, 20, 22)), (0.68, (-0.92, 0.40, -0.14, 20, 12)),
                (0.80, (-0.68, 0.48, 0.12, 14, 4)), (0.98, (-0.32, 0.30, 0.46, 6, 0)), (1.2, sed["piedeR"]), (1.9, sed["piedeR"])],
        manoL=mano((0, maniglia("Sale"), 0), (0.24, maniglia("Sale"), 1), (0.50, maniglia("Sale"), 1), (0.72, bordo("Sale", 0.80, 0.98), 1), (0.92, bordo("Sale", 0.76, 0.98), 1),
                   (1.12, bordo("Sale", 0.50, 0.80), 0.8), (1.38, bordo("Sale", 0.42, 0.74), 1), (1.54, bordo("Sale", 0.42, 0.74), 1), (1.76, volante(-1), 1), (1.9, volante(-1), 1)),
        manoR=mano((0, (X, 1, Z), 0), (0.78, volante(1), 0), (1.02, volante(1), 0.9), (1.2, volante(1), 1), (1.9, volante(1), 1)))
    scende = dict(
        bacino=[(0, SEDILE), (0.42, (SEDILE[0] - 0.05, 0.42, SEDILE[2])), (0.66, (-0.62, 0.48, -0.17)), (0.92, (-1.00, 0.74, -0.36)), (1.12, (-1.18, alto - 0.04, -0.41)),
                (1.36, (X, alto - 0.02, Z + 0.05)), (1.75, (X, alto, Z))],
        giro=[(0, 0), (0.3, -8), (0.62, -38), (0.95, -40), (1.2, -10), (1.38, 24), (1.55, 14), (1.75, 0)],
        bacino_giu=[(0, -18), (0.4, 0), (0.7, 12), (1.0, 14), (1.25, 2), (1.75, 0)],
        piega_bacino=zero,
        china=[(0, 2), (0.18, 16), (0.38, 48), (0.60, 66), (0.74, 58), (0.94, 32), (1.12, 14), (1.4, 8), (1.75, 0)],
        fianco=[(0, 0), (0.35, 6), (0.7, 8), (1.1, 0), (1.75, 0)],
        torce=[(0, 0), (0.25, -12), (0.55, 0), (1.75, 0)],
        sguardo=[(0, 0), (0.22, -40), (0.7, -45), (1.05, -25), (1.35, 30), (1.75, 0)],
        mento=[(0, 0), (0.3, 14), (0.62, 40), (0.86, 28), (1.12, 10), (1.35, 10), (1.75, 0)],
        piedeL=[(0, sed["piedeL"]), (0.26, sed["piedeL"]), (0.42, (-0.76, 0.46, 0.36, -20, 4)), (0.56, (-1.06, 0.28, 0.12, -34, 8)), (0.68, (-1.16, cav, 0.02, -36, 0)),
                (0.98, (-1.16, cav, 0.02, -32, 0)), (1.14, (X - 0.08, cav + 0.09, -0.34, -14, 14)), (1.30, (X - LARGO, cav, Z, -4, 0)), (1.75, (X - LARGO, cav, Z, -5, 0))],
        piedeR=[(0, sed["piedeR"]), (0.56, (SEDILE[0] + 0.05, 0.28, 0.50, -10, -6)), (0.76, (-0.66, 0.47, 0.20, -28, 10)), (0.90, (-0.98, 0.34, -0.12, -30, 14)),
                (1.04, (-1.12, cav, -0.36, -22, 0)), (1.24, (-1.12, cav, -0.36, -8, 0)), (1.34, (X + 0.13, cav + 0.07, Z + 0.16, 0, 12)), (1.46, (X + LARGO, cav, Z, 5, 0)), (1.75, (X + LARGO, cav, Z, 5, 0))],
        manoL=mano((0, volante(-1), 1), (0.16, bordo("Scende", 0.42, 0.74), 1), (0.42, bordo("Scende", 0.42, 0.74), 1), (0.66, bordo("Scende", 0.62, 0.78), 1),
                   (0.98, bordo("Scende", 0.85, 0.86), 1), (1.22, bordo("Scende", 1.14, 1.0), 1), (1.50, bordo("Scende", 1.12, 1.02), 1), (1.75, (X, 1, Z), 0)),
        manoR=mano((0, volante(1), 1), (0.42, volante(1), 1), (0.62, (-0.62, 0.62, -0.30), 0.5), (0.85, (-0.80, 0.8, -0.5), 0.3), (1.1, (X, 1, Z), 0), (1.75, (X, 1, Z), 0)))
    return {"Sale": sale, "Scende": scende}


def specchio(c, W, anca):
    """La stessa mossa dall'altra parte. Si specchia il giro di ogni osso rispetto alla posa a T, che e' simmetrica."""
    X, r = np.diag([-1.0, 1, 1]), c.sk.riposo
    altro = lambda o: o[:-1] + ("R" if o[-1] == "L" else "L") if o.endswith((".L", ".R")) else o
    return {altro(o): X @ (R @ r[o].T) @ X @ r[altro(o)] for o, R in W.items()}, anca * [-1, 1, 1]


def scrivi(stampo, c, nome, W, anca, fine):
    """anca: in coordinate dell'auto; nella clip e' relativa a POSTO, dove il gioco mette i piedi di chi sale o scende."""
    stampo.scrivi(nome, fine, c.sk.locali(W), A.anca_locale(anca), c.sk.fisse, giro=False)


def guid(clip):
    return re.search(r"guid: (\w+)", open(os.path.join(A.CLIP, clip + ".anim.meta")).read()).group(1)


def controller():
    """Gli stati Entra_Destra ed Esci_Destra: copie di Entra ed Esci con la loro clip. Li fa uguali Editor/PersonaAnimator.cs."""
    t = open(G.CONTROLLER, encoding="utf-8", newline="").read()
    testa, *pezzi = re.split(r"(?m)^(?=--- !u!)", t)
    miei = {G.numero(x) for s in ("Entra_Destra", "Esci_Destra") for x in (s, s + "/fine")}
    n_di = lambda p: int(re.match(r"--- !u!\d+ &(-?\d+)", p).group(1))
    pezzi = [p for p in pezzi if n_di(p) not in miei]
    base = next(i for i, p in enumerate(pezzi) if "AnimatorStateMachine:" in p and "m_Name: Base Layer" in p)
    pezzi[base] = re.sub(r"  - serializedVersion: 1\n    m_State: \{fileID: (-?\d+)\}\n    m_Position: \{[^}]*\}\n",
                         lambda m: "" if int(m.group(1)) in miei else m.group(0), pezzi[base])
    figli = ""
    for k, s in enumerate(("Entra", "Esci")):
        p = next(p for p in pezzi if "\nAnimatorState:" in p and f"\n  m_Name: {s}\n" in p)
        v = int(re.search(r"m_Transitions:\n  - \{fileID: (-?\d+)\}", p).group(1))
        tr, n, nt = next(q for q in pezzi if n_di(q) == v), G.numero(s + "_Destra"), G.numero(s + "_Destra/fine")
        pezzi.append(tr.replace(f"&{v}\n", f"&{nt}\n", 1))
        p = p.replace(f"{{fileID: {v}}}", f"{{fileID: {nt}}}").replace(f"&{n_di(p)}\n", f"&{n}\n", 1).replace(f"  m_Name: {s}\n", f"  m_Name: {s}_Destra\n", 1)
        pezzi.append(re.sub(r"guid: \w+", "guid: " + guid(s + "_Auto_Destra"), p, count=1))
        figli += f"  - serializedVersion: 1\n    m_State: {{fileID: {n}}}\n    m_Position: {{x: 300, y: {600 + 60 * k}, z: 0}}\n"
    m = re.search(r"  m_ChildStateMachines:", pezzi[base])
    pezzi[base] = pezzi[base][:m.start()] + figli + pezzi[base][m.start():]
    pezzi = [p if p.endswith("\n") else p + "\n" for p in pezzi]
    open(G.CONTROLLER, "w", encoding="utf-8", newline="").write(testa + "".join(pezzi))
    print("stati Entra_Destra ed Esci_Destra in Personaggio.controller")


def main():
    c = Corpo()
    prova = sys.argv[sys.argv.index("--prova") + 1] if "--prova" in sys.argv else None
    stampo = None if prova else A.Stampo()
    for nome, m, guida in [(n, m, g) for g in (True, False) for n, m in mosse(c, g).items()]:
        fine = TEMPI[nome]["fine"]
        n = round(fine * FPS)
        t = np.linspace(0, fine, n + 1)
        W, anca, P, manca = c.fai(m, t)
        cima = P["DEF-head"] + W["DEF-head"] @ (c.sk.riposo["DEF-head"].T @ np.array([0, 0.21, 0.02]))
        dentro = cima[:, 0] > -0.72
        tetto = np.interp(cima[:, 0], [-0.72, -0.55, -0.3], [1.27, 1.36, 1.41])
        print(nome, "non arrivano:", {k: round(float(v), 2) for k, v in manca.items() if v > 0.03},
              "| testa sopra il tetto, cm:", [int(100 * v) for v in np.where(dentro, cima[:, 1] - tetto, -1)[::3]])
        if not prova:
            clip = "Entra_Auto" if nome == "Sale" else "Esci_Auto"
            if guida:
                scrivi(stampo, c, clip, W, anca - POSTO, fine)
            else:                                                 # il posto accanto: la stessa mossa allo specchio, senza volante
                W2, a2 = specchio(c, W, anca - POSTO)
                scrivi(stampo, c, clip + "_Destra", W2, a2, fine)
        elif guida:
            Q = {o: q for o, q in c.sk.locali(W).items()}
            al = A.anca_locale(anca)
            v = []
            for i in range(n + 1):
                r = dict(c.sk.fisse)
                r.update({o: q[i] for o, q in Q.items()})
                v.append(c.sk.c.posa(r, {"DEF-hips": al[i]}))
            np.savez(os.path.join(prova, nome + ".npz"), v=np.array(v, np.float32), porta=porta(nome, t), vede=np.ones(n + 1))

    if not prova:
        controller()


if __name__ == "__main__":
    main()
