// Banco di prova del traffico: lo compila e lo lancia prova_traffico.py. Fa girare RoadNetwork, Precedenze e Itinerario veri,
// con auto che si muovono sul piano (niente ruote né urti) e vedono chi hanno davanti lungo la loro corsia.
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Threading.Tasks;
using UnityEngine;

namespace Salento.World
{
    public class SalentoWorld { public bool IsOnLand(Vector3 p) => true; }
    public class OsmWay { }
    static class Rilievo { public static float Quota(float x, float z) => 0f; }
    static class Random { public static float value => 0.5f; }
    static class Debug { public static void Log(string s) { } public static void LogWarning(string s) { } }

    public partial class RoadNetwork
    {
        public struct Linea { public Vector3 p, verso; public float mezza; public bool stop; }
        public readonly List<Linea> linee = new List<Linea>();

        public static RoadNetwork Carica(string[] righe)
        {
            var net = new RoadNetwork();
            foreach (var riga in righe)
            {
                var t = riga.Split(' ');
                float N(int i) => float.Parse(t[i], CultureInfo.InvariantCulture);
                List<Vector3> Punti(int da) { var l = new List<Vector3>(); for (int i = da; i + 1 < t.Length; i += 2) l.Add(new Vector3(N(i), 0f, N(i + 1))); return l; }
                switch (t[0])
                {
                    case "P": net.AddPolyline(null, Punti(9), N(1), N(2), (int)N(3), t[4] == "1", t[5] == "1", t[6] == "1", t[7] == "1"); break;
                    case "B":      // sotto un ponte
                        net.AddPolyline(null, Punti(9), N(1), N(2), (int)N(3), true, false, t[6] == "1", false);
                        foreach (var q in Punti(9)) net.nodes[net.NodeAt(q, true)].ponte = true;
                        break;
                    case "A": net.AgganciaRampa(Punti(1)); break;
                    case "E": net.LinkEndToTown(null, Punti(1)[0], 90f); break;
                    case "S":
                        var p = Punti(1);
                        int K(int i) => net.m_byKey.TryGetValue(Chiave(p[i]), out int id) ? id : -1;
                        net.m_svolte.Add((K(0), K(1), K(2)));
                        break;
                    case "L":
                        float a = N(3) * Mathf.Deg2Rad;
                        net.linee.Add(new Linea { p = new Vector3(N(1), 0f, N(2)), verso = new Vector3(Mathf.Sin(a), 0f, Mathf.Cos(a)), mezza = N(4), stop = t[5] == "1" });
                        break;
                }
            }
            net.SegnaCieche(); net.ContaVie(); net.SegnaRotatorie(); net.SegnaStrettoie();
            return net;
        }
    }

    class Auto
    {
        public const float Mezza = 2.1f, Larga = 0.88f;
        public int id; public Vector3 pos, muso; public float v, fermo, vista = 99f, laterale, fattore; public Itinerario via;
        public Vector3 Destra => new Vector3(muso.z, 0f, -muso.x);
        public float Da(Vector3 p)      // distanza di un punto dalla sagoma
        {
            Vector3 d = p - pos;
            float x = Mathf.Max(0f, Mathf.Abs(Vector3.Dot(d, Destra)) - Larga), z = Mathf.Max(0f, Mathf.Abs(Vector3.Dot(d, muso)) - Mezza);
            return Mathf.Sqrt(x * x + z * z);
        }
        public bool Tocca(Auto b)
        {
            Vector3 d = b.pos - pos;
            foreach (var asse in new[] { muso, Destra, b.muso, b.Destra })
            {
                float r = Mezza * Mathf.Abs(Vector3.Dot(muso, asse)) + Larga * Mathf.Abs(Vector3.Dot(Destra, asse))
                    + Mezza * Mathf.Abs(Vector3.Dot(b.muso, asse)) + Larga * Mathf.Abs(Vector3.Dot(b.Destra, asse));
                if (Mathf.Abs(Vector3.Dot(d, asse)) > r) return false;
            }
            return true;
        }
    }

    static class Banco
    {
        /// <summary>Ogni quanti secondi le auto guardano e decidono: PASSO=0.1 è un telefono in affanno (VehicleAI decide una volta per fotogramma).</summary>
        static readonly float Passo = float.Parse(Environment.GetEnvironmentVariable("PASSO") ?? "0.05", CultureInfo.InvariantCulture);
        static readonly bool Dettagli = Environment.GetEnvironmentVariable("DETTAGLI") != null;

        static void Main(string[] a)
        {
            var righe = File.ReadAllLines(a[0]);
            float minuti = float.Parse(a[1], CultureInfo.InvariantCulture);
            int quante = int.Parse(a[2]);
            int giri = int.Parse(a[3]);         // la stessa zona più volte, ogni volta con altre auto: un giro solo dice poco
            var zone = a.Skip(4).Select(z => z.Split(',')).ToArray();       // nome,x,z,raggio
            var esiti = new Esito[zone.Length * giri];
            Parallel.For(0, esiti.Length, new ParallelOptions { MaxDegreeOfParallelism = 4 }, n =>
            {
                int i = n / giri;
                float F(int k) => float.Parse(zone[i][k], CultureInfo.InvariantCulture);
                esiti[n] = Zona(RoadNetwork.Carica(righe), zone[i][0], new Vector3(F(1), 0f, F(2)), F(3), minuti, quante, 7 + n % giri * 1000);
            });
            for (int i = 0; i < zone.Length; i++)
            {
                var g = esiti.Skip(i * giri).Take(giri).ToArray();
                double m = g.Sum(e => e.metri), t = g.Sum(e => e.tempo);
                var urti = g.SelectMany(e => e.urti).ToList(); var ferme = g.SelectMany(e => e.ferme).ToList();
                Console.WriteLine($"{zone[i][0],-26} {m / 1000:0} km  media {m / t * 3.6:0} km/h  ferme a dare la precedenza {100 * g.Sum(e => e.attese) / t:0}%  frenate brusche {g.Sum(e => e.frenate) / (t / 3600):0.0} s/ora  " +
                    $"in curva troppo forte {100 * g.Sum(e => e.stretta) / t:0.0}%\n    si toccano {urti.Count} (ogni 100 km: {urti.Count / m * 1e5:0.0}) {Dove(urti)}\n    ferme oltre 45 s {ferme.Count} {Dove(ferme)}");
            }
        }

        class Esito { public double metri, tempo, attese, stretta, frenate; public List<Vector3> urti, ferme; }     // i posti: metri dal centro della zona

        static string Dove(IEnumerable<Vector3> l) => string.Join(" ", l.GroupBy(p => (Mathf.RoundToInt(p.x / 12f) * 12, Mathf.RoundToInt(p.z / 12f) * 12))
            .OrderByDescending(q => q.Count()).Take(6).Select(q => $"({q.Key.Item1},{q.Key.Item2})x{q.Count()}"));

        /// <summary>Una passa sotto il ponte (nodi "ponte" di RoadNetwork, o ci sta per entrare) e l'altra le va di traverso, sopra: non si vedono e non si toccano.</summary>
        static bool Livelli(RoadNetwork net, Auto a, Auto b)
        {
            bool Sotto(Auto x) => x.via.Da >= 0 && (net.nodes[x.via.Da].ponte || net.nodes[x.via.A].ponte);
            return (Sotto(a) || Sotto(b)) && Mathf.Abs(Vector3.Dot(a.muso, b.muso)) < 0.8f;
        }

        static Esito Zona(RoadNetwork net, string nome, Vector3 centro, float raggio, float minuti, int quante, int seme)
        {
            float dt = Passo;
            var rng = new System.Random(seme);
            var auto = new List<Auto>(); var urti = new Dictionary<(int, int), Vector3>(); var bloccate = new List<Vector3>();
            var linee = net.linee.Where(l => (l.p - centro).magnitude < raggio + 100f).ToList();
            int prossimo = 1; double metri = 0, tempo = 0, attese = 0; double stretta = 0; int frenate = 0;
            for (float ora = 0f; ora < minuti * 60f; ora += dt)
            {
                for (int k = 0; k < 4 && auto.Count < quante; k++)
                {
                    int n = net.RandomNodeAround(centro, 0f, raggio, rng);
                    var buone = net.nodes[n].edges.Where(e => !e.contromano && !e.cieca).ToList();
                    if (buone.Count == 0 || net.nodes[n].IsIntersection) continue;
                    var via = new Itinerario(net, prossimo, new System.Random(prossimo * 31 + seme));
                    via.Parti(n, buone[rng.Next(buone.Count)].to);
                    if (!via.Valido) continue;
                    Vector3 da = net.nodes[n].pos, d = net.nodes[via.A].pos - da;
                    if (d.magnitude < 12f) continue;
                    d.Normalize();
                    var c = new Auto { id = prossimo++, muso = d, via = via, fattore = 0.84f + 0.32f * (float)rng.NextDouble() };
                    c.pos = da + d * 3f + c.Destra * Itinerario.Corsia(via.Via);
                    if (auto.Any(x => (x.pos - c.pos).magnitude < 14f || Precedenze.TagliaLaStrada(c.pos, d, x.pos, x.muso * x.v))) { via.Lascia(); continue; }
                    auto.Add(c);
                }
                foreach (var c in auto)
                {
                    c.via.Avanza(c.pos, c.muso, Auto.Mezza);
                    var o = new Itinerario.Vista { ora = ora, velocita = c.v, mezza = Auto.Mezza, fattore = c.fattore,
                        rosso = float.PositiveInfinity, linea = float.PositiveInfinity, spazio = float.PositiveInfinity };
                    Vector3 naso = c.pos + c.muso * Auto.Mezza;
                    foreach (var l in linee)
                    {
                        Vector3 q = l.p - naso; float s = Vector3.Dot(q, l.verso);
                        if (s < -0.8f || s > 30f || s >= o.linea || Mathf.Abs(q.x * l.verso.z - q.z * l.verso.x) > l.mezza + 1f || Vector3.Dot(c.muso, l.verso) < 0.7f) continue;
                        o.linea = s; o.stop = l.stop;
                    }
                    float fin = 8f + c.v * 1.5f + c.v * c.v / 7f;
                    Auto chi = null;
                    for (float s = Auto.Mezza + 0.3f; s < fin + Auto.Mezza && chi == null; s += 1f)
                    {
                        Vector3 p = c.via.Punto(c.pos, s);
                        foreach (var x in auto) if (x != c && !Livelli(net, x, c) && (x.pos - p).sqrMagnitude < 16f && x.Da(p) < Auto.Larga * 0.85f) { chi = x; o.spazio = s - Auto.Mezza; o.davanti = Vector3.Dot(x.muso, c.muso) * x.v; break; }
                    }
                    float voluta = c.via.Velocita(o);
                    if (chi != null) voluta = Mathf.Min(voluta, Precedenze.InCoda(o.spazio, o.davanti, c.v, 1f));
                    float acc = Mathf.Clamp((voluta - c.v) * 2f, -7f, 2f);
                    if (acc < -5f) frenate++;
                    Vector3 a = c.via.Punto(c.pos, c.via.Sguardo(c.v)) - c.pos;
                    float ang = Vector3.SignedAngle(c.muso, a, Vector3.up) * Mathf.Deg2Rad;
                    float curva = Mathf.Clamp(2f * Mathf.Sin(Mathf.Clamp(ang, -1.5f, 1.5f)) / Mathf.Max(3f, a.magnitude), -0.21f, 0.21f);
                    c.v = Mathf.Max(0f, c.v + acc * dt);
                    float g = curva * c.v * dt, co = Mathf.Cos(g), si = Mathf.Sin(g);
                    c.muso = new Vector3(c.muso.x * co + c.muso.z * si, 0f, c.muso.z * co - c.muso.x * si).normalized;
                    c.pos += c.muso * c.v * dt;
                    if (Mathf.Abs(curva) * c.v * c.v > 4.5f) stretta += dt;
                    metri += c.v * dt; tempo += dt; if (c.via.Aspetta && c.v < 0.5f) attese += dt;
                    c.fermo = c.v < 0.3f ? c.fermo + dt : 0f;
                }
                for (int i = 0; i < auto.Count; i++)
                    for (int j = i + 1; j < auto.Count; j++)
                        if ((auto[i].pos - auto[j].pos).sqrMagnitude < 25f && !Livelli(net, auto[i], auto[j]) && auto[i].Tocca(auto[j]) && urti.TryAdd((auto[i].id, auto[j].id), auto[i].pos) && Dettagli)
                            lock (Console.Out) foreach (var x in new[] { auto[i], auto[j] })
                                Console.WriteLine($"{nome} {ora:0.0} urto ({x.pos.x - centro.x:0.0},{x.pos.z - centro.z:0.0}) muso {Mathf.Atan2(x.muso.x, x.muso.z) * Mathf.Rad2Deg:0} v {x.v:0.0} fuori asse {(x.via.Punto(x.pos, 0f) - x.pos).magnitude:0.0} via {x.via}");
                for (int i = auto.Count - 1; i >= 0; i--)
                {
                    var c = auto[i];
                    if (c.fermo > 45f) { bloccate.Add(c.pos); if (Dettagli) Console.WriteLine($"{nome} {ora:0.0} FERMA ({c.pos.x - centro.x:0.0},{c.pos.z - centro.z:0.0}) muso {Mathf.Atan2(c.muso.x, c.muso.z) * Mathf.Rad2Deg:0} aspetta {c.via.Aspetta} via {c.via}"); }
                    if (c.fermo > 45f || (c.pos - centro).magnitude > raggio + 60f) { c.via.Lascia(); auto.RemoveAt(i); }
                }
            }
            return new Esito { metri = metri, tempo = tempo, attese = attese, stretta = stretta, frenate = frenate * dt,
                urti = urti.Values.Select(p => p - centro).ToList(), ferme = bloccate.Select(p => p - centro).ToList() };
        }
    }
}
