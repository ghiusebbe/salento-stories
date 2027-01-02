using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Come si muove chi ha qualcosa in mano: la scopa, la chitarra, il bastone, la busta della spesa. Conti puri, nel sistema di chi la tiene (x a destra,
    /// y in su, z avanti, coi piedi nello zero): li usa Arnese e li prova Tools/prova_arnesi.py. Le forme sono in Tools/modelli/arnesi.py: le misure vanno insieme.
    /// </summary>
    public class ArneseConti
    {
        public enum Cosa { Niente, Scopa, Chitarra, Bastone, Busta, Guinzaglio }

        /// <summary>Quello che una mano stringe (Presa.Stringi).</summary>
        public struct Mano { public Vector3 capo, punta, palmo, gomito; public float raggio, chiude, peso; }

        /// <summary>Le ossa che servono, prima di muovere le braccia ma col busto già piegato.</summary>
        public struct Corpo
        {
            public Vector3 spallaD, spallaS, testa, anche, manoD;      // manoD: dove la porta l'animazione
            public float braccio;                                       // spalla-polso disteso
        }

        public Cosa Che;
        public bool Seduto;
        /// <summary>Scopa: sta spazzando (se no si riposa appoggiato al manico).</summary>
        public bool Lavora = true;
        /// <summary>Chitarra: a che ottavo di battuta è la musica.</summary>
        public float Battito;
        /// <summary>Guinzaglio: verso dove tira il cane, e quanto (0-1 di lunghezza).</summary>
        public Vector3 Tira;

        // quello che esce
        public float Piega, Torce, Pende;          // il busto, in gradi: avanti, verso destra, verso la spalla destra
        public float Capo;                         // la testa, in gradi, avanti
        public Vector3 Dove, Su, Davanti;          // la cosa: dov'è il suo zero, il suo asse y, il suo asse z
        public Mano Destra, Sinistra;

        const float Giro = Mathf.PI * 2f;
        float m_t, m_lavora = 1f, m_tasto = 0.42f;

        // ---- scopa: metri e secondi
        public const float Colpo = 1.25f;          // una spazzata, andata e ritorno
        const float ManicoAlto = 1.30f;
        // ---- bastone
        const float AltoBastone = 0.846f, Gancio = 0.046f;
        const float PassoBastone = 0.30f;          // di quanto lo porta avanti
        Vector3 m_terra, m_terraDa;
        float m_scatto = 1f;
        bool m_piantato;
        // ---- busta
        float m_dondola, m_dondolaV, m_manoZ, m_manoV;
        bool m_appesa;
        // ---- guinzaglio
        Vector3 m_tira;

        static float Liscio(float x) { x = Mathf.Clamp01(x); return x * x * (3f - 2f * x); }
        static Vector3 Mezzo(Vector3 a, Vector3 b, float k) => a + (b - a) * k;
        static Vector3 Piano(Vector3 v, Vector3 n) => (v - n * Vector3.Dot(v, n)).normalized;

        /// <summary>Il tempo che passa, e il busto. vel: a che velocità va, nel suo sistema.</summary>
        public void Avanza(float dt, Vector3 vel)
        {
            m_t += dt;
            Piega = Torce = Pende = Capo = 0f;
            switch (Che)
            {
                case Cosa.Niente:
                    if (Seduto) { Piega = 2f + Mathf.Sin(m_t * 1.1f) * 0.7f; Pende = Mathf.Sin(m_t * 0.37f) * 1.5f; }
                    break;
                case Cosa.Scopa:
                    m_lavora = Mathf.MoveTowards(m_lavora, Lavora ? 1f : 0f, dt / 0.7f);
                    float w = Liscio(m_lavora), x = Spazza(out _);
                    Piega = 4f + 13f * w;
                    Torce = x * 34f * w;
                    Pende = (1f - w) * 2.5f;
                    break;
                case Cosa.Chitarra:
                    Piega = 9f + Mathf.Sin(Battito / 12f * Giro) * 1.2f;
                    Pende = Mathf.Sin(Battito / 24f * Giro) * 2.2f;
                    Torce = -4f;
                    Capo = 12f + Mathf.Max(0f, Mathf.Cos(Battito / 6f * Giro)) * 4f;
                    break;
                case Cosa.Bastone:
                    if (Seduto) { Piega = 10f + Mathf.Sin(m_t * 1.1f) * 0.6f; Capo = -7f; }
                    else { Piega = 5f; Pende = 4f; Pianta(dt, vel); }      // ci si appoggia
                    break;
                case Cosa.Busta:
                    Pende = 2.5f;                  // il peso tira da quella parte
                    break;
            }
        }

        /// <summary>Dove va la cosa e che cosa stringono le mani.</summary>
        public void Posa(in Corpo c, float dt)
        {
            Destra = Sinistra = default;
            switch (Che)
            {
                case Cosa.Scopa: Scopa(c); break;
                case Cosa.Chitarra: Chitarra(c, dt); break;
                case Cosa.Bastone: if (Seduto) BastoneSeduto(c); else BastoneInPiedi(c); break;
                case Cosa.Busta: Busta(c, dt); break;
                case Cosa.Guinzaglio: Guinzaglio(c, dt); break;
            }
        }

        // ---------------------------------------------------------------- scopa
        /// <summary>Dove sta la saggina in una spazzata: da destra a sinistra rasente a terra, e indietro un po' alzata.</summary>
        float Spazza(out float alza)
        {
            float f = m_t / Colpo % 1f;
            const float Andata = 0.56f;
            alza = f < Andata ? 0f : Mathf.Sin((f - Andata) / (1f - Andata) * Mathf.PI) * 0.07f;
            return f < Andata ? Mathf.Lerp(0.34f, -0.30f, Liscio(f / Andata)) : Mathf.Lerp(-0.30f, 0.34f, Liscio((f - Andata) / (1f - Andata)));
        }

        void Scopa(in Corpo c)
        {
            float w = Liscio(m_lavora), x = Spazza(out float alza);
            Vector3 terra = Mezzo(new Vector3(0.17f, 0f, 0.34f), new Vector3(x, alza, 0.47f + Mathf.Cos(m_t / Colpo * Giro) * 0.04f), w);
            Vector3 alta = Mezzo(new Vector3(0.06f, Mathf.Min(c.spallaS.y - 0.10f, ManicoAlto - 0.02f), 0.24f), new Vector3(-0.04f + x * 0.22f, c.spallaS.y - 0.12f, c.spallaS.z + 0.21f), w);
            Vector3 d = alta - terra;
            float lunga = Mathf.Min(d.magnitude, ManicoAlto);
            Su = d.normalized;
            alta = terra + Su * lunga;
            Dove = terra;
            Davanti = Piano(Mezzo(new Vector3(0.1f, 0f, 1f), new Vector3(1f, 0f, 0.25f), w), Su);
            Vector3 bassa = terra + Su * (lunga - Mathf.Lerp(0.11f, 0.26f, w));
            Sinistra = Impugna(alta, Su, 0.0125f, new Vector3(0.9f, 0f, -0.35f));
            Destra = Impugna(bassa, Su, 0.0125f, Mezzo(new Vector3(-0.9f, 0f, -0.35f), new Vector3(-0.8f, 0f, 0.45f), w));
        }

        static Mano Impugna(Vector3 p, Vector3 indice, float raggio, Vector3 palmo) =>
            new Mano { capo = p + indice * 0.05f, punta = p - indice * 0.05f, palmo = palmo, raggio = raggio, chiude = 1f, peso = 1f };

        // ---------------------------------------------------------------- chitarra
        /// <summary>Il giro di accordi (SuonoChitarra suona gli stessi): a che distanza dalla buca sta la mano sulla tastiera.</summary>
        static readonly float[] s_tasti = { 0.425f, 0.385f, 0.425f, 0.345f };

        void Chitarra(in Corpo c, float dt)
        {
            Su = new Vector3(-0.875f, 0.39f, 0.29f).normalized;
            Davanti = Piano(new Vector3(0.20f, 0.20f, 0.96f), Su);
            Dove = c.anche + new Vector3(0.05f, 0.335f, 0.275f);
            Vector3 alto = Vector3.Cross(Davanti, Su);              // dalla parte della spalla: le corde gravi
            if (alto.y < 0f) alto = -alto;

            int battuta = Mathf.FloorToInt(Battito / 12f);
            m_tasto += (s_tasti[((battuta % 4) + 4) % 4] - m_tasto) * Mathf.Min(1f, dt * 14f);
            Vector3 tasto = Dove + Su * m_tasto - Davanti * 0.004f;
            Sinistra = Impugna(tasto, Su, 0.023f, Vector3.up * 0.95f - Davanti * 0.30f);
            Sinistra.chiude = 0.9f;

            // un colpo a ottavo, giù e su; gli accenti della pizzica sul primo e sul quarto di ogni sei
            float o = Battito - Mathf.Floor(Battito);
            int n = ((Mathf.FloorToInt(Battito) % 6) + 6) % 6;
            float forza = n == 0 ? 1f : n == 3 ? 0.85f : 0.55f, dopo = (n + 1) % 6 == 0 ? 1f : (n + 1) % 6 == 3 ? 0.85f : 0.55f;
            float scende = (n % 2 == 0 ? 1f : -1f) * Mathf.Cos(o * Mathf.PI) * Mathf.Lerp(forza, dopo, o) * 0.055f;
            Vector3 dita = (Su * 0.45f - alto * 0.85f).normalized, palmo = -Davanti;
            Vector3 mano = Dove - Su * 0.055f + Davanti * 0.045f + alto * (scende + 0.015f);
            Vector3 barra = Vector3.Cross(dita, palmo).normalized;
            Destra = new Mano { capo = mano - barra * 0.04f, punta = mano + barra * 0.04f, palmo = palmo, raggio = 0.012f, chiude = 0.55f, peso = 1f, gomito = new Vector3(1f, 0.15f, 0.25f) };
        }

        // ---------------------------------------------------------------- bastone
        void BastoneSeduto(in Corpo c)
        {
            // piantato fra i piedi, le due mani una sull'altra sul manico
            Vector3 terra = new Vector3(0.02f, 0f, 0.40f), cima = new Vector3(0.01f, 0.80f, 0.13f);
            Su = (cima - terra).normalized;
            Dove = terra;
            Davanti = Piano(Vector3.right, Su);
            Vector3 p = terra + Su * AltoBastone + Davanti * Gancio * 0.9f;
            Destra = Impugna(p, -Davanti, 0.0125f, Vector3.down);
            Sinistra = Impugna(p + Su * 0.030f - Vector3.forward * 0.012f, Davanti, 0.020f, Vector3.down);
            Sinistra.chiude = 0.8f;
        }

        /// <summary>La punta resta dov'è piantata finché il corpo non la lascia indietro, poi va avanti di un passo.</summary>
        void Pianta(float dt, Vector3 vel)
        {
            vel.y = 0f;
            float va = vel.magnitude;
            if (!m_piantato) { m_piantato = true; m_terra = new Vector3(0.25f, 0f, 0.10f); }
            m_terra -= vel * dt;
            m_terraDa -= vel * dt;
            Vector3 meta = new Vector3(0.25f, 0f, 0.10f + Mathf.Min(va, 1.3f) * 0.22f);
            if (m_scatto >= 1f)
            {
                Vector3 d = m_terra - new Vector3(0.25f, 0f, 0.10f);
                if (d.z < -0.06f - va * 0.10f || Mathf.Abs(d.x) > 0.10f || d.z > PassoBastone + 0.1f) { m_scatto = 0f; m_terraDa = m_terra; }
                else return;
            }
            m_scatto = Mathf.Min(1f, m_scatto + dt / Mathf.Lerp(0.42f, 0.30f, va));
            m_terra = Mezzo(m_terraDa, meta, Liscio(m_scatto));
            m_terra.y = Mathf.Sin(m_scatto * Mathf.PI) * 0.055f;
            if (m_scatto >= 1f) m_terra.y = 0f;
        }

        void BastoneInPiedi(in Corpo c)
        {
            Vector3 cima = new Vector3(c.spallaD.x + 0.055f, 0f, c.spallaD.z + 0.11f), d = cima - m_terra;
            d.y = 0f;
            d = Vector3.ClampMagnitude(d, 0.40f);
            d.y = Mathf.Sqrt(AltoBastone * AltoBastone - d.sqrMagnitude);
            Su = d.normalized;
            Dove = m_terra;
            Davanti = Piano(Vector3.back, Su);
            Destra = Impugna(m_terra + Su * AltoBastone + Davanti * Gancio * 0.8f, Vector3.forward, 0.0125f, new Vector3(-0.75f, -0.65f, 0f));
        }

        // ---------------------------------------------------------------- guinzaglio
        void Guinzaglio(in Corpo c, float dt)
        {
            // il pugno davanti al fianco, il gomito piegato; si allunga un po' dalla parte del cane
            m_tira += (Vector3.ClampMagnitude(Tira, 1f) - m_tira) * Mathf.Min(1f, dt * 6f);
            Vector3 p = c.spallaD + new Vector3(0.07f, -c.braccio * 0.74f, 0.17f + Mathf.Clamp(c.manoD.z - c.spallaD.z, -0.3f, 0.3f) * 0.22f);
            p += new Vector3(m_tira.x * 0.07f, Mathf.Min(0f, m_tira.y) * 0.03f, m_tira.z * 0.10f);
            Dove = p;
            Davanti = (Vector3.forward * 0.65f + Vector3.up * 0.75f).normalized;
            Su = Piano(Vector3.up, Davanti);
            Destra = Impugna(p, Davanti, 0.009f, new Vector3(-1f, -0.15f, 0f));
        }

        // ---------------------------------------------------------------- busta della spesa
        void Busta(in Corpo c, float dt)
        {
            // la mano va avanti e indietro meno dell'altra, perché pesa; la busta è un pendolo appeso lì
            Vector3 p = new Vector3(c.spallaD.x + 0.075f, 0f, c.spallaD.z + 0.02f + Mathf.Clamp(c.manoD.z - c.spallaD.z, -0.35f, 0.35f) * 0.38f);
            float lungo = c.braccio * 0.985f + 0.065f, fuori = p.x - c.spallaD.x, avanti = p.z - c.spallaD.z;
            p.y = c.spallaD.y - Mathf.Sqrt(Mathf.Max(0.05f, lungo * lungo - fuori * fuori - avanti * avanti));
            if (!m_appesa) { m_appesa = true; m_manoZ = p.z; m_manoV = m_dondola = m_dondolaV = 0f; }
            if (dt > 0f)
            {
                float v = (p.z - m_manoZ) / dt, a = Mathf.Clamp((v - m_manoV) / dt, -12f, 12f);
                m_manoZ = p.z;
                m_manoV += (v - m_manoV) * Mathf.Min(1f, dt * 12f);
                float resta = Mathf.Min(dt, 0.1f);
                while (resta > 0f)
                {
                    float h = Mathf.Min(resta, 0.012f);
                    resta -= h;
                    m_dondolaV += (-9.81f / 0.32f * m_dondola - a * 0.5f - m_dondolaV * 2.2f) * h;
                    m_dondola = Mathf.Clamp(m_dondola + m_dondolaV * h, -0.5f, 0.5f);
                }
            }
            Su = new Vector3(-0.05f, 1f, -m_dondola).normalized;     // sfiora la gamba: resta un po' in fuori
            Dove = p;
            Davanti = Piano(Vector3.right, Su);
            Destra = Impugna(p, Vector3.forward, 0.008f, Vector3.left);
        }
    }
}
