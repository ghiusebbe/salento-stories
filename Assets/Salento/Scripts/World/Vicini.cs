using System.Collections.Generic;
using Salento.Core;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// A chi dare un corpo col suo peso (Core/Movenze.cs: piedi sui gradini, busto che pende, testa che si gira, colpi dalla parte giusta). Costa
    /// qualche raggio a testa per fotogramma, quindi solo ai più vicini a chi gioca: passanti e chi si batte. Gli altri hanno l'animazione e basta.
    /// Lo chiama PedestrianManager ogni qualche decimo.
    /// </summary>
    public static class Vicini
    {
        const float Entro = 20f, Fuori = 24f;       // chi ce l'ha già lo tiene un po' di più: se no sul bordo si accende e si spegne
        const float AlleSpalle = 2f;                // chi non si vede conta come se fosse lontano il doppio

        struct Uno { public Ped ped; public float quanto; }
        static readonly List<Uno> s_chi = new List<Uno>();
        static readonly List<Movenze> s_accesi = new List<Movenze>();
        static readonly System.Comparison<Uno> s_ordine = (a, b) => a.quanto.CompareTo(b.quanto);

        public static void Scegli(Vector3 qui)
        {
            var cam = Camera.main;
            Vector3 occhio = cam != null ? cam.transform.position : qui, guarda = cam != null ? cam.transform.forward : Vector3.zero;
            s_chi.Clear();
            for (int i = 0; i < Ped.All.Count; i++)
                if (Ped.All[i] != null && Ped.All[i].Passeggia) Prova(Ped.All[i], qui, occhio, guarda);
            for (int i = 0; i < PedAI.All.Count; i++)
                if (PedAI.All[i] != null && PedAI.All[i].MyPed != null && !PedAI.All[i].MyPed.Passeggia) Prova(PedAI.All[i].MyPed, qui, occhio, guarda);
            s_chi.Sort(s_ordine);

            for (int i = s_accesi.Count - 1; i >= 0; i--)
                if (s_accesi[i] == null) s_accesi.RemoveAt(i);
                else if (s_accesi[i].transform != Ped.Instance?.transform) s_accesi[i].Acceso = false;     // si spegne piano, in LateUpdate: chi resta scelto si riaccende qui sotto
            s_accesi.Clear();
            for (int i = 0; i < s_chi.Count && i < Cellulare.Corpi; i++)
            {
                var ped = s_chi[i].ped;
                var m = ped.Movenze != null ? ped.Movenze : ped.gameObject.AddComponent<Movenze>();
                m.Acceso = true;
                s_accesi.Add(m);
            }
        }

        static void Prova(Ped p, Vector3 qui, Vector3 occhio, Vector3 guarda)
        {
            if (p == Ped.Instance || p.IsDead || p.IsInCraft || p.Animatore == null || !p.Animatore.enabled) return;
            Vector3 d = p.transform.position - qui;
            float quanto = d.magnitude;
            if (quanto > (p.Movenze != null && p.Movenze.Acceso ? Fuori : Entro)) return;
            if (Vector3.Dot(p.transform.position - occhio, guarda) < 0f) quanto *= AlleSpalle;
            s_chi.Add(new Uno { ped = p, quanto = quanto });
        }
    }
}
