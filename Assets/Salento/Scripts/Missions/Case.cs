using System;
using System.Collections.Generic;
using Salento.Core;
using Salento.World;
using UnityEngine;

namespace Salento.Missions
{
    /// <summary>
    /// Le case che si possono comprare: quali, quanto costano, fino a che ora ci si dorme. Solo dati e conti, da
    /// Resources/Salento/case.json; che cosa si fa dentro è in Casa.cs, l'auto in garage in GarageMemoria.cs.
    /// </summary>
    public static class Case
    {
        [Serializable]
        public class Scheda
        {
            public string id, poi, nome, paese;
            public int prezzo;
            /// <summary>Davanti alla porta, e il cartello VENDESI: metri dal luogo, nelle sue coordinate.</summary>
            public float[] porta, cartello;
            /// <summary>Il primo posto auto nel salvataggio (0-2 sono quelli del garage della stazione).</summary>
            public int posto;

            public Vector3 Porta => new Vector3(porta[0], porta[1], porta[2]);
            public Vector3 Cartello => new Vector3(cartello[0], cartello[1], cartello[2]);
        }

        /// <summary>A quest'ora si dorme fino alla sveglia.</summary>
        [Serializable]
        public class Sonno
        {
            public float da, a, sveglia;
            public string invito;

            public bool Adesso(float ora) => da < a ? ora >= da && ora < a : ora >= da || ora < a;
        }

        [Serializable]
        class Dati
        {
            public List<Scheda> @case = new List<Scheda>();
            public List<Sonno> sonno = new List<Sonno>();
        }

        static Dati s_dati;
        static Dati D
        {
            get
            {
                if (s_dati != null) return s_dati;
                var ta = Resources.Load<TextAsset>("Salento/case");
                return s_dati = ta != null ? JsonUtility.FromJson<Dati>(ta.text) : new Dati();
            }
        }

        public static List<Scheda> Tutte => D.@case;

        /// <summary>La casa di quel luogo; nella Gym la prima della lista, col suo totem. Null se lì non c'è una casa da comprare.</summary>
        public static Scheda Di(string poi) => Gym.Attiva && Tutte.Count > 0 ? Tutte[0] : Tutte.Find(c => c.poi == poi);

        public static bool Mia(SalentoSave save, Scheda c) => save != null && c != null && save.caseMie.Contains(c.id);

        public static Sonno Ora(float ora) => D.sonno.Find(s => s.Adesso(ora)) ?? new Sonno { sveglia = Mathf.Repeat(ora + 8f, 24f), invito = "Dormi" };

        /// <summary>Quante ore passano da adesso alla sveglia.</summary>
        public static float Quanto(float ora, Sonno s) => Mathf.Repeat(s.sveglia - ora, 24f);

        /// <summary>Riaprendo il gioco si riparte dalla porta della casa dove si è dormito l'ultima volta, all'ora della sveglia.</summary>
        public static bool Risveglio(SalentoSave save, out Vector3 dove, out Quaternion verso)
        {
            dove = Vector3.zero;
            verso = Quaternion.identity;
            if (Gym.Attiva || save == null || string.IsNullOrEmpty(save.dormeA)) return false;
            var c = Tutte.Find(x => x.id == save.dormeA);
            if (!Mia(save, c) || !SalentoWorld.Instance.TryGetPoi(c.poi, out var p, out var r)) return false;
            dove = Rilievo.A(p + r * (c.Porta + Vector3.back * 0.4f));
            verso = Quaternion.LookRotation(r * Vector3.back);
            if (save.savedHour >= 0f) SalentoGame.SetHour((int)save.savedHour, (int)(save.savedHour % 1f * 60f));
            return true;
        }
    }
}
