// Fa girare Core/InViaggio.Conti.cs fuori da Unity: lo usa Tools/prova_in_viaggio.py, che ci parla una riga per volta.
// I: seme, mezzeria, guida.   N: dt, velocità, curva, spinta, freccia, gomito -> busto (gira, avanti, lato), testa (gira, avanti, lato), gomito, occhiata.
// G: spalla, soglia, omero, dietro, davanti -> si può, gomito.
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
        InViaggioConti io = null;
        for (string riga; (riga = Console.ReadLine()) != null;)
        {
            var r = riga.Substring(2).Split(' ').Select(float.Parse).ToArray();
            if (riga[0] == 'I') { io = new InViaggioConti((int)r[0]) { Mezzeria = r[1], Guida = r[2] > 0.5f }; Console.WriteLine("ok"); }
            else if (riga[0] == 'N')
            {
                io.Avanza(r[0], new InViaggioConti.Mezzo { va = r[1], gira = r[2], spinge = r[3], freccia = (int)r[4] }, r[5] > 0.5f);
                Console.WriteLine($"{io.BustoGira} {io.BustoAvanti} {io.BustoLato} {io.TestaGira} {io.TestaAvanti} {io.TestaLato} {io.Gomito} {(io.Occhiata ? 1 : 0)}");
            }
            else
            {
                bool si = InViaggioConti.DoveIlGomito(new Vector3(r[0], r[1], r[2]), new Vector3(r[3], r[4], r[5]), r[6], r[7], r[8], out var g);
                Console.WriteLine($"{(si ? 1 : 0)} {g.x} {g.y} {g.z}");
            }
        }
    }
}
