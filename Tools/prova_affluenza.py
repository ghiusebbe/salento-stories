"""Quanta gente e quante auto ci sono a ogni ora, coi conti veri del gioco (World/Affluenza.cs) e i numeri di affluenza.json. Scrive una
tabella per centro, metà strada e periferia di ogni paese e, con --mappa, un'immagine con quattro ore del giorno.

  bash Tools/librerie_unity.sh                                     # una volta per sessione
  python3 Tools/prova_affluenza.py galatina lecce noha
  python3 Tools/prova_affluenza.py --mappa /tmp/gente.png galatina
"""
import argparse, glob, json, math, os, re, shutil, subprocess, sys, tempfile

QUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, QUI)
import compila_csharp as cc
MONDO = os.path.join(os.path.dirname(QUI), "Assets", "Salento", "Scripts", "World"); RES = os.path.join(os.path.dirname(QUI), "Assets", "Salento", "Resources", "Salento")
PR = {"trunk": 3, "primary": 3, "secondary": 2, "tertiary": 2, "unclassified": 1, "residential": 1, "living_street": 0}


def punti(nome, mondo, negozi):
    t = next(x for x in mondo["towns"] if x["id"] == nome); d = json.load(open(f"{RES}/towns/{nome}.json", encoding="utf-8"))
    K = 111320 * math.cos(math.radians(mondo["origin"]["lat"])); sx, sz = (d["centerLon"] - t["lon"]) * K, (d["centerLat"] - t["lat"]) * 110574
    righe = [f"N|{(p['lon'] - t['lon']) * K:.1f}|{(p['lat'] - t['lat']) * 110574:.1f}|{p.get('signNome') or p['name']}" for p in negozi if p["town"] == nome]
    vie = []
    for w in d["ways"]:
        k = w["kind"]; q = [(x + sx, z + sz) for x, z in zip(w["points"][::2], w["points"][1::2])]
        for a, b in zip(q, q[1:]):
            l = math.dist(a, b); n = 0
            while n < l and l >= 3:
                x, z = a[0] + (b[0] - a[0]) * n / l, a[1] + (b[1] - a[1]) * n / l; n += 12
                if k not in ("rail", "track") and not k.startswith(("trunk", "primary")):
                    vie.append((x, z))
                    righe.append(f"V|{x:.1f}|{z:.1f}|{k}|{int(w.get('piazza', 0) != 0)}|{int(w.get('ztl', 0) != 0)}")
        if k.replace("_link", "") in PR and not w.get("piazza"):
            righe += [f"A|{x:.1f}|{z:.1f}|{PR[k.replace('_link', '')]}|{int(w.get('ztl', 0) != 0)}" for x, z in q]
    # il centro è dove i negozi sono più fitti (come in Affluenza.CercaCentro); poi la via più vicina, a metà strada e in fondo
    N = [tuple(map(float, r.split("|")[1:3])) for r in righe if r[0] == "N"]
    C = max(N, key=lambda c: sum(max(0, 1 - math.dist(c, q) / 150) for q in N)) if N else (0, 0)
    for et, r in (("centro", 0), ("a metà", .45), ("periferia", .9)):
        g = min((v for v in vie if r == 0 or math.hypot(*v) < t["radius"]), key=lambda v: abs(math.dist(v, C) - r * t["radius"])); righe.append(f"L|{g[0]:.1f}|{g[1]:.1f}|{et}")
    return righe


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0]); ap.add_argument("paesi", nargs="*", default=["galatina", "lecce", "noha"])
    ap.add_argument("--massimo", default="30", help="passanti in un centro pieno (Cellulare.Passanti)"); ap.add_argument("--mappa"); args = ap.parse_args()
    tmp = tempfile.mkdtemp(prefix="salento_affluenza_"); os.environ.setdefault("DOTNET_ROLL_FORWARD", "Major")
    dati = os.path.join(cc.CASA, "Editor", "Data"); csc = cc.trova_csc(argparse.Namespace(csc=None, dotnet=None), dati)
    s = open(os.path.join(MONDO, "Affluenza.cs"), encoding="utf-8").read()       # senza la parte che legge il mondo di Unity
    s = re.sub(r"        /// <summary>Legge i numeri e segna.*?(?=        static bool Conta)", "", s, flags=re.S)
    open(os.path.join(tmp, "Affluenza.cs"), "w", encoding="utf-8").write(s)
    sdk = sorted(glob.glob(os.path.join(os.path.dirname(shutil.which(csc[0]) or csc[0]), "shared", "Microsoft.NETCore.App", "*")))[-1]
    nucleo = os.path.join(dati, "Managed", "UnityEngine", "UnityEngine.CoreModule.dll")
    lib = [p for p in glob.glob(os.path.join(sdk, "*.dll")) if re.match(r"(System\.|mscorlib|netstandard|Microsoft\.CSharp)", os.path.basename(p)) and "Native" not in p]
    exe = os.path.join(tmp, "prova.dll")
    if cc.compila("banco", csc, [os.path.join(tmp, "Affluenza.cs"), os.path.join(MONDO, "Precedenze.cs"), os.path.join(QUI, "prova_affluenza.cs")], lib + [nucleo], ["PROVA"], exe, ["-target:exe", "-optimize+"])[0]: sys.exit(1)
    shutil.copy(nucleo, tmp); v = os.path.basename(sdk)
    json.dump({"runtimeOptions": {"tfm": "net" + ".".join(v.split(".")[:2]), "framework": {"name": "Microsoft.NETCore.App", "version": v}}}, open(os.path.join(tmp, "prova.runtimeconfig.json"), "w"))
    mondo = json.load(open(f"{RES}/world.json", encoding="utf-8")); negozi = json.load(open(f"{RES}/negozi.json", encoding="utf-8"))["pois"]
    ore = [3, 7, 8, 10, 12, 13, 15, 17, 19, 21, 23, 1]
    for n, nome in enumerate(args.paesi):
        ing, usc = os.path.join(tmp, nome + ".txt"), os.path.join(tmp, nome + ".out"); open(ing, "w", encoding="utf-8").write("\n".join(punti(nome, mondo, negozi)))
        subprocess.run([csc[0], exe, os.path.join(RES, "affluenza.json"), ing, usc, args.massimo], check=True)
        righe = [r.split("|") for r in open(usc, encoding="utf-8").read().splitlines()]; L = {(r[2], int(r[1])): (r[3], r[4]) for r in righe if r[0] == "L"}
        print(f"\n{nome:22}" + "".join(f"{h:>5}" for h in ore) + "   ore")
        for et in ("centro", "a metà", "periferia"):
            for i, che in enumerate(("passanti", "auto")): print(f"  {et:10}{che:10}" + "".join(f"{L[et, h][i]:>5}" for h in ore))
        if args.mappa and n == 0: mappa(righe, args.mappa, nome)


def mappa(righe, dove, nome):
    from PIL import Image, ImageDraw, ImageFont
    L, M = 620, 44; im = Image.new("RGB", (L * 4, (L + M) * 2), (24, 24, 28)); d = ImageDraw.Draw(im); f = ImageFont.load_default(26)
    P = [(r[0], int(r[1]), float(r[2]), float(r[3]), float(r[4])) for r in righe if r[0] in "VA"]; R = max(math.hypot(x, z) for _, _, x, z, _ in P) * .8
    for riga, (che, et, pieno) in enumerate((("V", "persone", 1.45), ("A", "auto", 1.2))):
        for k, h in enumerate((10, 15, 20, 2)):
            x0, y0 = k * L, riga * (L + M); d.text((x0 + 14, y0 + 8), f"{nome.capitalize()}, {et}, ore {h}", fill=(240, 235, 220), font=f)
            for c, o, x, z, w in sorted(P, key=lambda p: p[4]):
                if c != che or o != h or abs(x) > R or abs(z) > R: continue
                t = min(1, w / pieno); px, py = x0 + L / 2 + x / R * L / 2 * .97, y0 + M + L / 2 - z / R * L / 2 * .97; r = 2 + 3.2 * t
                d.ellipse((px - r, py - r, px + r, py + r), fill=(int(58 + 197 * t), int(62 + 130 * t), int(84 - 30 * t)))
    im.save(dove); print("scritta", dove)


if __name__ == "__main__":
    main()
