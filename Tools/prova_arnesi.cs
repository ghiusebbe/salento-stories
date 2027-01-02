// Il banco di Tools/prova_arnesi.py: i conti veri di Core/Arnese.Conti.cs e di Core/SuonoChitarra.cs, un comando per riga.
using System;
using System.Globalization;
using System.IO;
using System.Linq;
using Salento.Core;
using UnityEngine;

static class Prova
{
    static void Main()
    {
        CultureInfo.DefaultThreadCurrentCulture = CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
        var c = new ArneseConti();
        string riga;
        while ((riga = Console.ReadLine()) != null)
        {
            var p = riga.Split(new[] { ' ' }, StringSplitOptions.RemoveEmptyEntries);
            if (p[0] == "suono")
            {
                var s = SuonoChitarra.Campioni(22050);
                using (var f = new BinaryWriter(File.Create(p[1]))) foreach (float x in s) f.Write(x);
                Console.WriteLine(s.Length);
                continue;
            }
            var n = p.Skip(1).Select(float.Parse).ToArray();
            Vector3 V(int i) => new Vector3(n[i], n[i + 1], n[i + 2]);
            if (p[0] == "nuovo") { c = new ArneseConti { Che = (ArneseConti.Cosa)(int)n[0], Seduto = n[1] > 0.5f }; Console.WriteLine("ok"); continue; }
            if (p[0] == "avanza")
            {
                c.Lavora = n[4] > 0.5f; c.Battito = n[5];
                c.Avanza(n[0], V(1));
                Console.WriteLine($"{c.Piega} {c.Torce} {c.Pende} {c.Capo} {(c.Carica ? 1 : 0)}");
                continue;
            }
            c.Posa(new ArneseConti.Corpo { spallaD = V(1), spallaS = V(4), testa = V(7), anche = V(10), manoD = V(13), braccio = n[16] }, n[0]);
            string T(Vector3 v) => $"{v.x} {v.y} {v.z}";
            string M(ArneseConti.Mano m) => $"{T(m.capo)} {T(m.punta)} {T(m.palmo)} {T(m.gomito)} {m.raggio} {m.chiude} {m.peso}";
            Console.WriteLine($"{T(c.Dove)} {T(c.Su)} {T(c.Davanti)} {M(c.Destra)} {M(c.Sinistra)}");
        }
    }
}
