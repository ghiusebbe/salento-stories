"""Il tubo del naspo mosso dal codice vero del gioco (Assets/Salento/Scripts/Core/Tubo.cs), senza Unity: lo usa Tools/prende_lancia.py per
l'anteprima. Da solo prova una passeggiata: si allontana, gira, torna; e dice quanto si piega, quanto si allunga e quanto ci mette.

  bash Tools/librerie_unity.sh      # una volta per sessione
  python3 Tools/prova_tubo.py [immagine.png]
"""
import argparse, glob, json, os, re, shutil, subprocess, sys, tempfile, time

import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import compila_csharp as cc

CORE = os.path.join(os.path.dirname(QUI), "Assets", "Salento", "Scripts", "Core")
_pronto = {}


def prepara(nome="Tubo"):
    """Compila una volta sola Core/<nome>.cs e prova_<nome>.cs; ritorna (dotnet, programma, cartella)."""
    if nome in _pronto:
        return _pronto[nome]
    tmp = tempfile.mkdtemp(prefix="salento_prova_")
    os.environ.setdefault("DOTNET_ROLL_FORWARD", "Major")
    dati = os.path.join(cc.CASA, "Editor", "Data")
    csc = cc.trova_csc(argparse.Namespace(csc=None, dotnet=None), dati)
    sdk = sorted(glob.glob(os.path.join(os.path.dirname(shutil.which(csc[0]) or csc[0]), "shared", "Microsoft.NETCore.App", "*")))[-1]
    nucleo = os.path.join(dati, "Managed", "UnityEngine", "UnityEngine.CoreModule.dll")
    lib = [p for p in glob.glob(os.path.join(sdk, "*.dll")) if re.match(r"(System\.|mscorlib|netstandard|Microsoft\.CSharp)", os.path.basename(p)) and "Native" not in p]
    exe = os.path.join(tmp, "prova.dll")
    if cc.compila("banco", csc, [os.path.join(CORE, nome + ".cs"), os.path.join(QUI, "prova_" + nome.replace("Giro", "").lower() + ".cs")], lib + [nucleo], ["PROVA"], exe, ["-target:exe", "-optimize+"])[0]:
        sys.exit(1)
    shutil.copy(nucleo, tmp)
    v = os.path.basename(sdk)
    with open(os.path.join(tmp, "prova.runtimeconfig.json"), "w") as f:
        json.dump({"runtimeOptions": {"tfm": "net" + ".".join(v.split(".")[:2]), "framework": {"name": "Microsoft.NETCore.App", "version": v}}}, f)
    _pronto[nome] = csc[0], exe, tmp
    return _pronto[nome]


def gira(righe, prima=None):
    """Ritorna (punti [fotogramma, punto, 3] riempiti ripetendo l'ultimo, quanti, metri fuori)."""
    dotnet, exe, tmp = prepara()
    with open(os.path.join(tmp, "in.txt"), "w") as f:
        f.write("\n".join(righe))
    subprocess.run([dotnet, exe, os.path.join(tmp, "in.txt"), os.path.join(tmp, "out.txt"), str(prima or 0)], check=True)
    R = [np.array(r.split(), float) for r in open(os.path.join(tmp, "out.txt"))]
    n = np.array([int(r[2]) for r in R])
    P = np.zeros((len(R), n.max(), 3))
    for i, r in enumerate(R):
        p = r[3:].reshape(-1, 3)
        P[i, :n[i]], P[i, n[i]:] = p, p[-1]
    return P, n, np.array([r[0] for r in R])


def misure(P, n):
    """Il raggio piu' stretto e l'allungamento piu' grande, in centimetri e in percento."""
    stretto, lungo = 9e9, 0
    for p, k in zip(P, n):
        p = p[:k]
        a, b = p[1:-1] - p[:-2], p[2:] - p[1:-1]
        la, lb = np.linalg.norm(a, axis=1), np.linalg.norm(b, axis=1)
        g = np.arccos(np.clip((a * b).sum(1) / (la * lb), -1, 1))
        stretto = min(stretto, ((la + lb) / 2 / np.maximum(2 * np.tan(g / 2), 1e-6)).min())
        lungo = max(lungo, la.max())
    return round(100 * stretto, 1), round(100 * lungo, 1)


def main():
    via = [(0, -1.7, -2.95), (1, -2.6, -3.1), (4, -8, -3), (7, -8, 4), (10, -3.2, 4), (12, -3.2, -1), (13.5, -2.2, -2.9), (15, -1.9, -2.95)]
    t = np.arange(0, 17, 1 / 60)
    x, z = (np.interp(t, [v[0] for v in via], [v[k] for v in via]) for k in (1, 2))
    vx, vz = np.gradient(x), np.gradient(z)
    g, righe = 0.0, []
    for i in range(len(t)):
        if np.hypot(vx[i], vz[i]) > 0.005:
            v = np.arctan2(vz[i], vx[i])
            g += ((v - g + np.pi) % (2 * np.pi) - np.pi) * 0.12
        d = np.array([np.cos(g), 0, np.sin(g)])
        s = np.array([d[2], 0, -d[0]])
        p = np.array([x[i], 0, z[i]])
        c = p + 0.19 * s + [0, 1.13, 0] - d * 0.02
        righe.append(" ".join("%.5f" % q for q in (1 / 60, *c, *d, *p, 0, 0, 0, 0, 0, 0, 1)))
    prepara()
    da = time.time()
    P, n, m = gira(righe)
    dura = time.time() - da
    print("metri fuori a 1, 4, 7, 10, 13, 16 s:", [round(float(m[int(k * 60)]), 1) for k in (1, 4, 7, 10, 13, 16)])
    R = np.array([misure(P[i:i + 1], n[i:i + 1]) for i in range(60, len(t), 3)])
    print("raggio piu' stretto cm, di solito", np.median(R[:, 0]), "| fotogrammi sotto i 10 cm:", "%.0f%%" % (100 * (R[:, 0] < 10).mean()), "| tratto piu' lungo cm (8 a riposo), di solito", np.median(R[:, 1]),
          "| punti al massimo", n.max(), "| ms a fotogramma", round(1000 * dura / len(t), 2))
    if len(sys.argv) > 1:
        from PIL import Image, ImageDraw
        im = Image.new("RGB", (1500, 900), (70, 70, 72))
        dr = ImageDraw.Draw(im)
        for k, q in enumerate((1, 4, 7, 10, 12.5, 16)):
            i, ox, oy = int(q * 60), (k % 3) * 500 + 420, (k // 3) * 450 + 190
            f = lambda a, b: (ox + a * 42, oy - b * 42)
            dr.rectangle([f(-1.225, 3.9), f(1.225, -3.84)], fill=(170, 40, 35))
            dr.line([f(a, b) for a, _, b in P[i, :n[i]]], fill=(240, 200, 120), width=3)
            dr.ellipse([f(x[i] - .2, z[i] + .2), f(x[i] + .2, z[i] - .2)], fill=(80, 160, 255))
            dr.text((k % 3 * 500 + 10, k // 3 * 450 + 8), f"{q} s, {m[i]:.1f} m", fill="white")
        im.save(sys.argv[1])


if __name__ == "__main__":
    main()
