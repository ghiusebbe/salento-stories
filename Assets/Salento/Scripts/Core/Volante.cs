using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Il volante dei mezzi coi vetri trasparenti: il pezzo "Volante" del modello gira attorno al piantone ("piantone" in veicoli.json) seguendo le ruote, e
    /// dice a ManiManubrio dove stringere (GiroVolante). Sull'Ape è un manubrio: gira quanto la ruota, e le mani restano sulle manopole.
    /// </summary>
    public sealed class Volante : MonoBehaviour
    {
        const float Rapporto = 3.5f;             // gradi di volante per ogni grado delle ruote: un terzo di giro a fondo, come si vede bene da fuori
        const float ManubrioMax = 28f;
        const float Dita = 13f;                  // mezza mano, in gradi di corona
        const float Alza = 0.045f, InFuori = 0.02f;   // metri: di quanto si stacca la mano che riprende

        readonly GiroVolante m_giro = new GiroVolante();
        Car m_car;
        Ped m_chi;
        Transform m_pezzo;
        Quaternion m_dritto;
        Vector3 m_centro, m_asse, m_alto, m_asseLoro, m_capo, m_punta;   // sul mezzo; m_asseLoro nello spazio del padre del pezzo
        float m_raggio, m_messo;
        bool m_manubrio;

        /// <summary>Cambia ogni volta che volante o mani si sono mossi.</summary>
        public int Conta { get; private set; }

        /// <summary>Gradi del volante: positivi a destra.</summary>
        public float Gradi => m_giro.Gradi;

        /// <summary>La mano che sta facendo altro (0 destra, 1 sinistra; -1 nessuna): lo dice InViaggio, per il gomito fuori dal finestrino.</summary>
        public int ManoVia { set => m_giro.Via = value; }

        /// <summary>Null se il modello non ha il volante a parte o non si sa com'è inclinato.</summary>
        public static Volante Attacca(Car car, Transform pezzo, float piantone)
        {
            if (pezzo == null || piantone <= 0f || car.Manubrio == null) return null;
            var v = car.gameObject.AddComponent<Volante>();
            v.m_car = car;
            v.m_pezzo = pezzo;
            v.m_dritto = pezzo.localRotation;
            float g = piantone * Mathf.Deg2Rad;
            v.m_asse = new Vector3(0f, Mathf.Sin(g), -Mathf.Cos(g));      // verso chi guida
            v.m_alto = new Vector3(0f, Mathf.Cos(g), Mathf.Sin(g));
            v.m_centro = car.transform.InverseTransformPoint(pezzo.position);
            v.m_asseLoro = pezzo.parent.InverseTransformDirection(car.transform.TransformDirection(v.m_asse));
            var m = car.Manubrio;
            v.m_capo = new Vector3(m[0], m[1], m[2]);
            v.m_punta = new Vector3(m[3], m[4], m[5]);
            v.m_raggio = Vector3.Distance(v.m_capo, v.m_centro);
            v.m_manubrio = Mathf.Abs(car.Seat.x) < 0.05f;                 // si guida in mezzo
            return v;
        }

        void Update()
        {
            if (m_pezzo == null || m_car.IsWrecked) return;
            var chi = m_car.Driver;
            if (chi == null && m_chi == null && m_messo == 0f) return;    // parcheggiata
            if (chi != m_chi) { m_chi = chi; m_giro.Lascia(); Conta++; }
            float prima = m_giro.Gradi, destra = m_giro.Mano(0), sinistra = m_giro.Mano(1);
            m_giro.Avanza(m_manubrio ? Mathf.Clamp(m_car.Sterzata, -ManubrioMax, ManubrioMax) : m_car.Sterzata * Rapporto, Time.deltaTime, chi != null && !m_manubrio);
            if (Mathf.Abs(m_giro.Gradi - m_messo) > 0.05f)
            {
                m_messo = Mathf.Abs(m_giro.Gradi) < 0.05f ? 0f : m_giro.Gradi;
                m_pezzo.localRotation = Quaternion.AngleAxis(m_messo, m_asseLoro) * m_dritto;
            }
            if (m_giro.Gradi != prima || m_giro.Mano(0) != destra || m_giro.Mano(1) != sinistra) Conta++;
        }

        /// <summary>La barra da stringere con una mano (0 destra, 1 sinistra), da dentro o da sopra in fuori, sul mezzo. Ritorna quanto è staccata (0-1).</summary>
        public float Stretta(int mano, out Vector3 capo, out Vector3 punta)
        {
            float lato = mano == 0 ? 1f : -1f;
            if (m_manubrio)
            {
                var q = Quaternion.AngleAxis(m_giro.Gradi, m_asse);
                capo = m_centro + q * Specchio(m_capo - m_centro, lato);
                punta = m_centro + q * Specchio(m_punta - m_centro, lato);
                return 0f;
            }
            float a = m_giro.Mano(mano), via = m_giro.Alzata(mano);
            Vector3 stacco = m_asse * (Alza * via);
            capo = Corona(a + Dita, lato, m_raggio + InFuori * via) + stacco;
            punta = Corona(a - Dita, lato, m_raggio + InFuori * via) + stacco;
            return via;
        }

        static Vector3 Specchio(Vector3 v, float lato) => new Vector3(v.x * lato, v.y, v.z);

        Vector3 Corona(float gradi, float lato, float raggio)
        {
            float a = gradi * Mathf.Deg2Rad;
            return m_centro + new Vector3(lato * raggio * Mathf.Cos(a), 0f, 0f) + m_alto * (raggio * Mathf.Sin(a));
        }
    }
}
