using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Un cane al guinzaglio: dove va rispetto a chi lo porta. Cammina di fianco, ogni tanto si ferma ad annusare e fa aspettare il padrone, si siede se
    /// quello sta fermo, corre se corre. Conti puri (li usa World/Guinzaglio.cs, li prova Tools/prova_animali.py).
    /// </summary>
    public class CaneConti
    {
        public const float Corda = 1.55f;       // lungo il guinzaglio
        const float Fianco = 0.62f;

        public Vector3 Pos;
        public float Verso;                     // gradi
        public float Va;                        // metri al secondo
        public float Lato = 1f;                 // 1 a destra, -1 a sinistra di chi lo porta
        public bool Stretto;                    // non ci passa di fianco: sta dietro
        /// <summary>Che mossa fa, e a che ritmo.</summary>
        public string Mossa = "fermo";
        public float Ritmo = 1f;
        /// <summary>Sta annusando e il guinzaglio è quasi teso: chi lo porta si ferma.</summary>
        public bool Aspetta { get; private set; }
        public bool Annusa => m_annusa > 0f;

        float m_annusa, m_poi = 6f, m_fermo, m_avanti;
        readonly System.Random m_caso;

        public CaneConti(Vector3 pos, float verso, int seme) { Pos = pos; Verso = verso; m_caso = new System.Random(seme); m_poi = R(3f, 12f); }

        float R(float a, float b) => a + (float)m_caso.NextDouble() * (b - a);
        static float Gradi(Vector3 v) => Mathf.Atan2(v.x, v.z) * Mathf.Rad2Deg;
        static Vector3 Da(float g) => new Vector3(Mathf.Sin(g * Mathf.Deg2Rad), 0f, Mathf.Cos(g * Mathf.Deg2Rad));
        static float Scarto(float a, float b) => Mathf.Repeat(b - a + 180f, 360f) - 180f;

        /// <summary>io: dove sta chi lo porta; avanti: da che parte guarda; vel: come si muove; buono: può fermarsi ad annusare.</summary>
        public void Segui(float dt, Vector3 io, Vector3 avanti, Vector3 vel, bool buono)
        {
            vel.y = avanti.y = 0f;
            float lui = vel.magnitude;
            Vector3 dir = lui > 0.3f ? vel / lui : avanti.normalized, destra = new Vector3(dir.z, 0f, -dir.x);
            Vector3 d = io - Pos;
            d.y = 0f;
            float lontano = d.magnitude;

            m_poi -= lui > 0.3f ? dt : 0f;
            if (m_annusa > 0f)
            {
                m_annusa -= dt;
                if (!buono || lui > 2.2f) m_annusa = 0f;
                Aspetta = m_annusa > 0f && lontano > 1.05f;
                Muovi(dt, 0f, Verso);
                Fa("annusa", 1f);
                if (m_annusa <= 0f) m_poi = R(9f, 24f);
                return;
            }
            Aspetta = false;
            if (m_poi <= 0f && buono && lontano < 1.1f) { m_annusa = R(1.8f, 4.2f); return; }

            // il posto: di fianco, un po' avanti quando si cammina e un po' per conto suo
            m_avanti += dt * 0.35f;
            float davanti = lui > 0.3f ? 0.30f + 0.28f * Mathf.Sin(m_avanti) : 0.12f;
            Vector3 posto = Stretto ? io - dir * 0.85f : io + destra * (Lato * Fianco) + dir * davanti;
            Vector3 m = posto - Pos;
            m.y = 0f;
            float l = m.magnitude;
            m_fermo = lui < 0.15f ? m_fermo + dt : 0f;
            if (m_fermo > 0.4f && l < 0.42f || (m_fermo > 2f && lontano < 1.2f))
            {
                Muovi(dt, 0f, Verso);
                Fa(m_fermo > 2.6f ? "seduto" : "fermo", 1f);
                return;
            }
            // va verso il suo posto come se fosse un po' più avanti: non ci gira attorno
            Vector3 verso = m + vel * 0.55f;
            if (verso.sqrMagnitude < 0.01f) verso = dir;
            float v = Mathf.Clamp(lui + Vector3.Dot(m, dir) * 1.7f, 0f, 6.5f);
            if (lui < 0.3f) v = Mathf.Min(1.5f, l * 1.8f);
            v = Mathf.Max(v, lontano > Corda * 0.85f ? lui + 0.8f : 0f);
            Muovi(dt, v, Gradi(verso));
        }

        /// <summary>Senza nessuno che lo tiene: va verso un punto.</summary>
        public void Vai(float dt, Vector3 dove, float v)
        {
            Aspetta = false; m_annusa = 0f;
            Vector3 m = dove - Pos;
            m.y = 0f;
            if (m.magnitude < 0.25f) { Muovi(dt, 0f, Verso); if (Va < 0.1f) Fa("fermo", 1f); return; }
            Muovi(dt, Mathf.Min(v, m.magnitude * 2.5f), Gradi(m));
        }

        void Muovi(float dt, float v, float verso)
        {
            float s = Scarto(Verso, verso);
            v *= Mathf.Clamp01(1.35f - Mathf.Abs(s) / 100f);
            Va += Mathf.Clamp(v - Va, -7f * dt, 5f * dt);
            if (v <= 0f && Va < 0.06f) Va = 0f;
            Verso += Mathf.Clamp(s * Mathf.Min(1f, dt * 7f), -260f * dt, 260f * dt);
            Pos += Da(Verso) * (Va * dt);
            if (Va < 0.1f) { if (Mathf.Abs(s) < 12f || v <= 0f) Fa("fermo", 1f); else Fa("passo", 1.2f); }
            else if (Va < 1.55f) Fa("passo", Mathf.Max(1f, Va / 0.50f));
            else if (Va < 2.7f) Fa("trotto", Va / 0.63f);
            else Fa("corsa", Mathf.Clamp(Va / 3.5f, 0.85f, 1.6f));
        }

        void Fa(string m, float ritmo) { Mossa = m; Ritmo = Mathf.Min(ritmo, 3.4f); }

        /// <summary>La corda non si allunga: se è tesa se lo porta dietro.</summary>
        public void Tira(Vector3 mano, Vector3 collare)
        {
            Vector3 d = mano - collare;
            float su = d.y;
            d.y = 0f;
            float piano = Mathf.Sqrt(Mathf.Max(0.04f, Corda * Corda - su * su)), l = d.magnitude;
            if (l > piano) Pos += d / l * (l - piano);
        }

        /// <summary>La curva del guinzaglio fra la mano e il collare: pende quanto avanza, e non va sotto terra.</summary>
        public static void Curva(Vector3 a, Vector3 b, float lunga, float terra, Vector3[] p)
        {
            float d = (b - a).magnitude, avanza = Mathf.Max(0f, lunga - d), pancia = Mathf.Sqrt(0.375f * Mathf.Max(0.01f, d) * avanza);
            for (int i = 0; i < p.Length; i++)
            {
                float u = i / (p.Length - 1f);
                p[i] = a + (b - a) * u;
                p[i].y = Mathf.Max(terra + 0.012f, p[i].y - 4f * pancia * u * (1f - u));
            }
        }
    }
}
