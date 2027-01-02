"""
Le piccole cose di Uccio, senza Unity: il fiatone con le mani sulle ginocchia, le braccia aperte sui muretti, la schiena contro il muro, la mano sugli
occhi per il sole. I conti sono quelli veri (Core/Abitudini.Conti.cs e Core/Movenze.Conti.cs, compilati qui) sopra le clip del gioco.

    bash Tools/librerie_unity.sh                             # una volta per sessione
    python3 Tools/prova_abitudini.py [uscita.npz] [scena]    # fiatone, equilibrio, fermo_sul_muretto, muro, sole (senza nome: tutte, solo i numeri)

Stampa di quanto una mano non arriva dove deve, quanto si piega il polso, quanto corre una mano, di quanto il corpo entra nel muro o una mano nella
coscia, e quanto scivolano i piedi da fermo. Nel file: vertici di Uccio per fotogramma (p). uccio_jeans.fbx è in Git LFS.
"""
import os
import sys

import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import fbx_corpo as F
import prova_movenze as P
from prova_arnesi import Schel, segue
from spinge_porta import Mano

FPS = 30
MURO = 0.38
NIENTE, FIATONE, EQUILIBRIO, CONTRO, SOLE = range(5)
# clip da fermo (None = la mescola di "A piedi"), velocità (istante), secondi, fiato di partenza, che cosa fa (istante, è sfinito)
FERMO = lambda t: 0.0
SCENE = {
    "fiatone": (None, lambda t: 5.5 if t < 1.5 else max(0.0, 5.5 - 11 * (t - 1.5)), 12.0, 0.95, lambda t, sfinito: FIATONE if t > 2.4 and sfinito else NIENTE),
    "equilibrio": (None, lambda t: 1.6, 7.0, 0.0, lambda t, s: EQUILIBRIO if 0.5 < t < 6 else NIENTE),
    "fermo_sul_muretto": ("Gesto_Fermo_Loop", FERMO, 7.0, 0.0, lambda t, s: EQUILIBRIO if 0.5 < t < 6 else NIENTE),
    "muro": ("Gesto_Braccia_Loop", FERMO, 6.0, 0.0, lambda t, s: CONTRO if 0.5 < t < 4.6 else NIENTE),
    "sole": ("Gesto_Fermo_Loop", FERMO, 5.0, 0.0, lambda t, s: SOLE if 0.5 < t < 3.8 else NIENTE),
}


def scena(nome, banco, u):
    clip, va, secondi, fiato, cosa = SCENE[nome]
    fermo = F.Clip(clip) if clip else None
    banco("I", fiato, MURO)
    u.fase, sfinito, prima, pelle, io = 0.0, 0, {}, [], np.zeros(3)
    fuori, storto, corre, dentro, piedi = {}, {}, {}, 0.0, []
    for i in range(round(secondi * FPS)):
        t, dt = i / FPS, 1 / FPS
        vel = va(t)
        rot, pos = fermo.a(t % fermo.fine) if fermo else u.posa(vel, dt, 0)
        io = io + [0, 0, vel * dt]
        X = u.mondo(rot, pos, np.zeros(3), 0.0)
        fa = cosa(t, sfinito)
        _, sfinito = banco("N", dt, vel, fa, 0)
        r = banco("P", *[np.hstack([X[o][0], P.quat(X[o][1])]) for o in P.OSSA]).reshape(13, 7)
        X = segue(Schel(u, X), u.c.ordine, X, {o: (k[:3], F.da_quat(k[3:])[:3, :3]) for o, k in zip(P.OSSA, r)})
        sk = Schel(u, X)
        q = lambda o: X[o][0]
        m = banco("M", q("DEF-upper_arm.R"), q("DEF-upper_arm.L"), q("DEF-head"), q("DEF-shin.R"), q("DEF-shin.L"), q("DEF-thigh.R"), q("DEF-thigh.L"),
                  np.linalg.norm(q("DEF-forearm.R") - q("DEF-upper_arm.R")) + np.linalg.norm(q("DEF-hand.R") - q("DEF-forearm.R"))).reshape(2, 13)
        for s, k in zip("RL", m):
            if k[12] > 0:
                b = Mano(sk, s)
                W, Q = {o: X[o][1].copy() for o in X}, {o: X[o][0].copy() for o in X}
                era = {o: P.quat(X[sk.su[o]][1].T @ X[o][1]) for o in b.o}
                manca = b.appoggia(W, Q, k[0:3], k[3:6], k[6:9], 1.0, k[9:12] if np.abs(k[9:12]).sum() > 0.01 else None)
                if k[12] >= 1:
                    fuori[s], storto[s] = max(fuori.get(s, 0), manca), max(storto.get(s, 0), b.storto)
                else:                                                # Presa: ogni osso a metà strada, rispetto a quello da cui parte
                    for o in b.o:
                        su = sk.su[o]
                        a, z = era[o], P.quat(W[su].T @ W[o]) if su not in b.o else None
                        era[o] = (a, z)
                    fin = {o: P.quat(W[sk.su[o]].T @ W[o]) for o in b.o}
                    for o in b.o:
                        a, z = era[o][0], fin[o]
                        v = a * (1 - k[12]) + (z if a @ z > 0 else -z) * k[12]
                        W[o] = W[sk.su[o]] @ F.da_quat(v / np.linalg.norm(v))[:3, :3]
                        Q[o] = Q[sk.su[o]] + W[sk.su[o]] @ sk.off[o]
                X = segue(sk, u.c.ordine, X, {o: (Q[o], W[o]) for o in b.o})
            p = X["DEF-hand." + s][0]
            if s in prima:
                corre[s] = max(corre.get(s, 0), np.linalg.norm(p - prima[s]) * FPS)
            prima[s] = p
        v = u.pelle(X)
        if nome == "muro" and m is not None and 2.0 < t < 4.5:
            dentro = max(dentro, -(v[:, 2].min() + MURO))
        if not vel and (clip or t > 3.5):
            piedi.append(X["DEF-foot.R"][0])
        v[:, 2] += io[2]
        pelle.append(v.astype(np.float32))
    g = lambda d, k, n: {s: round(float(x) * k, n) for s, x in d.items()}
    print(f"{nome:18s} non arriva cm {g(fuori, 100, 1)}  polso gradi {g(storto, 1, 0)}  mano m/s {g(corre, 1, 1)}"
          + (f"  nel muro cm {dentro * 100:.1f}" if nome == "muro" else "")
          + (f"  piede destro si sposta cm {100 * np.ptp(np.array(piedi), 0).max():.1f}" if piedi else ""))
    return dict(p=np.array(pelle))


def main():
    banco = P.Banco(P.prepara("Abitudini.Conti.cs+Movenze.Conti.cs", "prova_abitudini.cs"))
    u = P.Uccio()
    if len(sys.argv) > 2:
        np.savez(sys.argv[1], **scena(sys.argv[2], banco, u))
        return
    for n in SCENE:
        d = scena(n, banco, u)
        if len(sys.argv) > 1:
            np.savez(sys.argv[1].replace(".npz", "") + "_" + n + ".npz", **d)


if __name__ == "__main__":
    main()
