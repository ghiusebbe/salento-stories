"""
Un telo che cade davvero: la bandiera cucita all'asta per il lato corto, col suo peso, le pieghe che si urtano fra loro, il muro dietro. (Chiesto dall'utente:
"le bandiere non sono ancora stoffa": le pieghe disegnate a mano sembravano lamiera.) Solo numpy, mezzo minuto a bandiera; il risultato resta scritto, così
la stanza si rifà senza ricalcolarlo.

    python3 Tools/modelli/stoffa.py <uscita.json> '{"seme": 1}'         # parametri facoltativi: vedi PARAMETRI
    python3 Tools/modelli/stoffa.py <uscita.json> '{"anelli": 8, "l": 2.0, "largo": 0.65}'      # una tenda arricciata sugli anelli (vedi tenda)
"""
import json
import math
import sys

import numpy as np

PARAMETRI = {"n": 54, "m": 36, "l": 1.5, "h": 1.0, "verso": 1, "seme": 0.0, "giri": 3.5, "largo": 0.45, "cala": 0.5, "fondo": 0.06, "piega": 0.02, "muro": 0.2, "secondi": 4.0, "spessore": 0.014, "aria": 0.98}


def cade(**altri):
    """Punti in righe (dal basso) e colonne (dall'asta); l'asta è sullo zero, il muro a +y."""
    p = {**PARAMETRI, **altri}
    n, m, l, h, se = p["n"], p["m"], p["l"], p["h"], p["seme"]
    s, t = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(1, 0, m + 1))                 # t = 0 in cima
    f = p["giri"] * math.tau * (s + 0.03 * np.sin(s * 9 + se) + 0.03 * t * np.sin(s * 6 + 2 * se))
    a = p["fondo"] * np.minimum(1, s * 6) * (0.7 + 0.5 * np.sin(s * 7 + se) ** 2)
    x = np.stack([p["verso"] * (0.018 + p["largo"] * s ** 0.8), a * np.sin(f) + 0.02 * np.sin(5 * t + s * 4 + se) * s, h * (1 - t) - p["cala"] * s ** 1.15], -1).reshape(-1, 3)
    libero = np.ones(len(x))
    libero[np.arange(m + 1) * (n + 1)] = 0
    return _ferma(x, libero, n, m, l / n, h / m, p, asta=True)


def tenda(**altri):
    """Una tenda arricciata sugli anelli: telo largo `l`, tirato a occupare solo `largo`. Righe dal basso, x da 0 a `largo`, in cima z = 0."""
    p = {**PARAMETRI, "n": 76, "m": 44, "l": 2.0, "h": 2.05, "largo": 0.65, "anelli": 8, "fondo": 0.0, "muro": 9.0, "secondi": 3.0, "spessore": 0.016, "piega": 0.004, "aria": 0.94, "gioco": 0.035, "davanti": 0.062, **altri}
    n, m, l, h, se = p["n"], p["m"], p["l"], p["h"], p["seme"]
    s, t = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(1, 0, m + 1))
    onde = p["anelli"] - 1                                            # una piega per ogni tratto fra due anelli
    fase = s * onde * math.tau
    lungo = lambda a: np.sqrt((p["largo"] / 400) ** 2 + np.diff(a * np.sin(np.linspace(0, onde * math.tau, 401))) ** 2).sum()
    a0, a1 = 0.0, 0.5
    for _ in range(40):                                               # quanto sono profonde le pieghe, perché il telo ci stia tutto
        a0, a1 = ((a0 + a1) / 2, a1) if lungo((a0 + a1) / 2) < l else (a0, (a0 + a1) / 2)
    caso = np.random.default_rng(int(se * 100) + 7)
    forte = np.interp(s, np.linspace(0, 1, onde + 1), caso.uniform(0.75, 1.2, onde + 1))
    x = np.stack([p["largo"] * s + 0.012 * np.sin(t * 5 + s * 11 + se), a0 * forte * np.sin(fase + 0.5 * t * np.sin(s * 7 + se)), -h * t], -1).reshape(-1, 3)
    libero = np.ones(len(x))
    alto = m * (n + 1)
    for q in range(p["anelli"]):
        i = alto + round(q / onde * n)
        x[i] = (p["largo"] * q / onde, 0, 0)
        libero[i] = 0
    return _ferma(x, libero, n, m, l / n, h / m, p, asta=False)


def _ferma(x, libero, n, m, dx, dy, p, asta):
    """Il telo lasciato andare finché si ferma: lunghezze dei fili, piega, urti con sé stesso, muro e (se c'è) asta."""
    se = p["seme"]
    k = np.arange((n + 1) * (m + 1)).reshape(m + 1, n + 1)
    gruppi = []                                                       # legami che non hanno punti in comune: si risolvono insieme

    def lega(a, b, d, molle, asse, passi):
        for q in range(passi):
            fetta = (slice(None), slice(q, None, passi)) if asse else (slice(q, None, passi), slice(None))
            gruppi.append((a[fetta].ravel(), b[fetta].ravel(), d, molle))

    for _ in range(2):
        lega(k[:, :-1], k[:, 1:], dx, 0.0, 1, 2)
        lega(k[:-1], k[1:], dy, 0.0, 0, 2)
    d = math.hypot(dx, dy)
    lega(k[:-1, :-1], k[1:, 1:], d, 2e-5, 0, 2)
    lega(k[1:, :-1], k[:-1, 1:], d, 2e-5, 0, 2)
    for passo in (2, 4):                                              # quanto resiste a piegarsi
        lega(k[:, :-passo], k[:, passo:], passo * dx, p["piega"] * passo, 1, 2 * passo)
        lega(k[:-passo], k[passo:], passo * dy, p["piega"] * passo, 0, 2 * passo)
    caso = np.random.default_rng(int(se * 100))
    x += caso.normal(0, 0.0015, x.shape) * libero[:, None]
    righe, colonne = np.divmod(np.arange(len(x)), n + 1)
    dt, v = 1 / 480, np.zeros_like(x)
    sp = p["spessore"]
    passi = round(p["secondi"] / dt)
    coppie = None
    for g in range(passi):
        prima = x.copy()
        v[:, 2] -= 9.81 * dt
        v *= (p["aria"] if g < passi * 0.7 else 0.97)
        x = x + v * dt * libero[:, None]
        for i, j, lung, molle in gruppi:
            q = x[j] - x[i]
            r = np.sqrt((q * q).sum(1)) + 1e-9
            wi, wj = libero[i], libero[j]
            forza = (r - lung) / (r * (wi + wj + molle / (dt * dt) * 1e-4 + 1e-9))
            q *= forza[:, None]
            x[i] += q * wi[:, None]
            x[j] -= q * wj[:, None]
        if g % 12 == 0:                                               # chi può toccarsi nei prossimi passi
            cella = np.floor(x / 0.05).astype(int)
            codice = cella[:, 0] * 1000003 + cella[:, 1] * 1009 + cella[:, 2]
            ordine = np.argsort(codice)
            oc = codice[ordine]
            ii, jj = [], []
            for ax in (-1, 0, 1):
                for ay in (-1, 0, 1):
                    da = np.searchsorted(oc, codice + ax * 1000003 + ay * 1009 - 1)
                    a_ = np.searchsorted(oc, codice + ax * 1000003 + ay * 1009 + 1, side="right")
                    quanti = a_ - da
                    i = np.repeat(np.arange(len(x)), quanti)
                    ii.append(i)
                    jj.append(ordine[np.arange(len(i)) - np.repeat(np.cumsum(quanti) - quanti, quanti) + np.repeat(da, quanti)])
            i, j = np.concatenate(ii), np.concatenate(jj)
            lontani = (i < j) & (np.maximum(abs(righe[i] - righe[j]) * dy, abs(colonne[i] - colonne[j]) * dx) > sp * 1.9)
            i, j = i[lontani], j[lontani]
            vicini = ((x[i] - x[j]) ** 2).sum(1) < (sp + 0.02) ** 2
            coppie = i[vicini], j[vicini]
        i, j = coppie
        if len(i):
            q = x[j] - x[i]
            r = np.sqrt((q * q).sum(1)) + 1e-9
            tocca = r < sp
            i, j, q, r = i[tocca], j[tocca], q[tocca], r[tocca]
            q *= (0.35 * (sp - r) / r)[:, None]
            np.add.at(x, i, -q * libero[i][:, None])
            np.add.at(x, j, q * libero[j][:, None])
            # la stoffa contro la stoffa non scivola del tutto
            media = (x[i] - prima[i] + x[j] - prima[j]) / 2
            x[i] += 0.1 * (media - (x[i] - prima[i])) * libero[i][:, None]
            x[j] += 0.1 * (media - (x[j] - prima[j])) * libero[j][:, None]
        x[:, 1] = np.minimum(x[:, 1], p["muro"])
        if not asta:                                                  # una tenda resta fra i suoi montanti e non passa loro attraverso
            x[:, 0] = np.clip(x[:, 0], -p["gioco"], p["largo"] + p["gioco"])
            x[:, 1] = np.clip(x[:, 1], -p["davanti"], p["davanti"])
        if asta:
            r = np.hypot(x[:, 0], x[:, 1]) + 1e-9
            dentro = (r < 0.018) & (libero > 0)
            x[dentro, :2] *= (0.018 / r[dentro])[:, None]
        v = (x - prima) / dt
    print("STOFFA ferma a", round(float(np.sqrt((v * v).sum(1)).mean()), 4), "m/s; da", np.round(x.min(0), 2), "a", np.round(x.max(0), 2))
    return x.reshape(m + 1, n + 1, 3)


if __name__ == "__main__":
    param = json.loads(sys.argv[2] if len(sys.argv) > 2 else "{}")
    righe = tenda(**param) if "anelli" in param else cade(**param)
    json.dump([[[round(float(a), 4) for a in q] for q in r] for r in righe], open(sys.argv[1], "w"), separators=(",", ":"))
