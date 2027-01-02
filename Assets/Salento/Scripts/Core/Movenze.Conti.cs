using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// I conti di <see cref="Movenze"/>, senza oggetti né funzioni del motore di Unity: Tools/prova_movenze.py fa girare proprio questo file
    /// e mostra Uccio che corre, frena e sale le scale. Cambiato un numero, si rilancia e si guarda.
    /// </summary>
    public class MovenzeConti
    {
        // ------------------------------------------------ slancio e frenata (metri al secondo, al secondo)
        const float Parte = 14f, Ferma = 20f, InAria = 8f;      // alla corsa in 4 decimi, fermo in meno di 3: si sente il peso ma i comandi restano pronti

        /// <summary>La velocità di adesso, che insegue quella voluta. Vale per partire, fermarsi e cambiare direzione.</summary>
        public static Vector3 Slancio(Vector3 ora, Vector3 vuole, bool aTerra, float dt)
        {
            bool frena = Vector3.Dot(vuole, ora) < 0.25f * ora.sqrMagnitude;
            return Vector3.MoveTowards(ora, vuole, (!aTerra ? InAria : frena ? Ferma : Parte) * dt);
        }

        // ------------------------------------------------ il corpo
        /// <summary>Le ossa, nell'ordine delle tabelle qui sotto: dal bacino in su, poi le gambe (destra, sinistra).</summary>
        public static readonly string[] Ossa =
        {
            "DEF-hips", "DEF-spine.001", "DEF-spine.002", "DEF-neck", "DEF-head",
            "DEF-thigh.R", "DEF-shin.R", "DEF-foot.R", "DEF-toe.R", "DEF-thigh.L", "DEF-shin.L", "DEF-foot.L", "DEF-toe.L"
        };
        static readonly int[] s_padre = { -1, 0, 1, 2, 3, 0, 5, 6, 7, 0, 9, 10, 11 };
        public const int Quante = 13, GambaD = 5, GambaS = 9;

        const float Piega = 0.62f, PiegaMax = 12f;              // gradi per ogni m/s² di spinta, e il massimo
        const float MollaPiega = 13f, SmorzaPiega = 0.72f;      // un filo elastico: dopo la frenata il busto torna e si assesta
        const float MollaGinocchia = 15f, SmorzaGinocchia = 0.6f, Caduta = 0.5f, CadutaMax = 3.2f, GiuMax = 0.2f;
        const float FrenaGiu = 0.05f;                           // metri: in frenata le ginocchia cedono un poco
        const float SegueCorpo = 11f, PiedeSu = 26f, PiedeGiu = 14f;
        const float Alto = 0.4f, AltoInVolo = 0.24f, Basso = 0.4f;                // quanto il piede può salire o scendere rispetto ai piedi del personaggio; in volo meno, se no sulle scale sembra un calcio
        const float GiraTesta = 7.5f;
        /// <summary>Metri dall'osso della punta alla fine della scarpa.</summary>
        public const float Scarpa = 0.085f;

        Vector3 m_piega, m_piegaVel;      // gradi, nel verso della spinta
        float m_giu, m_giuVel;            // ginocchia: metri, negativi
        float m_corpo, m_corpoVel;        // quota del suolo "sotto il bacino", nel mondo
        readonly float[] m_piede = new float[2], m_poggia = { 1f, 1f }, m_indietro = new float[2];
        bool m_pronto, m_aTerra = true;
        float m_testaG, m_testaGVel, m_testaA, m_testaAVel;

        /// <summary>Le quote da cui ripartire: dopo uno spostamento lontano o quando torna in piedi.</summary>
        public void Azzera() { m_pronto = false; m_piega = m_piegaVel = Vector3.zero; m_giu = m_giuVel = m_testaG = m_testaGVel = m_testaA = m_testaAVel = 0f; }

        static void Molla(ref float x, ref float v, float meta, float forza, float smorza, float dt)
        {
            v += (forza * forza * (meta - x) - 2f * smorza * forza * v) * dt;
            x += v * dt;
        }

        /// <summary>
        /// Un fotogramma. quota: la y dei piedi del personaggio; spinta: di quanto è cambiata la velocità (m/s²); velY: quanto cadeva nel
        /// fotogramma prima; suoloD, suoloS: la quota del suolo sotto i due piedi;
        /// puntaD, puntaS: davanti alla scarpa; guardaG, guardaA: gradi di lato (+ destra) e in su verso cui voltare la testa.
        /// </summary>
        public void Avanza(float dt, float quota, Vector3 spinta, float velY, bool aTerra, float suoloD, float suoloS, float puntaD, float puntaS, float guardaG, float guardaA)
        {
            dt = Mathf.Min(dt, 0.1f);
            if (!m_pronto || Mathf.Abs(quota - m_corpo) > 1.5f)
            {
                m_pronto = true;
                m_corpo = quota; m_corpoVel = 0f; m_piede[0] = m_piede[1] = quota;
                m_aTerra = aTerra;
            }
            if (aTerra && !m_aTerra) m_giuVel -= Mathf.Min(Mathf.Max(0f, -velY - 1.5f) * Caduta, CadutaMax);      // atterra: piega le ginocchia e si rialza
            m_aTerra = aTerra;

            Vector3 meta = aTerra ? Vector3.ClampMagnitude(new Vector3(spinta.x, 0f, spinta.z) * Piega, PiegaMax) : Vector3.zero;
            float giu = aTerra ? -FrenaGiu * Mathf.Clamp01(Frenata * (1f / Ferma)) : 0f;
            // le molle a passi corti: a 20 fotogrammi al secondo devono fare come a 120
            int passi = Mathf.Max(1, Mathf.CeilToInt(dt / 0.009f));
            float h = dt / passi;
            for (int i = 0; i < passi; i++)
            {
                Molla(ref m_piega.x, ref m_piegaVel.x, meta.x, MollaPiega, SmorzaPiega, h);
                Molla(ref m_piega.z, ref m_piegaVel.z, meta.z, MollaPiega, SmorzaPiega, h);
                Molla(ref m_giu, ref m_giuVel, giu, MollaGinocchia, SmorzaGinocchia, h);
                Molla(ref m_testaG, ref m_testaGVel, guardaG, GiraTesta, 1f, h);
                Molla(ref m_testaA, ref m_testaAVel, guardaA, GiraTesta, 1f, h);
            }
            m_giu = Mathf.Clamp(m_giu, -GiuMax, 0.03f);

            for (int k = 0; k < 2; k++)
            {
                float s = k == 0 ? suoloD : suoloS;
                float punta = k == 0 ? puntaD : puntaS, arretra = 0f;
                if (punta > s + 0.03f)
                {
                    // davanti c'è l'alzata del gradino dopo: il piede in volo si alza già, quello che poggia si tira un po' indietro
                    if (m_poggia[k] < 0.5f) s = punta; else arretra = Scarpa;
                }
                m_indietro[k] = Mathf.MoveTowards(m_indietro[k], aTerra ? arretra : 0f, 0.7f * dt);
                if (!aTerra) s = quota;
                s = Mathf.Clamp(s, quota - Basso, quota + (m_poggia[k] < 0.5f ? AltoInVolo : Alto));
                m_piede[k] += (s - m_piede[k]) * (1f - Esp(-(s > m_piede[k] ? PiedeSu : PiedeGiu) * dt));
            }
            if (aTerra)
            {
                // il bacino segue il piede più basso. Il filtro impara la velocità: su una salita non resta indietro, su un gradino non fa lo scatto
                float voluto = Mathf.Min(quota, Mathf.Min(m_piede[0], m_piede[1])), previsto = m_corpo + m_corpoVel * dt, errore = voluto - previsto;
                float a = 1f - Esp(-2f * SegueCorpo * dt), b = 1f - Esp(-SegueCorpo * dt);
                m_corpo = previsto + a * errore;
                m_corpoVel += b * b * errore / Mathf.Max(dt, 0.001f);
            }
            else
            {
                m_corpo = quota + (m_corpo - quota) * Esp(-9f * dt);
                m_corpoVel = 0f;
            }
            m_corpo = Mathf.Clamp(m_corpo, quota - Basso, quota + 0.3f);
        }

        /// <summary>Quanto sta frenando (m/s² contro il verso in cui va): lo scrive chi chiama prima di <see cref="Avanza"/>.</summary>
        public float Frenata;

        static float Esp(float x) => (float)System.Math.Exp(x);

        // ------------------------------------------------ dalla posa dell'animazione a quella sullo schermo
        readonly Vector3[] m_primaP = new Vector3[2], m_primaPunta = new Vector3[2], m_primaDove = new Vector3[2];
        readonly Quaternion[] m_primaR = new Quaternion[2];

        /// <summary>
        /// p, r: posizioni e rotazioni nel mondo delle ossa, come le ha messe l'animazione; escono corrette. piede: la posizione del personaggio;
        /// normaD, normaS: come sono inclinati i due pezzi di suolo; peso: 0 = tutto com'era; pende: quanto vale la piega del busto (meno, per chi mira).
        /// </summary>
        public void Posa(Vector3[] p, Quaternion[] r, Vector3 piede, Vector3 avanti, Vector3 normaD, Vector3 normaS, float peso, float pende)
        {
            Vector3 su = Vector3.up, destra = Vector3.Cross(su, avanti);
            for (int k = 0; k < 2; k++)
            {
                int g = k == 0 ? GambaD : GambaS;
                m_primaP[k] = p[g + 2]; m_primaR[k] = r[g + 2]; m_primaPunta[k] = p[g + 3];
            }

            // 1. il bacino: su e giù col suolo e con le ginocchia, poi tutto il corpo pende attorno ai piedi
            float alza = (m_corpo - piede.y + m_giu) * peso;
            for (int i = 0; i < Quante; i++) p[i].y += alza;
            Vector3 perno = piede + su * alza;
            float gradi = m_piega.magnitude * peso * pende;
            Vector3 asse = Vector3.Cross(su, m_piega);
            if (gradi > 0.01f)
            {
                asse = asse.normalized;
                Quaternion q = Attorno(asse, gradi);
                for (int i = 0; i < Quante; i++) { p[i] = perno + q * (p[i] - perno); r[i] = q * r[i]; }
                // busto e testa si raddrizzano in parte: chi frena butta indietro il bacino, non la faccia
                Gira(p, r, 1, Attorno(asse, -gradi * 0.15f));
                Gira(p, r, 3, Attorno(asse, -gradi * 0.25f));
                Gira(p, r, 4, Attorno(asse, -gradi * 0.3f));
            }

            // 2. i piedi: dove li vuole l'animazione, ma alla quota del suolo che hanno sotto
            float scende = 0f;
            for (int k = 0; k < 2; k++)
            {
                int g = k == 0 ? GambaD : GambaS;
                Vector3 dove = m_primaDove[k] = m_primaP[k];
                dove.y += (m_piede[k] - piede.y) * peso;
                m_poggia[k] = Appoggia(k, piede.y);
                // salendo il passo si accorcia e si poggia di pianta: la camminata in piano, di tacco e lontano, su un gradino alto pare un calcio
                float sale = Mathf.Clamp01((m_piede[k] - piede.y) * 5f) * peso;
                if (sale > 0f)
                {
                    float lontano = Vector3.Dot(dove - piede, avanti) - 0.15f;
                    if (lontano > 0f) dove -= avanti * (lontano * 0.6f * sale);
                    Vector3 scarpa = (m_primaPunta[k] - m_primaDove[k]).normalized, piana = new Vector3(scarpa.x, 0f, scarpa.z).normalized * 0.82f - su * 0.57f;
                    if (scarpa.y > piana.y) m_primaR[k] = Da(scarpa, Vector3.Lerp(scarpa, piana, sale * 0.8f)) * m_primaR[k];
                }
                if (m_indietro[k] > 0f)
                {
                    Vector3 verso = m_primaPunta[k] - m_primaDove[k];
                    verso.y = 0f;
                    dove -= verso.normalized * (m_indietro[k] * peso);
                }
                m_primaP[k] = dove;
                float lunga = Lunga(p, g), libera = Mathf.Max(lunga * 0.985f, Mathf.Min((m_primaP[k] - p[g]).magnitude, lunga * 0.999f));
                Vector3 d = p[g] - dove;
                float piano2 = d.x * d.x + d.z * d.z, appoggia = m_poggia[k];
                // la gamba che porta il peso non ci arriva: scende il bacino, non si stacca il piede
                if (appoggia > 0f) scende = Mathf.Max(scende, (d.y - Mathf.Sqrt(Mathf.Max(libera * libera - piano2, 0.01f))) * appoggia);
            }
            scende = Mathf.Min(scende, 0.25f) * peso;
            if (scende > 0f) for (int i = 0; i < Quante; i++) p[i].y -= scende;
            for (int k = 0; k < 2; k++)
            {
                int g = k == 0 ? GambaD : GambaS;
                Vector3 norma = k == 0 ? normaD : normaS;
                Quaternion storto = Quaternion.identity;
                float inclina = Mathf.Acos(Mathf.Clamp(norma.y, -1f, 1f)) * Mathf.Rad2Deg;
                if (inclina > 0.5f && inclina < 50f) storto = Attorno(Vector3.Cross(su, norma).normalized, Mathf.Min(inclina, 28f) * Appoggia(k, piede.y) * peso);
                Gamba(p, r, g, m_primaP[k], storto * m_primaR[k], avanti);
            }

            // 3. lo sguardo: comincia dal petto e finisce nella testa
            if (Mathf.Abs(m_testaG) + Mathf.Abs(m_testaA) > 0.05f)
                for (int i = 2; i <= 4; i++)
                {
                    float parte = (i == 2 ? 0.16f : i == 3 ? 0.34f : 0.5f) * peso;
                    Gira(p, r, i, Attorno(su, m_testaG * parte) * Attorno(destra, -m_testaA * parte));
                }
        }

        /// <summary>1 se in questo istante il piede dell'animazione sta a terra, 0 se è per aria.</summary>
        float Appoggia(int k, float quota)
        {
            float punta = m_primaPunta[k].y - quota;
            return 1f - Mathf.Clamp01((punta - 0.045f) / 0.07f);
        }

        static float Lunga(Vector3[] p, int g) => (p[g + 1] - p[g]).magnitude + (p[g + 2] - p[g + 1]).magnitude;

        /// <summary>Gira un osso sul posto, con tutto quello che ci è attaccato.</summary>
        static void Gira(Vector3[] p, Quaternion[] r, int osso, Quaternion q)
        {
            Vector3 c = p[osso];
            r[osso] = q * r[osso];
            for (int i = osso + 1; i < Quante; i++)
            {
                int su = s_padre[i];
                while (su > osso) su = s_padre[su];
                if (su != osso) continue;
                p[i] = c + q * (p[i] - c);
                r[i] = q * r[i];
            }
        }

        /// <summary>Anca, ginocchio e caviglia: il ginocchio resta dalla parte in cui l'animazione lo piega.</summary>
        static void Gamba(Vector3[] p, Quaternion[] r, int g, Vector3 dove, Quaternion piede, Vector3 avanti)
        {
            float l1 = (p[g + 1] - p[g]).magnitude, l2 = (p[g + 2] - p[g + 1]).magnitude;
            Vector3 v = dove - p[g];
            float d = Mathf.Clamp(v.magnitude, Mathf.Abs(l1 - l2) + 0.02f, (l1 + l2) * 0.999f);
            v = v.normalized;
            Vector3 fuori = Vector3.ProjectOnPlane(p[g + 1] - p[g], v);
            if (fuori.sqrMagnitude < 0.0004f) fuori += Vector3.ProjectOnPlane(avanti, v) * 0.02f;      // gamba quasi dritta: il ginocchio va avanti
            fuori = fuori.normalized;
            float x = (l1 * l1 - l2 * l2 + d * d) / (2f * d);
            Vector3 ginocchio = p[g] + v * x + fuori * Mathf.Sqrt(Mathf.Max(l1 * l1 - x * x, 0f));
            dove = p[g] + v * d;
            Gira(p, r, g, Da(p[g + 1] - p[g], ginocchio - p[g]));
            Gira(p, r, g + 1, Da(p[g + 2] - p[g + 1], dove - p[g + 1]));
            Gira(p, r, g + 2, piede * Opposta(r[g + 2]));
        }

        // Quaternion.AngleAxis, FromToRotation e Inverse chiamano il motore: queste no
        static Quaternion Opposta(Quaternion q) => new Quaternion(-q.x, -q.y, -q.z, q.w);

        static Quaternion Attorno(Vector3 asse, float gradi)
        {
            float m = gradi * Mathf.Deg2Rad * 0.5f, s = Mathf.Sin(m);
            return new Quaternion(asse.x * s, asse.y * s, asse.z * s, Mathf.Cos(m));
        }

        static Quaternion Da(Vector3 a, Vector3 b)
        {
            a = a.normalized; b = b.normalized;
            Vector3 c = Vector3.Cross(a, b);
            float w = 1f + Vector3.Dot(a, b);
            if (w < 0.0001f) return Quaternion.identity;
            float n = 1f / Mathf.Sqrt(c.sqrMagnitude + w * w);
            return new Quaternion(c.x * n, c.y * n, c.z * n, w * n);
        }
    }
}
