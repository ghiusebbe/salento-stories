// Banco di prova: lo compila e lo lancia prova_affluenza.py, con Affluenza.cs e Precedenze.cs veri.
using System; using System.Collections.Generic; using System.Globalization; using System.IO; using System.Linq; using System.Text.Json; using UnityEngine;
namespace Salento.World
{
    static class Prova
    {
        static void Main(string[] a)
        {
            Affluenza.N = JsonSerializer.Deserialize<Affluenza.Numeri>(File.ReadAllText(a[0]), new JsonSerializerOptions { IncludeFields = true });
            float F(string s) => float.Parse(s, CultureInfo.InvariantCulture);
            var vie = new List<(Vector2 p, Affluenza.Posto posto)>(); var auto = new List<(Vector2 p, Affluenza.Posto posto, int pr, bool ztl)>(); var luoghi = new List<(string, Vector2)>();
            foreach (var r in File.ReadAllLines(a[1]))
            {
                var t = r.Split('|'); var p = new Vector2(F(t[1]), F(t[2]));
                if (t[0] == "N") Affluenza.Segna(p, Affluenza.DiChe(t[3]));
                if (t[0] == "V") vie.Add((p, Affluenza.Attorno(p, t[3], t[4] == "1", t[5] == "1", F(t[6]))));
                if (t[0] == "A") auto.Add((p, Affluenza.Attorno(p, "", false, false, 0f), int.Parse(t[3]), t[4] == "1"));
                if (t[0] == "L") luoghi.Add((t[3], p));
            }
            using var o = new StreamWriter(a[2]);
            int massimo = int.Parse(a[3]);
            for (int h = 0; h < 24; h++)
            {
                var ora = Affluenza.Ora(h);
                foreach (var (p, posto) in vie) o.WriteLine(FormattableString.Invariant($"V|{h}|{p.x}|{p.y}|{Affluenza.Morbida(Affluenza.Gente(posto, ora))}"));
                foreach (var (p, posto, pr, ztl) in auto) o.WriteLine(FormattableString.Invariant($"A|{h}|{p.x}|{p.y}|{Affluenza.Auto(posto, ora, pr, ztl) * Precedenze.Traffico(h)}"));
                foreach (var (nome, c) in luoghi)
                {
                    float s = 0f, g = 0f, sa = 0f, q = 0f;
                    foreach (var v in vie) if ((v.p - c).magnitude < 85f) { float x = Affluenza.Gente(v.posto, ora), m = Affluenza.Morbida(x); s += m; g += m * x; }
                    foreach (var v in auto) if ((v.p - c).magnitude < 200f) { float x = Affluenza.Auto(v.posto, ora, v.pr, v.ztl); sa += x; q += x * x; }
                    int n = s > 0f ? Affluenza.Quanti(massimo, g / s) : 0;
                    int m2 = Mathf.Clamp(Mathf.RoundToInt(16 * Precedenze.Traffico(h) * (sa > 0f ? Mathf.Pow(Mathf.Clamp01(q / sa / 0.85f), 0.7f) : 0f)), 1, 16);
                    o.WriteLine($"L|{h}|{nome}|{n}|{m2}");
                }
            }
        }
    }
}
