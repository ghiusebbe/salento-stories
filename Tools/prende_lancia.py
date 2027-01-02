"""
Prendere la lancia dall'autopompa e riporla: le mosse di chi alza la serranda, sgancia la lancia e tira fuori il tubo a bracciate.
Senza Blender e senza Unity (il tubo lo muove il codice vero del gioco, Core/Tubo.cs, con Tools/prova_tubo.cs): scrive le clip Personaggi/Clip/Prende_Lancia.anim e Ripone_Lancia.anim, e i loro stati in Personaggio.controller.

    python3 Tools/prende_lancia.py                     scrive le clip e gli stati
    python3 Tools/prende_lancia.py --prova <cartella>  niente clip: i vertici di Uccio, la lancia, la serranda e il tubo fotogramma per
                                                       fotogramma, da guardare con Tools/anteprima_prende_lancia.py

Dove stanno serranda, lancia e mani a ogni istante lo dicono le tabelle di Core/PrendeLancia.cs, che si leggono da li': qui c'e' solo il corpo.
Coordinate dai piedi di chi sta nel posto: x a destra, y su, z verso il mezzo. La clip e' relativa a lui, che tirando indietreggia davvero.
"""
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import andature_100style as A
import fbx_corpo as F
import gesti_rocketbox as G
import prova_tubo
import sale_scende as S

CS = open(os.path.join(F.PERSONAGGI, "..", "..", "..", "Scripts", "Core", "PrendeLancia.cs"), encoding="utf-8").read()
DITA = ["f_index", "f_middle", "f_ring", "f_pinky", "thumb"]
CARNE, DITO, FALANGE = 0.013, 0.0085, 0.022                 # come in Core/Presa.cs


def tabella(nome, colonne):
    corpo = re.sub(r"//.*", "", re.search(nome + r"\s*=\s*\{(.*?)\};", CS, re.S).group(1))
    return np.array([float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", corpo)]).reshape(-1, colonne)


def numero(nome):
    return float(re.search(r"\b" + nome + r" = (-?[\d.]+)f", CS).group(1))


def curva(k):
    return lambda t: S.morbida([(r[0], r[1:]) for r in k], t)


def sfuma(a, b, t):
    u = np.clip((t - a) / (b - a), 0, 1)
    return u * u * (3 - 2 * u)


FUORI, TRAVERSO, CINGHIA = numero("Fuori"), numero("Traverso"), numero("Cinghia")
GROSSE, CANNA = tabella("s_grosse", 4)[0], numero("CannaGrossa")
PALMO_TUBO = S.unita(np.array([[float(x) for x in re.search(r"s_palmoTubo = new Vector3\((.*?)\)", CS).group(1).replace("f", "").split(",")]]))[0]
RULLO = np.array([-0.12, 1.24, 0.72])                       # dove il tubo torna al rullo, dal posto (Lancia.VersoIlRullo)


class Mossa:
    """Quello che si legge dalle tabelle, agli istanti t."""
    def __init__(self, prende, t):
        self.t, self.prende = t, prende
        self.alta = curva(tabella("s_apre" if prende else "s_chiude", 2))(t)[:, 0]
        self.dietro = curva(tabella("s_indietro", 2))(t)[:, 0] if prende else 0 * t
        l = curva(tabella("s_fuori" if prende else "s_dentro", 7))(t)
        self.lancia, self.verso = l[:, :3], S.unita(l[:, 3:])
        self.tira = curva(tabella("s_bracciate", 4))(t)
        self.prese = tabella("s_presePrende" if prende else "s_preseRipone", 6)

    def assi(self):
        """Destra e su della lancia, come Quaternion.LookRotation."""
        x = S.unita(np.cross(np.array([[0, 1.0, 0]]), self.verso))
        return x, np.cross(self.verso, x)

    def barra(self, r):
        """Capo, punta, raggio e palmo (None = come viene) di quello che la riga r delle prese stringe, dai piedi di chi la porta."""
        n, destra, cosa = len(self.t), r[0] < 0.5, int(r[1])
        uno = lambda *v: np.repeat(np.array([v], float), n, 0)
        if cosa == 1:                                         # Lancia.Manico
            x, su = self.assi()
            if destra:
                return self.lancia - su * 0.035, self.lancia - su * 0.115 - self.verso * 0.020, GROSSE[1], -x
            return self.lancia + self.verso * 0.255, self.lancia + self.verso * 0.165, CANNA, su * 0.94 + x * 0.35
        if cosa == 2:
            d = S.unita(RULLO + np.c_[0 * self.t, 0 * self.t, self.dietro] - self.tira) * 0.05
            return self.tira + d, self.tira - d, GROSSE[2], uno(*PALMO_TUBO)
        c = np.c_[0 * self.t + TRAVERSO, self.alta - (CINGHIA if cosa == 3 else 0), FUORI + self.dietro]
        d = uno(0.05, 0, 0) if cosa == 0 else uno(0, 0.05, 0)
        return c + d, c - d, GROSSE[cosa], None

    def peso(self, r):
        return sfuma(r[2], r[3] - 0.06, self.t) * (1 - sfuma(r[4], r[5], self.t))

    def chiude(self, r):
        k = sfuma(r[3] - 0.16, r[3] + 0.06, self.t) * (1 - sfuma(r[4] - 0.05, r[4] + 0.06, self.t))
        return k * np.where((self.t > numero("ScorreDa")) & (self.t < numero("ScorreA")), 0.8, 1) if int(r[1]) == 2 else k

    def mano(self, destra):
        """Il polso fra una presa e l'altra: peso e punto, come li vuole Corpo.fai."""
        righe = [r for r in self.prese if (r[0] < 0.5) == destra]
        spalla = np.array([0.2 if destra else -0.2, 1.40, 0.0])
        tratti = []
        for i, r in enumerate(righe):
            a, b = self.barra(r)[:2]
            c = (a + b) / 2
            dove = (lambda q: (lambda t: q))(c - S.unita(c - spalla) * 0.09)
            tratti += [(r[2], dove, 0.0 if i == 0 or r[2] - righe[i - 1][5] > 0.6 else 0.9), (r[3], dove, 1.0), (r[4], dove, 1.0)]
            if i == len(righe) - 1 or righe[i + 1][2] - r[5] > 0.6:
                tratti.append((r[5] + 0.35, dove, 0.0))
        return S.mano(*sorted(tratti, key=lambda q: q[0]))


# ---- le dita: gli stessi conti di ManiManubrio.Stringi --------------------------------------------------------------------------------
def da_a(u, v):
    u, v = u / np.linalg.norm(u), v / np.linalg.norm(v)
    c = np.cross(u, v)
    s, k = np.linalg.norm(c), u @ v
    return np.eye(3) if s < 1e-9 else attorno(c / s, np.arctan2(s, k))


def attorno(a, g):
    a = a / np.linalg.norm(a)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(g) * K + (1 - np.cos(g)) * K @ K


def guarda(z, y):
    z = z / np.linalg.norm(z)
    x = np.cross(y, z)
    x /= np.linalg.norm(x)
    return np.stack([x, np.cross(z, x), z], 1)


class Braccio:
    def __init__(self, sk, s):
        self.sk, self.s = sk, s
        self.o = [f"DEF-{x}.{s}" for x in ("upper_arm", "forearm", "hand")] + [f"DEF-{d}.0{i}.{s}" for d in DITA for i in (1, 2, 3)]
        self.giu = {o: [p for p in self.o if self.sotto(p, o)] for o in self.o}

    def sotto(self, p, o):
        while p and p != o:
            p = self.sk.su[p]
        return p == o

    def posizioni(self):
        for o in self.o[1:]:
            su = self.sk.su[o]
            self.P[o] = self.P[su] + self.W[su] @ self.sk.off[o]

    def gira(self, i, q):
        for o in self.giu[self.o[i]]:
            self.W[o] = q @ self.W[o]
        self.posizioni()

    def p(self, i):
        return self.P[self.o[i]]

    def punta(self, i, verso):
        self.gira(i, da_a(self.p(i + 1) - self.p(i), verso))

    def gira_mano(self, lato, dita, palmo):
        f = self.p(6) - self.p(2)
        return guarda(dita, palmo) @ guarda(f, lato * np.cross(f, self.p(3) - self.p(12))).T

    def tocca(self, p, centro, barra, attorno_a, l, r):
        """Presa.Tocca: da che parte va una falange lunga l perche' la punta stia a r dall'asse, girandole attorno."""
        v = p - centro
        v = v - barra * (v @ barra)
        d = max(np.linalg.norm(v), 0.001)
        v = v / d
        c = np.clip((d * d + l * l - r * r) / (2 * d * l), -0.5, 1)
        return -v * c + np.cross(attorno_a, v) * np.sqrt(1 - c * c)

    def stringi(self, W, P, capo, punta, raggio, palmo, chiude, gomito=None):
        """Presa.Stringi. W e P: rotazioni e posizioni (nel mondo) delle ossa del braccio in un fotogramma; si cambiano sul posto."""
        self.W, self.P = W, P
        self.posizioni()
        lato = 1.0 if self.s == "R" else -1.0
        n = lambda v: v / np.linalg.norm(v)
        su_piano = lambda v, a: v - a * (v @ a)
        barra, centro, s = n(punta - capo), (capo + punta) / 2, self.p(0).copy()
        l1, l2, lungo = (np.linalg.norm(self.p(a) - self.p(b)) for a, b in ((1, 0), (2, 1), (6, 2)))
        arriva, scelto = centro - s, palmo is not None
        if scelto:
            palmo = n(su_piano(palmo, barra))
            dita = np.cross(-barra, palmo * lato)
        for _ in range(3):
            if not scelto:
                dita = n(su_piano(arriva, barra))
                palmo = lato * np.cross(dita, -barra)
            polso = centro - dita * lungo * 0.86 - palmo * (raggio + CARNE + 0.02 * (1 - chiude))
            v = polso - s
            d = min(np.linalg.norm(v), (l1 + l2) * 0.995)
            manca = np.linalg.norm(v) - d
            v = n(v)
            x = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
            fuori = n(su_piano(np.array([lato * 0.55, -1, -0.25]) if gomito is None else gomito, v))
            piega = s + v * x + fuori * np.sqrt(max(l1 * l1 - x * x, 0))
            polso = s + v * d
            arriva = polso - piega
        self.gira(0, da_a(self.p(1) - s, piega - s))
        self.gira(1, da_a(self.p(2) - self.p(1), polso - self.p(1)))
        q = self.gira_mano(lato, dita, palmo)
        asse = n(polso - piega)
        self.storto = np.degrees(np.arccos(np.clip(dita @ asse, -1, 1)))      # di quanto piega il polso
        nocche = self.p(3) - self.p(12)
        a, b = su_piano(nocche, asse), su_piano(q @ nocche, asse)
        self.gira(1, attorno(asse, np.arctan2(np.cross(a, b) @ asse, a @ b) * 0.5))
        self.gira(2, self.gira_mano(lato, dita, palmo))
        verso = lambda g: dita * np.cos(np.radians(g)) + palmo * np.sin(np.radians(g))
        def via(a, b, k):                                     # Vector3.Slerp fra due versi
            return attorno_da(n(a), n(b), k)
        giro = n(np.cross(dita, palmo))
        for f in (3, 6, 9, 12):
            prima = None
            for k in range(3):
                ora = self.p(f + k + 1) - self.p(f + k) if k < 2 else prima
                stretta = self.tocca(self.p(f + k), centro, barra, giro, np.linalg.norm(ora) if k < 2 else FALANGE, raggio + DITO)
                prima = via(verso(14 + 16 * k), stretta, chiude)
                self.gira(f + k, da_a(ora, prima))
        self.punta(15, dita * 0.62 - barra * 0.50 + palmo * 0.60)
        w1 = via(dita * 0.75 - barra * 0.35 + palmo * 0.45, self.tocca(self.p(16), centro, barra, -giro, np.linalg.norm(self.p(17) - self.p(16)), raggio + DITO + 0.002), chiude)
        self.punta(16, w1)
        w2 = via(dita * 0.85 - barra * 0.20 + palmo * 0.35, self.tocca(self.p(17), centro, barra, -giro, 0.028, raggio + DITO), chiude)
        self.gira(17, da_a(w1, w2))
        return manca


def attorno_da(a, b, k):
    g = np.arccos(np.clip(a @ b, -1, 1))
    return a if g < 1e-6 else (np.sin((1 - k) * g) * a + np.sin(k * g) * b) / np.sin(g)


def dita_chiuse(c, W, P, m):
    """Dopo Corpo.fai: le dita appese alle mani, e le mani strette attorno a quello che tengono."""
    sk, n = c.sk, len(m.t)
    for o in sk.c.ordine:
        if "DEF-f_" in o or "DEF-thumb" in o:
            W[o] = W[sk.su[o]] @ F.da_quat(sk.fisse[o])[:3, :3]
    bracci = {s: Braccio(sk, s) for s in "LR"}
    fuori, storti = {}, {}
    for k, r in enumerate(m.prese):
        b = bracci["R" if r[0] < 0.5 else "L"]
        peso, chiude, (capo, punta, grossa, palmo) = m.peso(r), m.chiude(r), m.barra(r)
        for i in range(n):
            if peso[i] <= 0:
                continue
            su = sk.su[b.o[0]]
            w, p = {o: W[o][i].copy() for o in b.o + [su]}, {b.o[0]: P[b.o[0]][i].copy()}
            prima = {o: w[sk.su[o]].T @ w[o] for o in b.o}
            manca = b.stringi(w, p, capo[i], punta[i], grossa, None if palmo is None else palmo[i], chiude[i])
            if peso[i] > 0.99:
                fuori[k] = max(fuori.get(k, 0), manca)
                storti[k] = max(storti.get(k, 0), round(float(b.storto)))
            for o in b.o:                                     # a peso intero la presa, a meta' una via di mezzo
                dopo = w[sk.su[o]].T @ w[o]
                v = A.vettore((dopo @ prima[o].T)[None]) * peso[i]
                prima[o] = A.matrice(v)[0] @ prima[o]
            for o in b.o:
                W[o][i] = W[sk.su[o]][i] @ prima[o]
    return {k: round(float(100 * v), 1) for k, v in fuori.items() if v > 0.005}, storti


# ---- il corpo --------------------------------------------------------------------------------------------------------------------------
def corpo(c, m):
    alto, zero = c.anca_fermo[1], [(0, 0), (1, 0)]
    PL, PR = c.P["DEF-foot.L"], c.P["DEF-foot.R"]
    cav = PL[1]
    def verso(s):
        R = c.fermo[f"DEF-foot.{s}"] @ c.sk.riposo[f"DEF-foot.{s}"].T
        return float(np.degrees(np.arctan2(R[0, 2], R[2, 2])))
    gL, gR = verso("L"), verso("R")
    L = lambda z, su=0.0, giro=gL, punta=0.0, x=PL[0]: (x, cav + su, z, giro, punta)
    R = lambda z, su=0.0, giro=gR, punta=0.0, x=PR[0]: (x, cav + su, z, giro, punta)
    def piede(*k):                                            # i passi sono a terra, la clip segue chi indietreggia
        return lambda t: S.morbida(k, t) + np.c_[0 * t, 0 * t, m.dietro, 0 * t, 0 * t]
    if m.prende:
        fine = -0.70
        q = dict(
            bacino=[(0, (0, alto, 0)), (0.42, (0.03, alto - 0.12, -0.05)), (0.6, (0.03, alto - 0.12, -0.04)), (1.04, (0.03, alto + 0.012, 0.07)), (1.3, (0.02, alto - 0.005, 0.04)),
                    (1.82, (0.01, alto - 0.02, 0.05)), (2.2, (0.01, alto - 0.01, 0.01)), (2.7, (0, alto - 0.03, 0.03)), (3.18, (0.03, alto - 0.11, -0.05)),
                    (3.66, (0.01, alto - 0.10, 0.03)), (4.08, (0.02, alto - 0.05, -0.07)), (4.58, (0, alto, 0)), (4.8, (0, alto, 0))],
            bacino_giu=[(0, 0), (0.42, 16), (0.6, 15), (1.04, -3), (1.3, 0), (1.82, 6), (2.2, 2), (2.7, 8), (3.18, -7), (3.66, 6), (4.08, -6), (4.53, 0), (4.8, 0)],
            china=[(0, 0), (0.42, 32), (0.6, 29), (1.04, -6), (1.3, 3), (1.82, 17), (2.2, 6), (2.7, 20), (3.18, -12), (3.36, -10), (3.66, 18), (4.1, -13), (4.33, -6), (4.58, 0), (4.8, 0)],
            torce=[(0, 0), (0.42, -14), (1.04, -16), (1.36, 0), (1.82, 0), (2.2, 4), (2.73, 20), (3.23, -16), (3.36, -14), (3.68, 20), (4.16, -16), (4.58, 0), (4.8, 0)],
            giro=[(0, 0), (2.73, 0), (3.18, 16), (3.68, 14), (4.18, 8), (4.58, 0), (4.8, 0)],
            fianco=[(0, 0), (0.5, 0), (1.04, 5), (1.36, 0), (4.8, 0)],
            sguardo=[(0, 0), (0.35, 8), (1.04, 6), (1.53, 0), (2.67, -8), (3.28, -4), (3.68, -8), (4.53, 0), (4.8, 0)],
            mento=[(0, 0), (0.36, 32), (0.6, 24), (1.02, -24), (1.28, -6), (1.76, 14), (2.2, 12), (2.7, 24), (3.23, 12), (3.66, 24), (4.16, 10), (4.53, 0), (4.8, 0)],
            piedeL=piede((0, L(PL[2])), (3.76, L(PL[2])), (3.96, L(-0.40, 0.08, gL, 16)), (4.18, L(PL[2] + fine)), (4.8, L(PL[2] + fine))),
            piedeR=piede((0, R(PR[2])), (2.74, R(PR[2])), (2.92, R(-0.32, 0.09, gR + 8, 18, 0.17)), (3.12, R(PR[2] + fine, 0, gR + 20, 0, 0.19)), (4.24, R(PR[2] + fine, 0, gR + 20, 0, 0.19)),
                         (4.36, R(PR[2] + fine, 0.045, gR + 8, 6, 0.165)), (4.5, R(PR[2] + fine)), (4.8, R(PR[2] + fine))))
    else:
        q = dict(
            bacino=[(0, (0, alto, 0)), (0.45, (0, alto - 0.01, 0.02)), (0.90, (0.01, alto - 0.015, 0.05)), (1.16, (0.02, alto, 0.04)), (1.40, (0.04, alto + 0.015, 0.09)),
                    (1.92, (0.03, alto - 0.07, -0.02)), (2.1, (0.02, alto - 0.07, -0.01)), (2.55, (0, alto, 0)), (2.7, (0, alto, 0))],
            bacino_giu=[(0, 0), (0.85, 5), (1.40, -3), (1.95, 12), (2.1, 11), (2.55, 0), (2.7, 0)],
            china=[(0, 0), (0.45, 6), (0.90, 17), (1.16, 4), (1.40, -6), (1.95, 24), (2.10, 22), (2.55, 0), (2.7, 0)],
            torce=[(0, 0), (0.45, 4), (0.9, 0), (1.40, -16), (1.95, -10), (2.5, 0), (2.7, 0)],
            giro=zero, fianco=[(0, 0), (1.05, 0), (1.40, 5), (1.9, 0), (2.7, 0)],
            sguardo=[(0, 0), (1.05, 0), (1.35, 6), (1.95, 6), (2.5, 0), (2.7, 0)],
            mento=[(0, 0), (0.45, 12), (0.90, 14), (1.30, -24), (1.55, -16), (1.95, 24), (2.15, 22), (2.55, 0), (2.7, 0)],
            piedeL=piede((0, L(PL[2])), (2.7, L(PL[2]))), piedeR=piede((0, R(PR[2])), (2.7, R(PR[2]))))
    return dict(q, piega_bacino=zero, manoL=m.mano(False), manoR=m.mano(True))


def tubo(m, passi_dopo=0):
    """Il tubo a ogni istante, mosso da Core/Tubo.cs con gli stessi ordini di Core/PrendeLancia.cs. Dal posto, ma in metri sul mezzo."""
    sul = lambda p: np.c_[-1.70 + p[:, 2], p[:, 1], -2.95 - p[:, 0]]
    ver = lambda v: np.c_[v[:, 2], v[:, 1], -v[:, 0]]
    d = np.c_[0 * m.t, 0 * m.t, m.dietro]
    coda, verso, piedi, mano = sul(m.lancia - d - m.verso * 0.108), ver(m.verso), sul(-d), sul(m.tira - d)
    da, a = (m.prese[2][3] - 0.06, m.prese[2][4]) if m.prende else (9, 9)
    righe = []
    for i, t in enumerate(m.t):
        aggancia = numero("Aggancia")
        rientra = 0.0 if m.prende else (1.0 if t >= aggancia else min(1, (1 / S.FPS) / max(1 / S.FPS, aggancia - 0.1 - t)))
        righe.append(" ".join("%.5f" % x for x in (1 / S.FPS, *coda[i], *verso[i], *piedi[i], float(da <= t < a), float(numero("ScorreDa") < t < numero("ScorreA")), *mano[i], rientra, 0)))
    return prova_tubo.gira(righe, None if m.prende else 3.2)


def stati():
    """PrendeLancia e RiponeLancia nel controller: copie di "Esci" con la loro clip. Li fa uguali Editor/PersonaAnimator.cs."""
    nomi = {"PrendeLancia": "Prende_Lancia", "RiponeLancia": "Ripone_Lancia"}
    t = open(G.CONTROLLER, encoding="utf-8", newline="").read()
    testa, *pezzi = re.split(r"(?m)^(?=--- !u!)", t)
    n_di = lambda p: int(re.match(r"--- !u!\d+ &(-?\d+)", p).group(1))
    miei = {G.numero(x) for s in nomi for x in (s, s + "/fine")}
    pezzi = [p for p in pezzi if n_di(p) not in miei]
    base = next(i for i, p in enumerate(pezzi) if "AnimatorStateMachine:" in p and "m_Name: Base Layer" in p)
    pezzi[base] = re.sub(r"  - serializedVersion: 1\n    m_State: \{fileID: (-?\d+)\}\n    m_Position: \{[^}]*\}\n",
                         lambda m: "" if int(m.group(1)) in miei else m.group(0), pezzi[base])
    figli = ""
    for k, (s, clip) in enumerate(nomi.items()):
        p = next(p for p in pezzi if "\nAnimatorState:" in p and "\n  m_Name: Esci\n" in p)
        v = int(re.search(r"m_Transitions:\n  - \{fileID: (-?\d+)\}", p).group(1))
        tr, n, nt = next(q for q in pezzi if n_di(q) == v), G.numero(s), G.numero(s + "/fine")
        pezzi.append(re.sub(r"m_ExitTime: [\d.]+", "m_ExitTime: 0.97", tr.replace(f"&{v}\n", f"&{nt}\n", 1)))
        p = p.replace(f"{{fileID: {v}}}", f"{{fileID: {nt}}}").replace(f"&{n_di(p)}\n", f"&{n}\n", 1).replace("  m_Name: Esci\n", f"  m_Name: {s}\n", 1)
        pezzi.append(re.sub(r"guid: \w+", "guid: " + S.guid(clip), p, count=1))
        figli += f"  - serializedVersion: 1\n    m_State: {{fileID: {n}}}\n    m_Position: {{x: 300, y: {720 + 60 * k}, z: 0}}\n"
    i = re.search(r"  m_ChildStateMachines:", pezzi[base]).start()
    pezzi[base] = pezzi[base][:i] + figli + pezzi[base][i:]
    open(G.CONTROLLER, "w", encoding="utf-8", newline="").write(testa + "".join(p if p.endswith("\n") else p + "\n" for p in pezzi))
    print("stati PrendeLancia e RiponeLancia in Personaggio.controller")


def main():
    c = S.Corpo()
    prova = sys.argv[sys.argv.index("--prova") + 1] if "--prova" in sys.argv else None
    stampo = None if prova else A.Stampo()
    for nome, prende in (("Prende_Lancia", True), ("Ripone_Lancia", False)):
        fine = numero("PrendeFine" if prende else "RiponeFine")
        n = round(fine * S.FPS)
        t = np.linspace(0, fine, n + 1)
        m = Mossa(prende, t)
        W, anca, P, manca = c.fai(corpo(c, m), t)
        W = {o: np.array(R) if R.ndim == 3 else np.repeat(R[None], n + 1, 0) for o, R in W.items()}
        corte = dita_chiuse(c, W, P, m)
        print(nome, "| piedi che non arrivano, cm:", {k: round(100 * float(v), 1) for k, v in manca.items() if v > 0.005 and "piede" in k}, "| prese che non arrivano, cm:", corte[0], "| polso piegato, gradi:", corte[1])
        if not prova:
            stampo.scrivi(nome, fine, c.sk.locali(W), A.anca_locale(anca), c.sk.fisse, giro=False)
            continue
        Q, al, v = c.sk.locali(W), A.anca_locale(anca), []
        for i in range(n + 1):
            r = dict(c.sk.fisse)
            r.update({o: q[i] for o, q in Q.items()})
            v.append(c.sk.c.posa(r, {"DEF-hips": al[i]}))
        linee, quanti, metri = tubo(m)
        np.savez(os.path.join(prova, nome + ".npz"), v=np.array(v, np.float32), t=t, alta=m.alta, dietro=m.dietro, lancia=m.lancia, verso=m.verso, tubo=linee, quanti=quanti, metri=metri)
    if not prova:
        stati()


if __name__ == "__main__":
    main()
