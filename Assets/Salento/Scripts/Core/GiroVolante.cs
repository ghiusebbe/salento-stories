using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Quanto è girato il volante e dove lo tengono le due mani, come insegnano a scuola guida: ogni mano resta nella sua metà della corona e la
    /// accompagna; quando arriva in fondo si stacca, torna indietro e riprende, mentre l'altra tiene. Così le braccia non si incrociano mai.
    /// Solo conti, niente scena: Tools/prova_volante.py lo fa girare senza Unity e controlla che le mani restino lontane.
    /// </summary>
    public sealed class GiroVolante
    {
        public const float Riposo = 8f;          // gradi sopra l'orizzontale: le mani alle nove e dieci circa
        public const float Presa = 40f;          // da qui in poi la mano può staccarsi; dall'altra parte è dove riprende
        public const float Fine = 70f;           // oltre non va: il volante aspetta che l'altra mano abbia ripreso
        const float Arriva = 58f;                // dove si trova, a sterzata finita, la mano che ha ripreso: così al ritorno non si stacca di nuovo
        const float InAlto = 25f;                // non riprende più su di così: con un volante piccolo e l'altra mano in cima gli avambracci si sfiorano
        const float Veloce = 360f;               // gradi al secondo
        const float Pronto = 12f;                // quanto in fretta insegue lo sterzo
        const float Stacca = 0.18f, Torna = 0.32f;   // secondi per riprendere la corona: girando, e con calma a volante fermo
        const float Calma = 0.4f, Lunga = 2.5f;  // dopo quanto, a volante fermo, le mani tornano al loro posto: dritti, e in una curva lunga

        const float Poco = 30f, Pazienza = 0.3f; // per così pochi gradi in più non si cambia presa, se non dura: nello zig-zag le mani restano dove sono

        /// <summary>La mano che in questo momento non è sul volante (0 destra, 1 sinistra), o -1: finché è via l'altra non si stacca.</summary>
        public int Via = -1;

        /// <summary>Gradi del volante: positivi a destra.</summary>
        public float Gradi { get; private set; }

        readonly float[] m_a = { Riposo, Riposo }, m_da = new float[2], m_va = new float[2], m_t = { -1f, -1f }, m_dura = new float[2];
        float m_fermo, m_attesa;

        /// <summary>Dove sta la mano (0 destra, 1 sinistra), in gradi sopra l'orizzontale dalla sua parte: 90 = in cima, -90 = in fondo.</summary>
        public float Mano(int i) => m_t[i] < 0f ? m_a[i] : Mathf.Lerp(m_da[i], m_va[i], m_t[i] * m_t[i] * (3f - 2f * m_t[i]));

        /// <summary>Quanto è staccata dalla corona: 0 = la stringe, 1 = a metà strada.</summary>
        public float Alzata(int i) => m_t[i] < 0f ? 0f : Mathf.Sin(m_t[i] * Mathf.PI);

        /// <summary>Le mani al loro posto: sale uno nuovo.</summary>
        public void Lascia()
        {
            m_a[0] = m_a[1] = Riposo;
            m_t[0] = m_t[1] = -1f;
            m_fermo = m_attesa = 0f;
            Via = -1;
        }

        // girando a destra la mano destra scende e la sinistra sale
        static float Segno(int i) => i == 0 ? -1f : 1f;

        /// <summary>Un fotogramma: "voluto" è dove lo sterzo porta il volante, in gradi.</summary>
        public void Avanza(float voluto, float dt, bool mani)
        {
            if (dt <= 0f) return;
            float passo = Mathf.Clamp((voluto - Gradi) * Mathf.Min(1f, Pronto * dt), -Veloce * dt, Veloce * dt);
            if (!mani)
            {
                Gradi += passo;
                return;
            }
            for (int i = 0; i < 2; i++)
            {
                if (m_t[i] >= 0f) continue;
                float d = Segno(i) * passo, spazio = Mathf.Max(0f, d > 0f ? Fine - m_a[i] : Fine + m_a[i]);
                int altra = 1 - i;
                if (m_t[altra] >= 0f) spazio *= Mathf.Min(1f, dt / Mathf.Max(dt, (1f - m_t[altra]) * m_dura[altra]));   // rallenta invece di piantarsi
                passo = Mathf.Clamp(passo, -spazio, spazio);
            }
            Gradi += passo;
            for (int i = 0; i < 2; i++)
            {
                if (m_t[i] < 0f) { m_a[i] += Segno(i) * passo; continue; }
                m_t[i] += dt / m_dura[i];
                if (m_t[i] < 1f) continue;
                m_a[i] = m_va[i];
                m_t[i] = -1f;
            }
            float manca = voluto - Gradi;
            m_fermo = Mathf.Abs(manca) < 3f ? m_fermo + dt : 0f;
            bool fermo = m_fermo > 0f;
            float calma = Mathf.Abs(voluto) < 12f ? Calma : Lunga;
            if (m_t[0] >= 0f || m_t[1] >= 0f) return;       // una per volta

            int chi = -1;
            float piu = 0f;
            bool serve = false;
            for (int i = 0; i < 2; i++)
            {
                if (Via == 1 - i) continue;
                float verso = Mathf.Sign(Segno(i) * manca), avanti = m_a[i] * verso;
                if (fermo ? m_fermo < calma || Mathf.Abs(m_a[i] - Riposo) < 20f
                                 : avanti + Mathf.Abs(manca) < Fine) continue;     // ci arriva senza staccarsi
                if (!fermo)
                {
                    serve = true;
                    if (avanti < Presa || avanti + Mathf.Abs(manca) < Fine + Poco && m_attesa < Pazienza) continue;
                }
                float quanto = fermo ? Mathf.Abs(m_a[i] - Riposo) : avanti;
                if (quanto > piu) { piu = quanto; chi = i; }
            }
            m_attesa = serve ? m_attesa + dt : 0f;
            if (chi < 0) return;
            m_da[chi] = m_a[chi];
            // riprende quel tanto più indietro che basta a finire la sterzata
            m_va[chi] = fermo ? Riposo : Mathf.Min(InAlto, Mathf.Sign(Segno(chi) * manca) * Mathf.Clamp(Arriva - Mathf.Abs(manca), -Presa, Presa - 20f));
            m_dura[chi] = fermo ? Torna : Stacca;
            m_t[chi] = 0f;
        }
    }
}
