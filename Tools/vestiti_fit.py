#!/usr/bin/env python3
"""
I tagli ("fit") della maglietta di Uccio, ricavati da uccio_su_maglietta.fbx spostando solo la stoffa: testa, mani e viso restano quelli.

    python3 Tools/vestiti_fit.py <cartella coi capi> [fit ...]      # legge e scrive uccio_su_maglietta_<fit>.fbx nella stessa cartella

  oversize   cade dritta dal petto, orlo 7 cm piu' giu', manica larga quasi al gomito (streetwear)
  aderente   segue il corpo, manica corta stretta sul braccio (sport)
  lunga      manica lunga fino al polso (marinara, sotto il giubbotto)
  canotta    spalle e braccia nude: la pelle la dipinge Tools/magliette.py
  Le misure sono in metri, nella posa a T (x lato, y alto, z davanti). Serve numpy. Dopo: magliette.py --forma per le stampe a piombo.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fbx_corpo as F

BRACCIO = np.array([1.430, -.088])                          # asse del braccio (y, z)
liscio = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1))


class Maglietta:
    def __init__(self, file, pantaloni):
        self.c = c = F.Corpo(file); self.v = v = c.posa().copy(); self.nomi = list(c.w)
        self.W = W = np.zeros((len(v), len(self.nomi)))
        for k, n in enumerate(self.nomi): i, w, _ = c.w[n]; W[i, k] += w
        W /= np.maximum(W.sum(1), 1e-9)[:, None]
        uv = c.uvc[c.c] * [2048, -2048] + [0, 2048]; m = uv.mean(1); corpo = np.array(["body" in c.mat[k] for k in c.m])
        lati = (m[:, 0] < 660) | (m[:, 0] > 1390)
        self.f_manica, self.f_busto = corpo & lati & (m[:, 1] > 850) & (m[:, 1] < 1180), corpo & ~lati
        self.f_pelle = corpo & lati & ~self.f_manica
        V = lambda q: np.isin(np.arange(len(v)), c.t[q])
        self.busto, self.pelle = V(self.f_busto), V(self.f_pelle)
        self.anello = V(self.f_manica) & self.pelle            # dove comincia la pelle, dentro la manica
        self.manica = V(self.f_manica) & ~self.pelle & ~self.busto
        self.stoffa = self.busto | self.manica
        conta = {}                                             # l'orlo interno del busto: il bordo aperto in basso
        for t in c.t[self.f_busto]:
            for i in range(3): k = tuple(sorted((t[i], t[i - 1]))); conta[k] = conta.get(k, 0) + 1
        b = {i for k, n in conta.items() if n == 1 for i in k}
        giu = [i for i in b if v[i, 1] < 1.0]; self.fodera = np.isin(np.arange(len(v)), [i for i in giu if v[i, 1] > .925])
        j = F.Corpo(pantaloni); self.pv = j.posa(); self.pW = np.zeros((len(self.pv), len(self.nomi)))
        for n, (i, w, _) in j.w.items():
            if n in self.nomi: self.pW[i, self.nomi.index(n)] += w

    def polari(self, p): return np.arctan2(p[:, 0], p[:, 2] - .015), np.hypot(p[:, 0], p[:, 2] - .015)

    def caduta(self, an, y):
        """Il raggio piu' largo che la stoffa incontra sopra quel punto: da li' cade dritta."""
        q = self.busto & ~self.fodera & (self.v[:, 1] < 1.37) & (np.abs(self.v[:, 0]) < .20); A, R = self.polari(self.v[q]); Y = self.v[q, 1]
        d = np.abs(np.angle(np.exp(1j * (an[:, None] - A[None])))); peso = np.where((d < .42) & (Y[None] >= y[:, None] - .03), np.exp(-(d / .22) ** 2), 0)
        return (peso ** 1 * R[None]).sum(1) / np.maximum(peso.sum(1), 1e-9), np.where(peso > .35, R[None], 0).max(1)

    def pesi_a_lato(self, x):
        """I pesi del braccio alla distanza x dal centro, presi dalla pelle e dalla manica di partenza."""
        q = (self.pelle | self.manica) & (self.v[:, 1] > 1.25); X = self.v[q, 0]; out = np.zeros((len(x), len(self.nomi)))
        for k, a in enumerate(x):
            s = np.exp(-((X - a) / .014) ** 2); out[k] = s @ self.W[q] / max(s.sum(), 1e-9)
        return out

    def fit(self, largo, giu, manica_a, manica_r, sotto, stringi=0.):
        """largo: aria attorno al busto; giu: quanto scende l'orlo; manica_a: dove finisce; manica_r: aria nella manica; sotto: giro manica."""
        v, n, W = self.v, self.v.copy(), self.W.copy(); s = self.stoffa; p = v[s]; lato = np.abs(p[:, 0]); segno = np.sign(p[:, 0])
        # busto
        an, r = self.polari(p); med, mas = self.caduta(an, p[:, 1]); y = np.where(p[:, 1] < 1.25, 1.25 - (1.25 - p[:, 1]) * (1 + giu / (1.25 - .885)), p[:, 1])
        cade = np.maximum(r, .45 * med + .55 * mas); k = liscio((1.44 - p[:, 1]) / .16)
        avanti = np.clip(np.cos(an), 0, 1) ** 2                 # davanti meno aria, se no di profilo fa la pancia
        r2 = r + k * ((cade - r) * (1 - .55 * avanti) * (largo > 0) + largo * (1 - .9 * avanti) * liscio((1.44 - p[:, 1]) / .30))
        if stringi: r2 = r2 - stringi * liscio((1.36 - p[:, 1]) / .10) * liscio((p[:, 1] - .98) / .10)
        B = np.stack([r2 * np.sin(an), y, .015 + r2 * np.cos(an)], 1)
        # manica: si allunga lungo il braccio e si allarga attorno al suo asse
        u = np.clip((lato - .17) / (.335 - .17), 0, 1.15); x2 = lato + u * (manica_a - .335)
        d = p[:, 1:] - BRACCIO; rr = np.maximum(np.hypot(*d.T), 1e-6); dir_ = d / rr[:, None]
        rn = rr + manica_r * (.35 + .65 * u) + sotto * np.clip(-dir_[:, 0], 0, 1) ** 1.5 * (1 - .4 * u)
        M = np.stack([segno * x2, BRACCIO[0] + dir_[:, 0] * rn, BRACCIO[1] + dir_[:, 1] * rn], 1)
        w = (liscio((lato - .165) / .07) * liscio((p[:, 1] - 1.24) / .06))[:, None]
        w = np.maximum(w, self.manica[s][:, None] * liscio((lato - .15) / .06)[:, None])
        n[s] = B * (1 - w) + M * w
        # il risvolto dentro l'orlo torna verso la vita e chiude la vista da sotto
        o = self.fodera; a, r = self.polari(v[o]); n[o] = np.stack([(r - .004) * np.sin(a), v[o, 1] - giu * .55, .015 + (r - .004) * np.cos(a)], 1)
        # pesi: la manica allungata segue il braccio dov'e' adesso, l'orlo lungo un po' le cosce
        m = s & (np.abs(n[:, 0]) > .22) & (np.abs(n[:, 0] - v[:, 0]) > .004); k = liscio((np.abs(n[m, 0]) - .22) / .08)[:, None]
        W[m] = W[m] * (1 - k) + self.pesi_a_lato(n[m, 0]) * k
        g = s & (n[:, 1] < .93) & (np.abs(n[:, 0]) < .4)
        if giu > 0:
            D = np.linalg.norm(n[g][:, None] - self.pv[None], axis=2); q = 1 / (D + .01) ** 3; P = (q / q.sum(1, keepdims=True)) @ self.pW
            k = .85 * liscio((.93 - n[g, 1]) / .12)[:, None]; W[g] = W[g] * (1 - k) + P * k
        self.n, self.w = n, W
        return self

    def salda(self, n, da):
        """Il vecchio orlo della manica corta sparisce: i suoi anelli vanno sull'anello di pelle, allo stesso angolo."""
        v, W = self.v, self.W.copy(); self.uniti = np.arange(len(v))
        for lato in (-1, 1):
            a = self.anello & (v[:, 0] * lato > 0); m = self.manica & (v[:, 0] * lato > da); C = (n[a, 1:].min(0) + n[a, 1:].max(0)) / 2
            f = lambda p: np.arctan2(p[:, 2] - C[1], p[:, 1] - C[0])
            o = np.argsort(f(n[a])); A = f(n[a])[o]; P = n[a][o]; A3 = np.r_[A - 2 * np.pi, A, A + 2 * np.pi]; P3 = np.r_[P, P, P]; t = f(v[m])
            giro = np.stack([np.interp(t, A3, P3[:, k]) for k in range(3)], 1); k = liscio((np.abs(v[m, 0]) - da) / .035)[:, None]
            giro[:, 0] = np.where(k[:, 0] > .99, giro[:, 0] - lato * .001, n[m, 0]); n[m] = n[m] * (1 - k) + giro * k
            Q = self.W[a][o]; Q3 = np.r_[Q, Q, Q]; pesi = np.stack([np.interp(t, A3, Q3[:, j]) for j in range(Q.shape[1])], 1)
            W[m] = W[m] * (1 - k) + pesi * k                    # stesse ossa: se no col braccio giu' si apre un gradino
            # l'ultimo anello diventa lo stesso vertice della pelle: due vertici attaccati ma divisi fanno una piega secca nella luce
            f, a = np.where(m & (np.abs(v[:, 0]) > .290))[0], np.where(a)[0]; self.uniti[f] = a[np.linalg.norm(n[f][:, None] - n[a][None], axis=2).argmin(1)]
        return n, W

    def lunga(self, fino=.700, aria=.005):
        """Le maniche arrivano al polso: la pelle del braccio si gonfia appena e diventa stoffa."""
        v, n = self.v, self.v.copy(); q = self.pelle & (np.abs(v[:, 0]) > .28) & (np.abs(v[:, 0]) < fino + .012) & (v[:, 1] > 1.2)
        x = np.abs(v[:, 0]); centri = {}
        def asse(a):                                            # centro del braccio a quella distanza
            k = round(a / .02)
            if k not in centri: z = self.pelle & (np.abs(x - k * .02) < .03) & (v[:, 1] > 1.2); centri[k] = (v[z, 1:].min(0) + v[z, 1:].max(0)) / 2
            return centri[k]
        C = np.array([asse(max(a, .345)) for a in x[q]]); d = v[q, 1:] - C; r = np.hypot(*d.T)
        pieghe = .0035 * np.sin((x[q] - .30) * 95) * np.exp(-((x[q] - .47) / .09) ** 2)
        R = aria + .002 * liscio((.50 - x[q]) / .2) + pieghe + .003 * (x[q] > fino - .03); n[q, 1:] = C + d * ((r + R) / r)[:, None]
        self.n, self.w = self.salda(n, .262); return self

    def canotta(self):
        """La manica si sgonfia fino al deltoide: poi la pelle la fa il colore."""
        v, n = self.v, self.v.copy(); x = np.abs(v[:, 0]); m = self.manica & (x > .17); d = v[m, 1:] - BRACCIO; r = np.maximum(np.hypot(*d.T), 1e-6)
        lim = np.interp(x[m], [.17, .22, .27, .32, .38], [.075, .066, .060, .0535, .050]); k = liscio((x[m] - .17) / .05)
        n[m, 1:] = BRACCIO + d * ((r * (1 - k) + np.minimum(r, lim) * k) / r)[:, None]; self.n, self.w = self.salda(n, .262); return self

    def scrivi(self, file):
        c, n = self.c, self.n; u = getattr(self, "uniti", np.arange(len(n))); t = u[c.t]; vivi = (t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2]); n, W0 = n[u], self.w[u]; chiavi = np.unique(np.round(self.v, 4), axis=0, return_inverse=True)[1].ravel()
        mossa = np.linalg.norm(n - self.v, axis=1) > 1e-5; f = mossa[t].any(1) | self.f_busto | self.f_manica
        tn = np.cross(n[t[:, 1]] - n[t[:, 0]], n[t[:, 2]] - n[t[:, 0]]); N = np.zeros((chiavi.max() + 1, 3)); orig = c.normali_angoli()
        if (np.einsum("ij,ij->i", tn, orig.mean(1))[f]).mean() < 0: tn = -tn
        for k in range(3): np.add.at(N, chiavi[t[f, k]], tn[f])
        N /= np.maximum(np.linalg.norm(N, axis=1), 1e-12)[:, None]; orig = orig.copy(); orig[f] = N[chiavi[t[f]]]
        W = W0.copy(); W[W < np.sort(W, axis=1)[:, -4][:, None]] = 0; W /= W.sum(1, keepdims=True)
        c.cambia_mesh(n, W, self.nomi, t[vivi], c.uvc[c.c][vivi], orig[vivi], np.asarray(c.m)[vivi]); c.fbx.salva(file); print("scritto", file)


FIT = {
    "oversize": lambda m: m.fit(largo=.020, giu=.070, manica_a=.445, manica_r=.022, sotto=.030),
    "aderente": lambda m: m.fit(largo=0, giu=0, manica_a=.315, manica_r=-.009, sotto=-.010, stringi=.010),
    "lunga": lambda m: m.lunga(),
    "canotta": lambda m: m.canotta(),
}

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    for k in a[1:] or FIT:
        m = Maglietta(os.path.join(a[0], "uccio_su_maglietta.fbx"), os.path.join(a[0], "uccio_giu_jeans_chiari.fbx"))
        print(k, "busto", m.busto.sum(), "manica", m.manica.sum(), "anello", m.anello.sum(), "fodera", m.fodera.sum())
        FIT[k](m).scrivi(os.path.join(a[0], "uccio_su_maglietta_%s.fbx" % k))
