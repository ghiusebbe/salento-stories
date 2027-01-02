#!/usr/bin/env python3
"""Prova fuori da Unity il gregge (Core/Gregge.Conti.cs) col suo cane: un campo di 60 x 40 m, chi ci passa, chi corre, un'auto, un botto.

  python3 Tools/prova_gregge.py                 i controlli: deve finire con "0 cose che non vanno"
  python3 Tools/prova_gregge.py --dati FILE     tiene i fotogrammi, per farne un'immagine
"""
import os, subprocess, sys, tempfile
import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import prova_movenze as P

FPS, N = 30, 14


def main():
    banco = P.prepara("Gregge.Conti.cs+Cane.Conti.cs", "prova_gregge.cs")
    f = sys.argv[-1] if "--dati" in sys.argv else os.path.join(tempfile.mkdtemp(prefix="salento_gregge_"), "g.f32")
    subprocess.run(list(banco) + [f, str(N)], check=True)
    D = np.fromfile(f, np.float32).reshape(-1, 7 + 7 * N)
    U, t = D[:, 7:].reshape(-1, N, 7), np.arange(len(D)) / FPS
    guai = []

    def deve(nome, ok, quanto):
        print(f"  {'ok ' if ok else 'NO '} {nome}: {quanto}")
        if not ok:
            guai.append(nome)
    X = U[..., :2]
    d = np.linalg.norm(X[:, :, None] - X[:, None], axis=3) + np.eye(N) * 9
    calma = (t < 60) | (t > 215)
    deve("da tranquille non si toccano", d[calma].min() > 0.55, f"{d[calma].min():.2f} m")
    deve("nella corsa non si entrano dentro", np.percentile(d.min((1, 2)), 1) > 0.33, f"{np.percentile(d.min((1, 2)), 1):.2f} m")
    deve("restano nel campo", (np.abs(X[..., 0]) < 30.05).all() and (np.abs(X[..., 1]) < 20.05).all(), f"{np.abs(X).max((0, 1))}")
    for o in ((-10, 6), (4, -5), (12, 8), (-20, -8)):
        m = np.linalg.norm(X - o, axis=2).min()
        deve(f"non passano nel tronco {o}", m > 0.6, f"{m:.2f} m")
    v = np.linalg.norm(np.diff(X, axis=0), axis=2) * FPS
    deve("nessuno scatto", v.max() < 5, f"{v.max():.1f} m/s")
    g = np.abs((np.diff(U[..., 2], axis=0) + 180) % 360 - 180) * FPS
    deve("girano con calma", g[calma[1:]].max() < 125 and g.max() < 305, f"{g[calma[1:]].max():.0f} e {g.max():.0f} gradi/s")
    fermi = (U[1:, :, 5] <= 2) & (U[:-1, :, 5] <= 2)
    deve("con la testa giù stanno ferme", np.percentile(v[fermi], 99.5) < 0.12, f"{np.percentile(v[fermi], 99.5):.2f} m/s")
    bruca = (U[t < 30][..., 5] == 0).mean()
    deve("quasi sempre brucano", 0.5 < bruca < 0.85, f"{bruca:.0%} del tempo")
    corre = lambda a, b: (U[(t > a) & (t < b)][..., 5] == 4).any(0).mean()
    deve("chi cammina non le fa correre", corre(60, 90) < 0.1, f"{corre(60, 90):.0%}")
    deve("chi corre sì", corre(100, 112) > 0.8, f"{corre(100, 112):.0%}")
    deve("il botto tutte", corre(150, 155) == 1, f"{corre(150, 155):.0%}")
    k = (t > 130) & (t < 136)
    a = np.linalg.norm(X[k] - D[k][:, None, :2], axis=2).min()
    deve("si tolgono davanti all'auto", a > 0.95, f"la più vicina a {a:.1f} m dal centro")
    m = np.linalg.norm(X[t > 215] - X[t > 215].mean(1, keepdims=True), axis=2)
    deve("poi tornano al pascolo", m.max() < 9 and (U[t > 215][..., 5] == 0).mean() > 0.4, f"la più lontana a {m.max():.1f} m dal mezzo, {(U[t > 215][..., 5] == 0).mean():.0%} bruca")
    c = np.linalg.norm(np.diff(D[:, 2:4], axis=0), axis=1) * FPS
    deve("il cane lavora", (c > 2.5).sum() / FPS > 2 and c.max() < 7, f"corre {(c > 2.5).sum() / FPS:.0f} s, al massimo {c.max():.1f} m/s")
    print(f"{len(guai)} cose che non vanno")
    sys.exit(len(guai) > 0)


if __name__ == "__main__":
    main()
