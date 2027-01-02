using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// I conti di <see cref="Abitudini"/>, senza oggetti né funzioni del motore di Unity: li fa girare anche Tools/prova_abitudini.py. Misure nel sistema
    /// di Uccio: x a destra, y su, z avanti, metri dai piedi.
    /// </summary>
    public class AbitudiniConti
    {
        public enum Cosa { Niente, Fiatone, Equilibrio, Muro, Sole }

        /// <summary>Dove va il palmo di una mano, da che parte guarda, dove puntano le dita e il gomito (zero = in basso e in fuori).</summary>
        public struct Mano { public Vector3 punto, palmo, dita, gomito; public float peso; }

        /// <summary>Com'è il corpo in questo fotogramma, dopo Movenze.</summary>
        public struct Corpo { public Vector3 spallaD, spallaS, testa, ginocchioD, ginocchioS, ancaD, ancaS; public float braccio; }

        // ------------------------------------------------ il fiato
        const float SiStanca = 28f, Riprende = 13f, CamminandoRiprende = 24f;      // secondi: di corsa fino in fondo, e per tornare come prima
        const float Corre = 4.4f;                                                // m/s
        const float SiPiega = 0.72f, SiRialza = 0.38f;                           // si ferma con le mani sulle ginocchia se ne ha più di così, e finché non scende a tanto
        /// <summary>Quanto è senza fiato, da 0 a 1.</summary>
        public float Fiato;
        /// <summary>È così stanco che, se sta fermo, si piega.</summary>
        public bool Sfinito { get; private set; }

        // ------------------------------------------------ la mossa di adesso
        readonly float[] m_peso = new float[5];
        float m_respiro, m_barcolla, m_strappo, m_prossimoStrappo = 4f, m_ora, m_lato, m_latoVel, m_verso = 1f;
        uint m_caso = 2463534242;

        /// <summary>Quanto dista il muro dietro la schiena, dal centro del corpo.</summary>
        public float Muro = 0.38f;
        /// <summary>Le mani libere (destra, sinistra): 0 = ha altro da fare.</summary>
        public float LiberaD = 1f, LiberaS = 1f;

        public float Peso(Cosa c) => m_peso[(int)c];
        public float Lato => m_lato;

        float Caso() { m_caso ^= m_caso << 13; m_caso ^= m_caso >> 17; m_caso ^= m_caso << 5; return (m_caso & 0xFFFFFF) / 16777216f; }
        static float Dolce(float x) { x = Mathf.Clamp01(x); return x * x * (3f - 2f * x); }

        public void Azzera() { for (int i = 0; i < m_peso.Length; i++) m_peso[i] = 0f; m_lato = m_latoVel = m_strappo = 0f; }

        /// <summary>Un fotogramma. va: m/s; fa: quello che vorrebbe fare adesso; via: ha ripreso i comandi, e la posa si scioglie in fretta.</summary>
        public void Avanza(float dt, float va, Cosa fa, bool via)
        {
            dt = Mathf.Min(dt, 0.1f);
            m_ora += dt;
            Fiato = Mathf.Clamp01(Fiato + (va > Corre ? dt / SiStanca : -dt / (va > 0.3f ? CamminandoRiprende : Riprende)));
            Sfinito = Fiato > (Sfinito ? SiRialza : SiPiega);
            for (int i = 1; i < m_peso.Length; i++)
            {
                bool si = i == (int)fa;
                float sale = i == (int)Cosa.Sole ? 2.6f : i == (int)Cosa.Equilibrio ? 3.2f : 1.5f, scende = via ? 5f : i == (int)Cosa.Equilibrio ? 2.4f : 1.7f;
                m_peso[i] = Mathf.MoveTowards(m_peso[i], si ? 1f : 0f, dt * (si ? sale : scende));
            }
            m_respiro += dt * Mathf.Lerp(0.36f, 0.72f, Fiato) * Mathf.PI * 2f;      // respiri al secondo

            // l'equilibrio: un dondolio lento, e ogni tanto uno strappo che le braccia recuperano
            if (m_peso[(int)Cosa.Equilibrio] > 0f)
            {
                float svelto = 0.55f + 0.45f * Mathf.Clamp01(va / 2.5f);
                m_barcolla += dt * svelto;
                m_prossimoStrappo -= dt * svelto;
                if (m_prossimoStrappo <= 0f) { m_prossimoStrappo = 3f + 5f * Caso(); m_verso = Caso() < 0.5f ? -1f : 1f; m_strappo = 1f; }
                m_strappo = Mathf.Max(0f, m_strappo - dt * 1.6f);
                float vuole = (0.34f * (float)System.Math.Sin(m_barcolla * 2.9f) + 0.22f * (float)System.Math.Sin(m_barcolla * 4.7f + 1f)) * svelto + m_verso * m_strappo * 0.9f;
                int passi = Mathf.Max(1, Mathf.CeilToInt(dt / 0.01f));
                float h = dt / passi;
                for (int i = 0; i < passi; i++) { m_latoVel += (70f * (vuole - m_lato) - 9f * m_latoVel) * h; m_lato += m_latoVel * h; }
            }
            else { m_lato = m_latoVel = 0f; }
        }

        // ------------------------------------------------ il corpo (MovenzeConti.Atteggiamento)
        const float Schiena = 0.16f;      // dal centro del bacino alla pelle della schiena

        public MovenzeConti.Atteggiamento Atteggiamento()
        {
            var a = new MovenzeConti.Atteggiamento();
            float f = Dolce(m_peso[(int)Cosa.Fiatone]), m = Dolce(m_peso[(int)Cosa.Muro]), e = Dolce(m_peso[(int)Cosa.Equilibrio]), s = Dolce(m_peso[(int)Cosa.Sole]);
            // il petto che si gonfia: si vede da quando comincia a essere stanco, di più se è piegato
            float ansima = Dolce((Fiato - 0.25f) / 0.6f), onda = (float)System.Math.Sin(m_respiro);
            a.petto = -onda * ansima * (2.6f + 1.2f * f);
            a.bacino.y += onda * ansima * 0.006f;

            a.bacino += new Vector3(0f, -0.075f, -0.15f) * f;
            a.bacinoGradi += 24f * f;
            a.busto += 34f * f;
            a.testa += -26f * f - a.petto * 0.5f;

            // la schiena contro il muro: il corpo va indietro tutto, i piedi restano dove sono; un piede sale contro il muro
            a.bacino += new Vector3(0f, -0.02f, -Mathf.Max(0f, Muro - Schiena)) * m;
            a.busto += 2f * m;
            a.testa += 5f * m;
            float su = Dolce((m_peso[(int)Cosa.Muro] - 0.45f) / 0.55f);
            a.piede = new Vector3(-0.10f, 0.40f, -(Muro - 0.13f));
            a.piedeGradi = 62f;
            a.piedePeso = su;

            // in equilibrio il busto va contro il dondolio
            a.bacino.x += -0.035f * m_lato * e;
            a.lato += 9f * m_lato * e;
            a.testa += 9f * e;                 // guarda dove mette i piedi
            a.testa += -3f * s;
            return a;
        }

        // ------------------------------------------------ le mani
        public void Mani(in Corpo c, out Mano destra, out Mano sinistra)
        {
            destra = Una(c, 1f); sinistra = Una(c, -1f);
            destra.peso *= LiberaD; sinistra.peso *= LiberaS;
        }

        Mano Una(in Corpo c, float lato)
        {
            var m = new Mano();
            Vector3 destra = new Vector3(lato, 0f, 0f), spalla = lato > 0f ? c.spallaD : c.spallaS;
            float e = m_peso[(int)Cosa.Equilibrio], f = m_peso[(int)Cosa.Fiatone], s = lato > 0f ? m_peso[(int)Cosa.Sole] : 0f;
            if (e > 0f)
            {
                // braccia aperte come un'asta: chi cade a destra alza la destra
                float g = (-20f + 30f * m_lato * lato) * Mathf.Deg2Rad;
                Vector3 verso = new Vector3(lato * (float)System.Math.Cos(g), (float)System.Math.Sin(g), 0.16f).normalized;
                m.punto = spalla + verso * (c.braccio * 0.96f);
                m.palmo = (Vector3.down + destra * 0.15f + Vector3.forward * 0.15f).normalized;
                m.dita = (verso + Vector3.up * 0.18f).normalized;
                m.gomito = (Vector3.down * 0.6f + Vector3.back).normalized;
                m.peso = Dolce(e);
            }
            else if (f > 0f)
            {
                // le mani sulle cosce appena sopra le ginocchia, dita in avanti e in dentro, gomiti in fuori
                Vector3 g = lato > 0f ? c.ginocchioD : c.ginocchioS, a = lato > 0f ? c.ancaD : c.ancaS, coscia = (g - a).normalized;
                Vector3 sopra = Vector3.up - coscia * Vector3.Dot(Vector3.up, coscia);
                sopra = (sopra.normalized + Vector3.forward * 0.35f).normalized;
                m.punto = g - coscia * 0.075f + sopra * 0.072f;
                m.palmo = -sopra;
                m.dita = (coscia * 0.9f - destra * 0.35f).normalized;
                m.gomito = (destra + Vector3.back * 0.35f).normalized;
                m.peso = Dolce((f - 0.25f) / 0.75f);
            }
            else if (s > 0f)
            {
                // una visiera: il taglio dell'indice sulla fronte
                m.punto = c.testa + new Vector3(0.045f, 0.115f, 0.165f);
                m.palmo = new Vector3(0f, -1f, 0.22f).normalized;
                m.dita = new Vector3(-1f, 0.10f, 0.25f).normalized;
                m.gomito = new Vector3(1f, -0.45f, 0.35f).normalized;
                m.peso = Dolce(s);
            }
            return m;
        }
    }
}
