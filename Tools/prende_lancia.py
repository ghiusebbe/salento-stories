"""
Prendere la lancia dall'autopompa e riporla: le mosse di chi alza la serranda, sgancia la lancia e tira fuori il tubo a bracciate.
Senza Blender e senza Unity: scrive le clip Personaggi/Clip/Prende_Lancia.anim e Ripone_Lancia.anim, e i loro stati in Personaggio.controller.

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
import sale_scende as S

CS = open(os.path.join(F.PERSONAGGI, "..", "..", "..", "Scripts", "Core", "PrendeLancia.cs"), encoding="utf-8").read()
DITA = ["f_index", "f_middle", "f_ring", "f_pinky", "thumb"]
SPESSORE = 0.032                                            # dal polso al centro di quello che stringe (ManiManubrio.Spessore)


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
USCITA = np.array([-0.12, 1.20, 0.61])                      # Naspo.Uscita e Naspo.Soglia, dal posto
SOGLIA = np.array([-0.10, 0.89, 0.425])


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

    def barra(self, r):
        """Capo e punta di quello che la riga r delle prese stringe, dai piedi di chi la porta."""
        n, destra, cosa = len(self.t), r[0] < 0.5, int(r[1])
        uno = lambda *v: np.repeat(np.array([v], float), n, 0)
        if cosa == 1:
            a, b = (0.08, -0.02) if destra else (0.25, 0.15)
            return self.lancia + self.verso * a, self.lancia + self.verso * b
        if cosa == 2:
            d = S.unita(USCITA + np.c_[0 * self.t, 0 * self.t, self.dietro] - self.tira) * 0.05
            return self.tira + d, self.tira - d
        c = np.c_[0 * self.t + TRAVERSO, self.alta - (CINGHIA if cosa == 3 else 0), FUORI + self.dietro]
        d = uno(0.05, 0, 0) if cosa == 0 else uno(0, 0.05, 0)
        return c + d, c - d

    def peso(self, r):
        return sfuma(r[2], r[3], self.t) * (1 - sfuma(r[4], r[5], self.t))

    def mano(self, destra):
        """Il polso fra una presa e l'altra: peso e punto, come li vuole Corpo.fai."""
        righe = [r for r in self.prese if (r[0] < 0.5) == destra]
        spalla = np.array([0.2 if destra else -0.2, 1.40, 0.0])
        tratti = []
        for i, r in enumerate(righe):
            a, b = self.barra(r)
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

    def stringi(self, W, P, capo, punta):
        """W e P: rotazioni e posizioni (nel mondo) delle ossa del braccio in un fotogramma; si cambiano sul posto."""
        self.W, self.P = W, P
        self.posizioni()
        lato = 1.0 if self.s == "R" else -1.0
        n = lambda v: v / np.linalg.norm(v)
        su_piano = lambda v, a: v - a * (v @ a)
        barra, centro, s = n(punta - capo), (capo + punta) / 2, self.p(0).copy()
        l1, l2, lungo = (np.linalg.norm(self.p(a) - self.p(b)) for a, b in ((1, 0), (2, 1), (6, 2)))
        arriva = centro - s
        for _ in range(3):
            dita = n(su_piano(arriva, barra))
            palmo = lato * np.cross(dita, -barra)
            polso = centro - dita * lungo * 0.95 - palmo * SPESSORE
            v = polso - s
            d = min(np.linalg.norm(v), (l1 + l2) * 0.995)
            v = n(v)
            x = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
            fuori = n(su_piano(np.array([lato * 0.55, -1, -0.25]), v))
            piega = s + v * x + fuori * np.sqrt(max(l1 * l1 - x * x, 0))
            manca = np.linalg.norm(polso - s) - d
            polso = s + v * d
            arriva = polso - piega
        self.gira(0, da_a(self.p(1) - s, piega - s))
        self.gira(1, da_a(self.p(2) - self.p(1), polso - self.p(1)))
        q = self.gira_mano(lato, dita, palmo)
        asse = n(polso - piega)
        nocche = self.p(3) - self.p(12)
        a, b = su_piano(nocche, asse), su_piano(q @ nocche, asse)
        self.gira(1, attorno(asse, np.arctan2(np.cross(a, b) @ asse, a @ b) * 0.5))
        self.gira(2, self.gira_mano(lato, dita, palmo))
        verso = lambda g: dita * np.cos(np.radians(g)) + palmo * np.sin(np.radians(g))
        traverso = n(np.cross(dita, palmo))
        for f in (3, 6, 9, 12):
            self.punta(f, verso(40))
            self.punta(f + 1, verso(115))
            self.gira(f + 2, attorno(traverso, np.radians(60)))
        sotto = dita * 0.95 + palmo * 0.25
        self.punta(15, dita * 0.6 - barra * 0.45 + palmo * 0.65)
        self.punta(16, sotto)
        self.gira(17, da_a(sotto, dita - palmo))
        return manca


def dita_chiuse(c, W, P, m):
    """Dopo Corpo.fai: le dita appese alle mani, e le mani strette attorno a quello che tengono."""
    sk, n = c.sk, len(m.t)
    for o in sk.c.ordine:
        if "DEF-f_" in o or "DEF-thumb" in o:
            W[o] = W[sk.su[o]] @ F.da_quat(sk.fisse[o])[:3, :3]
    bracci = {s: Braccio(sk, s) for s in "LR"}
    fuori = {}
    for k, r in enumerate(m.prese):
        b = bracci["R" if r[0] < 0.5 else "L"]
        peso, (capo, punta) = m.peso(r), m.barra(r)
        for i in range(n):
            if peso[i] <= 0:
                continue
            su = sk.su[b.o[0]]
            w, p = {o: W[o][i].copy() for o in b.o + [su]}, {b.o[0]: P[b.o[0]][i].copy()}
            prima = {o: w[sk.su[o]].T @ w[o] for o in b.o}
            manca = b.stringi(w, p, capo[i], punta[i])
            if peso[i] > 0.99:
                fuori[k] = max(fuori.get(k, 0), manca)
            for o in b.o:                                     # a peso intero la presa, a meta' una via di mezzo
                dopo = w[sk.su[o]].T @ w[o]
                v = A.vettore((dopo @ prima[o].T)[None]) * peso[i]
                prima[o] = A.matrice(v)[0] @ prima[o]
            for o in b.o:
                W[o][i] = W[sk.su[o]][i] @ prima[o]
    return {k: round(float(100 * v), 1) for k, v in fuori.items() if v > 0.005}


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
            bacino=[(0, (0, alto, 0)), (0.42, (0.03, alto - 0.12, -0.05)), (0.60, (0.03, alto - 0.12, -0.04)), (1.04, (0.03, alto + 0.012, 0.07)), (1.30, (0.02, alto - 0.005, 0.04)),
                    (1.75, (0.01, alto - 0.02, 0.05)), (2.05, (0.01, alto - 0.01, 0.01)), (2.42, (0, alto - 0.03, 0.03)), (2.90, (0.03, alto - 0.11, -0.05)),
                    (3.38, (0.01, alto - 0.10, 0.03)), (3.80, (0.02, alto - 0.05, -0.07)), (4.30, (0, alto, 0)), (4.45, (0, alto, 0))],
            bacino_giu=[(0, 0), (0.42, 16), (0.60, 15), (1.04, -3), (1.3, 0), (1.75, 6), (2.05, 2), (2.42, 8), (2.90, -7), (3.38, 6), (3.80, -6), (4.25, 0), (4.45, 0)],
            china=[(0, 0), (0.42, 32), (0.60, 29), (1.04, -6), (1.30, 3), (1.75, 17), (2.05, 6), (2.42, 20), (2.90, -12), (3.08, -10), (3.38, 18), (3.82, -13), (4.05, -6), (4.30, 0), (4.45, 0)],
            torce=[(0, 0), (0.42, -14), (1.04, -16), (1.35, 0), (1.75, 0), (2.05, 4), (2.45, 20), (2.95, -16), (3.08, -14), (3.40, 20), (3.88, -16), (4.30, 0), (4.45, 0)],
            giro=[(0, 0), (2.45, 0), (2.90, 16), (3.40, 14), (3.9, 8), (4.30, 0), (4.45, 0)],
            fianco=[(0, 0), (0.5, 0), (1.04, 5), (1.35, 0), (4.45, 0)],
            sguardo=[(0, 0), (0.35, 8), (1.04, 6), (1.5, 0), (2.4, -8), (3.0, -4), (3.4, -8), (4.25, 0), (4.45, 0)],
            mento=[(0, 0), (0.36, 32), (0.60, 24), (1.02, -24), (1.28, -6), (1.70, 14), (2.05, 12), (2.42, 24), (2.95, 12), (3.38, 24), (3.88, 10), (4.25, 0), (4.45, 0)],
            piedeL=piede((0, L(PL[2])), (3.48, L(PL[2])), (3.68, L(-0.40, 0.08, gL, 16)), (3.90, L(PL[2] + fine)), (4.45, L(PL[2] + fine))),
            piedeR=piede((0, R(PR[2])), (2.46, R(PR[2])), (2.64, R(-0.32, 0.09, gR + 8, 18, 0.17)), (2.84, R(PR[2] + fine, 0, gR + 20, 0, 0.19)), (3.96, R(PR[2] + fine, 0, gR + 20, 0, 0.19)),
                         (4.08, R(PR[2] + fine, 0.045, gR + 8, 6, 0.165)), (4.22, R(PR[2] + fine)), (4.45, R(PR[2] + fine))))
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


def tubo(m):
    """Il tubo a ogni istante: gli stessi punti di Lancia.Stendi (Core/Lancia.cs)."""
    t, n = m.t, len(m.t)
    d = np.c_[0 * t, 0 * t, m.dietro]
    uno = lambda *v: np.repeat(np.array([v], float), n, 0)
    A0, S0 = USCITA + d, SOGLIA + d
    C = m.lancia - m.verso * 0.12
    if m.prende:
        tira, cala, posa = sfuma(2.30, 2.46, t) * (1 - sfuma(3.95, 4.2, t)), sfuma(2.75, 3.95, t), sfuma(3.95, 4.4, t)
    else:
        tira, cala, posa = 0 * t, 1 - sfuma(0.05, 0.7, t), 1 - sfuma(0, 0.5, t)
    mix = lambda a, b, u: a + (b - a) * np.asarray(u).reshape(-1, 1)
    H = mix(mix(A0, C, 0.5 + 0 * t) - [0, 0.10, 0], m.tira, tira)
    terra = [uno(-0.16, 0.035, 0.28) + d, uno(-0.40, 0.035, 0.10), uno(-0.05, 0.035, -0.50), uno(0.42, 0.035, -0.28)]
    teso = [mix(A0, H, 0.33 + 0 * t), mix(H, C, 0.15 + 0 * t) - [0, 0.05, 0], mix(H, C, 0.45 + 0 * t) - [0, 0.10, 0], mix(H, C, 0.75 + 0 * t) - [0, 0.07, 0]]
    teso[0][:, 1] = np.maximum(teso[0][:, 1], SOGLIA[1])
    giu = [posa, cala, cala, cala]
    soglia = mix(mix(A0, H, 0.2 + 0 * t), S0, posa)
    P = [A0, soglia, mix(teso[0], terra[0], giu[0]), mix(H, mix(terra[0], terra[1], 0.5 + 0 * t), posa)] + [mix(a, b, u) for a, b, u in zip(teso[1:], terra[1:], giu[1:])]
    P += [mix(P[-1], C, 0.55 + 0 * t) - [0, 0.02, 0.12], C]
    return np.stack(P, 1)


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
        print(nome, "| piedi che non arrivano, cm:", {k: round(100 * float(v), 1) for k, v in manca.items() if v > 0.005 and "piede" in k}, "| prese che non arrivano, cm:", corte)
        if not prova:
            stampo.scrivi(nome, fine, c.sk.locali(W), A.anca_locale(anca), c.sk.fisse, giro=False)
            continue
        Q, al, v = c.sk.locali(W), A.anca_locale(anca), []
        for i in range(n + 1):
            r = dict(c.sk.fisse)
            r.update({o: q[i] for o, q in Q.items()})
            v.append(c.sk.c.posa(r, {"DEF-hips": al[i]}))
        np.savez(os.path.join(prova, nome + ".npz"), v=np.array(v, np.float32), t=t, alta=m.alta, dietro=m.dietro, lancia=m.lancia, verso=m.verso, tubo=tubo(m))
    if not prova:
        stati()


if __name__ == "__main__":
    main()
