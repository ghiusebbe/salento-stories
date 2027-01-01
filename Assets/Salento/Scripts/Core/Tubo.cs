using System;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Il tubo del naspo: gomma semirigida, che pesa, non si piega oltre un certo raggio, striscia sul bordo del vano e si posa a terra.
    /// Una fila di punti ogni otto centimetri: il primo lascia il rullo, l'ultimo sta dietro la lancia, uno può stare nella mano che tira.
    /// Quando si tende ne esce altro dal rullo. Quello già posato per strada resta fermo dov'è: chi cammina se lo lascia dietro, e quando
    /// ripassa di lì i giri fatti si raccolgono. Solo conti, niente scena: Tools/prende_lancia.py fa girare questo stesso codice per
    /// l'anteprima. Lo usa Core/Lancia.cs.
    /// </summary>
    public sealed class Tubo
    {
        /// <summary>Dov'è l'autopompa: origine e assi (x a destra, y su, z verso il muso).</summary>
        public struct Mezzo
        {
            public Vector3 O, X, Y, Z;
            public Vector3 Dentro(Vector3 p) { p -= O; return new Vector3(Vector3.Dot(p, X), Vector3.Dot(p, Y), Vector3.Dot(p, Z)); }
            public Vector3 Verso(Vector3 v) => X * v.x + Y * v.y + Z * v.z;
            public Vector3 Fuori(Vector3 p) => O + Verso(p);
        }

        public const float Raggio = 0.017f;             // del tubo
        public const float Passo = 0.08f;
        /// <summary>I metri che pendono fuori dal rullo con la lancia sul suo gancio.</summary>
        public const float Riposo = 0.74f;
        const float Curva = 0.15f;                      // il raggio sotto cui la gomma non si piega
        const float Molla = 0.10f;                      // quanto tende a raddrizzarsi
        const float Lungo = 60f;                        // tutto il tubo che c'è sul rullo
        const float Lasco = 0.06f;                      // quello in più che chi cammina si tiene dietro
        const float Vivo = 1.7f;                        // i metri dietro la lancia che non si addormentano mai
        const int Giri = 16;

        // il rullo e il mezzo, in metri sul mezzo (Modelli/officina/autopompa_misure.py)
        /// <summary>L'asse del rullo, dove sta il tubo che esce.</summary>
        public static readonly Vector3 Rullo = new Vector3(-0.900f, 1.095f, -2.83f);
        /// <summary>Il raggio del tubo avvolto.</summary>
        public const float Avvolto = 0.175f;
        const float Fianco = 1.235f, Muso = 3.90f, Coda = -3.84f, Bordo = 0.842f, Rullino = 0.886f, Serranda = 1.178f, VanoDa = -3.655f, VanoA = -2.455f;

        Vector3[] m_p = new Vector3[64], m_q = new Vector3[64];
        float[] m_l = new float[64], m_suolo = new float[64];           // lunghezza a riposo fino al punto dopo; quota della terra sotto
        Vector3[] m_visto = new Vector3[64];                            // dove si è guardata la terra
        byte[] m_quieto = new byte[64];                                 // da quanto non si muove: oltre Dorme resta lì
        const byte Dorme = 40;
        int m_n, m_mano = -1;
        float m_h = 1f / 90f, m_angolo;
        Vector3 m_coda, m_verso, m_presa, m_tira;     // m_presa insegue la mano, m_tira: non la raggiunge di scatto
        bool m_nato, m_scorre;
        int m_sveglio;                                  // fin qui si sta raccogliendo: non si riaddormenta

        public int Punti => m_n;
        public Vector3 Punto(int i) => m_p[i];
        /// <summary>I metri fuori dal rullo.</summary>
        public float Steso { get; private set; }
        /// <summary>A che punto del giro il tubo lascia il rullo: 0 davanti, pi/2 in cima.</summary>
        public float Angolo => m_angolo;
        /// <summary>La quota della terra in un punto; senza, è quella di chi porta la lancia.</summary>
        public Func<Vector3, float, float> Terra;

        /// <summary>Un punto sul giro del tubo avvolto.</summary>
        public static Vector3 SulRullo(float angolo, float raggio) => Rullo + new Vector3(-Mathf.Cos(angolo) * raggio, Mathf.Sin(angolo) * raggio, 0f);

        /// <summary>Appeso fra il rullo e la coda della lancia, che è ancora sul suo gancio.</summary>
        public void Nasce(Mezzo auto, Vector3 coda, Vector3 verso)
        {
            Vector3 a = SulRullo(0f, Avvolto), b = auto.Dentro(coda);
            m_n = Mathf.RoundToInt(Riposo / Passo) + 1;
            for (int i = 0; i < m_n; i++)
            {
                float u = i / (m_n - 1f);
                Vector3 p = Vector3.Lerp(a, b, u) - Vector3.up * (0.95f * u * (1f - u));
                m_p[i] = m_q[i] = auto.Fuori(p);
                m_l[i] = Riposo / (m_n - 1);
                m_suolo[i] = float.NaN;
                m_quieto[i] = 0;
            }
            m_angolo = 0f;
            m_mano = -1;
            m_coda = coda;
            m_verso = verso;
            Steso = Riposo;
            m_nato = true;
        }

        /// <summary>La mano che tira: prende il punto del tubo che ha più vicino e se lo porta dietro; se scorre, il tubo le passa dentro.</summary>
        public void Afferra(Vector3 mano, bool scorre)
        {
            m_tira = mano;
            m_scorre = scorre;
            if (m_mano >= 0) return;
            float meglio = float.MaxValue;
            for (int i = 1; i < m_n - 2; i++)
            {
                float d = (m_p[i] - mano).sqrMagnitude;
                if (d < meglio) { meglio = d; m_mano = i; }
            }
            if (m_mano >= 0) m_presa = m_p[m_mano];
        }

        public void Lascia() { m_mano = -1; }

        /// <summary>La mano scorre: tiene sempre il punto che le è più vicino.</summary>
        void Scorri()
        {
            while (m_mano > 1 && (m_p[m_mano - 1] - m_presa).sqrMagnitude < (m_p[m_mano] - m_presa).sqrMagnitude) m_mano--;
            while (m_mano < m_n - 3 && (m_p[m_mano + 1] - m_presa).sqrMagnitude < (m_p[m_mano] - m_presa).sqrMagnitude) m_mano++;
        }

        /// <summary>Va avanti di dt. coda, verso: dove il tubo entra nella lancia, e da che parte guarda la lancia; piedi: di chi la porta;
        /// cammina: il tubo già per terra resta lì (se no viene tutto dal rullo).</summary>
        public void Muovi(float dt, Mezzo auto, Vector3 coda, Vector3 verso, Vector3 piedi, bool cammina)
        {
            if (!m_nato) Nasce(auto, coda, verso);
            dt = Mathf.Min(dt, 0.066f);
            if (dt <= 0f) return;
            int passi = Mathf.Clamp(Mathf.CeilToInt(dt * 90f - 0.01f), 1, 5);
            float h = dt / passi;
            Vector3 c0 = m_coda, v0 = m_verso;
            for (int k = 1; k <= passi; k++)
            {
                m_coda = Vector3.Lerp(c0, coda, (float)k / passi);
                m_verso = Vector3.Lerp(v0, verso, (float)k / passi).normalized;
                if (m_mano >= 0) m_presa = Vector3.MoveTowards(m_presa, m_tira, Mathf.Max(2.5f * h, (m_presa - m_tira).magnitude * 0.35f));
                if (m_mano >= 0 && m_scorre) Scorri();
                Passa(h, auto, piedi, cammina);
            }
            float metri = 0f;
            for (int i = 0; i < m_n - 1; i++) metri += m_l[i];
            Steso = metri;
        }

        /// <summary>Il rullo ne tira dentro, fino a lasciarne fuori tanti metri.</summary>
        public void Riavvolge(float metri)
        {
            for (int i = 0; i < m_n; i++) m_quieto[i] = 0;
            float di = Steso - metri;
            if (di > 0f) { Accorcia(0, di); Steso = metri; }
        }

        void Passa(float h, Mezzo auto, Vector3 piedi, bool cammina)
        {
            // da dove lascia il rullo: la tangente verso i primi punti, da sopra
            Vector3 t = auto.Dentro(m_p[Mathf.Min(3, m_n - 1)]) - Rullo;
            float e = -t.x, d = Mathf.Max(Avvolto * 1.02f, Mathf.Sqrt(e * e + t.y * t.y));
            float angolo = Mathf.Clamp(Mathf.Atan2(t.y, e) + Mathf.Acos(Avvolto / d), -0.35f, 1.7f);
            m_angolo += (angolo - m_angolo) * Mathf.Min(1f, h * 12f);
            Vector3 a = auto.Fuori(SulRullo(m_angolo, Avvolto)), esce = auto.Verso(new Vector3(-Mathf.Sin(m_angolo), -Mathf.Cos(m_angolo), 0f));

            float ritmo = h / m_h;
            m_h = h;
            for (int i = 1; i < m_n - 1; i++)
            {
                if (m_quieto[i] >= Dorme) continue;
                Vector3 v = (m_p[i] - m_q[i]) * (ritmo * 0.975f);
                if (v.sqrMagnitude > 0.0225f) v = v.normalized * 0.15f;
                m_q[i] = m_p[i];
                m_p[i] += v + Vector3.down * (9.8f * h * h);
            }
            m_p[0] = m_q[0] = a;
            m_p[m_n - 1] = m_q[m_n - 1] = m_coda;

            for (int g = 0; g < Giri; g++)
            {
                if (m_mano >= 0) m_p[m_mano] = m_presa;
                // le lunghezze, una volta da un capo e una dall'altro
                for (int j = 0; j < m_n - 1; j++)
                {
                    int i = (g & 1) == 0 ? j : m_n - 2 - j;
                    float pa = Peso(i), pb = Peso(i + 1);
                    if (pa + pb <= 0f) continue;
                    Vector3 r = m_p[i + 1] - m_p[i];
                    float lungo = Mathf.Max(r.magnitude, 1e-5f);
                    r *= (lungo - m_l[i]) / (lungo * (pa + pb));
                    m_p[i] += r * pa;
                    m_p[i + 1] -= r * pb;
                }
                // le curve: un po' si raddrizza sempre, e più stretta di così non si piega; ai due capi comanda da dove esce
                for (int i = 0; i < m_n; i++)
                {
                    bool primo = i == 0, ultimo = i == m_n - 1;
                    Vector3 p0 = primo ? a - esce * Passo : m_p[i - 1], p1 = ultimo ? m_coda + m_verso * Passo : m_p[i + 1];
                    float l0 = primo ? Passo : m_l[i - 1], l1 = ultimo ? Passo : m_l[i];
                    float w0 = primo ? 0f : Peso(i - 1), w = Peso(i), w1 = ultimo ? 0f : Peso(i + 1);
                    float u = l0 / (l0 + l1), somma = w + w0 * (1f - u) * (1f - u) + w1 * u * u;
                    if (somma <= 0f) continue;
                    Vector3 gobba = m_p[i] - Vector3.Lerp(p0, p1, u);
                    float alta = gobba.magnitude, max = l0 * l1 / (2f * Curva);
                    if (alta < 1e-5f) continue;
                    float via = alta > max ? alta - max * (1f - Molla) : alta * Molla;
                    gobba *= via / (alta * somma);
                    if (w > 0f) m_p[i] -= gobba * w;
                    if (w0 > 0f) m_p[i - 1] += gobba * (w0 * (1f - u));
                    if (w1 > 0f) m_p[i + 1] += gobba * (w1 * u);
                }
                if ((g & 1) == 1) Urta(auto, piedi, g == Giri - 1);
            }
            if (m_mano >= 0) m_p[m_mano] = m_presa;

            for (int i = 1; i < m_n - 1; i++)
                if (m_quieto[i] < Dorme) m_quieto[i] = (m_p[i] - m_q[i]).sqrMagnitude < 1e-7f * ritmo + 4e-8f && Posato(i) && Morbido(i) ? (byte)(m_quieto[i] + 1) : (byte)0;
            Misura(h, piedi, cammina, a);
        }

        float m_corsa = float.MaxValue;                 // quant'era lontana dal rullo la mano che tira

        float Fuori(int da, int a)
        {
            float metri = 0f;
            for (int i = da; i < a; i++) metri += m_l[i];
            return metri;
        }

        /// <summary>Un po' verso la linea fra i due vicini: si può ripetere quanto si vuole, non scappa mai.</summary>
        void Distendi(int i, float quanto)
        {
            Vector3 p = Vector3.Lerp(m_p[i], (m_p[i - 1] + m_p[i + 1]) * 0.5f, quanto);
            if (!float.IsNaN(m_suolo[i])) p.y = Mathf.Max(p.y, m_suolo[i] + Raggio);
            m_p[i] = m_q[i] = p;
        }

        /// <summary>Qui piega più di quanto la gomma lasci.</summary>
        bool Stretto(int k)
        {
            Vector3 a = m_p[k] - m_p[k - 1], b = m_p[k + 1] - m_p[k];
            float l0 = a.magnitude, l1 = b.magnitude;
            return Vector3.Angle(a, b) * Mathf.Deg2Rad * Curva > (l0 + l1) * 0.6f;
        }

        /// <summary>Qui e accanto la curva è abbastanza larga da poterla lasciare così: una piega stretta non si addormenta.</summary>
        bool Morbido(int i) => !Stretto(i) && (i < 2 || !Stretto(i - 1)) && (i > m_n - 3 || !Stretto(i + 1));

        bool ATerra(int i) => m_p[i].y < m_suolo[i] + Raggio + 0.012f;

        /// <summary>È per terra, e i vicini pure: dove sta ancora scendendo dal mezzo si muove sempre.</summary>
        bool Posato(int i) => i > 1 && i < m_n - 2 && ATerra(i - 1) && ATerra(i) && ATerra(i + 1);

        float Peso(int i) => i <= 0 || i >= m_n - 1 || i == m_mano || m_quieto[i] >= Dorme ? 0f : 1f;

        /// <summary>Terra, fianco del mezzo e gambe di chi lo porta.</summary>
        void Urta(Mezzo auto, Vector3 piedi, bool striscia)
        {
            bool riposta = auto.Dentro(m_coda).x > -Serranda + 0.03f;            // la lancia è nella forcella: sta tutto dietro la serranda
            for (int i = 1; i < m_n - 1; i++)
            {
                if (Peso(i) <= 0f) continue;
                Vector3 p = m_p[i];
                // le gambe: non ci passa in mezzo
                Vector3 q = p - piedi;
                float alto = q.y;
                q.y = 0f;
                float lontano = q.magnitude;
                const float gamba = 0.20f;
                if (alto < 0.95f && lontano < gamba && i < m_n - 2) p += (lontano > 0.01f ? q / lontano : Vector3.right) * (gamba - lontano);

                // il mezzo: dentro il vano ci si sta, sotto il bordo no
                Vector3 m = auto.Dentro(p);
                const float r = Raggio;
                if (m.x > -Fianco - r && m.x < Fianco + r && m.z < Muso + r && m.z > Coda - r && m.y < 3f)
                {
                    bool vano = m.z > VanoDa && m.z < VanoA && m.x < 0f;
                    if (vano && riposta && m.x < -Serranda) { m.x = -Serranda; p = auto.Fuori(m); }
                    float su = vano ? (m.x < -1.13f ? Rullino : Bordo) + r - m.y : 9f;
                    if (su > 0f)
                    {
                        float sx = m.x + Fianco + r, dx = Fianco + r - m.x, av = Muso + r - m.z, di = m.z - Coda + r;
                        float min = Mathf.Min(su, Mathf.Min(Mathf.Min(sx, dx), Mathf.Min(av, di)));
                        if (min == su) m.y += su;
                        else if (min == sx) m.x -= sx;
                        else if (min == dx) m.x += dx;
                        else if (min == av) m.z += av;
                        else m.z -= di;
                        p = auto.Fuori(m);
                    }
                }

                // la terra, che frena
                if (float.IsNaN(m_suolo[i]) || Mathf.Abs(p.x - m_visto[i].x) + Mathf.Abs(p.z - m_visto[i].z) > 0.3f)
                {
                    m_suolo[i] = Terra != null ? Terra(p, piedi.y) : piedi.y;
                    m_visto[i] = p;
                }
                float giu = m_suolo[i] + r;
                if (p.y < giu + 0.002f)
                {
                    p.y = Mathf.Max(p.y, giu);
                    if (striscia) { p.x = Mathf.Lerp(p.x, m_q[i].x, 0.45f); p.z = Mathf.Lerp(p.z, m_q[i].z, 0.45f); m_q[i].y = p.y; }
                }
                m_p[i] = p;
            }
        }

        /// <summary>Quanto ce ne vuole: dal rullo finché lo si tira di lì, poi da dove è posato; i giri di chi è tornato indietro si raccolgono.</summary>
        void Misura(float h, Vector3 piedi, bool cammina, Vector3 a)
        {
            float tutto = 0f;
            for (int i = 0; i < m_n - 1; i++) tutto += m_l[i];
            int sta = 0;                                                // l'ultimo che dorme
            if (cammina) for (int i = m_n - 2; i > 0 && sta == 0; i--) if (m_quieto[i] >= Dorme) sta = i;

            // quello posato, se gli è rimasta una piega, la distende piano da solo
            for (int i = 1; i <= sta; i++)
            {
                if (!Stretto(i)) continue;
                for (int k = Mathf.Max(1, i - 3); k <= Mathf.Min(sta, i + 3); k++)
                    if (m_quieto[k] >= Dorme) Distendi(k, Mathf.Min(0.4f, 9f * h));
            }

            // vicino alla lancia è sempre sveglio
            float coda = 0f;
            for (int i = m_n - 2; i > 0; i--)
            {
                coda += m_l[i];
                if (coda < Vivo) m_quieto[i] = (byte)Mathf.Min(m_quieto[i], Dorme - 20);
                // chi cammina se lo lascia dietro: posato è posato, non viene trascinato
                else if (cammina && i > 3 && m_quieto[i] < Dorme && i > m_sveglio && Posato(i) && Morbido(i)) m_quieto[i] = Dorme;
            }

            if (tutto < Lungo)
            {
                int capo = m_mano >= 0 ? m_mano : m_n - 1;
                // dietro la lancia la gomma gira larga: più deve voltarsi, più ce ne vuole
                Vector3 dietro = m_p[m_mano >= 0 ? m_mano : sta] - m_coda;
                float volta = 0.19f * Mathf.Acos(Mathf.Clamp(Vector3.Dot(dietro.normalized, -m_verso), -1f, 1f));
                float lontano = Vector3.Distance(m_p[sta], m_p[capo]);
                // finché non tocca terra il rullo ne dà di più, se no resta tirato a mezz'aria
                float lasco = !cammina ? 0f : sta > 0 ? Lasco : Mathf.Clamp(lontano * 0.38f - 0.25f, Lasco, 0.95f);
                float serve = lontano * 1.004f + lasco + (m_mano < 0 ? volta : 0f) - Fuori(sta, capo);
                float tira = Vector3.Distance(m_p[sta], m_p[sta + 1]) - m_l[sta];      // passa sopra il bordo: la linea dritta non basta
                if (sta == 0 && tira > 0.006f) serve = Mathf.Max(serve, tira);
                if (serve > 0f) Allunga(sta, Mathf.Min(serve, (cammina ? 9f : 3f) * h));
                if (m_mano >= 0)
                {
                    // quello che la mano ha tirato va a finire dietro di lui; il rullo per inerzia ne dà un po' di più
                    serve = dietro.magnitude * 1.01f + volta - Fuori(m_mano, m_n - 1);
                    float corsa = m_scorre ? 0f : Vector3.Distance(m_presa, a) - m_corsa;
                    if (corsa > 0f) serve = Mathf.Max(serve, corsa * 1.1f);
                    m_corsa = Vector3.Distance(m_presa, a);
                    if (serve > 0f) Allunga(m_mano, Mathf.Min(serve, 3f * h));
                }
                else m_corsa = float.MaxValue;
            }
            else for (int i = 0; i < m_n; i++) m_quieto[i] = 0;         // finito: lo si trascina tutto

            m_sveglio = m_n;
            if (!cammina) return;
            m_sveglio = 0;
            float arco = tutto;
            for (int i = 0; i < m_n - 2 && arco > Vivo + 0.9f; arco -= m_l[i++])
            {
                float x = m_p[i].x - piedi.x, z = m_p[i].z - piedi.z;
                if (x * x + z * z > 0.9f * 0.9f) continue;
                for (int j = i + 1; j < m_n; j++) m_quieto[j] = 0;
                m_sveglio = m_n;
                // lo si tira via di qui, ma non più in fretta di quanto il resto riesca a venire dietro
                if (Vector3.Distance(m_p[i], m_p[i + 1]) < m_l[i] * 1.25f + 0.01f) Accorcia(i, Mathf.Min(arco - Vivo - 0.5f, Mathf.Clamp(arco * 1.2f, 5f, 10f) * h));
                return;
            }
        }

        void Allunga(int i, float di)
        {
            m_l[i] += di;
            while (m_l[i] > Passo * 1.9f)
            {
                float prima = Mathf.Min(Passo, m_l[i] * 0.5f);          // quello nuovo sta sulla stessa linea: non si vede nascere
                if (m_n + 1 > m_p.Length) Cresci();
                for (int j = m_n; j > i + 1; j--) { m_p[j] = m_p[j - 1]; m_q[j] = m_q[j - 1]; m_l[j] = m_l[j - 1]; m_suolo[j] = m_suolo[j - 1]; m_visto[j] = m_visto[j - 1]; m_quieto[j] = m_quieto[j - 1]; }
                m_n++;
                float u = 1f - prima / m_l[i];
                m_l[i + 1] = prima;
                m_l[i] -= prima;
                m_p[i + 1] = Vector3.Lerp(m_p[i], m_p[i + 2], u);
                m_q[i + 1] = Vector3.Lerp(m_q[i], m_q[i + 2], u);
                m_suolo[i + 1] = float.NaN;
                m_quieto[i + 1] = 0;
                if (m_mano > i) m_mano++;
            }
        }

        void Accorcia(int i, float di)
        {
            while (di > 0f)
            {
                float via = Mathf.Min(di, m_l[i] - Passo * 0.45f);
                if (via > 0f) { m_l[i] -= via; di -= via; }
                if (di <= 1e-6f || m_n - i <= 4) return;
                if (m_mano == i + 1) m_mano = -1;
                else if (m_mano > i + 1) m_mano--;
                m_l[i] += m_l[i + 1];
                for (int j = i + 1; j < m_n - 1; j++) { m_p[j] = m_p[j + 1]; m_q[j] = m_q[j + 1]; m_l[j] = m_l[j + 1]; m_suolo[j] = m_suolo[j + 1]; m_visto[j] = m_visto[j + 1]; m_quieto[j] = m_quieto[j + 1]; }
                m_n--;
            }
        }

        void Cresci()
        {
            int n = m_p.Length * 2;
            Array.Resize(ref m_p, n); Array.Resize(ref m_q, n); Array.Resize(ref m_l, n);
            Array.Resize(ref m_suolo, n); Array.Resize(ref m_visto, n); Array.Resize(ref m_quieto, n);
        }
    }
}
