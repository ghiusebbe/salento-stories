// Fa girare GiroVolante senza Unity: lo compila Tools/prova_volante.py. Ogni riga che entra: "voluto dt"; "nuovo" = sale un altro.
using System.Globalization;
using System.IO;
using Salento.Core;

static class ProvaVolante
{
    static void Main(string[] a)
    {
        var c = CultureInfo.InvariantCulture;
        var g = new GiroVolante();
        using var w = new StreamWriter(a[1]);
        foreach (var r in File.ReadAllLines(a[0]))
        {
            if (r == "nuovo") { g = new GiroVolante(); continue; }
            var p = r.Split(' ');
            g.Avanza(float.Parse(p[0], c), float.Parse(p[1], c), true);
            w.WriteLine(string.Format(c, "{0:F3} {1:F3} {2:F3} {3:F3} {4:F3}", g.Gradi, g.Mano(0), g.Mano(1), g.Alzata(0), g.Alzata(1)));
        }
    }
}
