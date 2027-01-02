"""
Chi spazza, chi suona, chi sta seduto col bastone, chi cammina col bastone o con la busta della spesa: i conti veri del gioco
(Core/Arnese.Conti.cs, compilato qui) sulle clip e sui personaggi veri, senza Unity. Le mani le chiude la stessa Presa di Tools/prende_lancia.py.

    bash Tools/librerie_unity.sh                          # una volta per sessione
    python3 Tools/prova_arnesi.py [uscita.npz] [scena]    # scopa, riposo, chitarra, panchina, sedia, bastone, busta, guinzaglio, parla, zappa, pertica, pietra (senza nome: tutte)
    python3 Tools/prova_arnesi.py --suono chitarra.wav    # la musica di Core/SuonoChitarra.cs

Stampa di quanto una mano non arriva a quello che deve stringere, quanto si piega il polso e quanto si sposta da un fotogramma all'altro.
Nel file: vertici della persona per fotogramma (p), e posa della cosa (o: origine e tre assi; nome: quale modello). Servono gli .fbx da Git LFS.
"""
import os
import sys
import wave

import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import fbx_corpo as F
import prende_lancia as L
import prova_movenze as P

FPS = 30
COSE = ("", "scopa", "chitarra", "bastone", "busta_1", "", "zappa", "pertica", "pietra_muro")
SCHIENA = ("DEF-spine.001", "DEF-spine.002", "DEF-spine.003")
LAVORO = lambda t: t < 99
# chi, cosa, seduto, clip da fermo (None = cammina), velocità, secondi, quando lavora
SCENE = {
    "scopa": ("folla_anziana_02", 1, 0, None, 0.0, 2.5, LAVORO),
    "riposo": ("folla_anziana_03", 1, 0, None, 0.0, 3.2, lambda t: 0.9 < t < 2.0),
    "chitarra": ("folla_uomo_03", 2, 1, "Sitting_Idle_Loop", 0.0, 4.1, LAVORO),
    "panchina": ("folla_anziano_02", 3, 1, "Sitting_Idle_Loop", 0.0, 2.0, LAVORO),
    "sedia": ("folla_anziano_03", 0, 1, "Sitting_Idle_Loop", 0.0, 2.0, LAVORO),
    "parla": ("folla_anziano_01", 0, 1, "Sitting_Talking_Loop", 0.0, 2.9, LAVORO),
    "bastone": ("folla_anziano_03", 3, 0, None, 0.95, 3.0, LAVORO),
    "busta": ("folla_anziana_03", 4, 0, None, 1.3, 3.0, LAVORO),
    "zappa": ("folla_anziano_03", 6, 0, None, 0.0, 8.0, lambda t: t < 6),
    "pertica": ("folla_uomo_03", 7, 0, None, 0.0, 8.0, lambda t: t < 6),
    "pietra": ("folla_anziano_02", 8, 0, None, 0.0, 15.0, lambda t: t < 9),
    "guinzaglio": ("folla_uomo_03", 5, 0, None, 1.25, 6.0, LAVORO),
}
VECCHIO = {0: "Andatura_vecchio_Fermo_Loop", 1: "Andatura_vecchio_Passo_Loop"}


class Schel:
    def __init__(s, u, X):
        s.su = {o: u.c.ossa[o][0] for o in u.c.ordine}
        s.off = {o: X[p][1].T @ (X[o][0] - X[p][0]) for o, p in s.su.items() if p in X}


def segue(sk, ordine, X, cambiate):
    """Le ossa figlie di quelle mosse vanno con loro."""
    Y = dict(X)
    Y.update(cambiate)
    for o in ordine:
        p = sk.su[o]
        if o in cambiate or p not in X or Y[p] is X[p]:
            continue
        Y[o] = (Y[p][0] + Y[p][1] @ sk.off[o], Y[p][1] @ X[p][1].T @ X[o][1])
    return Y


def asse(g, a):
    return L.attorno(np.array(a, float), np.radians(g))


def scena(nome, banco):
    chi, cosa, seduto, clip, vel, secondi, lavora = SCENE[nome]
    esiste = os.path.exists(os.path.join(F.PERSONAGGI, "Clip", VECCHIO[1] + ".anim"))
    u = P.Uccio(chi, VECCHIO if "anzian" in chi and esiste else {}, 1.05 if "anzian" in chi and esiste else 1.6)
    fermo = F.Clip(clip) if clip else None
    banco("nuovo", cosa, seduto)
    bracci = mani_prima = None
    ha = []
    pelle, pose, fuori, storto, scatti = [], [], {}, {}, {}
    perde = []
    for i in range(round(secondi * FPS)):
        t, dt = i / FPS, 1 / FPS
        rot, pos = fermo.a(t % fermo.fine) if fermo else u.posa(vel, dt, 0)
        io = np.array([0, 0, vel * t])
        X = u.mondo(rot, pos, np.zeros(3), 0.0)
        sk = Schel(u, X)
        piega, torce, pende, capo, carica = banco("avanza", dt, 0, 0, vel, lavora(t), t / 0.172)
        ha.append(carica if nome == "pietra" else 1)
        for o in SCHIENA:                                            # un terzo per vertebra
            q = asse(torce / 3, (0, 1, 0)) @ asse(piega / 3, (1, 0, 0)) @ asse(-pende / 3, (0, 0, 1))
            X = segue(sk, u.c.ordine, X, {o: (X[o][0], q @ X[o][1])})
        X = segue(sk, u.c.ordine, X, {"DEF-head": (X["DEF-head"][0], asse(capo, (1, 0, 0)) @ X["DEF-head"][1])})
        sD, sS = X["DEF-upper_arm.R"][0], X["DEF-upper_arm.L"][0]
        gomito, mano = X["DEF-forearm.R"][0], X["DEF-hand.R"][0]
        r = banco("posa", dt, sD, sS, X["DEF-head"][0], X["DEF-hips"][0], mano, np.linalg.norm(gomito - sD) + np.linalg.norm(mano - gomito))
        for s, k in (("R", 9), ("L", 24)):
            m = r[k:k + 15]
            if m[14] <= 0:
                continue
            b = L.Braccio(sk, s)
            W, Q = {o: X[o][1].copy() for o in X}, {o: X[o][0].copy() for o in X}
            manca = b.stringi(W, Q, m[0:3], m[3:6], m[12], m[6:9], m[13], m[9:12] if np.abs(m[9:12]).sum() > 0.01 else None)
            perde.append((i, s, manca))
            X = segue(sk, u.c.ordine, X, {o: (Q[o], W[o]) for o in b.o})
            fuori[s], storto[s] = max(fuori.get(s, 0), manca), max(storto.get(s, 0), b.storto)
            p = Q[b.o[2]] + io
            if mani_prima and s in mani_prima:
                scatti[s] = max(scatti.get(s, 0), np.linalg.norm(p - mani_prima[s]) * FPS)
            mani_prima = dict(mani_prima or {}, **{s: p})
        v = u.pelle(X)
        v[:, 2] += io[2]
        pelle.append(v.astype(np.float32))
        x = np.cross(r[3:6], r[6:9])
        pose.append(np.stack([r[0:3] + io, x, r[3:6], r[6:9]]))
    print(f"{nome:9s} {chi:18s} non arriva cm {({k: round(float(v) * 100, 1) for k, v in fuori.items()})}  polso gradi {({k: round(float(v)) for k, v in storto.items()})}  mano m/s {({k: round(float(v), 1) for k, v in scatti.items()})}")
    if os.environ.get("DOVE"): print([(i, s, round(float(m) * 100)) for i, s, m in perde if m > 0.02][::4])
    return dict(ha=np.array(ha), p=np.array(pelle), o=np.array(pose), nome=COSE[cosa], chi=chi)


def main():
    banco = P.Banco(P.prepara("Arnese.Conti.cs+SuonoChitarra.cs", "prova_arnesi.cs"))
    if "--suono" in sys.argv:
        fuori = sys.argv[-1]
        banco.p.stdin.write("suono " + os.path.abspath(fuori) + ".raw\n")
        banco.p.stdin.flush()
        banco.p.stdout.readline()
        s = np.fromfile(fuori + ".raw", np.float32)
        os.remove(fuori + ".raw")
        with wave.open(fuori, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050)
            w.writeframes((np.clip(s, -1, 1) * 32000).astype(np.int16).tobytes())
        print(fuori, round(len(s) / 22050, 1), "secondi, volume medio", round(float(np.sqrt((s ** 2).mean())), 3))
        return
    if len(sys.argv) > 2:
        np.savez(sys.argv[1], **scena(sys.argv[2], banco))
        return
    for n in SCENE:
        scena(n, banco)


if __name__ == "__main__":
    main()
