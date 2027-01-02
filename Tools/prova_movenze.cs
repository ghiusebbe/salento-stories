// Fa girare Core/Movenze.Conti.cs fuori da Unity: lo usa Tools/prova_movenze.py, che ci parla una riga per volta.
// V: dt, voluta(3), a terra, 0 Uccio / 1 passante / 2 passante che scappa -> velocità(3).   B: zoppica, botta (verso(3), forza, torsione), spinta in più(3).   A: dt, quota, spinta(3), frenata, cade, a terra, suolo destro e sinistro, e davanti alle punte, testa di lato e in su.
// K: dt, quota dietro e davanti, velocità in piano, falcata -> quanto accorcia il passo, quanto sposta in avanti piede destro e sinistro.   S: la prima z, poi le quote del suolo ogni centimetro.
// P: piede(3), avanti(3), norma destra(3) e sinistra(3), peso, quanto pende, poi 13 ossa (posizione e rotazione) -> le 13 ossa corrette.
using System;
using System.Globalization;
using System.Linq;
using System.Text;
using Salento.Core;
using UnityEngine;

static class Prova
{
    static void Main()
    {
        CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
        var conti = new MovenzeConti();
        Vector3 vel = Vector3.zero;
        var p = new Vector3[MovenzeConti.Quante];
        var q = new Quaternion[MovenzeConti.Quante];
        for (string riga; (riga = Console.ReadLine()) != null;)
        {
            var r = riga.Substring(2).Split(' ').Select(float.Parse).ToArray();
            Vector3 V(int i) => new Vector3(r[i], r[i + 1], r[i + 2]);
            if (riga[0] == 'V')
            {
                vel = r[5] > 0.5f ? MovenzeConti.SlancioPassante(vel, V(1), r[5] > 1.5f, r[0]) : MovenzeConti.Slancio(vel, V(1), r[4] > 0.5f, r[0]);
                Console.WriteLine(vel.x + " " + vel.y + " " + vel.z);
            }
            else if (riga[0] == 'S')
            {
                // il suolo delle scene cambia solo lungo z: una quota ogni centimetro
                float da = r[0];
                var quote = new float[r.Length - 1];
                Array.Copy(r, 1, quote, 0, quote.Length);
                conti.Quota = dove => quote[Math.Min(Math.Max((int)Math.Floor((dove.z - da) * 100f + 0.001f), 0), quote.Length - 1)];
                Console.WriteLine("ok");
            }
            else if (riga[0] == 'K')
            {
                conti.Scale(r[0], r[1], r[2], r[3], r[4]);
                Console.WriteLine(string.Join(" ", new[] { conti.Passo, conti.Accorcia(0, Vector3.zero, Vector3.zero, Vector3.forward).z, conti.Accorcia(1, Vector3.zero, Vector3.zero, Vector3.forward).z }.Select(x => x.ToString("R", CultureInfo.InvariantCulture))));
            }
            else if (riga[0] == 'B')
            {
                conti.Zoppica = r[0];
                if (r[4] > 0f) { conti.Botta(V(1), r[4], r[5]); vel += V(6); }
                Console.WriteLine("ok");
            }
            else if (riga[0] == 'A')
            {
                conti.Frenata = r[5];
                conti.Avanza(r[0], r[1], V(2), r[6], r[7] > 0.5f, r[8], r[9], r[10], r[11], r[12], r[13]);
                Console.WriteLine("ok");
            }
            else
            {
                for (int i = 0; i < p.Length; i++) { int k = 14 + i * 7; p[i] = V(k); q[i] = new Quaternion(r[k + 3], r[k + 4], r[k + 5], r[k + 6]); }
                conti.Posa(p, q, V(0), V(3), V(6), V(9), r[12], r[13]);
                var s = new StringBuilder();
                for (int i = 0; i < p.Length; i++) s.Append($"{p[i].x} {p[i].y} {p[i].z} {q[i].x} {q[i].y} {q[i].z} {q[i].w} ");
                Console.WriteLine(s.ToString().TrimEnd());
            }
        }
    }
}
