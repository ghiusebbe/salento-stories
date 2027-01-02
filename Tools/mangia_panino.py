"""
Uccio che compra un panino, un pasticciotto o un caffè e se lo manda giù, o se lo fa a casa con la moka, senza Unity: gli stessi conti di
Missions/AlBanco.cs, Missions/CaffeDellaMoka.cs, Core/Spuntino.cs, Core/Liquido.cs e Core/Presa.cs (Stringi) sopra la clip vera di chi sta fermo o cammina. Pose e tempi si leggono dal codice: cambiati
lì, si rilancia e si guarda.

    python3 Tools/mangia_panino.py <uscita.npz> <panino|pasticciotto|caffe|tazzina|moka> [putea|bar|pasticceria] [cammina] [passo in secondi, 0.0333]

Stampa quanto le mani restano lontane da dove dovrebbero stringere, quanto si piega il polso, a che distanza sta la punta (o l'orlo) dalle labbra e
quanto le mani entrano nel marmo. Nel file (nel posto: x di lato, y su, z verso il fondo): vertici di chi compra e di chi serve, posizione e assi della
cosa, quale forma si vede (-1 nessuna), vertici del caffè e posto del ghiaccio, istanti. Chi serve ha il corpo di Uccio; con la moka non c'è
nessuno, e ci sono posto, assi della moka e lunghezza del filo di caffè. La tazzina è quella del tabacchi. uccio.fbx e' in Git LFS.
"""
import json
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
leggi = lambda *p: open(os.path.join(SCRIPTS, *p), encoding="utf-8").read()
P_CS, T_CS, Q_CS, M_CS, TAB_CS = leggi("Core", "Spuntino.cs"), leggi("Missions", "AlBanco.cs"), leggi("Core", "Liquido.cs"), leggi("Missions", "CaffeDellaMoka.cs"), leggi("Missions", "Tabacchi.cs")
n = lambda v: v / np.linalg.norm(v)
piano = lambda v, a: v - a * (v @ a)
liscia = lambda u: (lambda q: q * q * (3 - 2 * q))(float(np.clip(u, 0, 1)))
fra = lambda a, b, t: liscia((t - a) / (b - a))
mescola = lambda a, b, k: a + (b - a) * k
su = np.array([0, 1.0, 0])


def num(cs, k):
    return float(re.search(r"\b" + k + r" = (-?[\d.]+)f", cs).group(1))


def vet(cs, k):
    return np.array([float(x.strip().rstrip("f")) for x in re.search(r"\b" + k + r" = new Vector3\((.*?)\)", cs).group(1).split(",")])


class Cibo:
    """Una ricetta di Core/Spuntino.cs."""
    def __init__(self, nome):
        r = re.search(r"Cibo " + nome + r" = new Cibo\s*\{(.*?)\};", P_CS, re.S).group(1)
        for k in ("Raggio", "RaggioFine", "Apre", "Aspetta", "Sale", "Morde", "Scende", "Mastica", "Via", "Dentro", "ChinaCollo", "ChinaTesta"):
            setattr(self, k, num(r, k))
        for k in ("PettoDove", "PettoAsse", "PettoPalmo", "BoccaAsse", "BoccaPalmo"):
            setattr(self, k, vet(r, k))
        elenco = lambda k: [float(x) for x in re.findall(r"([\d.]+)f", re.search(k + r" = new\[\] \{(.*?)\}", r).group(1))]
        self.Lungo, self.Beve = elenco("Lungo"), "Beve = true" in r
        self.Inclina = elenco("Inclina") if self.Beve else None
        self.Vaso = [float(x) for x in re.findall(r"(-?[\d.]+)f", re.search(r"Vaso = new\[\] \{(.*?)\}", r).group(1))] if "Vaso" in r else None
        self.Bocconi, self.Giro = len(self.Lungo), self.Sale + self.Morde + self.Scende + self.Mastica

    def versa(self, r):
        return fra(self.Sale * 0.55, self.Sale + self.Morde * 0.45, r) * (1 - fra(self.Sale + self.Morde * 0.85, self.Sale + self.Morde + self.Scende * 0.75, r))


TS = {k: num(T_CS, k) for k in ("TSotto", "TSu", "TPorge", "TTende", "TArriva", "TStringe", "TLascia", "TTorna", "Scosta", "ChinaServe", "ChinaCompra",
                               "Prepara", "ChinaPosa", "ChinaPrende", "PPosa", "PApre", "PVia", "PGiu", "PTende", "PArriva", "PStringe", "ServeX", "ServeDietro", "ServeArriva", "PosaDietro")}
VIA = {k: num(P_CS, k) for k in ("ViaPosa", "ViaApre", "ViaIndietro", "ChinaPosa", "Comodo", "GradiAlMetro")}
sporge = lambda gradi, lontano: gradi + VIA["GradiAlMetro"] * max(0, lontano - VIA["Comodo"])
slerp = lambda a, b, k: L.attorno_da(n(a), n(b), k)


def posto(quale):
    """(origine, altezza del piano dal pavimento, profondità, dove sta di solito chi serve): i bar da world.json, l'alimentari da Tabacchi.cs."""
    tre = lambda s: np.array([float(x.strip().rstrip("f")) for x in s.split(",")])
    if quale in ("putea", "tabacchi"):
        r = re.search(r"IEnumerator " + ("Panino" if quale == "putea" else "Caffe") + r"\(.*?origine = m_stanza.TransformPoint\((.*?)\).*?alto = ([\d.]+)f, largo = ([\d.]+)f(?:, macchina = m_stanza.TransformPoint\((.*?)\))?", TAB_CS, re.S)
        o = tre(r.group(1))
        return o, float(r.group(2)), float(r.group(3)), np.array([0.72, o[1], 2.25]) if quale == "putea" else tre(r.group(4))
    if quale == "casa":                                   # la cucina sta a sinistra: qui è girata come gli altri banchi, col muro in fondo
        r = re.search(r"Cucina = .*?alto = ([\d.]+)f, largo = ([\d.]+)f", leggi("Missions", "Casa.cs"))
        return np.zeros(3), float(r.group(1)), float(r.group(2)), None
    w = json.load(open(os.path.join(SCRIPTS, "..", "Resources", "Salento", "world.json"), encoding="utf-8"))
    d = next(p for p in w["pois"] if p["id"] == "galatina_" + quale)["interno"]
    x, alto, davanti, dietro = (float(v) for v in d["servizio"].split(","))
    pav = float(d["stanza"].split(",")[4])
    casa = d["persone"].split(";")[0].split(":")[1].split(",")
    return np.array([x, pav, davanti]), alto - pav, dietro - davanti, np.array([float(casa[0]), pav, float(casa[1])])


class Caffe:
    """Core/Liquido.cs: il pelo resta in piano."""
    def __init__(self, vaso=None):
        for k in ("Fondo", "Orlo", "RaggioFondo", "RaggioOrlo", "Pieno", "Resto", "MezzoCubetto", "Gruppo"):
            setattr(self, k, num(Q_CS, k))
        if vaso:
            self.Fondo, self.Orlo, self.RaggioFondo, self.RaggioOrlo, self.Pieno, self.Resto = vaso

    def muovi(self, livello, alto_mondo, N=16, G=3):
        F0, O = self.Fondo, self.Orlo
        cima, pende = F0 + (O - F0) * 0.97, max(alto_mondo[1], 0.12)
        giu = np.array([-alto_mondo[0], -alto_mondo[2]]) / pende
        quanto, a, b = mescola(self.Resto, self.Pieno, livello) * (O - F0), F0 - 0.25, O + 0.25
        g = np.r_[np.arange(8) / 8, np.arange(16) / 16] * 2 * np.pi
        r = self.RaggioOrlo * np.r_[np.full(8, 0.45), np.full(16, 0.85)]
        alza = giu[0] * r * np.cos(g) + giu[1] * r * np.sin(g)
        for _ in range(14):
            m = (a + b) / 2
            if (np.clip(m + alza, F0, cima) - F0).mean() < quanto:
                a = m
            else:
                b = m
        asse = (a + b) / 2
        raggio = lambda y: self.RaggioFondo + (self.RaggioOrlo - self.RaggioFondo) * (y - F0) / (O - F0)
        v = [[0, np.clip(asse, F0, cima), 0]]
        q = np.arange(N) / N * 2 * np.pi
        for k in range(G):
            r = np.full(N, self.RaggioFondo * (k + 1) / G)
            y = np.clip(asse + (giu[0] * np.cos(q) + giu[1] * np.sin(q)) * r, F0, cima)
            if k == G - 1:
                r = raggio(y)
                y = np.clip(asse + (giu[0] * np.cos(q) + giu[1] * np.sin(q)) * r, F0, cima)
            v += np.stack([np.cos(q) * r, y, np.sin(q) * r], 1).tolist()
        v += v[-N:]
        v += np.stack([np.cos(q) * self.RaggioFondo, np.full(N, F0), np.sin(q) * self.RaggioFondo], 1).tolist()
        return np.array(v), self.ghiaccio(asse, giu, cima)

    def ghiaccio(self, asse, giu, cima):
        """Posizione e, nelle colonne dopo, assi dei cubetti rispetto al bicchiere."""
        ripido, R, h = np.linalg.norm(giu), self.RaggioFondo, self.MezzoCubetto
        s0 = 0.5 * (max(-R, (self.Fondo - asse) / ripido) + min(R, (cima - asse) / ripido)) if ripido > 0.01 else 0
        cos = 1 / np.sqrt(1 + ripido ** 2)
        p = max(0, R - self.Gruppo * cos - h * ripido * cos)
        s0 = np.clip(s0, -p, p)
        sale = self.Gruppo * ripido * cos + h * cos
        d = giu / ripido * s0 if ripido > 0.01 else np.zeros(2)
        y = np.clip(asse + ripido * s0, self.Fondo + min(sale, 0.03), max(self.Fondo + 0.03, self.Orlo - sale))
        alto = n(np.array([-giu[0], 1, -giu[1]]))
        giro = L.da_a(su, alto)
        return np.column_stack([[d[0], y, d[1]], giro])


class Chi:
    """Una persona: la posa dell'animazione, il busto che si china, la mano destra che stringe."""
    def __init__(self, posto, verso):
        self.c = S.Corpo().sk
        self.metti(posto, verso)
        self.mano = L.Braccio(self.c, "R")
        self.ordine = self.c.c.ordine

    def metti(self, posto, verso):
        """verso: gradi, 0 = verso il fondo."""
        self.posto, self.gira = np.array(posto, float), attorno(su, np.radians(verso)).T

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
        return (np.asarray(p) - self.posto) @ self.gira.T


def busto(chi, gradi):
    for o, k in (("DEF-spine.001", 0.5), ("DEF-spine.002", 0.5), ("DEF-head", -0.6)):
        chi.china(o, gradi * k)


def spuntino(io, c, x, da, marmo, D):
    """Spuntino.Avanti e Posa, x secondi dopo Mangia: (posizione, asse, palmo) coi versi di chi mangia, forma, livello del caffè, l'ha posato."""
    q = x - c.Apre - c.Aspetta
    giro = int(np.clip(np.floor(q / c.Giro), 0, c.Bocconi - 1))
    r = q - giro * c.Giro
    alla = 0 if q < 0 else liscia(r / c.Sale) if r < c.Sale else 1 if r < c.Sale + c.Morde else 1 - liscia((r - c.Sale - c.Morde) / c.Scende)
    morsi = giro + (1 if r > c.Sale + c.Morde / 2 else 0) if q > 0 else 0
    fine = x - (c.Apre + c.Aspetta + c.Bocconi * c.Giro)
    china = da[3] * (1 - liscia(x / c.Apre))
    if fine > 0 and marmo is not None:
        china = sporge(VIA["ChinaPosa"], io.sua(marmo)[2]) * liscia(fine / VIA["ViaPosa"]) * (1 - fra(VIA["ViaApre"], VIA["ViaIndietro"], fine))
    busto(io, china)
    io.china("DEF-neck", c.ChinaCollo * alla)
    io.china("DEF-head", c.ChinaTesta * alla)
    petto = io.P["DEF-upper_arm.R"] + c.PettoDove
    bocca, a = io.P["DEF-head"] + io.W["DEF-head"] @ vet(P_CS, "BoccaOsso"), n(c.BoccaAsse)
    if c.Beve:
        g = np.radians(c.Inclina[giro]) * max(c.versa(r), 0.65 * alla)
        asse, labbro = su * np.cos(g) + a * np.sin(g), a * np.cos(g) - su * np.sin(g)
        dove = mescola(petto, bocca - asse * c.Lungo[giro] - labbro * (c.Raggio - c.Dentro), alla)
    else:
        dove, asse = mescola(petto, bocca - a * (c.Lungo[giro] - c.Dentro), alla), slerp(c.PettoAsse, a, alla)
    palmo = slerp(c.PettoPalmo, c.BoccaPalmo, alla)
    if x < c.Apre:
        u = liscia(x / c.Apre)
        dove, asse, palmo = mescola(da[0], dove, u), slerp(da[1], asse, u), slerp(da[2], palmo, u)
    raggio, peso, chiude, posato = c.Raggio, 1.0, 1.0, False
    if morsi >= c.Bocconi:
        raggio = mescola(c.Raggio, c.RaggioFine, np.clip((x - (c.Apre + c.Aspetta + (c.Bocconi - 1) * c.Giro + c.Sale + c.Morde)) / c.Scende, 0, 1))
    if fine > 0 and marmo is not None:
        b = io.sua(marmo)
        dove = mescola(petto, b, liscia(fine / VIA["ViaPosa"])) + su * 0.05 * np.sin(np.pi * np.clip(fine / VIA["ViaPosa"], 0, 1))
        dove = mescola(dove, petto, fra(VIA["ViaApre"], VIA["ViaIndietro"], fine))
        chiude, posato = 1 - fra(VIA["ViaPosa"], VIA["ViaApre"], fine), fine > VIA["ViaPosa"]
        peso = 1 - fra(VIA["ViaIndietro"] - 0.08, c.Via, fine)
    elif fine > 0:
        peso = 1 - liscia(fine / min(c.Via, 0.55))
    m, st = io.stringi(dove, asse, palmo, raggio, peso, chiude)
    if peso > 0.99:
        D["compra manca cm"].append(m * 100); D["polso mangia"].append(st)
        if "-v" in sys.argv:
            print("compra %.2f manca %.1f polso %.0f" % (x, m * 100, st))
    if alla == 1:
        orlo = dove + asse * c.Lungo[giro] + (labbro * c.Raggio if c.Beve else 0)
        D["punta-labbra cm"].append(100 * np.linalg.norm(orlo - bocca))
    forma = (0 if c.Beve else -1 if fine > min(c.Via, 0.55) * 0.45 else 0 if x < c.Apre * 0.7 else 1 + morsi)
    livello = 1 - (giro + np.clip((r - c.Sale - c.Morde * 0.25) / (c.Morde * 0.6), 0, 1)) / c.Bocconi
    return dove, asse, palmo, forma, livello, posato


def nel_marmo(pelle, origine, alto, largo, D, chi, t):
    o = pelle - origine
    nel = (o[:, 1] > 0.6) & (o[:, 2] > 0.01) & (o[:, 2] < largo - 0.01) & (o[:, 1] < alto)
    if "-v" in sys.argv and nel.any() and alto - o[nel, 1].min() > 0.015:
        print("nel marmo", chi, "%.2f" % t, "%.1f cm a" % (100 * (alto - o[nel, 1].min())), np.round(o[nel][o[nel, 1].argmin()], 2))
    D["mani nel marmo cm"].append(100 * (alto - o[nel, 1].min()) if nel.any() else 0)


def assi_di(asse, avanti):
    """LookRotation(avanti, asse): le tre righe sono gli assi della cosa."""
    av = n(piano(avanti, asse))
    return np.stack([np.cross(asse, av), asse, av])


def moka(uscita, dt):
    """Missions/CaffeDellaMoka.cs: la moka dal fuoco, il caffè nella tazzina, la moka sul fuoco, e si beve."""
    c, (origine, alto, largo, _) = Cibo("Tazzina"), posto("casa")
    K = {k: num(M_CS, k) for k in ("RaggioManico", "Pende", "ChinaMoka", "ChinaVersa", "ChinaTazza", "Su", "MPrende", "MStringe", "MSopra", "MVersa", "MSmette", "MTorna", "MLascia", "MTazza", "MFine")}
    A = lambda k: origine + vet(M_CS, k) + [0, alto, 0]
    fuoco, marmo, becco, sinistra = A("SulFuoco"), A("SulMarmo"), vet(M_CS, "Becco"), np.array([-1.0, 0, 0])
    io, fermo, liquido = Chi(origine + vet(T_CS, "PostoCompra"), 0), F.Clip("Gesto_Fermo_Loop"), Caffe(c.Vaso)
    fine = K["MFine"] + c.Apre + c.Aspetta + c.Bocconi * c.Giro + c.Via
    fuori = {k: [] for k in ("compra", "dove", "assi", "forma", "t", "caffe", "ghiaccio", "moka", "moka_assi", "filo")}
    D = {k: [] for k in ("compra manca cm", "manico manca cm", "polso compra", "polso mangia", "punta-labbra cm", "mani nel marmo cm", "becco sopra l'orlo cm", "becco dal centro cm", "testa sotto la cappa cm")}
    t, da = 0.0, None
    while t < fine:
        io.anima(*fermo.a(t % fermo.fine))
        sopra = fra(K["MStringe"], K["MSopra"], t) * (1 - fra(K["MSmette"] + 0.15, K["MTorna"], t))
        g = np.radians(K["Pende"] * fra(K["MSopra"] - 0.15, K["MVersa"], t) * (1 - fra(K["MSmette"] - 0.1, K["MSmette"] + 0.35, t)))
        q = mescola(fuoco, A("Versando"), sopra) + su * K["Su"] * np.sin(np.pi * sopra)
        asse, palmo = su * np.cos(g) + sinistra * np.sin(g), sinistra * np.cos(g) - su * np.sin(g)
        ma = assi_di(asse, np.cross(palmo, asse))
        punta, filo = q + becco @ ma, 0
        if K["MVersa"] < t < K["MSmette"]:
            filo = punta[1] - marmo[1] + 0.005
            D["becco sopra l'orlo cm"].append(100 * (punta[1] - marmo[1] - c.Lungo[0])); D["becco dal centro cm"].append(100 * np.hypot(*(punta - marmo)[[0, 2]]))
        livello, posato, forma, cosa, ax, pal = float(np.clip((t - K["MVersa"]) / (K["MSmette"] - K["MVersa"]), 0, 1)), True, 0, marmo, su, sinistra
        if t < K["MFine"]:
            if t < K["MLascia"]:
                mano, a, p, r = mescola(origine + vet(T_CS, "PrimaDiTendere"), q, fra(0.25, K["MPrende"], t)), asse, palmo, K["RaggioManico"]
                ch, peso, chiude = mescola(K["ChinaMoka"], K["ChinaVersa"], sopra) * fra(0.1, K["MPrende"], t), fra(0, 0.38, t), fra(K["MPrende"], K["MStringe"], t) * (1 - fra(K["MTorna"], K["MLascia"], t))
            else:
                mano = mescola(mescola(fuoco, A("Scansa"), fra(K["MLascia"], K["MLascia"] + 0.42, t)), marmo, fra(K["MLascia"] + 0.30, K["MTazza"], t))
                a, p, r, peso, chiude, ch = su, sinistra, c.Raggio, 1.0, fra(K["MTazza"], K["MFine"], t), mescola(K["ChinaMoka"], K["ChinaTazza"], fra(K["MLascia"], K["MTazza"], t))
            busto(io, ch)
            m, st = io.stringi(io.sua(mano), a, p, r, peso, chiude)
            if peso > 0.99:
                D["manico manca cm" if t < K["MLascia"] else "compra manca cm"].append(m * 100); D["polso compra"].append(st)
                if "-v" in sys.argv:
                    print("%.2f manca %.1f polso %.0f" % (t, m * 100, st))
            da = (io.sua(mano), su, sinistra, ch)
        else:
            dove, ax, pal, forma, livello, posato = spuntino(io, c, t - K["MFine"], da, marmo, D)
            if not posato:
                cosa = io.nella(dove)
            else:
                ax = su
        D["testa sotto la cappa cm"].append(0)
        assi = assi_di(ax, np.array([0, 0, 1.0]) if posato else np.cross(n(piano(pal, ax)), ax))
        v, gh = liquido.muovi(livello, assi @ su)
        pelle = io.pelle()
        nel_marmo(pelle, origine, alto, largo, D, "compra", t)
        o = pelle - origine                                # la trave della cappa: in casa_interno.py il bordo è a 6 cm dal filo del marmo, alta 1,84
        nel = (o[:, 1] > 1.84) & (o[:, 2] > -0.06)
        D["testa sotto la cappa cm"][-1] = 100 * (o[nel, 1].max() - 1.84) if nel.any() else 0
        for k, x in zip(fuori, (pelle.astype(np.float32), cosa, assi, forma, t, v, gh, q, ma, filo)):
            fuori[k].append(x)
        t += dt
    print("moka")
    for k, v in D.items():
        print("  ", k, "%.1f..%.1f" % (min(v), max(v)) if v else "-")
    np.savez(uscita, **{k: np.array(v) for k, v in fuori.items()})


def main():
    uscita, cammina = sys.argv[1], "cammina" in sys.argv
    nome = next(k for k in ("panino", "pasticciotto", "caffe", "tazzina", "moka") if k in sys.argv)
    luogo = next((k for k in ("putea", "bar", "pasticceria") if k in sys.argv), {"panino": "putea", "tazzina": "tabacchi"}.get(nome, "bar"))
    dt = next((float(a) for a in sys.argv[2:] if a[0].isdigit()), 1 / 30)
    if nome == "moka":
        return moka(uscita, dt)
    c = Cibo(nome.capitalize())
    origine, alto, largo, casa = posto(luogo)
    A = lambda p: origine + p
    K = lambda k: A(vet(T_CS, k))
    serve = A(np.array([TS["ServeX"], 0, largo + TS["PosaDietro"] if c.Beve else min(largo + TS["ServeDietro"], max(TS["ServeArriva"], largo + 0.20))]))
    fermo, passo = F.Clip("Gesto_Fermo_Loop"), F.Clip("Walk_Loop")
    io, lui = Chi(K("PostoCompra"), 0), Chi(serve, 180)
    asse_s, liquido = np.array([-1.0, 0, 0]), Caffe(c.Vaso)
    marmo = A(np.array([0, alto, 0]) + vet(T_CS, "Marmo") * [1, 1, largo]) if c.Beve else None
    sotto = vet(T_CS, "SottoBanco")
    sotto[2] = max(sotto[2], largo + 0.08)
    gira, prima = 0.16 + 180 / 600, TS["Prepara"]
    presa = prima + gira + TS["PStringe"] if c.Beve else TS["TLascia"]
    fine = presa + c.Apre + c.Aspetta + c.Bocconi * c.Giro + c.Via
    fuori = {k: [] for k in ("compra", "serve", "dove", "assi", "forma", "t", "caffe", "ghiaccio")}
    D = {k: [] for k in ("compra manca cm", "serve manca cm", "polso compra", "polso serve", "polso mangia", "punta-labbra cm", "mani nel marmo cm")}
    t, da = 0.0, None
    while t < fine:
        clip = passo if cammina and t > presa + 0.3 else fermo
        io.anima(*clip.a(t % clip.fine))
        lui.anima(*fermo.a((t + 1.3) % fermo.fine))
        livello, cosa = 1.0, None
        if c.Beve:
            # il barista: girato alla macchina, si volta col bicchiere, lo posa, torna indietro
            u = liscia((t - prima) / gira)
            lui.metti(mescola(casa, serve, u), 180 * u)
            porta, tt = vet(T_CS, "Porta"), t - prima - gira
            if tt < 0:
                p = mescola(vet(T_CS, "Macchina"), porta, fra(prima - 0.4, prima, t))
                m, st = lui.stringi(p, su, np.array([-1.0, 0, 0]), c.Raggio, fra(0, 0.4, t), 1.0)
                cosa = (lui.nella(p), su, np.array([-1.0, 0, 0]) @ lui.gira, lui.gira[2], 0 if t > 0.5 else -1)
                ps = 0
            else:
                p = mescola(lui.nella(porta), marmo, fra(0, TS["PPosa"], tt)) + su * 0.05 * np.sin(np.pi * np.clip(tt / TS["PPosa"], 0, 1))
                torna = vet(T_CS, "PoiTorna") + [0, 0, largo]
                mano = mescola(p, A(torna), fra(TS["PApre"], TS["PVia"], tt))
                busto(lui, sporge(TS["ChinaPosa"], serve[2] - marmo[2]) * fra(0, TS["PPosa"], tt) * (1 - fra(TS["PApre"], TS["PGiu"] - 0.2, tt)))
                ps = 1 - fra(TS["PVia"] - 0.1, TS["PGiu"], tt)
                m, st = lui.stringi(lui.sua(mano), su, np.array([-1.0, 0, 0]), c.Raggio, ps, 1 - fra(TS["PPosa"], TS["PApre"], tt))
                cosa = (p, su, None, lui.gira[2] if tt < TS["PPosa"] else np.array([0, 0, 1.0]), 0)
        else:
            p = mescola(mescola(A(sotto), K("SopraBanco"), fra(TS["TSotto"], TS["TSu"], t)), K("Passaggio"), fra(TS["TSu"] - 0.1, TS["TPorge"], t))
            ps = fra(0, TS["TSotto"], t) * (1 - fra(TS["TLascia"] + 0.34, TS["TTorna"], t))
            sua = mescola(p, K("MentreTorna"), fra(TS["TLascia"], TS["TLascia"] + 0.45, t))
            busto(lui, TS["ChinaServe"] * fra(TS["TSu"], TS["TPorge"], t) * (1 - fra(TS["TLascia"], TS["TTorna"], t)))
            m, st = lui.stringi(lui.sua(sua + asse_s * TS["Scosta"]), asse_s @ lui.gira.T, su, c.Raggio, ps, 1 - fra(TS["TStringe"], TS["TLascia"], t))
            cosa = (p, asse_s, None, np.array([0, 0, -1.0]), 0 if t > TS["TSotto"] else -1)
        if ps > 0.99:
            D["serve manca cm"].append(m * 100); D["polso serve"].append(st)
            if "-v" in sys.argv:
                print("serve %.2f manca %.1f polso %.0f" % (t, m * 100, st))
        if t < presa:
            if c.Beve:
                tt = t - prima - gira
                arriva, tende, stringe, k, ax, pal = TS["PArriva"], TS["PTende"], TS["PStringe"], sporge(TS["ChinaPrende"], io.sua(marmo)[2]), su, np.array([-1.0, 0, 0])
                meta = marmo
            else:
                tt, arriva, tende, stringe, k, ax, pal, meta = t, TS["TArriva"], TS["TTende"], TS["TStringe"], TS["ChinaCompra"], asse_s, -su, p
            peso = fra(tende, tende + 0.38, tt)
            mia = mescola(K("PrimaDiTendere"), meta, fra(tende + 0.22, arriva, tt))
            ch = k * fra(tende + 0.1, arriva, tt)
            busto(io, ch)
            m, st = io.stringi(io.sua(mia), ax, pal, c.Raggio, peso, fra(arriva, stringe, tt))
            if peso > 0.99:
                D["compra manca cm"].append(m * 100); D["polso compra"].append(st)
            da = (io.sua(mia), ax, pal, ch)
        else:
            dove, asse, palmo, forma, livello, posato = spuntino(io, c, t - presa, da, None if cammina else marmo, D)
            pal = n(piano(palmo, asse))
            cosa = (marmo, su, None, np.array([0, 0, 1.0]), 0) if posato else (io.nella(dove), asse @ io.gira, None, np.cross(pal, asse) @ io.gira, forma)
        assi = assi_di(cosa[1], cosa[3])
        v, g = liquido.muovi(livello, assi @ su)
        pelle = [io.pelle(), lui.pelle()]
        for q in pelle if not cammina else ():
            nel_marmo(q, origine, alto, largo, D, "compra" if q is pelle[0] else "serve", t)
        for k, q in zip(fuori, (pelle[0].astype(np.float32), pelle[1].astype(np.float32), cosa[0], assi, cosa[4], t, v, g)):
            fuori[k].append(q)
        t += dt
    print(nome, luogo, "cammina" if cammina else "")
    for k, v in D.items():
        print("  ", k, "%.1f..%.1f" % (min(v), max(v)) if v else "-")
    np.savez(uscita, **{k: np.array(v) for k, v in fuori.items()})


if __name__ == "__main__":
    main()
