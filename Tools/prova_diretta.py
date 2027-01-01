"""Prova la diretta dei virtualini fuori dal gioco: compila il copione vero (CopioneCalcio.cs), gli fa montare tante partite e controlla che
la palla entri quando cambia il punteggio, che segni la squadra giusta dalla parte giusta e che non si riveda sempre la stessa cosa.
I due lettori di Unity (RegiaCalcio.cs) qui non ci sono: quelli si provano nel gioco.

  bash Tools/librerie_unity.sh                          # una volta per sessione
  python3 Tools/prova_diretta.py                        # 3000 partite, pochi secondi
  python3 Tools/prova_diretta.py --film uscita.mp4 --seme 12     # monta quella partita in un filmato (serve ffmpeg)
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
    static readonly int[][] Colori = { new[]{196,30,42}, new[]{238,196,28}, new[]{214,52,40}, new[]{128,22,44}, new[]{32,140,212}, new[]{22,66,156}, new[]{232,112,22}, new[]{22,128,62}, new[]{110,52,150}, new[]{28,28,32} };
    static float N(string s) => float.Parse(s, CultureInfo.InvariantCulture);
    static string S(float f) => f.ToString("0.000", CultureInfo.InvariantCulture);
    static int Main(string[] a)
    {
        var squadre = new List<CopioneCalcio.Squadre>(); var clip = new List<CopioneCalcio.Clip>();
        foreach (var r in File.ReadAllLines(a[0]))
        {
            var c = r.Split(' ');
            if (c[0] == "S") squadre.Add(new CopioneCalcio.Squadre { id = c[1], maglia = new[]{int.Parse(c[2]),int.Parse(c[3]),int.Parse(c[4])}, bordo = new[]{int.Parse(c[5]),int.Parse(c[6]),int.Parse(c[7])} });
            else clip.Add(new CopioneCalcio.Clip { nome = c[1], tipo = c[2], partita = c[3], bianchi = int.Parse(c[4]), attacca = int.Parse(c[5]), momento = N(c[6]), durata = N(c[7]) });
        }
        var copione = new CopioneCalcio(new CopioneCalcio.Dati { partite = squadre.ToArray(), clip = clip.ToArray() });
        var o = Console.Out; int da = int.Parse(a[1]), n = int.Parse(a[2]); float durata = N(a[3]), fine = N(a[4]), passo = N(a[5]);
        for (int seme = da; seme < da + n; seme++)
        {
            var caso = new Random(seme * 31 + 5);
            float attC = 0.5f + (float)caso.NextDouble() * 2f, attO = 0.5f + (float)caso.NextDouble() * 2f;
            float[] Tempi(float attesi) { var l = new List<float>(); double p = Math.Exp(-attesi), x = caso.NextDouble(); while (x > p && l.Count < 6) { l.Add(0.02f + (float)caso.NextDouble() * 0.96f); x *= caso.NextDouble(); } l.Sort(); return l.ToArray(); }
            var tc = Tempi(attC); var to = Tempi(attO); CopioneCalcio.Scosta(tc, to, 0.06f);
            int casa = caso.Next(10), ospite = (casa + 1 + caso.Next(9)) % 10;
            copione.Nuova(seme, durata, tc, to, Colori[casa], Colori[ospite]);
            copione.Maglia(true, out var mc, out _);
            o.WriteLine("P " + seme + " " + casa + " " + ospite + " " + (mc[0] > 240 ? 1 : 0) + " " + string.Join(",", Array.ConvertAll(tc, t => S(t * durata))) + "; " + string.Join(",", Array.ConvertAll(to, t => S(t * durata))));
            float ora = 0f;
            while (ora < durata + fine)
            {
                bool finita = ora >= durata;
                if (!copione.Prossima(ora, attC / (attC + attO), Math.Min(1.8f, Math.Max(0.5f, (attC + attO) / 2.6f)), finita, out var q)) { o.WriteLine("V " + S(ora)); ora += passo; continue; }
                float fino = ora + q.dura;
                if (!finita && fino > durata) fino = durata;      // al fischio finale si stacca
                fino = (float)Math.Ceiling(fino / passo - 0.001f) * passo;
                o.WriteLine("Q " + q.clip.nome + " " + S(ora) + " " + S(fino - ora) + " " + S(q.da) + " " + S(q.velocita) + " " + (q.specchio ? 1 : 0) + " " + (q.replay ? 1 : 0) + " " + S(q.palla) + " " + S(q.gol));
                ora = Math.Max(fino, ora + 0.1f);
            }
        }
        return 0;
    }
}
'''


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
                o.write(f"S {s['id']} {' '.join(map(str, s['maglia'] + s['bordo']))}\n")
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
            tutte.append({"seme": int(c[0]), "casa": int(c[1]), "ospite": int(c[2]), "bianca": c[3] == "1", "golC": casa, "golO": ospite, "q": [], "vuoti": 0})
        elif t == "V":
            tutte[-1]["vuoti"] += 1
        else:
            k = ["clip", "ora", "dura", "da", "velocita", "specchio", "replay", "palla", "gol"]
            tutte[-1]["q"].append(dict(zip(k, [c[0]] + [float(x) for x in c[1:]])))
    return dati, tutte


def controlla(dati, tutte):
    clip = {c["nome"]: c for c in dati["clip"]}
    conta = dict.fromkeys(("gol", "gol senza filmato", "gol fuori tempo", "gol della squadra sbagliata", "verso sbagliato", "maglie mescolate", "oltre la fine dello spezzone",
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
            if (c["attacca"] == 1) != (casa == p["bianca"]):
                segna("gol della squadra sbagliata", p, q)
        for q in p["q"]:
            c = clip[q["clip"]]
            conta["inquadrature"] += 1
            conta["specchiate"] += int(q["specchio"])
            if q["da"] + q["dura"] * q["velocita"] > c["durata"] + 0.15:
                segna("oltre la fine dello spezzone", p, q)
            if len({clip[x["clip"]]["partita"] for x in p["q"]}) > 1:
                segna("maglie mescolate", p, q)
            if q["ora"] >= DURATA or q["replay"]:
                continue
            if q["dura"] < 1.4 and q["gol"] < 0:
                segna("troppo corte", p, q)
            # i bianchi attaccano dalla stessa parte per tutto il tempo, e dall'altra dopo l'intervallo
            quando = q["gol"] if q["gol"] >= 0 else q["ora"]
            if abs(quando - DURATA / 2) > 3:
                v = c["bianchi"] * (-1 if q["specchio"] else 1) * (1 if quando < DURATA / 2 else -1)
                if primo and v != primo:
                    segna("verso sbagliato", p, q)
                primo = primo or v
            if any(a < q["da"] + q["dura"] - 0.5 and q["da"] + 0.5 < b for a, b in viste.get(q["clip"], [])):
                segna("stesso gol rivisto" if c["tipo"] == "gol" else "stessa azione rivista", p, q)
            viste.setdefault(q["clip"], []).append((q["da"], q["da"] + q["dura"]))
    for k, n in conta.items():
        print(f"{k:32} {n:6}" + (f"   es. {esempi[k]}" if k in esempi else ""))
    gravi = sum(conta[k] for k in ("gol fuori tempo", "gol della squadra sbagliata", "verso sbagliato", "maglie mescolate", "oltre la fine dello spezzone", "buchi neri"))
    print(f"{len(tutte)} partite, {gravi} errori")
    return gravi


def film(p, uscita):
    """La partita come la monta il copione, senza la grafica della TV."""
    pezzi, filtri = [], []
    for i, q in enumerate(p["q"]):
        pezzi += ["-ss", f"{q['da']:.3f}", "-t", f"{q['dura'] * q['velocita'] + 0.2:.3f}", "-i", os.path.join(RES, "Video", "Calcio", q["clip"] + ".mp4")]
        filtri.append(f"[{i}:v]" + ("hflip," if q["specchio"] else "") + f"setpts=(PTS-STARTPTS)/{q['velocita']},fps=30,tpad=stop_mode=clone:stop_duration=1,trim=duration={q['dura']:.3f},setpts=PTS-STARTPTS[v{i}]")
    filtri.append("".join(f"[v{i}]" for i in range(len(p["q"]))) + f"concat=n={len(p['q'])}:v=1:a=0[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *pezzi, "-filter_complex", ";".join(filtri), "-map", "[v]", "-pix_fmt", "yuv420p", "-crf", "18", uscita], check=True)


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
        print(f"gol di casa {p['golC']}, ospiti {p['golO']}")
        for q in p["q"]:
            print(f"{q['ora']:6.1f} s  {q['dura']:5.1f} s  {q['clip']:12} da {q['da']:5.1f}" + ("  GOL" if q["gol"] >= 0 else "  replay" if q["replay"] else "") + ("  specchiato" if q["specchio"] else ""))
        film(p, a.film)
        return 0
    return 1 if controlla(dati, tutte) else 0


if __name__ == "__main__":
    sys.exit(main())
