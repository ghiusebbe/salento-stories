// Fa girare Core/Tubo.cs fuori da Unity: lo usa Tools/prova_tubo.py. Una riga per fotogramma: dt, coda(3), verso(3), piedi(3), tira, scorre,
// mano(3), rientra, cammina. Esce: metri, angolo del rullo, quanti punti, i punti.
using System;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Text;
using Salento.Core;
using UnityEngine;

static class Prova
{
    static void Main(string[] a)
    {
        CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
        var righe = File.ReadAllLines(a[0]).Select(r => r.Split(' ').Select(float.Parse).ToArray()).ToArray();
        float prima = float.Parse(a[2]);
        var auto = new Tubo.Mezzo { X = new Vector3(1, 0, 0), Y = new Vector3(0, 1, 0), Z = new Vector3(0, 0, 1) };
        var tubo = new Tubo();
        Vector3 V(float[] r, int i) => new Vector3(r[i], r[i + 1], r[i + 2]);
        if (prima > 0f)
        {
            // comincia già fuori: lo tira fuori piano piano, e si lascia posare
            var r = righe[0];
            Vector3 da = new Vector3(-1.1f, 1.2f, -2.9f);
            for (int i = 0; i < 400; i++)
            {
                float u = Mathf.Clamp01(i / 90f), v = Mathf.Clamp01((i - 90) / 120f);
                Vector3 giro = new Vector3(-0.9f * Mathf.Sin(v * Mathf.PI), 0f, 0.35f * Mathf.Sin(v * Mathf.PI));
                tubo.Muovi(1f / 60f, auto, Vector3.Lerp(da, V(r, 1), u) + giro, V(r, 4), V(r, 7) + giro, i > 90);
            }
        }
        var esce = new StringBuilder();
        foreach (var r in righe)
        {
            if (r[10] > 0.5f) tubo.Afferra(V(r, 12), r[11] > 0.5f); else tubo.Lascia();
            if (r[15] > 0f) tubo.Riavvolge(Mathf.Lerp(tubo.Steso, Tubo.Riposo, r[15]));
            tubo.Muovi(r[0], auto, V(r, 1), V(r, 4), V(r, 7), r[16] > 0.5f);
            esce.Append(tubo.Steso).Append(' ').Append(tubo.Angolo).Append(' ').Append(tubo.Punti);
            for (int i = 0; i < tubo.Punti; i++) { var p = tubo.Punto(i); esce.Append(' ').Append(p.x).Append(' ').Append(p.y).Append(' ').Append(p.z); }
            esce.Append('\n');
        }
        File.WriteAllText(a[1], esce.ToString());
    }
}
