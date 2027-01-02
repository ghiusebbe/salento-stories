// Fa girare Core/Fantoccio.Conti.cs fuori da Unity: lo usa Tools/prova_fantoccio.py, che ci parla una riga per volta.
// M: le scatole del mondo (centro(3), mezze misure(3), velocità(3) ciascuna; il suolo è y = 0).   C: morto, velocità(3), poi 14 ossa (posizione e rotazione) e 7 misure (posizione).
// U: punto(3), spinta(3).   I: velocità(3), suolo.   E: scoppio da(3), velocità.   N: dt -> anche(3), 14 rotazioni, fermo, quanto corre.
using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;
using Salento.Core;
using UnityEngine;

static class Prova
{
    static void Main()
    {
        CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
        var conti = new FantoccioConti();
        var scatole = new List<(Vector3 c, Vector3 m, Vector3 v)>();
        float tempo = 0f;
        conti.Tocca = (p, r, n, q, v) =>
        {
            int k = 0;
            if (p.y < r) { n[k] = Vector3.up; q[k] = 0f; v[k++] = Vector3.zero; }
            foreach (var s in scatole)
            {
                if (k >= n.Length) break;
                Vector3 c = s.c + s.v * tempo, d = p - c, vicino = new Vector3(Math.Clamp(d.x, -s.m.x, s.m.x), Math.Clamp(d.y, -s.m.y, s.m.y), Math.Clamp(d.z, -s.m.z, s.m.z)), fuori = d - vicino;
                float l = fuori.magnitude;
                if (l > r) continue;
                if (l > 1e-5f) fuori /= l;
                else
                {
                    // il centro è dentro: esce dalla faccia più vicina, come fa Physics.ComputePenetration
                    float x = s.m.x - Math.Abs(d.x), y = s.m.y - Math.Abs(d.y), z = s.m.z - Math.Abs(d.z);
                    if (y <= x && y <= z) { fuori = new Vector3(0f, Math.Sign(d.y), 0f); vicino.y = fuori.y * s.m.y; }
                    else if (x <= z) { fuori = new Vector3(Math.Sign(d.x), 0f, 0f); vicino.x = fuori.x * s.m.x; }
                    else { fuori = new Vector3(0f, 0f, Math.Sign(d.z)); vicino.z = fuori.z * s.m.z; }
                }
                n[k] = fuori; q[k] = Vector3.Dot(fuori, c + vicino); v[k++] = s.v;
            }
            return k;
        };
        var rot = new Quaternion[FantoccioConti.Quanti];
        for (string riga; (riga = Console.ReadLine()) != null;)
        {
            var r = riga.Length > 2 ? riga.Substring(2).Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(float.Parse).ToArray() : new float[0];
            Vector3 V(int i) => new Vector3(r[i], r[i + 1], r[i + 2]);
            if (riga[0] == 'M') { scatole.Clear(); tempo = 0f; for (int i = 0; i + 8 < r.Length; i += 9) scatole.Add((V(i), V(i + 3), V(i + 6))); }
            else if (riga[0] == 'C')
            {
                var p = new Vector3[FantoccioConti.Quanti];
                var m = new Vector3[FantoccioConti.Misure.Length];
                for (int i = 0; i < p.Length; i++) { int k = 4 + i * 7; p[i] = V(k); rot[i] = new Quaternion(r[k + 3], r[k + 4], r[k + 5], r[k + 6]); }
                for (int i = 0; i < m.Length; i++) m[i] = V(4 + p.Length * 7 + i * 3);
                conti.Comincia(p, rot, m, V(1), r[0] > 0.5f);
            }
            else if (riga[0] == 'U') conti.Colpo(V(0), V(3));
            else if (riga[0] == 'I') conti.Investito(V(0), r[3]);
            else if (riga[0] == 'E') conti.Scoppio(V(0), r[3]);
            else
            {
                conti.Avanza(r[0]);
                tempo += r[0];
                Vector3 a = conti.Posa(rot);
                Console.WriteLine(string.Join(" ", new[] { a.x, a.y, a.z }.Concat(rot.SelectMany(q => new[] { q.x, q.y, q.z, q.w })).Concat(new[] { conti.Fermo ? 1f : 0f, conti.Corre, conti.Supino(out var testa) ? 1f : 0f, testa.x, testa.z }).Select(x => x.ToString("R", CultureInfo.InvariantCulture))));
                continue;
            }
            Console.WriteLine("ok");
        }
    }
}
