using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Un corpo che cade per conto suo (ragdoll): quattordici pezzi rigidi col loro peso, tenuti insieme da giunture che piegano solo fin dove piega una
    /// persona, e appoggiati a quello che trovano: suolo, gradini, muri, auto. Solo conti, niente scena: si provano con Tools/prova_fantoccio.py.
    /// Metodo: posizioni corrette tante volte al secondo (Müller 2020, "Detailed rigid body simulation with extended position based dynamics").
    /// Ogni pezzo ha x a destra, y verso l'alto e z in avanti come se la persona stesse dritta con le braccia giù: dritti, tutte le giunture sono a zero.
    /// </summary>
    public class FantoccioConti
    {
        /// <summary>Le ossa che si muovono, una per pezzo; il padre viene sempre prima.</summary>
        public static readonly string[] Ossa =
        {
            "DEF-hips", "DEF-spine.001", "DEF-spine.002", "DEF-neck", "DEF-upper_arm.R", "DEF-forearm.R", "DEF-upper_arm.L", "DEF-forearm.L",
            "DEF-thigh.R", "DEF-shin.R", "DEF-foot.R", "DEF-thigh.L", "DEF-shin.L", "DEF-foot.L"
        };
        /// <summary>Le ossa che servono solo a prendere le misure: testa, mani, nocche, punte dei piedi.</summary>
        public static readonly string[] Misure = { "DEF-head", "DEF-hand.R", "DEF-hand.L", "DEF-f_middle.01.R", "DEF-f_middle.01.L", "DEF-toe.R", "DEF-toe.L" };
        public const int Quanti = 14;
        public const int Bacino = 0, Torace = 2, Testa = 3;
        static readonly int[] Padre = { -1, 0, 1, 2, 2, 4, 2, 6, 0, 8, 9, 0, 11, 12 };
        static readonly float[] Peso = { 12f, 9f, 17f, 5f, 2.3f, 1.9f, 2.3f, 1.9f, 8.5f, 3.8f, 1.2f, 8.5f, 3.8f, 1.2f };

        // gradi attorno a x (in avanti e indietro), y (girato su sé stesso), z (di lato): da, a. Per la parte sinistra y e z si specchiano.
        static readonly Vector3[] Meno =
        {
            Vector3.zero, new Vector3(-14f, -14f, -14f), new Vector3(-16f, -18f, -16f), new Vector3(-38f, -50f, -32f),
            new Vector3(-150f, -60f, -12f), new Vector3(-140f, -40f, -3f), default, default,
            new Vector3(-112f, -25f, -14f), new Vector3(0f, -6f, -3f), new Vector3(-18f, -10f, -12f), default, default, default
        };
        static readonly Vector3[] Piu =
        {
            Vector3.zero, new Vector3(28f, 14f, 14f), new Vector3(30f, 18f, 16f), new Vector3(38f, 50f, 32f),
            new Vector3(45f, 70f, 115f), new Vector3(0f, 40f, 3f), default, default,
            new Vector3(14f, 30f, 42f), new Vector3(138f, 6f, 3f), new Vector3(42f, 10f, 12f), default, default, default
        };

        /// <summary>Che cosa c'è attorno a una palla: per ogni superficie vicina la norma, la quota (norma · punto) e a che velocità si muove. Dà quante ne ha scritte.</summary>
        public delegate int Attorno(Vector3 centro, float raggio, Vector3[] norma, float[] quota, Vector3[] velocita);
        public Attorno Tocca;

        struct Pezzo
        {
            public Vector3 x, v, w, px, lento;      // dove sta il suo centro, velocità, giro al secondo, dov'era; quanto è facile girarlo attorno a ogni asse
            public Quaternion q, pq;
            public float leggero;                   // uno diviso il peso
        }
        struct Palla
        {
            public int pezzo, piani;
            public Vector3 dove;
            public float raggio;
        }

        const float Passo = 1f / 480f, Attrito = 0.75f;
        const int PianiMax = 4, PalleMax = 32;

        readonly Pezzo[] m_p = new Pezzo[Quanti];
        readonly Vector3[] m_attacco = new Vector3[Quanti], m_sede = new Vector3[Quanti];       // la giuntura col padre, vista dal pezzo e dal padre
        readonly Quaternion[] m_osso = new Quaternion[Quanti], m_posa = new Quaternion[Quanti], m_lascia = new Quaternion[Quanti]; // dal pezzo al suo osso; com'era messo quando è cominciato
        readonly Vector3[] m_molle = new Vector3[Quanti];
        readonly float[] m_cede = new float[2];
        readonly Palla[] m_palle = new Palla[PalleMax];
        readonly Vector3[] m_norma = new Vector3[PalleMax * PianiMax], m_corre = new Vector3[PalleMax * PianiMax], m_n = new Vector3[PianiMax], m_vel = new Vector3[PianiMax];
        readonly float[] m_quota = new float[PalleMax * PianiMax], m_q = new float[PianiMax];
        int m_quante;
        Vector3 m_anche;
        float m_t, m_resto, m_quieto;
        bool m_morto;

        /// <summary>Non si muove più: si può smettere di fare conti.</summary>
        public bool Fermo { get; private set; }
        public float Tempo => m_t;
        /// <summary>Quanto va veloce il pezzo più veloce, m/s.</summary>
        public float Corre { get; private set; }

        static Vector3 Ortogonale(Vector3 v, Vector3 asse) => v - asse * Vector3.Dot(v, asse);
        static Quaternion Contrario(Quaternion q) => new Quaternion(-q.x, -q.y, -q.z, q.w);
        static Quaternion Pari(Quaternion q)
        {
            float n = 1f / Mathf.Sqrt(q.x * q.x + q.y * q.y + q.z * q.z + q.w * q.w);
            return new Quaternion(q.x * n, q.y * n, q.z * n, q.w * n);
        }
        /// <summary>Il giro di una rotazione: la direzione è l'asse, la lunghezza i radianti.</summary>
        static Vector3 Giro(Quaternion q)
        {
            float s = Mathf.Sqrt(q.x * q.x + q.y * q.y + q.z * q.z);
            if (s < 1e-7f) return Vector3.zero;
            float a = 2f * Mathf.Atan2(s, Mathf.Abs(q.w)) / s;
            if (q.w < 0f) a = -a;
            return new Vector3(q.x * a, q.y * a, q.z * a);
        }
        static Quaternion Da(Vector3 giro)
        {
            float a = giro.magnitude;
            if (a < 1e-7f) return new Quaternion(0f, 0f, 0f, 1f);
            float s = Mathf.Sin(a * 0.5f) / a;
            return new Quaternion(giro.x * s, giro.y * s, giro.z * s, Mathf.Cos(a * 0.5f));
        }
        /// <summary>La rotazione con y da quella parte e x il più vicino possibile a quell'altra.</summary>
        static Quaternion Assi(Vector3 y, Vector3 x)
        {
            y.Normalize();
            x = Ortogonale(x, y).normalized;
            Vector3 z = Vector3.Cross(x, y);
            float t = x.x + y.y + z.z;
            Quaternion q;
            if (t > 0f) { float s = Mathf.Sqrt(t + 1f) * 2f; q = new Quaternion((y.z - z.y) / s, (z.x - x.z) / s, (x.y - y.x) / s, s * 0.25f); }
            else if (x.x > y.y && x.x > z.z) { float s = Mathf.Sqrt(1f + x.x - y.y - z.z) * 2f; q = new Quaternion(s * 0.25f, (y.x + x.y) / s, (z.x + x.z) / s, (y.z - z.y) / s); }
            else if (y.y > z.z) { float s = Mathf.Sqrt(1f + y.y - x.x - z.z) * 2f; q = new Quaternion((y.x + x.y) / s, s * 0.25f, (z.y + y.z) / s, (z.x - x.z) / s); }
            else { float s = Mathf.Sqrt(1f + z.z - x.x - y.y) * 2f; q = new Quaternion((z.x + x.z) / s, (z.y + y.z) / s, s * 0.25f, (x.y - y.x) / s); }
            return Pari(q);
        }

        /// <summary>
        /// Comincia da come sta adesso. p, r: posizione e rotazione nel mondo delle ossa (Ossa); m: le posizioni delle altre (Misure); va: a che velocità
        /// si muoveva. morto: cede subito; se no si irrigidisce un po', come chi cade e se ne accorge. caso: un numero, perché due non cadano uguali.
        /// </summary>
        public void Comincia(Vector3[] p, Quaternion[] r, Vector3[] m, Vector3 va, bool morto, int caso = 1)
        {
            m_morto = morto;
            m_t = m_resto = m_quieto = 0f;
            Fermo = false;
            m_quante = 0;
            Vector3 su = p[3] - p[2], destra = p[4] - p[6], anche = p[8] - p[11];
            float scala = Mathf.Clamp((p[3] - p[0]).magnitude / 0.63f, 0.5f, 1.4f);

            Pezzo B(int i, Quaternion q, Vector3 centro, Vector3 misure)
            {
                // quanto è difficile girarlo: una scatola di quelle misure, mai troppo sottile se no trema
                float k = Peso[i] / 12f;
                misure = new Vector3(Mathf.Max(misure.x, 0.16f), Mathf.Max(misure.y, 0.16f), Mathf.Max(misure.z, 0.16f)) * scala;
                Vector3 d = new Vector3(misure.x * misure.x, misure.y * misure.y, misure.z * misure.z);
                m_osso[i] = Contrario(q) * r[i];
                m_attacco[i] = Contrario(q) * (p[i] - centro);
                return new Pezzo { x = centro, q = q, v = va, leggero = 1f / Peso[i], lento = new Vector3(1f / (k * (d.y + d.z)), 1f / (k * (d.x + d.z)), 1f / (k * (d.x + d.y))) };
            }

            m_p[0] = B(0, Assi(p[1] - p[0], anche), (p[0] + p[1]) * 0.5f, new Vector3(0.34f, 0.22f, 0.22f));
            m_p[1] = B(1, Assi(p[2] - p[1], anche.normalized + destra.normalized), (p[1] + p[2]) * 0.5f, new Vector3(0.32f, 0.18f, 0.22f));
            m_p[2] = B(2, Assi(su, destra), p[2] + su * 0.55f, new Vector3(0.38f, 0.34f, 0.24f));
            m_p[3] = B(3, m_p[2].q, m[0] + su.normalized * 0.09f * scala, new Vector3(0.16f, 0.26f, 0.20f));
            Vector3 dx = destra.normalized;
            for (int lato = 0; lato < 2; lato++)
            {
                int b = 4 + lato * 2, g = 8 + lato * 3;
                Vector3 mano = m[1 + lato], nocche = m[3 + lato], punta = m[5 + lato];
                // il gomito piega nel piano in cui è già un po' piegato; col braccio dritto, in avanti
                Vector3 omero = p[b] - p[b + 1], avambraccio = p[b + 1] - mano, piega = -Vector3.Cross(omero.normalized, avambraccio.normalized) + dx * 0.05f;
                m_p[b] = B(b, Assi(omero, piega), (p[b] + p[b + 1]) * 0.5f, new Vector3(0.1f, 0.28f, 0.1f));
                m_p[b + 1] = B(b + 1, Assi(avambraccio, piega), (p[b + 1] + nocche) * 0.5f, new Vector3(0.1f, 0.34f, 0.1f));
                // il ginocchio piega verso dove guarda il piede
                Vector3 coscia = p[g] - p[g + 1], stinco = p[g + 1] - p[g + 2], piede = punta - p[g + 2];
                Vector3 perno = Vector3.Cross(stinco.normalized, piede.normalized) + anche.normalized * 0.25f;
                m_p[g] = B(g, Assi(coscia, perno), (p[g] + p[g + 1]) * 0.5f, new Vector3(0.16f, 0.40f, 0.16f));
                m_p[g + 1] = B(g + 1, Assi(stinco, perno), (p[g + 1] + p[g + 2]) * 0.5f, new Vector3(0.12f, 0.40f, 0.12f));
                // dalla caviglia alle dita scende di 35 gradi anche a piede piatto
                Vector3 x = Ortogonale(perno, piede.normalized).normalized;
                Quaternion piatto = Da(x * (-35f * Mathf.Deg2Rad));
                m_p[g + 2] = B(g + 2, Assi(Vector3.Cross(piatto * piede.normalized, x), x), p[g + 2] + piede * 0.45f, new Vector3(0.1f, 0.1f, 0.25f));

                Metti(b + 1, p[b + 1], 0.050f * scala);                                   // gomito
                Metti(b + 1, mano, 0.036f * scala);                                       // polso
                Metti(b + 1, nocche + (nocche - mano) * 0.45f, 0.032f * scala);           // dita
                Metti(g + 1, p[g + 1] + (m_p[g + 1].q * Vector3.forward) * 0.005f, 0.066f * scala);      // ginocchio
                Metti(g + 1, p[g + 2] + stinco * 0.45f - (m_p[g + 1].q * Vector3.forward) * 0.015f, 0.062f * scala);    // polpaccio
                Vector3 giuPiede = -(m_p[g + 2].q * Vector3.up), avantiPiede = m_p[g + 2].q * Vector3.forward;
                Metti(g + 2, p[g + 2] + (giuPiede * 0.088f - avantiPiede * 0.035f) * scala, 0.040f * scala);              // tallone
                Metti(g + 2, punta + avantiPiede * 0.050f * scala, 0.030f * scala);                                      // punta
                Metti(b, p[b] - dx * (lato == 0 ? 0.035f : -0.035f) * scala, 0.084f * scala);      // spalla
            }
            Vector3 zb = m_p[0].q * Vector3.forward, xb = m_p[0].q * Vector3.right, yb = m_p[0].q * Vector3.up;
            Vector3 zt = m_p[2].q * Vector3.forward, xt = m_p[2].q * Vector3.right;
            Metti(0, p[0] + (xb * 0.072f + zb * 0.006f - yb * 0.02f) * scala, 0.125f * scala);
            Metti(0, p[0] + (-xb * 0.072f + zb * 0.006f - yb * 0.02f) * scala, 0.125f * scala);
            Metti(1, (p[1] + p[2]) * 0.5f + m_p[1].q * Vector3.forward * 0.014f * scala, 0.136f * scala);
            Metti(2, p[2] + su * 0.42f + (zt * 0.012f + xt * 0.065f) * scala, 0.127f * scala);
            Metti(2, p[2] + su * 0.42f + (zt * 0.012f - xt * 0.065f) * scala, 0.127f * scala);
            Metti(3, m[0] + (su.normalized * 0.117f + zt * 0.015f) * scala, 0.116f * scala);
            Metti(2, p[2] + su * 0.80f - zt * 0.008f * scala, 0.110f * scala);           // fra le scapole

            m_anche = Contrario(m_p[0].q) * (p[0] - m_p[0].x);
            for (int i = 1; i < Quanti; i++)
            {
                int k = Padre[i];
                m_sede[i] = Contrario(m_p[k].q) * (p[i] - m_p[k].x);
                m_posa[i] = Contrario(m_p[k].q) * m_p[i].q;
            }
            // dove vanno da sole le giunture quando si lascia andare: mai tutto dritto, mai uguale dalle due parti
            var dado = new System.Random(caso);
            float Tra(float da, float a) => da + (float)dado.NextDouble() * (a - da);
            m_molle[1] = new Vector3(Tra(-4f, 10f), Tra(-10f, 10f), Tra(-8f, 8f));
            m_molle[2] = new Vector3(Tra(-4f, 10f), Tra(-12f, 12f), Tra(-8f, 8f));
            m_molle[3] = new Vector3(Tra(-10f, 20f), Tra(-45f, 45f), Tra(-15f, 15f));
            bool qualeGamba = dado.NextDouble() < 0.5;
            for (int lato = 0; lato < 2; lato++)
            {
                float s = lato == 0 ? 1f : -1f;
                bool piega = (lato == 0) == qualeGamba;                 // una gamba si piega più dell'altra
                int b = 4 + lato * 2, g = 8 + lato * 3;
                m_molle[b] = new Vector3(Tra(-35f, 15f), s * Tra(-20f, 40f), s * Tra(18f, 70f));
                m_molle[b + 1] = new Vector3(Tra(-75f, -20f), 0f, 0f);
                m_molle[g] = new Vector3(piega ? Tra(-50f, -25f) : Tra(-15f, 0f), s * Tra(8f, 28f), s * Tra(8f, 30f));
                m_molle[g + 1] = new Vector3(piega ? Tra(50f, 85f) : Tra(8f, 30f), 0f, 0f);
                m_molle[g + 2] = new Vector3(Tra(12f, 32f), 0f, 0f);
                m_cede[lato] = piega ? 1.25f : 0.75f;
            }
            for (int i = 1; i < Quanti; i++) m_lascia[i] = Da(m_molle[i] * Mathf.Deg2Rad);
        }

        void Metti(int pezzo, Vector3 dove, float raggio) =>
            m_palle[m_quante++] = new Palla { pezzo = pezzo, dove = Contrario(m_p[pezzo].q) * (dove - m_p[pezzo].x), raggio = raggio };

        /// <summary>Un colpo in un punto del mondo: kg per m/s. Muove soprattutto il pezzo più vicino.</summary>
        public void Colpo(Vector3 punto, Vector3 spinta)
        {
            int chi = 0;
            float meno = float.MaxValue;
            for (int i = 0; i < Quanti; i++) { float d = (m_p[i].x - punto).sqrMagnitude; if (d < meno) { meno = d; chi = i; } }
            // un pezzo leggero non prende tutto da solo: il resto va al busto
            float suo = Mathf.Min(1f, Peso[chi] / 12f);
            Urta(chi, punto, spinta * suo);
            if (suo < 1f) Urta(Torace, m_p[Torace].x, spinta * (1f - suo));
            Sveglia();
        }
        void Urta(int i, Vector3 punto, Vector3 spinta)
        {
            m_p[i].v += spinta * m_p[i].leggero;
            m_p[i].w += Gira(i, Vector3.Cross(punto - m_p[i].x, spinta)) * 0.6f;
        }

        /// <summary>Lo prende un mezzo: le gambe partono alla sua velocità, il busto resta indietro e ci si rovescia sopra.</summary>
        public void Investito(Vector3 velocita, float suolo)
        {
            for (int i = 0; i < Quanti; i++)
            {
                float alto = Mathf.Clamp01((m_p[i].x.y - suolo - 0.35f) / 1.1f);
                m_p[i].v = Vector3.Lerp(m_p[i].v, velocita, Mathf.Lerp(0.95f, 0.5f, alto)) + Vector3.up * (velocita.magnitude * Mathf.Lerp(0.22f, 0.12f, alto));
            }
            Sveglia();
        }

        /// <summary>Uno scoppio: via da lì, tutto insieme, e un po' in su.</summary>
        public void Scoppio(Vector3 da, float velocita)
        {
            for (int i = 0; i < Quanti; i++)
            {
                Vector3 d = m_p[i].x - da;
                m_p[i].v += (d.normalized + Vector3.up * 0.45f) * (velocita / (1f + d.magnitude * 0.12f));
            }
            Sveglia();
        }

        /// <summary>Era vivo e cadeva: adesso si lascia andare del tutto.</summary>
        public void Muore() { m_morto = true; m_t = Mathf.Max(m_t, 0.3f); Sveglia(); }

        public void Sveglia() { Fermo = false; m_quieto = 0f; }

        /// <summary>Un fotogramma.</summary>
        public void Avanza(float dt)
        {
            if (Fermo) return;
            dt = Mathf.Min(dt, 0.05f);
            Guardati(dt);
            m_resto += dt;
            for (float t = 0f; m_resto >= Passo; m_resto -= Passo, t += Passo) Scatto(Passo, t);
            m_t += dt;
            Corre = 0f;
            for (int i = 0; i < Quanti; i++) Corre = Mathf.Max(Corre, m_p[i].v.magnitude + m_p[i].w.magnitude * 0.1f);
            m_quieto = Corre < 0.22f ? m_quieto + dt : 0f;
            if (m_quieto > 0.35f) Fermo = true;
        }

        /// <summary>Le superfici vicine a ogni palla, una volta a fotogramma: per quello che dura sono piani.</summary>
        void Guardati(float dt)
        {
            for (int i = 0; i < m_quante; i++)
            {
                ref var b = ref m_palle[i];
                ref var p = ref m_p[b.pezzo];
                Vector3 c = p.x + p.q * b.dove;
                int n = Tocca != null ? Mathf.Min(Tocca(c, b.raggio + 0.04f + p.v.magnitude * dt * 1.3f, m_n, m_q, m_vel), PianiMax) : 0;
                b.piani = n;
                for (int k = 0; k < n; k++) { m_norma[i * PianiMax + k] = m_n[k]; m_quota[i * PianiMax + k] = m_q[k]; m_corre[i * PianiMax + k] = m_vel[k]; }
            }
        }

        // quanto gira un pezzo per una torsione data
        Vector3 Gira(int i, Vector3 torsione)
        {
            Vector3 l = Contrario(m_p[i].q) * torsione;
            return m_p[i].q * new Vector3(l.x * m_p[i].lento.x, l.y * m_p[i].lento.y, l.z * m_p[i].lento.z);
        }
        void Ruota(int i, Vector3 torsione)
        {
            Vector3 w = Gira(i, torsione);
            float a = w.magnitude;
            if (a > 0.5f) w *= 0.5f / a;
            m_p[i].q = Pari(Da(w) * m_p[i].q);
        }
        float Molle(int i, Vector3 r, Vector3 n) { Vector3 c = Vector3.Cross(r, n); return m_p[i].leggero + Vector3.Dot(c, Gira(i, c)); }

        /// <summary>Gira il figlio di e rispetto al padre, ognuno per quanto pesa. cede: 0 subito, di più piano piano.</summary>
        void Piega(int padre, int figlio, Vector3 e, float cede)
        {
            float a = e.magnitude;
            if (a < 1e-6f) return;
            Vector3 n = e / a;
            float w = Vector3.Dot(n, Gira(padre, n)) + Vector3.Dot(n, Gira(figlio, n));
            n *= a / (w + cede);
            Ruota(figlio, n);
            Ruota(padre, -n);
        }

        void Scatto(float h, float dentro)
        {
            for (int i = 0; i < Quanti; i++)
            {
                ref var p = ref m_p[i];
                p.px = p.x;
                p.pq = p.q;
                p.v.y -= 9.81f * h;
                p.x += p.v * h;
                p.q = Pari(Da(p.w * h) * p.q);
            }

            // i muscoli: all'inizio tengono la posa, poi mollano; chi è vivo resta un po' più duro
            float t = m_t + dentro, duro = m_morto ? 70f * Mathf.Exp(-t / 0.14f) + 2.5f : 110f * Mathf.Exp(-t / 0.28f) + 7f;
            const float molla = 0.7f;
            for (int i = 1; i < Quanti; i++)
            {
                int k = Padre[i];
                Quaternion r = Contrario(m_p[k].q) * m_p[i].q, posa = t < molla ? m_posa[i] : m_lascia[i];
                bool coscia = i == 8 || i == 11, stinco = i == 9 || i == 12;
                if (t < molla && (coscia || stinco))                    // le ginocchia cedono: non cade come un palo
                    posa = posa * Da(new Vector3((stinco ? 62f : -34f) * Mathf.Deg2Rad * m_cede[i < 11 ? 0 : 1] * Mathf.Min(1f, t / 0.25f), 0f, 0f));
                float forza = duro * (i <= 3 ? 1.3f : stinco || coscia ? 0.9f : 0.35f) + (t < molla && (coscia || stinco) ? 22f : 0f);
                // una gamba alzata non resta in equilibrio per aria: i tessuti la riportano giù, e il ginocchio si piega
                if (t >= molla && (coscia || stinco)) forza += (coscia ? 48f : 12f) * Mathf.Min(1f, (t - molla) / 0.4f);
                Piega(k, i, m_p[k].q * Giro(posa * Contrario(r)), 1f / (forza * h * h));
            }

            for (int i = 1; i < Quanti; i++)
            {
                int k = Padre[i];
                // le giunture non si staccano
                Vector3 ra = m_p[k].q * m_sede[i], rb = m_p[i].q * m_attacco[i], d = m_p[k].x + ra - m_p[i].x - rb;
                float c = d.magnitude;
                if (c > 1e-6f)
                {
                    Vector3 n = d / c, f = n * (c / (Molle(k, ra, n) + Molle(i, rb, n)));
                    m_p[k].x -= f * m_p[k].leggero;
                    m_p[i].x += f * m_p[i].leggero;
                    Ruota(k, -Vector3.Cross(ra, f));
                    Ruota(i, Vector3.Cross(rb, f));
                }
                // e non piegano oltre
                Quaternion r = Contrario(m_p[k].q) * m_p[i].q;
                Vector3 g = Giro(r) * Mathf.Rad2Deg, da, a;
                bool sinistra = i == 6 || i == 7 || i >= 11;
                int come = i == 6 || i == 7 ? i - 2 : i >= 11 ? i - 3 : i;
                da = Meno[come];
                a = Piu[come];
                if (sinistra) { float y = da.y, z = da.z; da.y = -a.y; da.z = -a.z; a.y = -y; a.z = -z; }
                Vector3 entro = new Vector3(Mathf.Clamp(g.x, da.x, a.x), Mathf.Clamp(g.y, da.y, a.y), Mathf.Clamp(g.z, da.z, a.z));
                if ((entro - g).sqrMagnitude > 1e-6f) Piega(k, i, m_p[k].q * Giro(Da(entro * Mathf.Deg2Rad) * Contrario(r)), 1f / (4000f * h * h));
            }

            Addosso();

            for (int i = 0; i < m_quante; i++)
            {
                ref var b = ref m_palle[i];
                for (int k = 0; k < b.piani; k++)
                {
                    int j = i * PianiMax + k, chi = b.pezzo;
                    Vector3 n = m_norma[j], r = m_p[chi].q * b.dove, corre = m_corre[j];
                    float dentroDi = m_quota[j] + Vector3.Dot(n, corre) * (dentro + h) + b.raggio - Vector3.Dot(n, m_p[chi].x + r);
                    if (dentroDi <= 0f) continue;
                    dentroDi = Mathf.Min(dentroDi, 2.5f * h + 0.0015f);           // se ci si trova già molto dentro ne esce in fretta, ma non di botto
                    Vector3 sotto = r - n * b.raggio;
                    float l = dentroDi / Molle(chi, sotto, n);
                    Sposta(chi, sotto, n * l);
                    // l'attrito: quanto è scivolato in questo scatto, al massimo quanto preme
                    Vector3 prima = m_p[chi].px + m_p[chi].pq * (Contrario(m_p[chi].q) * sotto), scivola = Ortogonale(m_p[chi].x + sotto - prima - corre * h, n);
                    float s = scivola.magnitude;
                    if (s < 1e-7f) continue;
                    Vector3 t1 = scivola / s;
                    Sposta(chi, sotto, t1 * -Mathf.Min(s / Molle(chi, sotto, t1), Attrito * l));
                }
            }

            float aria = Mathf.Exp(-0.15f * h), molle = Mathf.Exp(-1.2f * h);
            for (int i = 0; i < Quanti; i++)
            {
                ref var p = ref m_p[i];
                p.v = (p.x - p.px) / h * aria;
                p.w = Giro(p.q * Contrario(p.pq)) / h * molle;
                float v = p.v.magnitude, w = p.w.magnitude;
                if (v > 32f) p.v *= 32f / v;
                if (w > 26f) p.w *= 26f / w;
            }
            // carne e muscoli frenano le giunture, se no il corpo sembra di gomma
            float frena = 1f - Mathf.Exp(-(m_morto ? 7f : 10f) * h);
            for (int i = 1; i < Quanti; i++)
            {
                int k = Padre[i];
                Vector3 d = m_p[i].w - m_p[k].w;
                float peso = Peso[i] / (Peso[i] + Peso[k]);
                m_p[i].w -= d * (frena * (1f - peso));
                m_p[k].w += d * (frena * peso);
            }
        }

        void Sposta(int i, Vector3 r, Vector3 f)
        {
            m_p[i].x += f * m_p[i].leggero;
            Ruota(i, Vector3.Cross(r, f));
        }

        // le palle che si toccano fra loro: mani e avambracci col busto e con le gambe, una gamba con l'altra. Otto per lato, poi bacino, pancia, petto, testa
        const int PerLato = 8, Bacini = 16, Pancia = 18, Petti = 19;
        void Addosso()
        {
            for (int lato = 0; lato < 2; lato++)
            {
                int a = lato * PerLato;
                for (int k = a; k < a + 3; k++)
                {
                    for (int j = Bacini; j <= Petti + 2; j++) Scosta(k, j);
                    Scosta(k, 3);
                    Scosta(k, PerLato + 3);
                }
            }
            for (int i = 3; i < 7; i++) for (int j = PerLato + 3; j < PerLato + 7; j++) Scosta(i, j);
        }
        void Scosta(int i, int j)
        {
            ref var a = ref m_palle[i];
            ref var b = ref m_palle[j];
            Vector3 ra = m_p[a.pezzo].q * a.dove, rb = m_p[b.pezzo].q * b.dove, d = m_p[a.pezzo].x + ra - m_p[b.pezzo].x - rb;
            float insieme = (a.raggio + b.raggio) * 0.92f, q = d.sqrMagnitude;
            if (q >= insieme * insieme || q < 1e-8f) return;
            q = Mathf.Sqrt(q);
            Vector3 n = d / q, f = n * (Mathf.Min(insieme - q, 0.003f) / (Molle(a.pezzo, ra, n) + Molle(b.pezzo, rb, n)));
            Sposta(a.pezzo, ra, f);
            Sposta(b.pezzo, rb, -f);
        }

        /// <summary>Dove stanno le anche e come sono girate le ossa adesso.</summary>
        public Vector3 Posa(Quaternion[] r)
        {
            for (int i = 0; i < Quanti; i++) r[i] = m_p[i].q * m_osso[i];
            return m_p[0].x + m_p[0].q * m_anche;
        }

        /// <summary>Dove sta un pezzo.</summary>
        public Vector3 Dove(int i) => m_p[i].x;
        /// <summary>A pancia in su? E da che parte sta la testa rispetto al bacino.</summary>
        public bool Supino(out Vector3 testa)
        {
            testa = m_p[Torace].x - m_p[Bacino].x;
            testa.y = 0f;
            return (m_p[Torace].q * Vector3.forward).y + (m_p[Bacino].q * Vector3.forward).y > 0f;
        }
    }
}
