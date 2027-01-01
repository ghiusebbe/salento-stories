using System.Collections.Generic;
using Salento.Core;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Arrivare lontano in un colpo solo (taxi, treno, "Riprova"). Chi sposta il giocatore fa lo schermo nero e poi, nell'ordine:
    /// <see cref="PreparaArrivo"/>, aspetta <see cref="ArrivoPronto"/>, sposta il giocatore, <see cref="Arrivato"/>, aspetta
    /// <see cref="TuttoPronto"/>, <see cref="FineBuio"/> e solo allora riaccende. Il paese si costruisce comunque a pezzi, ma grossi: nessuno vede
    /// gli scatti e il gioco non resta bloccato. Finché il giocatore è ancora dall'altra parte il paese nuovo non si tocca: prima sembrava
    /// lontano, veniva tolto appena fatto e si rifaceva davanti agli occhi.
    /// </summary>
    public partial class SalentoWorld
    {
        const float FettaAlBuio = 150f;     // ms di costruzione per fotogramma con lo schermo nero
        const float FrettaAlBuio = 0.1f;    // s per fotogramma a chi fa un pezzo per volta (muretti, campi)

        Vector3? m_arrivo;                  // dove sta per comparire il giocatore
        bool m_alBuio;
        int m_smontaggi;                    // paesi lasciati che si stanno ancora togliendo
        float m_arrivoDa;
        readonly Dictionary<string, float> m_fasi = new Dictionary<string, float>();      // secondi per fase, in questo arrivo

        static int s_ultimoPezzo, s_fotogramma = -1;
        static float s_fotogrammaDa;

        /// <summary>Prima di riaccendere ci dev'essere quello che si vede: fin dove arriva la nebbia, non oltre dove si carica di solito.</summary>
        static float DistanzaArrivo => Mathf.Min(LoadDistance, 900f * Cellulare.Vista);

        /// <summary>Quanto ci ha messo l'ultimo arrivo e dove è andato il tempo; lo mostra il contatore di F3 per un po'.</summary>
        public static string RiepilogoArrivo { get; private set; } = "";
        public static float ArrivoFinitoA { get; private set; } = -1f;

        /// <summary>Che cosa si sta costruendo, per chi guarda lo schermo nero; null se non si sta aspettando un paese.</summary>
        public string FaseArrivo => m_arrivo.HasValue && m_jobTown != null ? (string.IsNullOrEmpty(OsmTownBuilder.Fase) ? "preparazione" : OsmTownBuilder.Fase) : null;

        /// <summary>Lo schermo è nero: da adesso si costruisce qui, e quello che c'è qui non si toglie.</summary>
        public void PreparaArrivo(Vector3 p)
        {
            m_arrivo = p;
            m_alBuio = true;
            m_arrivoDa = Time.realtimeSinceStartup;
            m_fasi.Clear();
            CaricaLuoghiAttorno(p, CaricaLuoghi);
        }

        /// <summary>Il giocatore è già al suo posto ma lo schermo è ancora nero: si può far comparire gente davanti a lui.</summary>
        public bool AlBuio => m_alBuio && !m_arrivo.HasValue;

        public bool ArrivoPronto => !m_arrivo.HasValue || !Manca(m_arrivo.Value);

        /// <summary>Il giocatore è al suo posto: il paese di prima si può togliere.</summary>
        public void Arrivato() => m_arrivo = null;

        /// <summary>Attorno al giocatore non c'è più niente da costruire né da togliere.</summary>
        public bool TuttoPronto => m_smontaggi == 0 && Time.frameCount - s_ultimoPezzo > 2 && (Ped.Instance == null || !Manca(Ped.Instance.transform.position));

        public void FineBuio()
        {
            if (!m_alBuio) return;
            m_arrivo = null;
            m_alBuio = false;
            ArrivoFinitoA = Time.realtimeSinceStartup;
            var fasi = new List<KeyValuePair<string, float>>(m_fasi);
            fasi.Sort((a, b) => b.Value.CompareTo(a.Value));
            var testo = new System.Text.StringBuilder($"arrivo {ArrivoFinitoA - m_arrivoDa:0.0} s");
            for (int i = 0; i < fasi.Count && i < 5; i++) testo.Append(i == 0 ? ": " : " · ").Append($"{fasi[i].Key} {fasi[i].Value:0.0}");
            RiepilogoArrivo = testo.ToString();
            Debug.Log("[Salento] " + RiepilogoArrivo);
        }

        bool Manca(Vector3 p)
        {
            foreach (var t in Data.towns)
                if (!m_loadedTowns.ContainsKey(t.id) && DistanceToTownEdge(t, p) < DistanzaArrivo) return true;
            return false;
        }

        /// <summary>Lo chiama chi costruisce un pezzo per fotogramma attorno alla camera, a ogni pezzo fatto. Vero: lo schermo è nero
        /// e c'è ancora tempo, se ne può fare subito un altro.</summary>
        public static bool FattoUnPezzo()
        {
            s_ultimoPezzo = Time.frameCount;
            if (Instance == null || !Instance.m_alBuio) return false;
            if (s_fotogramma != Time.frameCount) { s_fotogramma = Time.frameCount; s_fotogrammaDa = Time.realtimeSinceStartup; }
            return Time.realtimeSinceStartup - s_fotogrammaDa < FrettaAlBuio;
        }
    }
}
