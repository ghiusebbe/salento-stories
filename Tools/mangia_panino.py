"""
Uccio che compra il panino e se lo mangia, senza Unity: gli stessi conti di Missions/Tabacchi.Panino.cs, Core/Panino.cs e Core/Presa.cs (Stringi)
sopra la clip vera di chi sta fermo o cammina. Pose e tempi si leggono dal codice: cambiati lì, si rilancia e si guarda.

    python3 Tools/mangia_panino.py <uscita.npz> [cammina] [passo in secondi, 0.0333]

Stampa quanto le mani restano lontane da dove dovrebbero stringere, quanto si piega il polso e a che distanza sta la punta del panino dalle labbra.
Nel file (spazio della stanza, x di lato, y su, z verso il fondo): vertici di chi compra e di chi serve, posizione e assi del panino, quale
forma si vede, istanti. Chi serve ha il corpo di Uccio. uccio.fbx e' in Git LFS.
"""
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fbx_corpo as F
import prende_lancia as L
import sale_scende as S
from prende_lancia import attorno

SCRIPTS = os.path.join(F.PERSONAGGI, "..", "..", "..", "Scripts")
P_CS = open(os.path.join(SCRIPTS, "Core", "Panino.cs"), encoding="utf-8").read()
T_CS = open(os.path.join(SCRIPTS, "Missions", "Tabacchi.Panino.cs"), encoding="utf-8").read()
n = lambda v: v / np.linalg.norm(v)
piano = lambda v, a: v - a * (v @ a)
liscia = lambda u: (lambda q: q * q * (3 - 2 * q))(float(np.clip(u, 0, 1)))
fra = lambda a, b, t: liscia((t - a) / (b - a))
mescola = lambda a, b, k: a + (b - a) * k


def num(cs, k):
    return float(re.search(r"\b" + k + r" = (-?[\d.]+)f", cs).group(1))


def vet(cs, k):
    return np.array([float(x.strip().rstrip("f")) for x in re.search(r"\b" + k + r" = new Vector3\((.*?)\)", cs).group(1).split(",")])


APRE, ASPETTA, SALE, MORDE, SCENDE, MASTICA, VIA = (num(P_CS, k) for k in ("Apre", "Aspetta", "Sale", "Morde", "Scende", "Mastica", "Via"))
GIRO, BOCCONI = SALE + MORDE + SCENDE + MASTICA, 4
LUNGO = [float(x) for x in re.findall(r"([\d.]+)f", re.search(r"s_lungo = \{(.*?)\}", P_CS).group(1))]
TS = {k: num(T_CS, k) for k in ("TSotto", "TSu", "TPorge", "TTende", "TArriva", "TStringe", "TLascia", "TTorna", "Scosta", "ChinaServe", "ChinaCompra")}
slerp = lambda a, b, k: L.attorno_da(n(a), n(b), k)


class Chi:
    """Una persona: la posa dell'animazione, il busto che si china, la mano destra che stringe."""
    def __init__(self, posto, verso):
        self.c = S.Corpo().sk
        self.posto, self.gira = np.array(posto, float), np.diag([verso, 1.0, verso])
        self.mano = L.Braccio(self.c, "R")
        self.ordine = self.c.c.ordine

    def anima(self, rot, pos):
        Z = np.diag([1.0, 1, -1])
        M = self.c.c.pose(rot, pos)
        self.rot, self.pos = dict(rot), pos
        self.W = {o: Z @ m[:3, :3] @ Z for o, m in M.items()}          # coi versi suoi, non della stanza
        self.P = {o: m[:3, 3] * [1, 1, -1] for o, m in M.items()}
        self.rel = {o: (self.W[s].T @ self.W[o], self.W[s].T @ (self.P[o] - self.P[s])) for o in self.ordine for s in [self.c.su.get(o)] if s in self.W}
        self.toccate = set()

    def china(self, osso, gradi):
        """Gira un osso in avanti e si porta dietro tutto quello che ci sta attaccato."""
        if abs(gradi) < 1e-6:
            return
        q = attorno(np.array([1.0, 0, 0]), np.radians(gradi))
        self.W[osso] = q @ self.W[osso]
        self.toccate.add(osso)
        mossi = {osso}
        for o in self.ordine:
            s = self.c.su.get(o)
            if s in mossi and o != osso:
                r, t = self.rel[o]
                self.W[o], self.P[o] = self.W[s] @ r, self.P[s] + self.W[s] @ t
                mossi.add(o)
        s = self.c.su[osso]
        self.rel[osso] = (self.W[s].T @ self.W[osso], self.rel[osso][1])

    def stringi(self, dove, asse, palmo, raggio, peso, chiude):
        if peso <= 0:
            return 0, 0
        m = self.mano
        prima = {o: self.W[self.c.su[o]].T @ self.W[o] for o in m.o}
        manca = m.stringi(self.W, self.P, dove + asse * 0.05, dove - asse * 0.05, raggio, palmo, chiude)
        for o in m.o:
            a, b = F.a_quat(prima[o]), F.a_quat(self.W[self.c.su[o]].T @ self.W[o])
            self.rel[o] = (F.da_quat(n(a * (1 - peso) + (b if a @ b > 0 else -b) * peso))[:3, :3], self.rel[o][1])
            self.toccate.add(o)
        return manca, m.storto

    def pelle(self):
        for o in self.toccate:
            self.rot[o] = F.a_quat(self.rel[o][0])
        return self.nella(self.c.c.posa(self.rot, self.pos))

    def nella(self, p):
        return p @ self.gira + self.posto

    def sua(self, p):
        return (np.asarray(p) - self.posto) @ self.gira


def main():
    uscita, cammina = sys.argv[1], "cammina" in sys.argv
    dt = next((float(a) for a in sys.argv[2:] if a[0].isdigit()), 1 / 30)
    fermo, passo = F.Clip("Gesto_Fermo_Loop"), F.Clip("Walk_Loop")
    io, lui = Chi(vet(T_CS, "PostoCompra"), 1.0), Chi(vet(T_CS, "PostoServe"), -1.0)
    sotto, sopra, passa = vet(T_CS, "SottoBanco"), vet(T_CS, "SopraBanco"), vet(T_CS, "Passaggio")
    asse_s, su = np.array([-1.0, 0, 0]), np.array([0, 1.0, 0])
    V, U, C, A, Q, T = [], [], [], [], [], []
    D = {"compra manca cm": [], "serve manca cm": [], "polso compra": [], "polso serve": [], "polso mangia": [], "punta-labbra cm": [], "mano nel marmo cm": []}
    t, da, fine = 0.0, None, TS["TLascia"] + APRE + ASPETTA + BOCCONI * GIRO + VIA
    while t < fine:
        clip = passo if cammina and t > TS["TTorna"] else fermo
        io.anima(*clip.a(t % clip.fine))
        lui.anima(*fermo.a((t + 1.3) % fermo.fine))
        p = mescola(mescola(sotto, sopra, fra(TS["TSotto"], TS["TSu"], t)), passa, fra(TS["TSu"] - 0.1, TS["TPorge"], t))
        peso = fra(0, TS["TSotto"], t) * (1 - fra(TS["TLascia"] + 0.34, TS["TTorna"], t))
        sua = mescola(p, vet(T_CS, "MentreTorna"), fra(TS["TLascia"], TS["TLascia"] + 0.45, t))
        ch = TS["ChinaServe"] * fra(TS["TSu"], TS["TPorge"], t) * (1 - fra(TS["TLascia"], TS["TTorna"], t))
        for o, k in (("DEF-spine.001", 0.5), ("DEF-spine.002", 0.5), ("DEF-head", -0.6)):
            lui.china(o, ch * k)
        m, st = lui.stringi(lui.sua(sua + asse_s * TS["Scosta"]), asse_s @ lui.gira, su, 0.034, peso, 1 - fra(TS["TStringe"], TS["TLascia"], t))
        if peso > 0.99:
            D["serve manca cm"].append(m * 100) if "-v" not in sys.argv else print("serve", round(t, 2), round(m * 100, 1), round(st)); D["polso serve"].append(st)
        if t < TS["TLascia"]:
            peso, chiude = fra(TS["TTende"], TS["TTende"] + 0.38, t), fra(TS["TArriva"], TS["TStringe"], t)
            mia = mescola(vet(T_CS, "PrimaDiTendere"), p, fra(TS["TTende"] + 0.22, TS["TArriva"], t))
            ch = TS["ChinaCompra"] * fra(TS["TTende"] + 0.1, TS["TArriva"], t)
            for o, k in (("DEF-spine.001", 0.5), ("DEF-spine.002", 0.5), ("DEF-head", -0.6)):
                io.china(o, ch * k)
            m, st = io.stringi(io.sua(mia), asse_s, -su, 0.034, peso, chiude)
            if peso > 0.99:
                D["compra manca cm"].append(m * 100) if "-v" not in sys.argv else print("compra", round(t, 2), round(m * 100, 1), round(st)); D["polso compra"].append(st)
            da = (io.sua(p), asse_s, -su)
            cosa, ax, pal, quale = p, asse_s, -su, 0 if t > TS["TSotto"] else -1
        else:
            # Panino.Avanti e Panino.Posa
            x = t - TS["TLascia"]
            q = x - APRE - ASPETTA
            giro = int(np.clip(np.floor(q / GIRO), 0, BOCCONI - 1))
            r = q - giro * GIRO
            alla = 0 if q < 0 else liscia(r / SALE) if r < SALE else 1 if r < SALE + MORDE else 1 - liscia((r - SALE - MORDE) / SCENDE)
            morsi = giro + (1 if r > SALE + MORDE / 2 else 0) if q > 0 else 0
            for o, k in (("DEF-spine.001", 0.5), ("DEF-spine.002", 0.5), ("DEF-head", -0.6)):
                io.china(o, TS["ChinaCompra"] * (1 - liscia(x / APRE)) * k)
            io.china("DEF-neck", num(P_CS, "ChinaCollo") * alla)
            io.china("DEF-head", num(P_CS, "ChinaTesta") * alla)
            petto = io.P["DEF-upper_arm.R"] + vet(P_CS, "PettoDove")
            bocca, a = io.P["DEF-head"] + io.W["DEF-head"] @ vet(P_CS, "BoccaOsso"), n(vet(P_CS, "BoccaAsse"))
            dove = mescola(petto, bocca - a * (LUNGO[giro] - num(P_CS, "Dentro")), alla)
            asse = slerp(vet(P_CS, "PettoAsse"), a, alla)
            palmo = slerp(vet(P_CS, "PettoPalmo"), vet(P_CS, "BoccaPalmo"), alla)
            if x < APRE:
                u = liscia(x / APRE)
                dove, asse, palmo = mescola(da[0], dove, u), slerp(da[1], asse, u), slerp(da[2], palmo, u)
            raggio = mescola(0.034, 0.020, np.clip((x - (APRE + ASPETTA + (BOCCONI - 1) * GIRO + SALE + MORDE)) / SCENDE, 0, 1)) if morsi >= BOCCONI else 0.034
            f = x - (APRE + ASPETTA + BOCCONI * GIRO)
            peso = 1 - liscia(f / VIA) if f > 0 else 1
            m, st = io.stringi(dove, asse, palmo, raggio, peso, 1.0)
            if peso > 0.99:
                D["compra manca cm"].append(m * 100); D["polso mangia"].append(st)
            if alla == 1:
                D["punta-labbra cm"].append(100 * np.linalg.norm(dove + asse * LUNGO[giro] - bocca))
            cosa, ax, pal = io.nella(dove), asse @ io.gira, palmo @ io.gira
            quale = -1 if f > VIA * 0.45 else 0 if x < APRE * 0.7 else 1 + morsi
        px = n(piano(pal, ax))
        pelle = [io.pelle(), lui.pelle()]
        for v in pelle:                                     # il bancone: alto 1,02, da 1,12 a 1,80
            nel = (v[:, 2] > 1.13) & (v[:, 2] < 1.79) & (v[:, 1] < 1.02)
            D["mano nel marmo cm"].append(100 * (1.02 - v[nel, 1].min()) if nel.any() else 0)
        V.append(pelle[0].astype(np.float32)); U.append(pelle[1].astype(np.float32))
        C.append(cosa); A.append(np.stack([px, ax, np.cross(px, ax)]))
        Q.append(quale); T.append(t)
        t += dt
    for k, v in D.items():
        print(k, "%.1f..%.1f" % (min(v), max(v)) if v else "-")
    np.savez(uscita, compra=np.array(V), serve=np.array(U), dove=np.array(C), assi=np.array(A), forma=np.array(Q), t=np.array(T))


if __name__ == "__main__":
    main()
