using System.Collections.Generic;
using Salento.Core;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Un gatto di strada: sta seduto o sdraiato su un muretto o accanto a una porta, guarda chi passa, ogni tanto fa due passi lungo il muro. Se gli vai
    /// addosso di corsa salta giù e scappa; piano, o accovacciato, ti lascia avvicinare. Li crea e li toglie Animali.
    /// </summary>
    public class Gatto : MonoBehaviour
    {
        enum Fa { Riposa, Passeggia, Salta, Scappa }

        static readonly string[] s_mantelli = { "soriano", "soriano", "rosso", "nero", "bianco_nero" };
        static readonly RaycastHit[] s_colpi = new RaycastHit[8];
        const float Corre = 5.2f;

        Bestia m_corpo;
        Fa m_fa;
        Vector3 m_meta, m_da, m_pericolo;
        float m_cambia, m_occhi, m_senti, m_t, m_y, m_ancora, m_terraA, m_miao, m_fine, m_va, m_allarme = -1f;
        bool m_giu, m_lungoMuro;
        Vector3 m_lungo;

        /// <summary>Sta scappando: quando non si vede più può sparire.</summary>
        public bool InFuga => m_fa == Fa.Salta || m_fa == Fa.Scappa;
        /// <summary>lungo: da che parte va il muro, se può passeggiarci accanto.</summary>
        public static Gatto Crea(Vector3 p, Vector3 verso, Vector3 lungo, System.Random rng)
        {
            var world = SalentoWorld.Instance;
            string m = "gatto_" + s_mantelli[rng.Next(s_mantelli.Length)];
            var b = Bestia.Crea("gatto", p, Quaternion.LookRotation(verso), world.Materials.Get(m, Color.white, 0.05f, Animali.Foglio(m)));
            if (b == null) return null;
            b.transform.localScale = Vector3.one * (0.9f + 0.18f * (float)rng.NextDouble());
            var g = b.gameObject.AddComponent<Gatto>();
            g.m_corpo = b;
            g.m_y = g.m_ancora = p.y;
            g.m_lungo = lungo;
            g.m_lungoMuro = lungo != Vector3.zero;
            g.Riposa(rng.NextDouble() < 0.5, 0.01f);
            return g;
        }

        void Riposa(bool sdraiato, float dissolvenza)
        {
            m_fa = Fa.Riposa;
            m_corpo.Ritmo = 1f;
            m_corpo.Mosse.Fai(sdraiato ? "sdraiato" : "seduto", dissolvenza);
            m_cambia = Time.time + Random.Range(9f, 30f);
            m_va = 0f;
        }

        /// <summary>Un botto lì vicino.</summary>
        public void Spavento(Vector3 dove) { if (!InFuga) { m_pericolo = dove; m_allarme = Time.time + Random.Range(0.05f, 0.35f); } }

        void Update()
        {
            float dt = Time.deltaTime;
            if (dt <= 0f) return;
            if (!InFuga && Time.time >= m_senti) { m_senti = Time.time + 0.15f; Senti(); }
            if (m_allarme >= 0f && Time.time >= m_allarme) { m_allarme = -1f; Scappa(); }
            switch (m_fa)
            {
                case Fa.Riposa: Riposando(); break;
                case Fa.Passeggia: Cammina(dt, 0.42f, "passo"); break;
                case Fa.Scappa: Cammina(dt, Corre, "corsa"); break;
                case Fa.Salta: Saltando(dt); break;
            }
        }

        void Senti()
        {
            Vector3 qui = transform.position;
            var io = Ped.Instance;
            if (io != null)
            {
                Vector3 d = io.transform.position - qui, v = io.IsInVehicle ? io.CurrentVehicle.RigidBody.linearVelocity : io.Andando;
                d.y = 0f;
                float l = d.magnitude, va = v.magnitude;
                bool verso = Vector3.Dot(v, -d) > 0f || l < 0.7f;
                if (verso && l < (io.IsCrouching ? 0.45f : 0.75f) + 0.58f * va && va > 0.2f) { m_pericolo = io.transform.position; m_allarme = Time.time + Random.Range(0f, 0.12f); return; }
                if (l < 5f && va < 2f && Time.time >= m_miao)
                {
                    m_miao = Time.time + Random.Range(18f, 50f);
                    if (Random.value < 0.5f) { m_corpo.Guarda(io.transform, 3f); m_corpo.Verso("miao", 0.35f, Random.Range(0.92f, 1.2f)); }
                }
            }
            foreach (var g in Guinzaglio.Tutti)
                if ((g.DoveCane - qui).sqrMagnitude < 3.2f * 3.2f && Mathf.Abs(g.DoveCane.y - qui.y) < 0.5f) { m_pericolo = g.DoveCane; m_allarme = Time.time; g.Spavento(qui); return; }
            for (int i = 0; i < Car.All.Count; i++)
            {
                var c = Car.All[i];
                if (c == null || Mathf.Abs(c.Speed) < 3f) continue;
                Vector3 d = c.transform.position - qui;
                float l = 2.2f + Mathf.Min(5f, Mathf.Abs(c.Speed) * 0.25f);
                if (d.sqrMagnitude < l * l && m_ancora < c.transform.position.y + 0.3f && Vector3.Dot(d, c.transform.forward * c.Speed) < 0f) { m_pericolo = c.transform.position; m_allarme = Time.time; return; }
            }
        }

        void Riposando()
        {
            if (Time.time >= m_occhi)
            {
                m_occhi = Time.time + Random.Range(1.5f, 6f);
                var io = Ped.Instance;
                if (io != null && (io.transform.position - transform.position).sqrMagnitude < 9f * 9f && Random.value < 0.75f) m_corpo.Guarda(io.transform, Random.Range(2f, 5f));
                else
                {
                    var gente = PedestrianManager.Passanti;
                    for (int i = 0, k = gente.Count; i < 5 && k > 0; i++)
                    {
                        var g = gente[Random.Range(0, k)];
                        if (g == null || (g.transform.position - transform.position).sqrMagnitude > 9f * 9f) continue;
                        m_corpo.Guarda(g.transform, Random.Range(1.5f, 4f));
                        break;
                    }
                }
            }
            if (Time.time < m_cambia) return;
            if (m_lungoMuro && Random.value < 0.35f)
            {
                // due passi lungo il muro
                Vector3 d = Random.value < 0.5f ? m_lungo : -m_lungo;
                float l = Random.Range(1.6f, 4.5f);
                if (!Ostacolo(d, l + 0.4f) && !Ostacolo(-d, 0.05f)) { m_meta = transform.position + d * l; m_fa = Fa.Passeggia; m_fine = Time.time + 20f; return; }
            }
            Riposa(m_corpo.Mosse.Che != "sdraiato", 0.9f);
        }

        bool Ostacolo(Vector3 d, float l) => Physics.SphereCast(transform.position + Vector3.up * 0.25f, 0.13f, d, out _, l, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore);

        void Scappa()
        {
            m_corpo.NonGuarda();
            Vector3 via = transform.position - m_pericolo;
            via.y = 0f;
            via = via.sqrMagnitude > 0.01f ? via.normalized : transform.forward;
            // la via più libera fra quelle che allontanano
            float alto = m_y - Sotto(transform.position + via * 0.9f, m_y);
            Vector3 meglio = via;
            float punti = -1f, quanto = 3f;
            Vector3 da = new Vector3(transform.position.x, m_y - Mathf.Max(0f, alto) + 0.3f, transform.position.z);
            for (int i = 0; i < 9; i++)
            {
                Vector3 d = Quaternion.Euler(0f, (i % 2 == 0 ? 1f : -1f) * ((i + 1) / 2) * 24f + Random.Range(-8f, 8f), 0f) * via;
                float l = Physics.SphereCast(da + d * 0.35f, 0.14f, d, out var h, 16f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore) ? h.distance : 16f;
                float p = l * (0.5f + 0.5f * Vector3.Dot(d, via));
                if (p > punti) { punti = p; meglio = d; quanto = l; }
            }
            m_meta = transform.position + meglio * Mathf.Max(1f, quanto);
            m_fine = Time.time + 6f;
            if (alto > 0.28f)
            {
                // giù dal muretto con un salto
                m_fa = Fa.Salta;
                m_t = 0f;
                m_da = transform.position;
                Vector3 p = m_da + meglio * 1.25f;
                p.y = Sotto(p, m_y);
                m_giu = true;
                m_lungo = meglio;
                m_pericolo = p;
                m_corpo.Mosse.Fai("corsa", 0.12f);
                m_corpo.Ritmo = 0.7f;
                return;
            }
            m_fa = Fa.Scappa;
        }

        void Saltando(float dt)
        {
            m_t += dt;
            float T = 0.30f + 0.12f * Mathf.Max(0f, m_da.y - m_pericolo.y), k = Mathf.Clamp01(m_t / T);
            Vector3 p = Vector3.Lerp(m_da, m_pericolo, k);
            p.y = Mathf.Lerp(m_da.y, m_pericolo.y, k * k) + Mathf.Sin(k * Mathf.PI) * 0.10f;
            var q = Quaternion.LookRotation(m_lungo) * Quaternion.Euler(Mathf.Lerp(-8f, 24f, k) * (k < 0.9f ? 1f : 0.4f), 0f, 0f);
            transform.SetPositionAndRotation(p, Quaternion.Slerp(transform.rotation, q, 1f - Mathf.Exp(-dt * 22f)));
            if (k < 1f) return;
            m_y = m_ancora = m_pericolo.y;
            m_giu = false;
            m_lungoMuro = false;
            m_va = Corre;
            m_fa = Fa.Scappa;
        }

        /// <summary>Quanto è alto il suolo lì, guardando da poco sopra: senza le persone.</summary>
        static float Sotto(Vector3 p, float da)
        {
            int n = Physics.RaycastNonAlloc(new Vector3(p.x, da + 0.45f, p.z), Vector3.down, s_colpi, 3.2f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore);
            float y = float.MinValue;
            for (int i = 0; i < n; i++) if (!(s_colpi[i].collider is CharacterController) && s_colpi[i].normal.y > 0.5f) y = Mathf.Max(y, s_colpi[i].point.y);
            return y > float.MinValue ? y : Rilievo.A(p).y;
        }

        void Cammina(float dt, float v, string mossa)
        {
            Vector3 d = m_meta - transform.position;
            d.y = 0f;
            float l = d.magnitude;
            if (l < 0.12f || Time.time > m_fine)
            {
                // in fuga, se chi lo insegue è ancora lì cambia strada; se no si siede e lo guarda
                var io = Ped.Instance;
                if (m_fa == Fa.Scappa && io != null && (io.transform.position - transform.position).sqrMagnitude < 7f * 7f) { m_pericolo = io.transform.position; Scappa(); return; }
                bool fuga = m_fa == Fa.Scappa;
                Riposa(false, 0.6f);
                if (fuga && io != null) { m_corpo.Guarda(io.transform, 6f); m_occhi = Time.time + 6f; }
                return;
            }
            m_va = Mathf.MoveTowards(m_va, Mathf.Min(v, 0.25f + l * 3f), dt * (v > 2f ? 16f : 1.2f));
            transform.rotation = Quaternion.RotateTowards(transform.rotation, Quaternion.LookRotation(d), (v > 2f ? 620f : 200f) * dt);
            Vector3 p = transform.position + d / l * Mathf.Min(l, m_va * dt);
            if (Time.time >= m_terraA) { m_terraA = Time.time + 0.05f; m_ancora = Sotto(p + d / l * 0.1f, m_y); }
            m_y = Mathf.Lerp(m_y, m_ancora, 1f - Mathf.Exp(-dt * 18f));
            p.y = m_y;
            transform.position = p;
            m_corpo.Mosse.Fai(mossa, 0.2f);
            m_corpo.Ritmo = Mathf.Clamp(m_va / Mathf.Max(0.05f, m_corpo.Mosse.Velocita * transform.localScale.x), 0.6f, 2.6f);
        }
    }
}
