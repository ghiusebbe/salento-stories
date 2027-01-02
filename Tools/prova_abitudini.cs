// Fa girare Core/Abitudini.Conti.cs e Core/Movenze.Conti.cs fuori da Unity: lo usa Tools/prova_abitudini.py, che ci parla una riga per volta.
// I: fiato, muro.   N: dt, velocità, cosa fa, ha ripreso i comandi -> fiato, sfinito.   M: spalle (d, s), testa, ginocchia (d, s), anche (d, s), braccio
// -> per ogni mano punto, palmo, dita, gomito, peso.   P: come in prova_movenze.cs, su terreno piano e coi piedi fermi.
using System;
using System.Globalization;
using System.Linq;
using Salento.Core;
using UnityEngine;

static class Prova
{
    static void Main()
    {
        CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
        var io = new AbitudiniConti();
        var corpo = new MovenzeConti { Quota = dove => 0f };
        var p = new Vector3[MovenzeConti.Quante];
        var q = new Quaternion[MovenzeConti.Quante];
        for (string riga; (riga = Console.ReadLine()) != null;)
        {
            var r = riga.Substring(2).Split(' ').Select(float.Parse).ToArray();
            Vector3 V(int i) => new Vector3(r[i], r[i + 1], r[i + 2]);
            string T(Vector3 v) => $"{v.x} {v.y} {v.z}";
            string M(in AbitudiniConti.Mano m) => $"{T(m.punto)} {T(m.palmo)} {T(m.dita)} {T(m.gomito)} {m.peso}";
            if (riga[0] == 'I') { io.Azzera(); corpo.Azzera(); io.Fiato = r[0]; io.Muro = r[1]; Console.WriteLine("ok"); }
            else if (riga[0] == 'N')
            {
                io.Avanza(r[0], r[1], (AbitudiniConti.Cosa)(int)r[2], r[3] > 0.5f);
                corpo.Posato = io.Atteggiamento();
                corpo.Avanza(r[0], 0f, Vector3.zero, -1f, true, 0f, 0f, 0f, 0f, 0f, 0f);
                Console.WriteLine($"{io.Fiato} {(io.Sfinito ? 1 : 0)}");
            }
            else if (riga[0] == 'M')
            {
                io.Mani(new AbitudiniConti.Corpo { spallaD = V(0), spallaS = V(3), testa = V(6), ginocchioD = V(9), ginocchioS = V(12), ancaD = V(15), ancaS = V(18), braccio = r[21] }, out var d, out var s);
                Console.WriteLine(M(d) + " " + M(s));
            }
            else
            {
                for (int i = 0; i < p.Length; i++) { int k = i * 7; p[i] = V(k); q[i] = new Quaternion(r[k + 3], r[k + 4], r[k + 5], r[k + 6]); }
                corpo.Posa(p, q, Vector3.zero, Vector3.forward, Vector3.up, Vector3.up, 1f, 1f);
                Console.WriteLine(string.Join(" ", p.Select((v, i) => $"{T(v)} {q[i].x} {q[i].y} {q[i].z} {q[i].w}")));
            }
        }
    }
}
