using System.Collections.Generic;
using Salento.World;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// L'ombrello in mano, sopra l'animazione che c'è, fermo o camminando: la sinistra lo impugna davvero (Presa) e la destra resta libera, per il
    /// telefono e per i gesti. Si alza chiuso e si apre di scatto, balla un po' col passo, e chi se la dà a gambe lo lascia cadere. La forma la fa il codice.
    /// </summary>
    [DefaultExecutionOrder(45)]      // dopo chi muove busto e braccia (Movenze, Corpo, Telefonino)
    public class Ombrello : MonoBehaviour
    {
        const float Raggio = 0.52f, Alto = 0.17f, Asta = 0.80f, Presa0 = 0.70f, Spessore = 0.013f;      // metri; la mano sta a Presa0 dalla cima
        static readonly Vector3 DallaSpalla = new Vector3(0.09f, 0f, 0.23f), Cima = new Vector3(0f, 0.47f, 0.07f);      // la mano dalla spalla sinistra; la cima dalla testa
        const float SottoTesta = 0.28f;
        const float Alza = 0.45f, Apre = 0.30f;      // secondi
        const float Lontano = 30f;                    // più in là il braccio non si vede: sta su da solo

        Ped m_ped;
        Animator m_anim;
        readonly Transform[] m_braccia = new Transform[ManiManubrio.Braccio * 2];
        readonly Quaternion[] m_letto = new Quaternion[ManiManubrio.Braccio], m_scritto = new Quaternion[ManiManubrio.Braccio];
        Transform m_testa, m_cosa, m_telo;
        Renderer m_asta;
        bool m_intero, m_cercato, m_aperto;
        float m_su, m_largo, m_caso;
        Vector3 m_mano = new Vector3(-0.08f, 1.27f, 0.22f), m_asse = new Vector3(0.08f, 1f, -0.12f);

        public static Ombrello Di(Ped ped)
        {
            var o = ped.GetComponent<Ombrello>();
            return o != null ? o : ped.gameObject.AddComponent<Ombrello>();
        }

        void Awake() { m_ped = GetComponent<Ped>(); m_caso = Random.value * 100f; }

        /// <summary>Lo apre o lo chiude, coi suoi tempi. subito: ce l'aveva già aperto.</summary>
        public void Usa(bool aperto, bool subito = false)
        {
            m_aperto = aperto;
            if (aperto && m_cosa == null) Crea();
            if (subito) m_su = m_largo = aperto ? 1f : 0f;
            if (aperto) enabled = true;
        }
        public bool InMano => m_aperto || m_su > 0f;

        /// <summary>Gli scappa di mano: cade lì e dopo un po' sparisce.</summary>
        public void Molla()
        {
            m_aperto = false;
            m_su = 0f;
            if (m_cosa == null) return;
            var c = m_cosa;
            m_cosa = null;
            if (m_largo < 0.5f || Ped.Instance == null || (Ped.Instance.transform.position - transform.position).sqrMagnitude > 60f * 60f) { Destroy(c.gameObject); return; }
            c.SetParent(null, true);
            c.gameObject.layer = CrolloMuretti.Livello;          // per le auto non pesa
            var scatola = c.gameObject.AddComponent<BoxCollider>();
            scatola.center = new Vector3(0f, -Alto * 0.5f, 0f);
            scatola.size = new Vector3(Raggio * 1.5f, Alto, Raggio * 1.5f);
            var manico = c.gameObject.AddComponent<BoxCollider>();
            manico.center = new Vector3(0f, -Asta * 0.6f, 0f);
            manico.size = new Vector3(0.05f, Asta * 0.8f, 0.05f);
            var rb = c.gameObject.AddComponent<Rigidbody>();
            rb.mass = 0.5f;
            rb.linearDamping = 1.6f;
            rb.angularDamping = 1.2f;
            rb.linearVelocity = m_ped.Andando * 0.5f + Vector3.up * 1.2f;
            rb.angularVelocity = Random.insideUnitSphere * 3f;
            Destroy(c.gameObject, 25f);
        }

        void OnDestroy() { if (m_cosa != null) Destroy(m_cosa.gameObject); }

        void LateUpdate()
        {
            if (m_cosa == null && !m_aperto) { enabled = false; return; }
            if (m_ped.IsDead || m_ped.ATerra || m_ped.IsSwimming) { Molla(); return; }
            float dt = Time.deltaTime;
            // prima si alza e poi si apre; per chiudere il contrario
            if (m_aperto) { m_su = Mathf.MoveTowards(m_su, 1f, dt / Alza); if (m_su >= 0.9f) m_largo = Mathf.MoveTowards(m_largo, 1f, dt / Apre); }
            else { m_largo = Mathf.MoveTowards(m_largo, 0f, dt / (Apre * 1.6f)); if (m_largo <= 0.05f) m_su = Mathf.MoveTowards(m_su, 0f, dt / Alza); }
            if (!m_aperto && m_su <= 0f) { Destroy(m_cosa.gameObject); m_cosa = null; enabled = false; return; }
            bool siVede = !m_ped.IsInCraft && m_su > 0.12f;      // in auto no, e prima che la mano sia su nemmeno
            if (m_cosa.gameObject.activeSelf != siVede) m_cosa.gameObject.SetActive(siVede);
            if (m_ped.IsInCraft) return;

            if (!m_cercato || m_ped.Animatore != m_anim) Ossa();
            var cam = Camera.main;
            bool vicino = m_intero && cam != null && (cam.transform.position - transform.position).sqrMagnitude < Lontano * Lontano;
            if (vicino) Rimetti();
            if (m_asta.enabled != vicino) m_asta.enabled = vicino;
            float su = Mathf.SmoothStep(0f, 1f, m_su), t = Time.time + m_caso, va = m_ped.Andando.magnitude;
            if (vicino)
            {
                Vector3 testa = transform.InverseTransformPoint(m_testa.position);
                m_mano = transform.InverseTransformPoint(m_braccia[ManiManubrio.Braccio].position) + DallaSpalla;
                m_mano.y = testa.y - SottoTesta;      // l'altezza la decide la testa, che non ci deve finire dentro
                m_asse = testa + Cima - m_mano;
            }
            // il vento, e chi cammina lo inclina un po' in avanti
            Vector3 asse = m_asse.normalized + new Vector3(Mathf.Sin(t * 1.1f) * 0.035f, 0f, Mathf.Sin(t * 1.7f) * 0.03f + Mathf.Min(va, 3f) * 0.045f);
            Vector3 mano = m_mano - Vector3.up * (0.28f * (1f - su));
            asse = transform.TransformDirection(Vector3.Slerp(new Vector3(0.1f, 0.5f, 0.85f).normalized, asse.normalized, su));
            mano = transform.TransformPoint(mano);
            if (vicino)
            {
                Presa.Stringi(m_braccia, ManiManubrio.Braccio, mano + asse * 0.05f, mano - asse * 0.05f, Spessore, transform.right * 0.8f + transform.forward * -0.35f, su, 1f, transform);
                for (int i = 0; i < ManiManubrio.Braccio; i++) m_scritto[i] = m_braccia[ManiManubrio.Braccio + i].localRotation;
            }
            m_cosa.SetPositionAndRotation(mano + asse * Presa0, Quaternion.LookRotation(Vector3.Cross(transform.right, asse), asse));
            // si apre di scatto: passa un po' oltre e torna
            float k = m_largo >= 1f ? 1f : m_aperto ? Mathf.Sin(m_largo * Mathf.PI * 0.62f) * 1.08f : m_largo;
            m_telo.localScale = new Vector3(Mathf.Lerp(0.07f, 1f, k), Mathf.Lerp(3.4f, 1f, k), Mathf.Lerp(0.07f, 1f, k));
        }

        void Rimetti()
        {
            for (int i = 0; i < ManiManubrio.Braccio; i++)
            {
                var o = m_braccia[ManiManubrio.Braccio + i];
                if (o.localRotation.Equals(m_scritto[i])) o.localRotation = m_letto[i];      // l'animazione non le ha riscritte: fuori vista
                else m_letto[i] = o.localRotation;
            }
        }

        void Ossa()
        {
            m_cercato = true;
            m_anim = m_ped.Animatore;
            m_testa = null;
            System.Array.Clear(m_scritto, 0, m_scritto.Length);
            m_intero = m_anim != null && ManiManubrio.TrovaBraccia(m_anim, m_braccia, 0);
            if (!m_intero) return;
            foreach (var t in m_anim.GetComponentsInChildren<Transform>()) if (t.name == "DEF-head") m_testa = t;
            m_intero = m_testa != null;
        }

        // ------------------------------------------------ com'è fatto
        static readonly Color[] Tinte =      // quasi tutti scuri, come si vedono in giro
        {
            new Color(0.05f, 0.05f, 0.06f), new Color(0.05f, 0.05f, 0.06f), new Color(0.06f, 0.08f, 0.17f), new Color(0.06f, 0.08f, 0.17f),
            new Color(0.26f, 0.05f, 0.07f), new Color(0.08f, 0.17f, 0.12f), new Color(0.38f, 0.30f, 0.20f), new Color(0.55f, 0.12f, 0.10f)
        };
        static Mesh s_telo, s_asta;

        void Crea()
        {
            if (s_telo == null) { s_telo = Telo(); s_asta = Manico(); }
            int c = Random.Range(0, Tinte.Length);
            m_cosa = new GameObject("Ombrello").transform;
            m_cosa.SetParent(transform, false);
            m_telo = Pezzo("Telo", s_telo, Looks.Material("ombrello_" + c, Tinte[c]));
            m_asta = Pezzo("Asta", s_asta, Looks.Material("ombrello_asta", new Color(0.13f, 0.10f, 0.08f))).GetComponent<Renderer>();
            m_asta.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
            m_cosa.gameObject.SetActive(false);
        }

        Transform Pezzo(string nome, Mesh mesh, Material mat)
        {
            var go = new GameObject(nome);
            go.transform.SetParent(m_cosa, false);
            go.AddComponent<MeshFilter>().sharedMesh = mesh;
            go.AddComponent<MeshRenderer>().sharedMaterial = mat;
            return go.transform;
        }

        /// <summary>Otto spicchi tesi fra le stecche, con l'orlo che rientra fra una e l'altra. L'origine è la cima.</summary>
        static Mesh Telo()
        {
            const int Spicchi = 8, File = 3;
            var v = new List<Vector3>();
            var tri = new List<int>();
            Vector3 P(float a, float r, bool stecca) => new Vector3(Mathf.Cos(a) * Raggio * r * (stecca ? 1f : 0.90f), -Alto * r * r + (stecca ? 0f : -0.012f * r), Mathf.Sin(a) * Raggio * r * (stecca ? 1f : 0.90f));
            void Lato(Vector3 a, Vector3 b, Vector3 c, Vector3 d)
            {
                int n = v.Count;
                v.Add(a); v.Add(b); v.Add(c); v.Add(d);
                bool su = Vector3.Cross(b - a, c - a).y > 0f;
                tri.AddRange(su ? new[] { n, n + 1, n + 2, n, n + 2, n + 3 } : new[] { n, n + 2, n + 1, n, n + 3, n + 2 });
                n = v.Count;
                v.Add(a); v.Add(b); v.Add(c); v.Add(d);          // e da sotto
                tri.AddRange(su ? new[] { n, n + 2, n + 1, n, n + 3, n + 2 } : new[] { n, n + 1, n + 2, n, n + 2, n + 3 });
            }
            for (int s = 0; s < Spicchi * 2; s++)
            {
                float a0 = s * Mathf.PI / Spicchi, a1 = (s + 1) * Mathf.PI / Spicchi;
                bool st = s % 2 == 0;
                for (int f = 0; f < File; f++)
                {
                    float r0 = f == 0 ? 0.01f : f / (float)File, r1 = (f + 1f) / File;
                    Lato(P(a0, r0, st), P(a1, r0, !st), P(a1, r1, !st), P(a0, r1, st));
                }
            }
            return Fatta("ombrello_telo", v, tri);
        }

        /// <summary>Il puntale, l'asta e il manico ricurvo.</summary>
        static Mesh Manico()
        {
            var v = new List<Vector3>();
            var tri = new List<int>();
            var giu = new List<(Vector3 p, float r)> { (new Vector3(0f, 0.06f, 0f), 0.003f), (Vector3.zero, 0.006f), (new Vector3(0f, -0.62f, 0f), 0.006f), (new Vector3(0f, -0.63f, 0f), Spessore), (new Vector3(0f, -Asta, 0f), Spessore) };
            for (int i = 1; i <= 6; i++)
            {
                float a = Mathf.PI * i / 6f;
                giu.Add((new Vector3(0f, -Asta - Mathf.Sin(a) * 0.035f, 0.035f - Mathf.Cos(a) * 0.035f), Spessore * (i == 6 ? 0.8f : 1f)));
            }
            const int Lati = 6;
            for (int i = 0; i < giu.Count; i++)
            {
                Vector3 d = (giu[Mathf.Min(i + 1, giu.Count - 1)].p - giu[Mathf.Max(i - 1, 0)].p).normalized, x = Vector3.right, y = Vector3.Cross(d, x);
                for (int k = 0; k < Lati; k++) { float a = k * 2f * Mathf.PI / Lati; v.Add(giu[i].p + (x * Mathf.Cos(a) + y * Mathf.Sin(a)) * giu[i].r); }
                if (i == 0) continue;
                for (int k = 0; k < Lati; k++)
                {
                    int a = (i - 1) * Lati + k, b = (i - 1) * Lati + (k + 1) % Lati, c = b + Lati, e = a + Lati;
                    tri.AddRange(new[] { a, b, c, a, c, e });
                }
            }
            return Fatta("ombrello_asta", v, tri);
        }

        static Mesh Fatta(string nome, List<Vector3> v, List<int> tri)
        {
            var m = new Mesh { name = nome };
            m.SetVertices(v);
            m.SetTriangles(tri, 0);
            m.RecalculateNormals();
            m.RecalculateBounds();
            return m;
        }
    }
}
