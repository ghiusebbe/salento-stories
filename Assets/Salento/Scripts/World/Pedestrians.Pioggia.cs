using Salento.Core;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Il passante sotto la pioggia. Metà ha l'ombrello e lo apre quando si accorge che piove; gli altri corrono sotto il riparo più vicino (un portico,
    /// un balcone; se no si stringono al muro di una casa) e aspettano che smetta, o vanno a casa di fretta. Ognuno coi suoi tempi.
    /// </summary>
    public partial class SalentoWalker
    {
        const float Trotta = 3.2f;          // m/s: di fretta sotto l'acqua, non in fuga
        const float Copre = 12f;            // un posto coperto vale quanto essere tanti metri più vicino

        bool m_piove, m_haOmbrello, m_deciso;
        float m_cambiaA, m_nato, m_riparoEntro, m_prossimaRicerca, m_guardaCielo;
        Vector3? m_riparo;
        Vector3 m_fuori;                    // da che parte dà il riparo: ci si mette con le spalle al muro
        Ombrello m_ombrello;

        void Start() => m_nato = Time.time;

        bool ColOmbrello => m_ombrello != null && m_ombrello.InMano;
        /// <summary>Piove e non ha niente in testa: non si ferma a guardare le vetrine.</summary>
        bool SiBagna => m_piove && m_cambiaA <= 0f && !ColOmbrello && !m_riparo.HasValue;

        /// <summary>Che cosa fa per la pioggia. Vero se per adesso fa solo questo (corre al riparo, o ci sta sotto).</summary>
        bool Piove(bool scappa)
        {
            float quanto = SalentoAtmosphere.Pioggia;
            bool piove = m_piove ? quanto > 0.08f : quanto > 0.2f;
            if (piove != m_piove)
            {
                m_piove = piove;
                m_cambiaA = Time.time + (Time.time - m_nato < 2f ? 0f : Random.Range(0.3f, 5f));
            }
            if (scappa)
            {
                if (ColOmbrello) { m_ombrello.Molla(); m_haOmbrello = false; }
                m_riparo = null;
                return false;
            }
            if (m_cambiaA > 0f && Time.time >= m_cambiaA)
            {
                m_cambiaA = 0f;
                if (m_piove) Comincia(); else Smette();
            }
            if (!m_riparo.HasValue)
            {
                if (SiBagna && Chiacchiera == null && Time.time >= m_prossimaRicerca) VaAlRiparo();
                if (!m_riparo.HasValue) return false;
            }

            Vector3 d = Flat(m_riparo.Value - transform.position);
            if (d.magnitude > 0.45f && m_riparoEntro > 0f)
            {
                if (Time.time > m_riparoEntro) { m_riparo = null; m_prossimaRicerca = Time.time + 8f; return false; }      // non ci si arriva: via per la sua strada
                m_ped.IsWalkOn = d.magnitude < 1.2f;
                m_ped.IsRunOn = !m_ped.IsWalkOn;
                if (m_ped.IsRunOn) m_ped.Frena(Trotta);
                m_ped.Movement = m_ped.PathDirection(m_riparo.Value);
                m_ped.Heading = Vector3.zero;
                return true;
            }
            if (m_riparoEntro > 0f)
            {
                m_riparoEntro = 0f;                               // arrivato
                m_guardaCielo = Time.time + Random.Range(1f, 4f);
                Stand();
                m_ped.VoltaVerso(m_fuori);
                if (Random.value < 0.6f) m_ped.Gesto("Braccia", 0f, 0.4f);
            }
            Stand();
            if (Time.time >= m_guardaCielo)
            {
                m_guardaCielo = Time.time + Random.Range(6f, 15f);
                m_ped.Guarda(transform.position + transform.forward * 4f + Vector3.up * 5f + transform.right * Random.Range(-2f, 2f), Random.Range(1.2f, 2.5f));
            }
            return true;
        }

        void Comincia()
        {
            if (!m_deciso) { m_deciso = true; m_haOmbrello = m_rng.NextDouble() < 0.5; }
            bool eraCosi = Time.time - m_nato < 2f;
            if (m_haOmbrello)
            {
                m_ombrello = Ombrello.Di(m_ped);
                m_ombrello.Usa(true, eraCosi);
                return;
            }
            if (!eraCosi) m_ped.Guarda(transform.position + transform.forward * 3f + Vector3.up * 5f, 0.9f);
            Chiacchiera?.Lascia(this);
            m_pauseUntil = 0f;
            VaAlRiparo();
        }

        void Smette()
        {
            if (m_ombrello != null) m_ombrello.Usa(false);
            if (!m_riparo.HasValue) return;
            m_riparo = null;
            m_ped.Guarda(transform.position + transform.forward * 4f + Vector3.up * 6f, 1.5f);      // ha smesso davvero?
            Riparte(Random.Range(1f, 3f));
        }

        void VaAlRiparo()
        {
            m_prossimaRicerca = Time.time + Random.Range(7f, 12f);
            if (!Riparo(out Vector3 posto, out m_fuori)) return;
            SmetteDiGuardare();
            m_riparo = posto;
            m_riparoEntro = Time.time + 12f;
            m_ped.IsTalking = false;
            m_dest = null;
        }

        /// <summary>Il muro di casa più vicino nelle dodici direzioni, meglio se con qualcosa sopra; non dove sta già qualcun altro.</summary>
        bool Riparo(out Vector3 posto, out Vector3 fuori)
        {
            posto = fuori = Vector3.zero;
            float meno = 15f;
            Vector3 qui = transform.position;
            for (int i = 0; i < 12; i++)
            {
                Vector3 dir = Quaternion.Euler(0f, i * 30f, 0f) * Vector3.forward;
                if (!Physics.Raycast(qui + Vector3.up * 1.1f, dir, out var muro, 16f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore)) continue;
                if (muro.distance < 0.3f || muro.rigidbody != null || muro.collider is CharacterController || Mathf.Abs(muro.normal.y) > 0.3f) continue;
                if (!Physics.Raycast(qui + Vector3.up * 2.9f, dir, muro.distance + 1f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore)) continue;      // un muretto non ripara
                Vector3 n = Flat(muro.normal).normalized, p = muro.point + n * 0.42f;
                if (!Physics.Raycast(p, Vector3.down, out var terra, 2.2f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore) || Mathf.Abs(terra.point.y - qui.y) > 1.2f) continue;
                float costa = muro.distance - (Physics.Raycast(terra.point + Vector3.up * 1.9f, Vector3.up, 9f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore) ? Copre : 0f);
                if (costa >= meno || Occupato(terra.point)) continue;
                meno = costa;
                posto = terra.point;
                fuori = n;
            }
            return meno < 15f;
        }

        bool Occupato(Vector3 p)
        {
            var gente = PedestrianManager.Passanti;
            for (int i = 0; i < gente.Count; i++)
                if (gente[i] != null && gente[i] != this && gente[i].m_riparo.HasValue && (gente[i].m_riparo.Value - p).sqrMagnitude < 0.8f) return true;
            return false;
        }
    }
}
