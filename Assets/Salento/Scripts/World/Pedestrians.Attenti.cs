using Salento.Core;
using UnityEngine;

namespace Salento.World
{
    /// <summary>Il passante che si accorge di chi ha attorno: guarda Uccio, gli cede il passo, barcolla e protesta se gli corre addosso.</summary>
    public partial class SalentoWalker
    {
        const float Contatto = 0.95f;       // due corpi che si toccano (raggio 0,3 più il margine del CharacterController)
        const float DiCorsa = 3f;           // da questa velocità in su è una spallata; più piano ci si scansa e basta
        const float Largo = 0.8f;           // quanto posto lascia a chi incrocia
        static float s_ultimaFrase = -100f;

        float m_scarto, m_scartoVuole, m_prossimoScarto, m_prossimaOcchiata, m_toccatoFino, m_protestaA;

        void OnEnable() => Passeggia(true);
        void OnDisable() => Passeggia(false);
        void Passeggia(bool si) { var p = m_ped != null ? m_ped : GetComponent<Ped>(); if (p != null) p.Passeggia = si; }

        /// <summary>Si accorge di chi gioca. Non decide dove va, tranne quando viene urtato: allora si ferma e si lamenta.</summary>
        void Bada(bool scappa)
        {
            var lui = Ped.Instance;
            if (lui == null || lui == m_ped || lui.IsDead || lui.IsInCraft) return;
            Vector3 d = lui.transform.position - transform.position;
            if (Mathf.Abs(d.y) > 1.5f) return;
            d.y = 0f;
            float q = d.sqrMagnitude;
            if (q < Contatto * Contatto && Time.time >= m_toccatoFino && !m_ped.ATerra) Tocca(lui, d, scappa);

            if (m_protestaA > 0f && Time.time >= m_protestaA)
            {
                m_protestaA = 0f;
                if (!scappa && !lui.IsDead)
                {
                    m_ped.Gesto(Gesti.Per("Protesta", m_ped.Donna), 0f, 0.3f);
                    if (Time.time - s_ultimaFrase > 5f) { s_ultimaFrase = Time.time; SalentoChatter.DiceSpallata(m_ped); }
                }
            }

            // un'occhiata a chi gli viene incontro, ogni tanto; se ha un'arma in mano non gli toglie gli occhi di dosso
            bool armato = lui.Armato;
            float vede = armato ? 11f : 5.5f;
            if (scappa || Time.time < m_prossimaOcchiata || q > vede * vede || Vector3.Dot(d.normalized, transform.forward) < 0.15f) return;
            float quanto = armato ? 1.5f : Random.Range(0.9f, 2f);
            m_ped.Guarda(lui.transform, quanto);
            m_prossimaOcchiata = Time.time + (armato ? 1f : quanto + Random.Range(7f, 18f));
        }

        void Tocca(Ped lui, Vector3 d, bool scappa)
        {
            Vector3 via = d.sqrMagnitude > 0.0001f ? -d.normalized : transform.forward;
            float va = Vector3.Dot(lui.Andando, via);              // quanto veloce gli viene addosso
            if (va < 0.5f) return;
            Vector3 lato = Vector3.Cross(Vector3.up, lui.Andando.normalized);
            if (Vector3.Dot(lato, via) < 0f) lato = -lato;         // dalla parte in cui è già: così chi corre passa
            if (va < DiCorsa)
            {
                // al passo: si sposta di un passo e lascia passare
                m_toccatoFino = Time.time + 0.8f;
                m_ped.Barcolla(lato + via * 0.4f, 1.5f);
                m_ped.Guarda(lui.transform, 1.5f);
                return;
            }
            m_toccatoFino = Time.time + 1.2f;
            float forza = Mathf.InverseLerp(DiCorsa, 7f, va);
            float spalla = Vector3.Dot(transform.right, lato) > 0f ? -1f : 1f;      // la spalla colpita va indietro
            m_ped.Barcolla(lato * 0.7f + via, Mathf.Lerp(1.5f, 2.6f, forza));
            if (m_ped.Movenze != null) m_ped.Movenze.Botta(lato * 0.7f + via, Mathf.Lerp(12f, 22f, forza), spalla * 24f);
            if (lui.Movenze != null) lui.Movenze.Botta(-via, Mathf.Lerp(5f, 9f, forza), spalla * 12f);
            SalentoAudio.PlayTocco(transform.position + Vector3.up * 1.2f);
            if (scappa) return;
            Chiacchiera?.Lascia(this);
            m_dest = null;
            m_pauseUntil = Time.time + Random.Range(3f, 4.5f);
            m_protestaA = Time.time + 0.7f;
            m_ped.IsTalking = false;
            m_ped.Guarda(lui.transform, 3.5f);
            m_ped.VoltaVerso(d);
            m_prossimaOcchiata = Time.time + 8f;
        }

        /// <summary>Piega un po' la strada se sta per andare addosso a qualcuno: ognuno cede la sua metà, tenendo la destra se sono proprio di fronte.</summary>
        Vector3 Scansa(Vector3 dir)
        {
            if (dir.sqrMagnitude < 0.01f) { m_scarto = 0f; return dir; }
            Vector3 avanti = dir.normalized, destra = Vector3.Cross(Vector3.up, avanti);
            if (Time.time >= m_prossimoScarto)
            {
                m_prossimoScarto = Time.time + 0.15f;
                float vince = 2.4f;                                 // secondi: conta il primo in cui si imbatte
                m_scartoVuole = 0f;
                if (Ped.Instance != null) Incrocia(Ped.Instance, avanti, destra, ref vince);
                var gente = PedestrianManager.Passanti;
                for (int i = 0; i < gente.Count; i++) if (gente[i] != null && gente[i] != this && gente[i].m_ped != null) Incrocia(gente[i].m_ped, avanti, destra, ref vince);
            }
            m_scarto = Mathf.MoveTowards(m_scarto, m_scartoVuole, 2.5f * Time.deltaTime);
            return Mathf.Abs(m_scarto) < 0.01f ? dir : (avanti + destra * m_scarto).normalized * dir.magnitude;
        }

        void Incrocia(Ped altro, Vector3 avanti, Vector3 destra, ref float vince)
        {
            if (altro.IsDead || altro.IsInCraft) return;
            Vector3 d = altro.transform.position - transform.position;
            if (d.x * d.x + d.z * d.z > 36f || Mathf.Abs(d.y) > 1.5f) return;
            d.y = 0f;
            if (Vector3.Dot(avanti, d) < 0.1f) return;
            Vector3 v = avanti * m_ped.walkSpeed - altro.Andando;
            v.y = 0f;
            float stringe = Vector3.Dot(v, d);
            if (stringe <= 0.05f) return;
            float fra = stringe / v.sqrMagnitude;
            if (fra > vince) return;
            Vector3 passa = d - v * fra;                            // dove sta l'altro, rispetto a lui, quando sono più vicini
            float largo = altro == Ped.Instance && altro.Armato ? Largo * 2f : Largo;
            if (passa.sqrMagnitude > largo * largo) return;
            vince = fra;
            float dove = Vector3.Dot(destra, passa);
            m_scartoVuole = (dove > 0.12f ? -1f : 1f) * Mathf.Lerp(0.75f, 0.3f, fra / 2.4f);
        }
    }
}
