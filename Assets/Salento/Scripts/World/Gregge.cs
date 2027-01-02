using System;
using System.Collections.Generic;
using Salento.Core;
using UnityEngine;
using UnityEngine.Rendering;
using Random = UnityEngine.Random;

namespace Salento.World
{
    /// <summary>
    /// Un gregge in un campo, col suo cane da pastore. Che cosa fanno lo decide GreggeConti; qui si disegnano le pecore in instancing (FormePronte), si muove il
    /// cane (Bestia) e si guarda chi le spaventa. Lo mette su e lo toglie la scena del pastore (Scenetta.Campagna). Nessun collider: si spostano loro.
    /// </summary>
    public class Gregge
    {
        static readonly string[] s_mantelli = { "pecora_bianca", "pecora_leccese", "pecora_scura" };
        static readonly string[] s_nomi = { "bruca", "alza", "fermo", "passo", "corsa" };      // nell'ordine di GreggeConti.Fa
        static readonly List<Gregge> s_tutti = new List<Gregge>();
        static readonly GreggeConti.Paura[] s_paure = new GreggeConti.Paura[16];
        static readonly Dictionary<(Mesh, int), List<Matrix4x4>> s_gruppi = new Dictionary<(Mesh, int), List<Matrix4x4>>();
        static FormePronte.Mossa[] s_mosse;
        static Material[] s_mat;
        static float s_guarda;
        static int s_quante;

        const float Lontano = 220f;
        const float CanePasso = 0.76f, CaneTrotto = 2.03f, CaneCorsa = 4.44f;      // a che velocità sono fatte le mosse del pastore tedesco (gregge.py)

        readonly GreggeConti m_c;
        readonly int[] m_manto;
        readonly float[] m_scala;
        readonly Bestia m_cane;
        readonly CaneConti m_passi;
        float m_fermo, m_occhi;
        string m_sosta = "fermo";

        public Vector3 Centro => m_c.Centro;
        public Vector3 Meta => m_c.Meta;
        public float Raggio => m_c.Raggio;
        public bool InFuga => m_c.InFuga;
        public Transform Cane => m_cane != null ? m_cane.transform : null;
        /// <summary>Dove sta il pastore: il cane torna lì.</summary>
        public Vector3 Pastore { set => m_c.Pastore = value; }
        public void Porta(Vector3 dove) => m_c.Porta(dove);

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Azzera() { s_tutti.Clear(); s_gruppi.Clear(); s_mosse = null; s_mat = null; s_guarda = 0f; s_quante = 0; }

        static bool Pronto()
        {
            if (s_mosse != null) return s_mosse.Length > 0;
            s_mosse = Array.Empty<FormePronte.Mossa>();
            var corpi = FormePronte.Leggi("pecora");
            if (corpi.Count == 0) return false;
            var m = new FormePronte.Mossa[s_nomi.Length];
            for (int i = 0; i < m.Length; i++) if (!corpi[0].TryGetValue(s_nomi[i], out m[i])) return false;
            s_mosse = m;
            return true;
        }

        /// <summary>dentro: dove possono stare. ostacoli: tronchi e pozzi (x, raggio, z). Null se mancano i modelli.</summary>
        public static Gregge Nasce(Vector3 dove, Vector3 pastore, int quante, int seme, Func<Vector3, bool> dentro, Vector3[] ostacoli)
        {
            if (!Pronto()) return null;
            var g = new Gregge(dove, pastore, quante, seme, dentro, ostacoli);
            s_tutti.Add(g);
            return g;
        }

        Gregge(Vector3 dove, Vector3 pastore, int quante, int seme, Func<Vector3, bool> dentro, Vector3[] ostacoli)
        {
            var caso = new System.Random(seme);
            m_c = new GreggeConti(quante, dove, seme) { Dentro = dentro, Ostacoli = ostacoli, Quota = p => Rilievo.Quota(p.x, p.z), Pastore = pastore };
            m_c.Sparse();
            m_manto = new int[quante];
            m_scala = new float[quante];
            for (int i = 0; i < quante; i++)
            {
                double r = caso.NextDouble();
                m_manto[i] = r < 0.66 ? 0 : r < 0.92 ? 1 : 2;
                m_scala[i] = 0.92f + 0.14f * (float)caso.NextDouble();
            }
            var mats = SalentoWorld.Instance != null ? SalentoWorld.Instance.Materials : null;
            if (mats == null) return;
            Vector3 c = Rilievo.A(pastore + Vector3.Cross(Vector3.up, (dove - pastore).normalized) * 1.1f);
            m_cane = Bestia.Crea("pastore_tedesco", c, Quaternion.LookRotation(Piano(dove - pastore)), mats.Get("pastore_tedesco", Color.white, 0.1f, Animali.Foglio("pastore_tedesco")));
            if (m_cane != null) m_passi = new CaneConti(c, m_cane.transform.eulerAngles.y, seme);
        }

        static Vector3 Piano(Vector3 v) { v.y = 0f; return v; }

        public void Via()
        {
            s_tutti.Remove(this);
            if (m_cane != null) UnityEngine.Object.Destroy(m_cane.gameObject);
        }

        public static void Spavento(Vector3 dove, float raggio)
        {
            foreach (var g in s_tutti) { float r = raggio + g.m_c.Raggio; if ((g.Centro - dove).sqrMagnitude < r * r) g.m_c.Spavento(dove); }
        }

        /// <summary>Se ne vede almeno una.</summary>
        public bool Visto()
        {
            for (int i = 0; i < m_c.Chi.Length; i += 3) if (PedestrianManager.SiVede(m_c.Chi[i].pos)) return true;
            return false;
        }

        // ---------------------------------------------------------------- a ogni fotogramma
        internal static void Passo(float dt)
        {
            if (s_tutti.Count == 0) return;
            if (Time.time >= s_guarda) { s_guarda = Time.time + 0.1f; Paure(); }
            dt = Mathf.Min(dt, 0.1f);
            for (int i = 0; i < s_tutti.Count; i++)
            {
                var g = s_tutti[i];
                g.m_c.Cane = g.m_cane != null ? g.m_passi.Pos : new Vector3(1e6f, 0f, 0f);
                g.m_c.Avanza(dt, s_paure, s_quante);
                if (g.m_cane != null) g.Cagna(dt);
            }
        }

        static void Paure()
        {
            s_quante = 0;
            var io = Ped.Instance;
            if (io != null && !io.IsInCraft) Metti(io.transform.position, io.IsCrouching ? io.Andando * 0.4f : io.Andando);
            for (int i = 0; i < Car.All.Count; i++)
            {
                var c = Car.All[i];
                if (c == null || c.RigidBody == null || !Vicino(c.transform.position, 28f)) continue;
                Vector3 v = c.RigidBody.linearVelocity;
                if (v.sqrMagnitude < 0.3f) continue;
                Metti(c.transform.position + c.transform.forward * (Mathf.Sign(c.Speed) * c.BodySize.z * 0.4f), v);
            }
            var gente = PedestrianManager.Passanti;
            for (int i = 0; i < gente.Count; i++)
                if (gente[i] != null && gente[i].Ped != null && Vicino(gente[i].transform.position, 6f)) Metti(gente[i].transform.position, gente[i].Ped.Andando);
        }

        static bool Vicino(Vector3 p, float r)
        {
            foreach (var g in s_tutti) { float l = r + g.m_c.Raggio; if ((g.Centro - p).sqrMagnitude < l * l) return true; }
            return false;
        }

        static void Metti(Vector3 p, Vector3 v) { if (s_quante < s_paure.Length) s_paure[s_quante++] = new GreggeConti.Paura { pos = p, vel = v }; }

        void Cagna(float dt)
        {
            m_passi.Vai(dt, m_c.CaneVa, m_c.CaneCorre);
            Vector3 p = m_passi.Pos;
            foreach (var o in m_c.Ostacoli)
            {
                // non passa attraverso gli alberi
                float dx = p.x - o.x, dz = p.z - o.z, l = Mathf.Sqrt(dx * dx + dz * dz), r = o.y + 0.3f;
                if (l < r && l > 0.001f) { p.x = o.x + dx / l * r; p.z = o.z + dz / l * r; }
            }
            p.y = Rilievo.Quota(p.x, p.z);
            m_passi.Pos = p;
            m_cane.transform.SetPositionAndRotation(p, Quaternion.Euler(0f, m_passi.Verso, 0f));
            float va = m_passi.Va;
            if (va < 0.1f && m_passi.Mossa == "fermo")
            {
                // vicino al pastore: un po' in piedi, un po' seduto, ogni tanto annusa per terra
                if (m_fermo <= 0f)
                {
                    m_sosta = m_sosta != "fermo" ? "fermo" : Random.value < 0.7f ? "seduto" : "annusa";
                    m_fermo = m_sosta == "fermo" ? Random.Range(2f, 6f) : m_sosta == "seduto" ? Random.Range(8f, 25f) : Random.Range(2f, 5f);
                }
                m_fermo -= dt;
                m_cane.Ritmo = 1f;
                m_cane.Mosse.Fai(m_sosta, 0.45f);
            }
            else
            {
                m_sosta = "annusa"; m_fermo = 0f;      // appena si ferma sta in piedi
                bool passo = va < 1.35f;
                string m = passo ? "passo" : va < 3.1f ? "trotto" : "corsa";
                m_cane.Ritmo = Mathf.Max(0.5f, va / (passo ? CanePasso : va < 3.1f ? CaneTrotto : CaneCorsa));
                m_cane.Mosse.Fai(m, 0.25f);
            }
            if (Time.time < m_occhi) return;
            m_occhi = Time.time + Random.Range(1.5f, 5f);
            var io = Ped.Instance;
            if (m_sosta == "annusa" && m_fermo > 0f) m_cane.NonGuarda();
            else if (io != null && (io.transform.position - p).sqrMagnitude < 12f * 12f && Random.value < 0.7f) m_cane.Guarda(io.transform, Random.Range(1.5f, 4f));
            else m_cane.Guarda(m_c.Chi[Random.Range(0, m_c.Chi.Length)].pos + Vector3.up * 0.5f, 2f);      // le tiene d'occhio
        }

        // ---------------------------------------------------------------- il disegno
        internal static void Disegna(Vector3 cam)
        {
            if (s_tutti.Count == 0) return;
            if (s_mat == null)
            {
                var mats = SalentoWorld.Instance != null ? SalentoWorld.Instance.Materials : null;
                if (mats == null) return;
                s_mat = new Material[s_mantelli.Length];
                for (int i = 0; i < s_mat.Length; i++) { s_mat[i] = mats.Get(s_mantelli[i], Color.white, 0.05f, Animali.Foglio(s_mantelli[i])); s_mat[i].enableInstancing = true; }
            }
            foreach (var l in s_gruppi.Values) l.Clear();
            foreach (var g in s_tutti)
                for (int i = 0; i < g.m_c.Chi.Length; i++)
                {
                    ref var u = ref g.m_c.Chi[i];
                    float d = (u.pos - cam).sqrMagnitude;
                    if (d > Lontano * Lontano) continue;
                    var m = Matrix4x4.TRS(u.pos, Quaternion.Euler(0f, u.verso, 0f), Vector3.one * g.m_scala[i]);
                    if (!Inquadratura.Vede(m, 1.1f)) continue;
                    var mossa = s_mosse[(int)u.fa];
                    float t = u.t;
                    if (u.fa == GreggeConti.Fa.Alza && u.giu) t = GreggeConti.Alza - t;
                    else if (mossa.gira) t += g.m_scala[i] * 40f;                  // non tutte allo stesso passo
                    var chiave = (mossa.A(t), g.m_manto[i]);
                    if (!s_gruppi.TryGetValue(chiave, out var l)) s_gruppi[chiave] = l = new List<Matrix4x4>();
                    l.Add(m);
                }
            foreach (var g in s_gruppi)
            {
                if (g.Value.Count == 0) continue;
                var rp = new RenderParams(s_mat[g.Key.Item2])
                {
                    worldBounds = new Bounds(cam, Vector3.one * (Lontano * 2f + 20f)),
                    shadowCastingMode = ShadowCastingMode.On,
                    receiveShadows = true
                };
                Graphics.RenderMeshInstanced(rp, g.Key.Item1, 0, g.Value);
            }
        }
    }
}
