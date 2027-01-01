"""Prova la diretta dei virtualini fuori dal gioco: compila il copione vero (CopioneCalcio.cs), gli fa montare tante partite e controlla che
la palla entri quando cambia il punteggio, che segni la squadra giusta dalla parte giusta e che non si riveda sempre la stessa cosa.
I due lettori di Unity (RegiaCalcio.cs) qui non ci sono: quelli si provano nel gioco.

  bash Tools/librerie_unity.sh                          # una volta per sessione
  python3 Tools/prova_diretta.py                        # 3000 partite, pochi secondi
  python3 Tools/prova_diretta.py --film uscita.mp4 --seme 12     # monta quella partita in un filmato (servono ffmpeg, numpy e opencv-python-headless)
"""
import argparse, glob, json, os, re, subprocess, sys, tempfile

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import compila_csharp as cc

RADICE = os.path.dirname(QUI)
RES = os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento")
DURATA, FINE, PASSO = 90.0, 30.0, 0.1      # SalaBet: TempoDiretta, TempoRisultati; il televisore si aggiorna 10 volte al secondo

BANCO = r'''
using System; using System.Collections.Generic; using System.Globalization; using System.IO; using Salento.Missions;
static class Banco
{
    static CopioneCalcio.Divisa[] Sociali;      // da SalaBet.cs: maglia e pantaloncini di ogni squadra
    static string D(CopioneCalcio.Divisa d) => string.Join(",", d.maglia) + "," + string.Join(",", d.corti);
    static float N(string s) => float.Parse(s, CultureInfo.InvariantCulture);
    static string S(float f) => f.ToString("0.000", CultureInfo.InvariantCulture);
    static int Main(string[] a)
    {
        var campi = new List<CopioneCalcio.Campo>(); var divise = new List<CopioneCalcio.Divisa>(); var clip = new List<CopioneCalcio.Clip>();
        foreach (var r in File.ReadAllLines(a[0]))
        {
            var c = r.Split(' ');
            if (c[0] == "S") campi.Add(new CopioneCalcio.Campo { id = c[1] });
            else if (c[0] == "D") divise.Add(new CopioneCalcio.Divisa { maglia = new[]{int.Parse(c[1]),int.Parse(c[2]),int.Parse(c[3])}, corti = new[]{int.Parse(c[4]),int.Parse(c[5]),int.Parse(c[6])} });
            else clip.Add(new CopioneCalcio.Clip { nome = c[1], tipo = c[2], partita = c[3], bianchi = int.Parse(c[4]), attacca = int.Parse(c[5]), momento = N(c[6]), durata = N(c[7]) });
        }
        Sociali = divise.ToArray();
        var copione = new CopioneCalcio(new CopioneCalcio.Dati { partite = campi.ToArray(), clip = clip.ToArray() });
        var o = Console.Out; int da = int.Parse(a[1]), n = int.Parse(a[2]); float durata = N(a[3]), fine = N(a[4]), passo = N(a[5]);
        for (int seme = da; seme < da + n; seme++)
        {
            var caso = new Random(seme * 31 + 5);
            float attC = 0.5f + (float)caso.NextDouble() * 2f, attO = 0.5f + (float)caso.NextDouble() * 2f;
            float[] Tempi(float attesi) { var l = new List<float>(); double p = Math.Exp(-attesi), x = caso.NextDouble(); while (x > p && l.Count < 6) { l.Add(0.02f + (float)caso.NextDouble() * 0.96f); x *= caso.NextDouble(); } l.Sort(); return l.ToArray(); }
            var tc = Tempi(attC); var to = Tempi(attO); CopioneCalcio.Scosta(tc, to, 0.06f);
            int casa = caso.Next(Sociali.Length), ospite = (casa + 1 + caso.Next(Sociali.Length - 1)) % Sociali.Length;
            copione.Nuova(seme, durata, tc, to);
            CopioneCalcio.Divisa dc = Sociali[casa], dosp = Sociali[ospite];
            CopioneCalcio.Divise(ref dc, ref dosp);
            o.WriteLine("P " + seme + " " + casa + " " + ospite + " " + D(dc) + ";" + D(dosp) + " " + string.Join(",", Array.ConvertAll(tc, t => S(t * durata))) + "; " + string.Join(",", Array.ConvertAll(to, t => S(t * durata))));
            float ora = 0f;
            while (ora < durata + fine)
            {
                bool finita = ora >= durata;
                if (!copione.Prossima(ora, attC / (attC + attO), Math.Min(1.8f, Math.Max(0.5f, (attC + attO) / 2.6f)), finita, out var q)) { o.WriteLine("V " + S(ora)); ora += passo; continue; }
                float fino = ora + q.dura;
                if (!finita && fino > durata) fino = durata;      // al fischio finale si stacca
                fino = (float)Math.Ceiling(fino / passo - 0.001f) * passo;
                o.WriteLine("Q " + q.clip.nome + " " + S(ora) + " " + S(fino - ora) + " " + S(q.da) + " " + S(q.velocita) + " " + (q.specchio ? 1 : 0) + " " + (q.replay ? 1 : 0) + " " + S(q.palla) + " " + S(q.gol) + " " + (q.casaBianca ? 1 : 0));
                ora = Math.Max(fino, ora + 0.1f);
            }
        }
        return 0;
    }
}
'''


def colori_sociali():
    """Maglie e bordi delle squadre, come sono scritti in SalaBet.cs."""
    testo = open(os.path.join(RADICE, "Assets", "Salento", "Scripts", "Missions", "SalaBet.cs"), encoding="utf-8").read()
    tutti = []
    for nome in ("Maglia", "Bordo"):
        blocco = re.search(r"Color32\[\] " + nome + r" =\s*\{(.*?)\};", testo, re.S).group(1)
        tutti.append([[int(x) for x in t] for t in re.findall(r"Color32\((\d+), (\d+), (\d+), 255\)", blocco)])
    assert len(tutti[0]) == len(tutti[1]) > 1
    return tutti


def partite(da, quante):
    dati = json.load(open(os.path.join(RES, "video_calcio.json"), encoding="utf-8"))
    csc = cc.trova_csc(argparse.Namespace(csc=None, dotnet=None), os.path.join(cc.CASA, "Editor", "Data"))
    dove = subprocess.run(["which", csc[0]], capture_output=True, text=True).stdout.strip() or csc[0]
    sdk = sorted(glob.glob(os.path.join(os.path.dirname(os.path.realpath(dove)), "shared", "Microsoft.NETCore.App", "*")))[-1]
    os.environ.setdefault("DOTNET_ROLL_FORWARD", "Major")
    with tempfile.TemporaryDirectory() as tmp:
        f = lambda n: os.path.join(tmp, n)
        open(f("Banco.cs"), "w").write(BANCO)
        with open(f("dati.txt"), "w") as o:
            for s in dati["partite"]:
                o.write(f"S {s['id']}\n")
            for m, b in zip(*colori_sociali()):
                o.write(f"D {' '.join(map(str, m + b))}\n")
            for c in dati["clip"]:
                o.write(f"C {c['nome']} {c['tipo']} {c['partita']} {c['bianchi']} {c['attacca']} {c['momento']} {c['durata']}\n")
        r = subprocess.run(csc + ["-nologo", "-nostdlib", "-nowarn:1701,1702,0649", "-langversion:9", "-out:" + f("banco.dll")]
                           + ["-r:" + d for d in glob.glob(os.path.join(sdk, "System*.dll")) + glob.glob(os.path.join(sdk, "netstandard.dll"))]
                           + [f("Banco.cs"), os.path.join(RADICE, "Assets", "Salento", "Scripts", "Missions", "CopioneCalcio.cs")], capture_output=True, text=True)
        if r.returncode:
            sys.exit(r.stdout + r.stderr)
        v = os.path.basename(sdk)
        json.dump({"runtimeOptions": {"tfm": "net" + ".".join(v.split(".")[:2]), "framework": {"name": "Microsoft.NETCore.App", "version": v}}},
                  open(f("banco.runtimeconfig.json"), "w"))
        r = subprocess.run([csc[0], f("banco.dll"), f("dati.txt"), str(da), str(quante), str(DURATA), str(FINE), str(PASSO)], capture_output=True, text=True)
        if r.returncode:
            sys.exit(r.stdout[-500:] + r.stderr)
    tutte = []
    for riga in r.stdout.splitlines():
        t, *c = riga.split(" ", 5) if riga[0] == "P" else riga.split()
        if t == "P":
            casa, ospite = ([float(x) for x in g.split(",") if x.strip()] for g in c[4].split(";"))
            tutte.append({"seme": int(c[0]), "casa": int(c[1]), "ospite": int(c[2]), "divise": [[tuple(v[:3]), tuple(v[3:])] for v in ([int(x) for x in d.split(",")] for d in c[3].split(";"))], "golC": casa, "golO": ospite, "q": [], "vuoti": 0})
        elif t == "V":
            tutte[-1]["vuoti"] += 1
        else:
            k = ["clip", "ora", "dura", "da", "velocita", "specchio", "replay", "palla", "gol", "casaBianca"]
            tutte[-1]["q"].append(dict(zip(k, [c[0]] + [float(x) for x in c[1:]])))
    return dati, tutte


def controlla(dati, tutte):
    clip = {c["nome"]: c for c in dati["clip"]}
    conta = dict.fromkeys(("gol", "gol senza filmato", "gol fuori tempo", "gol della squadra sbagliata", "verso sbagliato", "campi mescolati", "maglie simili", "oltre la fine dello spezzone",
                           "buchi neri", "stesso gol rivisto", "stessa azione rivista", "inquadrature", "troppo corte", "specchiate"), 0)
    esempi = {}
    def segna(che, p, q=None):
        conta[che] += 1
        esempi.setdefault(che, f"seme {p['seme']}" + (f" a {q['ora']:.1f} s ({q['clip']})" if q else ""))
    for p in tutte:
        conta["buchi neri"] += p["vuoti"]
        if p["vuoti"]:
            esempi.setdefault("buchi neri", f"seme {p['seme']}")
        viste, primo = {}, 0
        if sum((a - b) ** 2 for a, b in zip(p["divise"][0][0], p["divise"][1][0])) ** .5 < 125:
            segna("maglie simili", p)
        gol = sorted([(t, True) for t in p["golC"]] + [(t, False) for t in p["golO"]])
        for t, casa in gol:
            conta["gol"] += 1
            q = next((q for q in p["q"] if abs(q["gol"] - t) < 0.002), None)
            if not q:
                segna("gol senza filmato", p)
                continue
            c = clip[q["clip"]]
            if abs(q["ora"] + (c["momento"] - q["da"]) - t) > 0.15 or not q["ora"] < t < q["ora"] + q["dura"]:
                segna("gol fuori tempo", p, q)
            if (c["attacca"] == 1) != (casa == bool(q["casaBianca"])):
                segna("gol della squadra sbagliata", p, q)
        for q in p["q"]:
            c = clip[q["clip"]]
            conta["inquadrature"] += 1
            conta["specchiate"] += int(q["specchio"])
            if q["da"] + q["dura"] * q["velocita"] > c["durata"] + 0.15:
                segna("oltre la fine dello spezzone", p, q)
            if len({clip[x["clip"]]["partita"] for x in p["q"]}) > 1:
                segna("campi mescolati", p, q)
            if q["ora"] >= DURATA or q["replay"]:
                continue
            if q["dura"] < 1.4 and q["gol"] < 0:
                segna("troppo corte", p, q)
            # la squadra di casa attacca dalla stessa parte per tutto il tempo, e dall'altra dopo l'intervallo
            quando = q["gol"] if q["gol"] >= 0 else q["ora"]
            if abs(quando - DURATA / 2) > 3:
                v = c["bianchi"] * (1 if q["casaBianca"] else -1) * (-1 if q["specchio"] else 1) * (1 if quando < DURATA / 2 else -1)
                if primo and v != primo:
                    segna("verso sbagliato", p, q)
                primo = primo or v
            chiave = q["clip"], q["casaBianca"] and c["tipo"] == "gol"      # un gol lo possono rifare gli altri, coi loro colori
            if any(a < q["da"] + q["dura"] - 0.5 and q["da"] + 0.5 < b for a, b in viste.get(chiave, [])):
                segna("stesso gol rivisto" if c["tipo"] == "gol" else "stessa azione rivista", p, q)
            viste.setdefault(chiave, []).append((q["da"], q["da"] + q["dura"]))
    for k, n in conta.items():
        print(f"{k:32} {n:6}" + (f"   es. {esempi[k]}" if k in esempi else ""))
    gravi = sum(conta[k] for k in ("gol fuori tempo", "gol della squadra sbagliata", "verso sbagliato", "campi mescolati", "maglie simili", "oltre la fine dello spezzone", "buchi neri"))
    print(f"{len(tutte)} partite, {gravi} errori")
    return gravi


def _pezzo(lavoro):
    """Un'inquadratura, con le divise colorate come fa il gioco (Maglie.shader)."""
    import cv2
    import numpy as np
    from cameraman import vesti
    cv2.setNumThreads(1)
    q, (casa, ospite), dove = lavoro
    larga, alta = 1024, 576
    chi = (casa, ospite) if q["casaBianca"] else (ospite, casa)
    leggi = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "1", "-ss", f"{q['da']:.3f}", "-t", f"{q['dura'] * q['velocita'] + 0.2:.3f}", "-i",
                              os.path.join(RES, "Video", "Calcio", q["clip"] + ".mp4"), "-vf",
                              f"setpts=(PTS-STARTPTS)/{q['velocita']},fps=25,tpad=stop_mode=clone:stop_duration=1,trim=duration={q['dura']:.3f}",
                              "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    scrivi = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{larga}x{alta}", "-r", "25", "-i", "-",
                               "-pix_fmt", "yuv420p", "-preset", "veryfast", "-threads", "1", "-crf", "20", dove], stdin=subprocess.PIPE)
    peso = larga * alta * 9 // 2
    while len(b := leggi.stdout.read(peso)) == peso:
        f = vesti(np.frombuffer(b, np.uint8).reshape(alta * 3 // 2, larga, 3), *chi)
        scrivi.stdin.write((f[:, ::-1] if q["specchio"] else f).tobytes())
    scrivi.stdin.close()
    if leggi.wait() or scrivi.wait():
        raise RuntimeError("ffmpeg non ce l'ha fatta con " + q["clip"])


def film(p, uscita):
    """La partita come la monta il copione, senza la grafica della TV."""
    from concurrent.futures import ProcessPoolExecutor
    with tempfile.TemporaryDirectory() as tmp:
        pezzi = [os.path.join(tmp, f"{i:03}.mp4") for i in range(len(p["q"]))]
        with ProcessPoolExecutor() as squadra:
            list(squadra.map(_pezzo, [(q, p["divise"], d) for q, d in zip(p["q"], pezzi)]))
        elenco = os.path.join(tmp, "elenco.txt")
        open(elenco, "w").write("".join(f"file '{d}'\n" for d in pezzi))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", elenco, "-c", "copy", uscita], check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--partite", type=int, default=3000)
    ap.add_argument("--seme", type=int, default=1)
    ap.add_argument("--film", help="monta la partita col --seme dato in questo mp4")
    a = ap.parse_args()
    quante = [re.search(nome + r" = (\d+)", open(os.path.join(RADICE, "Assets", "Salento", "Scripts", "Missions", f), encoding="utf-8").read()).group(1)
              for f, nome in (("SalaBet.cs", "NumPartite"), ("CopioneCalcio.cs", "InGiornata"))]
    if quante[0] != quante[1]:
        sys.exit("1 errori: CopioneCalcio.InGiornata deve essere uguale a SalaBet.NumPartite")
    dati, tutte = partite(a.seme, 1 if a.film else a.partite)
    if a.film:
        p = tutte[0]
        print(f"gol di casa {p['golC']}, ospiti {p['golO']}; maglia e pantaloncini: casa {p['divise'][0]}, ospiti {p['divise'][1]}")
        for q in p["q"]:
            print(f"{q['ora']:6.1f} s  {q['dura']:5.1f} s  {q['clip']:12} da {q['da']:5.1f}" + ("  GOL" if q["gol"] >= 0 else "  replay" if q["replay"] else "") + ("  specchiato" if q["specchio"] else ""))
        film(p, a.film)
        return 0
    return 1 if controlla(dati, tutte) else 0


if __name__ == "__main__":
    sys.exit(main())
