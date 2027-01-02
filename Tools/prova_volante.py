"""Come girano volante e mani di chi guida, col codice vero del gioco (Assets/Salento/Scripts/Core/GiroVolante.cs), senza Unity: sterza in tanti
modi, da tastiera e da pad, e controlla che le mani non si incrocino, non si stacchino insieme e non saltino. L'anteprima la fa gira_volante.py.

  bash Tools/librerie_unity.sh      # una volta per sessione
  python3 Tools/prova_volante.py
"""
import math, os, subprocess, sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prova_tubo

RAPPORTO, MANO = 3.5, 13                       # come in Volante.cs: volante per grado di ruota, mezza mano in gradi
RUOTE, PASSO = 33, 1 / 60


def gira(prove, passo=PASSO):
    """Per ogni prova (lista di gradi voluti) una tabella: gradi, mano destra, mano sinistra, quanto sono staccate."""
    dotnet, exe, tmp = prova_tubo.prepara("GiroVolante")
    dentro, fuori = (os.path.join(tmp, n) for n in ("in.txt", "out.txt"))
    with open(dentro, "w") as f:
        for p in prove:
            f.write("nuovo\n" + "".join("%.4f %.6f\n" % (v, passo) for v in p))
    subprocess.run([dotnet, exe, dentro, fuori], check=True)
    return np.split(np.loadtxt(fuori), np.cumsum([len(p) for p in prove])[:-1])


def tastiera(tasti, velocita, passo=PASSO):
    """I gradi che Car.cs chiede al volante: "tasti" è -1, 0 o 1 a ogni fotogramma, "velocita" in metri al secondo."""
    grande = RUOTE + (max(5.8, RUOTE * .2) - RUOTE) * min(1, velocita / 44) ** .72
    s, out = 0.0, []
    for t in tasti:
        v = 11 if abs(t) < .05 else 7.2 + (3.6 - 7.2) * min(1, velocita / 36)
        s += max(-v * passo, min(v * passo, t - s))
        out.append(s * grande * RAPPORTO)
    return out


def prove(passo=PASSO):
    n = lambda s: int(round(s / passo))
    t = np.arange(0, 12, passo)
    P = {"curva a destra da fermo": tastiera([0] * n(1) + [1] * n(3) + [0] * n(3), 3, passo),
         "curva a sinistra da fermo": tastiera([0] * n(1) + [-1] * n(3) + [0] * n(3), 3, passo),
         "da tutto a destra a tutto a sinistra": tastiera([1] * n(2) + [-1] * n(2) + [1] * n(2) + [0] * n(2), 2, passo),
         "zig-zag": tastiera(np.sign(np.sin(t * 5)), 8, passo), "colpetti": tastiera((np.sin(t * 9) > .6) * 1.0, 20, passo),
         "autostrada": tastiera(np.sign(np.sin(t * 2)), 40, passo), "pad, piano": list(RUOTE * RAPPORTO * np.sin(t * .8))}
    caso = np.random.default_rng(4)
    for k in range(40):
        tasti = np.repeat(caso.choice([-1, 0, 1], 60), caso.integers(n(.05), n(.9), 60))
        P[f"a caso {k}"] = tastiera(tasti, caso.uniform(0, 40), passo)
    return P


def main():
    male = 0
    for passo in (1 / 60, 1 / 25):
        P = prove(passo)
        R = gira(list(P.values()), passo)
        peggio = [0.0] * 4
        for (nome, voluto), r in zip(P.items(), R):
            voluto = np.array(voluto)
            g, d, s, ad, as_ = r.T
            insieme = ((ad > 0) & (as_ > 0)).sum()
            alto = max(abs(d).max(), abs(s).max()) + MANO                        # oltre 90 sarebbe nella metà dell'altra
            # ferma sulla corona la mano si muove col volante, non di suo
            f = (ad[1:] == 0) & (ad[:-1] == 0), (as_[1:] == 0) & (as_[:-1] == 0)
            scivola = max((abs(np.diff(d) + np.diff(g)) * f[0]).max(), (abs(np.diff(s) - np.diff(g)) * f[1]).max())
            salto = max(abs(np.diff(d)).max(), abs(np.diff(s)).max()) / passo
            dritto = abs(g - voluto)
            peggio = [max(a, b) for a, b in zip(peggio, (insieme, alto, scivola, salto))]
            if not nome.startswith("a caso"):
                prese = sum(((a[1:] > 0) & (a[:-1] == 0)).sum() for a in (ad, as_))
                print(f"{nome:38} volante fino a {abs(g).max():4.0f} gradi, mani fra {min(d.min(), s.min()):4.0f} e {max(d.max(), s.max()):3.0f}, riprese {prese:2d}, indietro di {np.median(dritto):3.0f} gradi, max {dritto.max():3.0f}")
            if insieme or alto >= 90 or scivola > .05 or salto > 1300:
                male += 1
                print("  MALE:", nome, "| staccate insieme", insieme, "| mano fino a", round(alto), "gradi | scivola", round(scivola, 2), "| salto", round(salto), "gradi/s")
        print(f"a {1 / passo:.0f} fotogrammi: staccate insieme {peggio[0]:.0f}, mano fino a {peggio[1]:.0f} gradi (90 = metà dell'altra), scivola {peggio[2]:.2f}, gradi al secondo {peggio[3]:.0f}")
    print("mani sul volante:", "0 errori" if not male else f"{male} prove sbagliate")
    sys.exit(male > 0)


if __name__ == "__main__":
    main()
