using Salento.World;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Il relitto che brucia: le fiamme durano pochi secondi e il fumo una quarantina, ma se arrivano i Vigili del Fuoco (World/Pompieri.cs)
    /// restano accese finché non le spengono. Con l'acqua il fumo nero diventa vapore bianco.
    /// </summary>
    public partial class Car : IFuoco
    {
        const float RelittoFiamme = 12f, RelittoFumo = 40f, RelittoAcqua = 9f, RelittoAttesa = 150f;
        float m_fuoco, m_nero;                // fiamme e fumo del relitto, da 1 a 0
        float m_scoppiatoAlle, m_bagnatoAlle = -10f;
        bool m_spentoConAcqua, m_atteso;
        float m_raffreddato;                  // secondi d'acqua sul cofano in fiamme

        Vector3 IFuoco.Punto => transform.TransformPoint(new Vector3(0f, m_bodySize.y * 0.45f, 0f));
        float IFuoco.Raggio => Mathf.Max(m_bodySize.x, m_bodySize.z) * 0.5f;
        bool IFuoco.Arde => m_fuoco > 0f;
        bool IFuoco.Atteso { set => m_atteso = value; }

        void IFuoco.Bagna(float secondi)
        {
            m_bagnatoAlle = Time.time;
            m_spentoConAcqua = true;
            m_nero = Mathf.Min(m_nero, 0.55f);
            if (m_fuoco > 0f && (m_fuoco -= secondi / RelittoAcqua) <= 0f) Spento();
        }

        /// <summary>Acqua sul motore che brucia, prima del botto: un secondo e mezzo basta a spegnerlo. Il mezzo resta malconcio.</summary>
        public void Raffredda(float secondi)
        {
            if (!IsBurning) return;
            m_explodeAt += secondi;             // sotto l'acqua non scoppia
            if ((m_raffreddato += secondi) < 1.5f) return;
            m_raffreddato = 0f;
            m_explodeAt = -1f;
            Health = MaxHealth * 0.15f;
        }

        void Spento()
        {
            m_fuoco = 0f;
            m_atteso = false;
            Fuochi.Togli(this);
        }

        void Incendiato()
        {
            m_fuoco = m_nero = 1f;
            m_scoppiatoAlle = Time.time;
            m_spentoConAcqua = false;
            Fuochi.Aggiungi(this);
        }

        void UpdateRelitto(Vector3 vel)
        {
            float dt = Time.deltaTime;
            Vector3 centro = transform.TransformPoint(new Vector3(0f, m_bodySize.y * 0.45f, 0f));
            if (m_fuoco > 0f)
            {
                if (!m_atteso || Time.time - m_scoppiatoAlle > RelittoAttesa) { m_fuoco -= dt / RelittoFiamme; m_nero -= dt / RelittoFumo; }
                else if (Time.time - m_bagnatoAlle > 1.5f) m_fuoco = Mathf.MoveTowards(m_fuoco, 0.85f, dt * 0.08f);     // aspettandoli riprende
                Effetti.Fiamme(centro, vel, m_fuoco, m_bodySize.x * 0.35f, ref m_accFuoco);
                if (m_fuoco <= 0f) Spento();
            }
            else m_nero -= dt / RelittoFumo;
            if (m_nero <= 0f) return;
            if (m_spentoConAcqua) Effetti.Vapore(centro + Vector3.up * 0.7f, m_nero, ref m_accFumo);
            else Effetti.FumoNero(centro + Vector3.up * 0.8f, vel, m_nero, ref m_accFumo);
        }
    }
}
