using System.Collections.Generic;
using Salento.Core;
using UnityEngine;
using UnityEngine.Rendering;

namespace Salento.World
{
    /// <summary>
    /// Un passante che porta a spasso il cane: il pugno sulla maniglia (Arnese), la corda che pende, e il cane che decide CaneConti. Se il padrone scappa il
    /// cane corre con lui; se lo buttano giù gli resta vicino e abbaia. Il cane non si può colpire.
    /// </summary>
    [DefaultExecutionOrder(46)]      // dopo Arnese: la mano è già al suo posto
    public class Guinzaglio : MonoBehaviour
    {
        /// <summary>Da dove parte la corda, rispetto alla maniglia.</summary>
        public static readonly Vector3 Attacco = new Vector3(0f, -0.075f, 0.01f);
        static readonly string[] s_mantelli = { "miele", "macchiato", "nero_focato" };
        static readonly Color[] s_ciuffi = { new Color(0.76f, 0.61f, 0.41f), new Color(0.84f, 0.81f, 0.76f), new Color(0.18f, 0.165f, 0.165f) };
        static readonly Color[] s_corde = { new Color(0.62f, 0.10f, 0.09f), new Color(0.14f, 0.26f, 0.55f), new Color(0.30f, 0.19f, 0.11f) };
        static readonly List<Guinzaglio> s_tutti = new List<Guinzaglio>();
        static readonly RaycastHit[] s_colpi = new RaycastHit[8];
        static Mesh s_maniglia;

        SalentoWalker m_chi;
        Ped m_ped;
        Arnese m_mano;
        Bestia m_cane;
        CaneConti m_conti;
        LineRenderer m_corda;
        readonly Vector3[] m_curva = new Vector3[12];
        Vector3 m_capo, m_scappa;
        float m_guarda, m_abbaia, m_ancora, m_largo, m_terraA, m_solo, m_tono, m_fugge;
        float m_y;
        bool m_libero;

        public bool Aspetta => !m_libero && m_conti != null && m_conti.Aspetta;
        /// <summary>I cani in giro: i gatti li guardano da lontano.</summary>
        public static List<Guinzaglio> Tutti => s_tutti;
        public Vector3 DoveCane => m_cane != null ? m_cane.transform.position : transform.position;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Azzera() { s_tutti.Clear(); s_maniglia = null; }

        /// <summary>È uno di quelli che escono col cane? Presto la mattina e dopo il tramonto più che a mezzogiorno.</summary>
        public static bool Esce(System.Random rng, float ora)
        {
            if (s_tutti.Count >= (Cellulare.Attivo ? 1 : 3) || SalentoAtmosphere.Pioggia > 0.1f || Gym.Attiva) return false;
            float quanti = ora > 6f && ora < 10f ? 0.11f : ora > 17.5f && ora < 23.5f ? 0.09f : ora > 10f && ora < 13f ? 0.04f : 0.015f;
            return rng.NextDouble() < quanti;
        }

        public static void Dai(SalentoWalker w, System.Random rng)
        {
            var world = SalentoWorld.Instance;
            if (world == null) return;
            int k = rng.Next(s_mantelli.Length);
            var mats = world.Materials;
            Vector3 p = w.transform.position + w.transform.right * 0.62f;
            var cane = Bestia.Crea("cane", p, w.transform.rotation,
                mats.Get("cane_" + s_mantelli[k], Color.white, 0.05f, Animali.Foglio("cane_" + s_mantelli[k])),
                mats.Get("cane_ciuffi_" + s_mantelli[k], s_ciuffi[k], 0.05f, Animali.Foglio("cane_ciuffi"), cutout: true));
            if (cane == null) return;
            var g = w.gameObject.AddComponent<Guinzaglio>();
            g.m_chi = w;
            g.m_ped = w.Ped;
            g.m_cane = cane;
            cane.transform.localScale = Vector3.one * (0.86f + 0.2f * (float)rng.NextDouble());
            g.m_tono = 1.9f - cane.transform.localScale.x + 0.1f * (float)rng.NextDouble();
            g.m_conti = new CaneConti(p, w.transform.eulerAngles.y, rng.Next());
            g.m_y = p.y;
            g.m_mano = Arnese.Dai(w.Ped, ArneseConti.Cosa.Guinzaglio);
            var filo = new GameObject("corda");
            filo.transform.SetParent(cane.transform, false);
            var c = g.m_corda = filo.AddComponent<LineRenderer>();
            c.useWorldSpace = true;
            c.sharedMaterial = mats.Get("guinzaglio_" + k, s_corde[k]);
            c.widthMultiplier = 0.013f;
            c.positionCount = g.m_curva.Length;
            c.generateLightingData = true;
            c.shadowCastingMode = ShadowCastingMode.Off;
            w.Cane = g;
        }

        /// <summary>La maniglia di fettuccia che si tiene in pugno.</summary>
        public static Transform Maniglia(Transform padre)
        {
            if (s_maniglia == null)
            {
                const int N = 12;
                var v = new Vector3[N * 4];
                var t = new int[N * 24];
                for (int i = 0; i < N; i++)
                {
                    float a = i * Mathf.PI * 2f / N;
                    Vector3 fuori = new Vector3(0f, Mathf.Cos(a), Mathf.Sin(a)), c = new Vector3(0f, fuori.y * 0.038f - 0.036f, fuori.z * 0.055f);
                    v[i * 4] = c + fuori * 0.002f + Vector3.right * 0.007f; v[i * 4 + 1] = c + fuori * 0.002f - Vector3.right * 0.007f;
                    v[i * 4 + 2] = c - fuori * 0.002f - Vector3.right * 0.007f; v[i * 4 + 3] = c - fuori * 0.002f + Vector3.right * 0.007f;
                    int j = (i + 1) % N;
                    for (int q = 0; q < 4; q++)
                    {
                        int a0 = i * 4 + q, a1 = i * 4 + (q + 1) % 4, b0 = j * 4 + q, b1 = j * 4 + (q + 1) % 4, n = (i * 4 + q) * 6;
                        t[n] = a0; t[n + 1] = a1; t[n + 2] = b0; t[n + 3] = b0; t[n + 4] = a1; t[n + 5] = b1;
                    }
                }
                s_maniglia = new Mesh { name = "guinzaglio", vertices = v, triangles = t };
                s_maniglia.RecalculateNormals();
            }
            var go = new GameObject("guinzaglio");
            go.transform.SetParent(padre, false);
            go.AddComponent<MeshFilter>().sharedMesh = s_maniglia;
            var r = go.AddComponent<MeshRenderer>();
            r.sharedMaterial = SalentoWorld.Instance.Materials.Get("guinzaglio_2", s_corde[2]);
            r.shadowCastingMode = ShadowCastingMode.Off;
            return go.transform;
        }

        void OnEnable() { if (!s_tutti.Contains(this)) s_tutti.Add(this); }
        void OnDisable() => s_tutti.Remove(this);

        void OnDestroy()
        {
            if (m_cane != null) Destroy(m_cane.gameObject);
        }

        /// <summary>Un botto: se nessuno lo tiene scappa, se no si spaventa e abbaia.</summary>
        public void Spavento(Vector3 dove)
        {
            if (m_cane == null) return;
            if (!m_libero) { m_abbaia = Mathf.Min(m_abbaia, Time.time + Random.Range(0.4f, 1.4f)); return; }
            Vector3 via = m_conti.Pos - dove;
            via.y = 0f;
            m_scappa = m_conti.Pos + via.normalized * 30f;
            m_fugge = Time.time + 9f;
        }

        void LateUpdate()
        {
            float dt = Time.deltaTime;
            if (dt <= 0f || m_cane == null || m_ped == null) return;
            if (!m_libero && (!m_mano.InMano || m_ped.IsDead || m_ped.InBalia || m_ped.ATerra || m_ped.IsInCraft)) Scappato();
            if (m_libero) Solo(dt); else ConLui(dt);

            Terra(dt);
            var t = m_cane.transform;
            t.SetPositionAndRotation(new Vector3(m_conti.Pos.x, m_y, m_conti.Pos.z), Quaternion.Euler(0f, m_conti.Verso, 0f));
            m_cane.Ritmo = m_conti.Ritmo / t.localScale.x;
            m_cane.Mosse.Fai(m_conti.Mossa, m_conti.Mossa == "seduto" || m_cane.Mosse.Che == "seduto" ? 0.55f : 0.28f);
            Occhi();
            Corda();
        }

        void ConLui(float dt)
        {
            bool buono = !m_chi.InFuga && m_chi.Chiacchiera == null && !m_ped.IsRunOn;
            if (Time.time >= m_largo)
            {
                // se di fianco c'è un muro passa dall'altra parte, se no dietro
                m_largo = Time.time + 0.45f;
                Vector3 io = transform.position + Vector3.up * 0.35f, destra = transform.right;
                bool qui = !Muro(io, destra * m_conti.Lato, 0.95f);
                if (!qui && !Muro(io, destra * -m_conti.Lato, 0.95f)) { m_conti.Lato = -m_conti.Lato; qui = true; }
                m_conti.Stretto = !qui;
            }
            m_conti.Segui(dt, transform.position, transform.forward, m_ped.Andando, buono);
            Vector3 mano = m_mano.Corda(m_cane.Collare), collare = m_cane.Collare;
            m_conti.Tira(mano, collare + (new Vector3(m_conti.Pos.x, collare.y, m_conti.Pos.z) - new Vector3(m_cane.transform.position.x, collare.y, m_cane.transform.position.z)));
            m_capo = mano;
        }

        static bool Muro(Vector3 da, Vector3 verso, float l) =>
            Physics.Raycast(da, verso, out var h, l, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore) && !(h.collider is CharacterController) && h.rigidbody == null;

        /// <summary>Il padrone non lo tiene più.</summary>
        void Scappato()
        {
            m_libero = true;
            m_solo = Time.time;
            m_abbaia = Time.time + Random.Range(0.3f, 1f);
            m_chi.Cane = null;
        }

        void Solo(float dt)
        {
            if (Time.time < m_fugge) { m_conti.Vai(dt, m_scappa, 6f); }
            else
            {
                // torna da lui e ci resta: se si è rialzato lo segue, se no abbaia
                Vector3 d = m_conti.Pos - transform.position;
                d.y = 0f;
                m_conti.Vai(dt, transform.position + (d.sqrMagnitude > 0.01f ? d.normalized : transform.right) * 1.0f, d.magnitude > 4f ? 4.5f : 1.3f);
                if (!m_ped.IsDead && !m_ped.ATerra && !m_ped.InBalia && !m_ped.IsInCraft && !m_chi.InFuga && Time.time > m_solo + 4f && d.sqrMagnitude < 1.5f * 1.5f && m_ped.DestraLibera)
                {
                    m_mano = Arnese.Dai(m_ped, ArneseConti.Cosa.Guinzaglio);      // lo riprende
                    m_chi.Cane = this;
                    m_libero = false;
                    return;
                }
            }
            // la corda se la trascina dietro
            Vector3 c = m_cane.Collare, k = m_capo - c;
            k.y = 0f;
            if (k.magnitude > 1.3f) k = k.normalized * 1.3f;
            m_capo = new Vector3(c.x + k.x, m_y + 0.015f, c.z + k.z);
        }

        void Terra(float dt)
        {
            if (Time.time >= m_terraA)
            {
                m_terraA = Time.time + 0.06f;
                int n = Physics.RaycastNonAlloc(new Vector3(m_conti.Pos.x, m_y + 0.7f, m_conti.Pos.z), Vector3.down, s_colpi, 1.9f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore);
                float y = float.MinValue;
                for (int i = 0; i < n; i++) if (!(s_colpi[i].collider is CharacterController) && s_colpi[i].rigidbody == null && s_colpi[i].normal.y > 0.5f) y = Mathf.Max(y, s_colpi[i].point.y);
                m_ancora = y > float.MinValue ? y : Mathf.Lerp(m_ancora, transform.position.y, 0.5f);
            }
            m_y = Mathf.Abs(m_ancora - m_y) > 1.5f ? m_ancora : Mathf.Lerp(m_y, m_ancora, 1f - Mathf.Exp(-dt * 14f));
        }

        void Occhi()
        {
            var io = Ped.Instance;
            if (io == null) return;
            Vector3 qui = m_cane.transform.position, lui = io.transform.position;
            float d = (lui - qui).magnitude, va = io.Andando.magnitude;
            if (Time.time >= m_guarda)
            {
                m_guarda = Time.time + Random.Range(1.5f, 4.5f);
                if (m_conti.Annusa) m_cane.NonGuarda();
                else if (d < 7f) m_cane.Guarda(io.transform, Random.Range(1.5f, 4f));
                else if (!m_libero && Random.value < 0.4f) m_cane.Guarda(transform, 1.6f);       // ogni tanto cerca il padrone
            }
            if (Time.time < m_abbaia) return;
            bool motivo = m_libero || (d < 6f && va > 4.5f) || (d < 2f && Random.value < 0.3f);
            if (!motivo || d > 40f) { m_abbaia = Time.time + 0.5f; return; }
            if (d < 9f) m_cane.Guarda(io.transform, 2f);
            m_cane.Verso("abbaia", 0.6f, m_tono * Random.Range(0.95f, 1.06f));
            m_abbaia = Time.time + (Random.value < 0.62f ? Random.Range(0.28f, 0.45f) : Random.Range(3f, m_libero ? 7f : 16f));
        }

        void Corda()
        {
            var cam = Camera.main;
            bool si = cam != null && (cam.transform.position - m_cane.transform.position).sqrMagnitude < 45f * 45f;
            if (m_corda.enabled != si) m_corda.enabled = si;
            if (!si) return;
            // in mano se ne tiene un giro: pende appena, tranne quando se la trascina lui
            Vector3 collare = m_cane.Collare;
            CaneConti.Curva(m_capo, collare, m_libero ? CaneConti.Corda : Mathf.Min(CaneConti.Corda, (collare - m_capo).magnitude * 1.06f + 0.03f), m_y, m_curva);
            m_corda.SetPositions(m_curva);
        }
    }
}
