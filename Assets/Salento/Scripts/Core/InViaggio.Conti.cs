using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// I conti di <see cref="InViaggio"/>, senza oggetti né funzioni del motore di Unity: li fa girare anche Tools/prova_in_viaggio.py. Gradi positivi:
    /// busto e testa girati a destra, chinati in avanti, piegati verso destra.
    /// </summary>
    public class InViaggioConti
    {
        /// <summary>Quello che fa il mezzo: m/s (negativi in retromarcia), gradi al secondo di curva (a destra), m/s² in avanti, freccia (-1, 0, 1).</summary>
        public struct Mezzo { public float va, gira, spinge; public int freccia; }

        // ------------------------------------------------ il busto: una molla, spinta in fuori dalle curve e in avanti dalle frenate
        const float Molla = 7.5f, Smorza = 0.5f;                                 // un solo rimbalzo, piccolo: quello di quando l'auto si ferma
        const float FuoriCurva = 1.0f, InFrenata = 0.95f, InSpinta = 0.45f;      // gradi per ogni m/s² (dietro c'è lo schienale)
        const float LatoMax = 8f, AvantiMax = 9f, IndietroMax = 2.5f;
        // ------------------------------------------------ gli occhi
        const float Anticipo = 0.85f, CurvaMax = 34f;                            // guarda dove sarà fra tanti secondi
        const float Dietro = 62f, DietroBusto = 9f;                             // retromarcia
        const float Specchio = 31f, SpecchioFuori = 43f;                         // quello in mezzo, e quello dalla sua parte

        const float AltoMax = 0.085f;                                            // gomito sopra la spalla di così: oltre è scomodo, e non lo fa

        /// <summary>1 se il mezzo dell'auto gli sta a destra (chi guida, in Italia), -1 a sinistra, 0 se sta seduto al centro.</summary>
        public float Mezzeria = 1f;
        public bool Guida = true;

        public float BustoGira { get; private set; }
        public float BustoAvanti { get; private set; }
        public float BustoLato { get; private set; }
        public float TestaGira { get; private set; }
        public float TestaAvanti { get; private set; }
        public float TestaLato { get; private set; }
        /// <summary>Sta guardando da qualche parte apposta (specchio, incrocio, finestrino).</summary>
        public bool Occhiata => m_fine > m_ora;
        /// <summary>Da quanti secondi va dritto e tranquillo.</summary>
        public float Dritto => m_drittoDa;
        /// <summary>Quanto tiene il gomito fuori dal finestrino, da 0 a 1.</summary>
        public float Gomito { get; private set; }

        float m_vLato, m_vAvanti, m_vGira, m_vTestaGira, m_vTestaAvanti;
        float m_ora, m_fine, m_prossima, m_gira, m_giu, m_poi, m_fermoDa, m_drittoDa;
        int m_freccia, m_lati;
        uint m_caso;

        public InViaggioConti(int seme) { m_caso = (uint)seme * 2654435761u | 1u; for (int i = 0; i < 4; i++) Caso(); m_prossima = 1f + 5f * Caso(); }

        float Caso() { m_caso ^= m_caso << 13; m_caso ^= m_caso >> 17; m_caso ^= m_caso << 5; return (m_caso & 0xFFFFFF) / 16777216f; }

        static void Insegui(ref float x, ref float v, float dove, float svelta, float smorza, float dt)
        {
            v += (svelta * svelta * (dove - x) - 2f * smorza * svelta * v) * dt;
            x += v * dt;
        }

        /// <summary>Un fotogramma. gomito: il finestrino è giù e non c'è altro da fare con quella mano.</summary>
        public void Avanza(float dt, in Mezzo m, bool gomito)
        {
            dt = Mathf.Min(dt, 0.1f);
            m_ora += dt;
            bool dietro = Guida && m.va < -0.4f;
            m_fermoDa = Mathf.Abs(m.va) < 0.5f ? m_fermoDa + dt : 0f;
            m_drittoDa = Mathf.Abs(m.gira) < 7f && m.va > -0.1f && m.freccia == 0 && m.spinge > -3f ? m_drittoDa + dt : 0f;

            Guarda(m, dietro);
            bool occhiata = Occhiata;
            float curva = Mathf.Clamp(m.gira * Anticipo, -CurvaMax, CurvaMax) * (Guida ? 1f : 0.35f);
            float gira = dietro ? Mezzeria * Dietro + (Mezzeria == 0f ? Dietro : 0f) : occhiata ? m_gira : curva;
            float giu = occhiata && !dietro ? m_giu : 0f;

            float fuori = Mathf.Clamp(-m.gira * Mathf.Deg2Rad * m.va * FuoriCurva * (Guida ? 0.8f : 1.1f), -LatoMax, LatoMax);      // chi guida si tiene al volante
            float avanti = Mathf.Clamp(-m.spinge * (m.spinge < 0f ? InFrenata : InSpinta), -IndietroMax, AvantiMax);
            float torce = dietro ? (Mezzeria == 0f ? 1f : Mezzeria) * DietroBusto : Mathf.Clamp(gira * 0.08f, -4f, 4f);
            float l = BustoLato, a = BustoAvanti, g = BustoGira, tg = TestaGira, ta = TestaAvanti;
            int passi = Mathf.Max(1, Mathf.CeilToInt(dt / 0.012f));
            float h = dt / passi, collo = occhiata || dietro ? 9f : 6f;
            for (int i = 0; i < passi; i++)
            {
                Insegui(ref l, ref m_vLato, fuori, Molla, Smorza, h);
                Insegui(ref a, ref m_vAvanti, avanti, Molla, Smorza, h);
                Insegui(ref g, ref m_vGira, torce, 5f, 1f, h);
                Insegui(ref tg, ref m_vTestaGira, gira, collo, 0.95f, h);
                Insegui(ref ta, ref m_vTestaAvanti, giu, collo, 1f, h);
            }
            BustoLato = l; BustoAvanti = a; BustoGira = g; TestaGira = tg; TestaAvanti = ta;
            TestaLato = -l * (Guida ? 1.25f : 0.5f);      // chi guida tiene gli occhi in piano e si piega un filo dentro la curva; il passeggero si lascia andare

            bool fuoriSta = gomito && (Guida ? m_drittoDa > 2.5f && m.va > 4f || m_fermoDa > 2f && m.freccia == 0 || Gomito > 0.5f && m_drittoDa > 0f : true) && !dietro;
            Gomito = Mathf.MoveTowards(Gomito, fuoriSta ? 1f : 0f, dt * (fuoriSta ? 0.75f : 1.5f));
        }

        /// <summary>Decide dove butta l'occhio, e quando.</summary>
        void Guarda(in Mezzo m, bool dietro)
        {
            if (dietro) { m_fine = 0f; m_lati = 0; m_prossima = m_ora + 2f + 4f * Caso(); return; }
            float fuori = Mezzeria == 0f ? (Caso() < 0.5f ? 1f : -1f) : -Mezzeria;       // da che parte ha il finestrino
            if (!Guida)
            {
                if (m_ora < m_prossima) return;
                if (Caso() < 0.65f) Occhia(fuori * (38f + 24f * Caso()), 4f * Caso(), 1.8f + 4f * Caso());      // quello che passa fuori
                else Occhia(-fuori * (40f + 10f * Caso()), 0f, 1f + 1.6f * Caso());                             // chi guida
                m_prossima = m_fine + 2.5f + 6f * Caso();
                return;
            }
            if (m.freccia != m_freccia)
            {
                m_freccia = m.freccia;
                if (m.freccia != 0 && m.va > 2f) { Occhia(m.freccia == -Mezzeria ? fuori * SpecchioFuori : Mezzeria * Specchio, m.freccia == -Mezzeria ? 5f : -6f, 0.65f); return; }
            }
            if (m_lati > 0 && m_ora >= m_poi)      // all'incrocio: prima a sinistra, poi a destra
            {
                m_lati--;
                Occhia(m_lati == 1 ? -46f : 46f, 0f, 0.75f + 0.3f * Caso());
                m_poi = m_fine;
                m_prossima = m_fine + 2.5f + 4f * Caso();
                return;
            }
            if (m_ora < m_prossima || m_lati > 0) return;
            if (m_fermoDa > 0.5f) { m_lati = 2; m_poi = m_ora; return; }
            if (Mathf.Abs(m.gira) > 9f) return;                     // in curva si guarda la curva
            float che = Caso();
            if (che < 0.5f) Occhia(Mezzeria * Specchio, -6f, 0.55f + 0.3f * Caso());
            else if (che < 0.8f) Occhia(fuori * SpecchioFuori, 5f, 0.6f + 0.3f * Caso());
            else Occhia(0f, 15f, 0.5f + 0.25f * Caso());            // il cruscotto
            m_prossima = m_fine + 4f + 8f * Caso();
        }

        void Occhia(float gira, float giu, float dura) { m_gira = gira; m_giu = giu; m_fine = m_ora + dura; }

        /// <summary>Dove va il gomito che sporge: "spalla" e "soglia" (il filo sotto del vetro, in fuori) nello stesso sistema, braccio lungo "omero". Falso se non ci arriva.</summary>
        public static bool DoveIlGomito(Vector3 spalla, Vector3 soglia, float omero, float dietro, float davanti, out Vector3 gomito)
        {
            gomito = soglia;
            gomito.y += 0.045f;                                     // l'osso sta in mezzo al braccio
            float x = gomito.x - spalla.x, y = gomito.y - spalla.y, q = omero * omero - x * x - y * y;
            gomito.z = spalla.z + Mathf.Sqrt(Mathf.Max(q, 0f));
            return q >= 0f && y <= AltoMax && gomito.z > dietro + 0.05f && gomito.z < davanti - 0.1f;
        }
    }
}
