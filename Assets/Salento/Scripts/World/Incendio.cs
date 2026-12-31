using System.Collections.Generic;
using Salento.Core;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Alberi che bruciano: fiamme al piede e sui rami, e una colonna di fumo che si vede da lontano (Core/Effetti). Lo accende un
    /// passo "incendio" di una missione. Spento, le fiamme calano in pochi secondi e il fumo in un minuto; poi si toglie da solo.
    /// Se lo finiscono i Vigili del Fuoco (<see cref="Finisci"/>) le fiamme si abbassano e aspettano l'acqua, un albero per volta.
    /// </summary>
    public class Incendio : MonoBehaviour
    {
        const float DurataFiamme = 9f, DurataFumo = 60f, Acqua = 6f;
        const float AttesaChiamata = 20f, AttesaMax = 200f;      // braci: quanto aspettano se non parte nessuno, e in tutto

        class Focolaio : IFuoco
        {
            public Vector3 p;
            public float forza, fase, piede, rami, fumo, vapore;  // gli ultimi quattro: contatori di Effetti
            public float vivo = 1f;                               // quanto ne resta: lo abbassa l'acqua
            public bool bagnato;
            public Incendio di;

            Vector3 IFuoco.Punto => p + Vector3.up * 0.8f;
            float IFuoco.Raggio => 1.2f;
            bool IFuoco.Arde => vivo > 0f && di != null && di.m_spentoDa < 0f;
            bool IFuoco.Atteso { set { if (di != null) di.m_attesi = value; } }
            void IFuoco.Bagna(float secondi) { bagnato = true; vivo = Mathf.Max(0f, vivo - secondi / Acqua); }
        }

        readonly List<Focolaio> m_focolai = new List<Focolaio>();
        Vector3 m_cima;              // sopra il mezzo del campo: lì il fumo si raccoglie
        float m_spentoDa = -1f;      // negativo: brucia ancora
        float m_braciDa = -1f;       // da quanto aspetta i pompieri
        bool m_attesi;

        /// <param name="fuochi">punto a terra (x, y, z) e forza da 0 a 1 (w)</param>
        public static Incendio Accendi(List<Vector4> fuochi)
        {
            var inc = new GameObject("Incendio").AddComponent<Incendio>();
            foreach (var f in fuochi)
            {
                inc.m_focolai.Add(new Focolaio { p = f, forza = Mathf.Clamp01(f.w), fase = f.x * 1.7f + f.z, di = inc });
                inc.m_cima += (Vector3)f / fuochi.Count;
            }
            return inc;
        }

        /// <summary>Se l'oggetto è un incendio lo spegne (piano) e dice vero; altrimenti non fa niente.</summary>
        public static bool Spegni(GameObject go)
        {
            var inc = go.GetComponent<Incendio>();
            if (inc == null) return false;
            if (inc.m_spentoDa < 0f) inc.m_spentoDa = 0f;
            return true;
        }

        /// <summary>Come <see cref="Spegni"/>, ma il lavoro lo finiscono i Vigili del Fuoco: le fiamme si abbassano e restano finché non arrivano.
        /// Se nessuno può venire si spengono da sole.</summary>
        public static bool Finisci(GameObject go)
        {
            var inc = go.GetComponent<Incendio>();
            if (inc == null) return false;
            if (inc.m_spentoDa >= 0f || inc.m_braciDa >= 0f) return true;
            inc.m_braciDa = 0f;
            foreach (var f in inc.m_focolai) Fuochi.Aggiungi(f);
            return true;
        }

        void OnDestroy() => Togli();

        void Togli() { foreach (var f in m_focolai) Fuochi.Togli(f); }

        /// <summary>Le braci che aspettano l'acqua: quando sono tutte spente, o l'attesa è finita, l'incendio finisce come sempre.</summary>
        void Braci()
        {
            if (!PlayerController.CutsceneActive) m_braciDa += Time.deltaTime;
            bool vive = false;
            foreach (var f in m_focolai)
            {
                if (!f.bagnato) f.vivo = Mathf.MoveTowards(f.vivo, 0.35f, Time.deltaTime * 0.1f);
                if (f.vivo <= 0f) Fuochi.Togli(f);
                else vive = true;
            }
            if (vive && m_braciDa < (m_attesi ? AttesaMax : AttesaChiamata)) return;
            m_spentoDa = 0f;
            Togli();
        }

        void Update()
        {
            if (m_braciDa >= 0f && m_spentoDa < 0f) Braci();
            float fiamme = 1f, fumo = 1f;
            if (m_spentoDa >= 0f)
            {
                m_spentoDa += Time.deltaTime;
                if (m_spentoDa > DurataFumo) { Destroy(gameObject); return; }
                fiamme = 1f - m_spentoDa / DurataFiamme;
                fumo = 1f - m_spentoDa / DurataFumo;
            }
            foreach (var f in m_focolai)
            {
                float vivo = f.forza * f.vivo * (0.8f + 0.2f * Mathf.Sin(Time.time * 1.3f + f.fase));   // a folate
                if (fiamme * f.vivo > 0.03f)
                {
                    Effetti.Fiamme(f.p + Vector3.up * 0.2f, Vector3.zero, vivo * fiamme, 1.1f, ref f.piede);
                    Effetti.Fiamme(f.p + Vector3.up * 1.5f, Vector3.zero, vivo * fiamme * 0.8f, 0.55f, ref f.rami);
                }
                if (f.bagnato) Effetti.Vapore(f.p + Vector3.up * 0.8f, fumo * 0.8f, ref f.vapore);
                Effetti.Colonna(f.p + Vector3.up * 1.8f, m_cima, f.forza * fumo * (f.bagnato ? 0.4f : 1f), ref f.fumo);
            }
        }
    }
}
