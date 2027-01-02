using UnityEngine;

namespace Salento.Core
{
    /// <summary>Cadere: chi è vicino cade per conto suo (Fantoccio), chi è lontano con l'animazione.</summary>
    public partial class Ped
    {
        Fantoccio m_fantoccio;

        /// <summary>È per terra, o ci sta andando, e il corpo va dove lo portano peso e urti.</summary>
        public bool InBalia => m_fantoccio != null && m_fantoccio.InCorso;

        bool Stramazza(bool morto)
        {
            if (m_anim == null || IsInCraft || IsSwimming) return false;
            if (m_fantoccio == null) m_fantoccio = gameObject.AddComponent<Fantoccio>();
            // chi tocca terra dopo un volo non ci passa attraverso: la caduta l'ha già fermata il suolo
            if (!m_fantoccio.Comincia(m_andando + Vector3.up * Mathf.Clamp(m_vy, -3f, 6f), morto)) return false;
            m_andando = Vector3.zero;
            m_vy = 0f;
            m_attesa = null;
            if (m_cc != null) m_cc.enabled = false;
            return true;
        }

        /// <summary>La spinta di un colpo a chi sta cadendo, all'altezza del petto e mai proprio al centro: così si gira anche.</summary>
        void SpingiCorpo(float quanto)
        {
            if (!InBalia || m_cade.sqrMagnitude < 0.01f) return;
            Vector3 lato = Vector3.Cross(Vector3.up, m_cade) * Random.Range(-0.13f, 0.13f);
            m_fantoccio.Conti.Colpo(m_fantoccio.Conti.Dove(FantoccioConti.Torace) + lato + Vector3.up * Random.Range(-0.1f, 0.12f), (m_cade + Vector3.up * 0.08f) * quanto);
        }

        /// <summary>L'ha preso un mezzo che andava a quella velocità.</summary>
        public void Travolto(Vector3 velocita) { if (InBalia) m_fantoccio.Conti.Investito(velocita, transform.position.y); }

        /// <summary>Uno scoppio lì vicino lo butta via. velocita: m/s, a un metro.</summary>
        public void Scaraventato(Vector3 da, float velocita) { if (InBalia) m_fantoccio.Conti.Scoppio(da, velocita); }

        /// <summary>Ancora giù: da terra non si spara, non si colpisce e non ci si muove (lo dice Fantoccio a ogni fotogramma).</summary>
        internal void RestaGiu()
        {
            m_aTerraFino = Time.time + 0.3f;
            m_stunUntil = Mathf.Max(m_stunUntil, Time.time + 0.3f);
            m_nonRicadeFino = m_aTerraFino + TempoInPiedi;
            m_nextShot = Mathf.Max(m_nextShot, m_aTerraFino);
        }

        /// <summary>Si sta rialzando, e ci mette tanti secondi: il corpo torna un ostacolo e poi i comandi tornano a chi lo muove.</summary>
        internal void DiNuovoSu(float fra)
        {
            if (m_cc != null) m_cc.enabled = !IsDead && !IsInCraft;
            m_vy = -1f;
            if (IsDead) { SetAnimInt(P_Morte, ComeCade()); SetAnimBool(P_Dead, true); return; }
            m_aTerraFino = Time.time + fra * 0.9f;
            m_stunUntil = Time.time + fra;
            m_nonRicadeFino = m_aTerraFino + TempoInPiedi;
            m_nextShot = Mathf.Max(m_nextShot, m_aTerraFino);
        }
    }
}
