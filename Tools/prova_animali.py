#!/usr/bin/env python3
"""Prova fuori da Unity gli animali del gioco: lo stormo di piccioni (Core/Stormo.Conti.cs), il cane al guinzaglio (Core/Cane.Conti.cs), le mosse con le
ossa (Core/Bestia.Conti.cs) e i versi (Core/VersiAnimali.cs).

  python3 Tools/prova_animali.py                    i controlli: deve finire con "0 cose che non vanno"
  python3 Tools/prova_animali.py --suoni CARTELLA   i quattro versi in .wav, da ascoltare
  python3 Tools/prova_animali.py --dati CARTELLA    i fotogrammi, per farne un'immagine
"""
import os, subprocess, sys, tempfile, wave
import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import prova_movenze as P

DATI = os.path.join(QUI, "..", "Assets", "Salento", "Resources", "Salento", "animali")


def vertici(nome):
    """Quanti punti ha la pelle: si legge dal file (Core/Bestia.Conti.cs, Leggi)."""
    b = open(os.path.join(DATI, nome + ".bytes"), "rb").read(); i = 5
    for _ in range(b[4]):
        i += 2 + b[i]
    i += 28 * b[4]
    return b[i] + 256 * b[i + 1]

FPS = 30


def main():
    banco = P.prepara("Bestia.Conti.cs+Stormo.Conti.cs+Cane.Conti.cs+VersiAnimali.cs", "prova_animali.cs")

    def gira(*a):
        subprocess.run(list(banco) + list(a), check=True)

    if "--suoni" in sys.argv:
        d = sys.argv[-1]
        os.makedirs(d, exist_ok=True)
        gira("suoni", d)
        for n in ("tuba", "ali", "miao", "abbaia"):
            s = np.fromfile(os.path.join(d, n + ".raw"), np.float32)
            os.remove(os.path.join(d, n + ".raw"))
            with wave.open(os.path.join(d, n + ".wav"), "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050)
                w.writeframes((np.clip(s, -1, 1) * 32000).astype(np.int16).tobytes())
            f = np.abs(np.fft.rfft(s * np.hanning(len(s)))) ** 2
            hz = np.fft.rfftfreq(len(s), 1 / 22050)
            print(f"{n:7s} {len(s) / 22050:.2f} s  picco {np.abs(s).max():.2f}  centro {(f * hz).sum() / f.sum():.0f} Hz")
        return
    d = sys.argv[-1] if "--dati" in sys.argv else tempfile.mkdtemp(prefix="salento_animali_")
    os.makedirs(d, exist_ok=True)
    guai = []

    def deve(nome, ok, quanto):
        print(f"  {'ok ' if ok else 'NO '} {nome}: {quanto}")
        if not ok:
            guai.append(nome)

    gira("stormo", os.path.join(d, "stormo.f32"))
    s = np.fromfile(os.path.join(d, "stormo.f32"), np.float32).reshape(-1, 3 + 12 * 11)
    u = s[:, 3:].reshape(len(s), 12, 11)
    p, fa = u[:, :, :3], u[:, :, 6]
    t = np.arange(len(s)) / FPS
    v = np.linalg.norm(np.diff(p, axis=0), axis=2) * FPS
    print("stormo (un passante fino a 24 s, uno che corre, un botto a 62)")
    deve("il passante non li fa partire tutti", (fa[t < 23] >= 4).sum(1).max() <= 6 and p[t < 23][:, :, 1].max() < 3, f"{int((fa[t < 23] >= 4).sum(1).max())} al massimo in volo")
    deve("chi corre in mezzo sì", (fa[(t > 27) & (t < 32)] >= 3).sum(1).max() == 12, f"{int((fa[(t > 27) & (t < 32)] >= 3).sum(1).max())} su 12")
    terra = [x for x in np.where((fa < 3).all(1))[0] if t[x] > 32]
    deve("poi tornano giù", bool(terra) and t[terra[0]] < 60, f"tutti a terra a {t[terra[0]]:.0f} s" if terra else "mai")
    deve("il botto li fa ripartire", (fa[(t > 62) & (t < 64)] >= 3).sum(1).max() == 12, "")
    deve("mai sotto terra", p[:, :, 1].min() > -0.01, f"{p[:, :, 1].min():.2f} m")
    deve("velocità in volo", 7 < np.percentile(v[fa[1:] == 4], 95) < 15, f"di solito {np.median(v[fa[1:] == 4]):.1f}, al massimo {v.max():.1f} m/s")
    deve("nessuno scatto", v.max() < 16, f"{v.max():.1f} m/s")
    dist = np.linalg.norm(p[:, :, None] - p[:, None], axis=3) + np.eye(12) * 9
    aterra = (fa[:, :, None] < 3) & (fa[:, None] < 3)
    deve("a terra non stanno uno sull'altro", (dist[aterra] < 0.1).mean() < 0.01, f"{(dist[aterra] < 0.1).mean() * 100:.2f}% dei fotogrammi sotto i 10 cm")
    vola = (fa[:, :, None] == 4) & (fa[:, None] == 4)
    deve("in volo nemmeno", (dist[vola] < 0.25).mean() < 0.02, f"{(dist[vola] < 0.25).mean() * 100:.2f}% sotto i 25 cm")

    gira("cane", os.path.join(DATI, "cane.bytes"), os.path.join(d, "cane.f32"))
    c = np.fromfile(os.path.join(d, "cane.f32"), np.float32).reshape(-1, 16 + 36 + vertici("cane") * 3)
    t = np.arange(len(c)) / FPS
    print("cane (cammina, gira, 22-32 s il padrone è fermo, poi riparte, a 44 corre)")
    corda = np.linalg.norm(c[:, 8:11] - c[:, 11:14], axis=1)
    deve("la corda non si allunga", corda.max() < 1.62, f"al massimo {corda.max():.2f} m")
    piano = np.linalg.norm(c[:, 0:2] - c[:, 4:6], axis=1)
    deve("non gli finisce sui piedi", piano.min() > 0.28, f"mai più vicino di {piano.min():.2f} m")
    deve("si siede quando il padrone è fermo", (c[(t > 27) & (t < 32), 14] == 5).mean() > 0.6, f"{(c[(t > 27) & (t < 32), 14] == 5).mean() * 100:.0f}% del tempo")
    deve("corre quando corre lui", (c[(t > 47) & (t < 51), 14] == 3).mean() > 0.9, f"{(c[(t > 47) & (t < 51), 14] == 3).mean() * 100:.0f}%")
    deve("ogni tanto annusa", 1 <= (np.diff((c[:, 14] == 4).astype(int)) == 1).sum() <= 5, f"{(np.diff((c[:, 14] == 4).astype(int)) == 1).sum()} volte in 60 s")
    cambi = (np.diff(c[:, 14]) != 0).sum()
    deve("non cambia mossa di continuo", cambi < 45, f"{cambi} volte")
    gv = np.abs(np.diff(np.unwrap(np.radians(c[:, 6])))) * FPS
    deve("non si gira a scatti", np.degrees(gv.max()) < 265, f"{np.degrees(gv.max()):.0f} gradi/s")
    pelle = c[:, 52:].reshape(len(c), -1, 3)
    g = np.radians(c[:, 6]); dx, dz = c[:, 11] - c[:, 4], c[:, 13] - c[:, 5]       # la punta della corda, vista dal cane
    punta = np.stack([dx * np.cos(g) - dz * np.sin(g), c[:, 12], dx * np.sin(g) + dz * np.cos(g)], 1)
    aria = np.linalg.norm(pelle - punta[:, None], axis=2).min(1).max() * 100
    deve("la corda è agganciata al collare", aria < 0.5, f"mai più di {aria:.1f} cm")
    sotto = np.percentile(pelle[:, :, 1], 1, axis=1)          # qualche punto della pancia o della coda schiacciato a terra non si vede
    deve("i piedi stanno a terra", np.abs(np.percentile(sotto, [3, 97])).max() < 0.07, f"fra {sotto.min():.3f} e {sotto.max():.3f} m")

    gira("bestia", os.path.join(DATI, "gatto.bytes"), os.path.join(d, "gatto.f32"), "seduto:3:1,passo:3:2,sdraiato:4:1,corsa:2:1.5,seduto:2:1")
    g = np.fromfile(os.path.join(d, "gatto.f32"), np.float32).reshape(-1, vertici("gatto"), 3)
    salto = np.linalg.norm(np.diff(g, axis=0), axis=2).max() * FPS
    print("gatto")
    deve("passa da una mossa all'altra senza strappi", salto < 16, f"il punto più svelto va a {salto:.1f} m/s")
    sotto = np.percentile(g[:, :, 1], 1, axis=1)
    deve("resta appoggiato", np.percentile(sotto, 3) > -0.03, f"di solito {np.median(sotto):.3f} m, al peggio {sotto.min():.3f} nel passaggio")
    print(f"{len(guai)} cose che non vanno" + (": " + ", ".join(guai) if guai else ""))
    sys.exit(bool(guai))


if __name__ == "__main__":
    main()
