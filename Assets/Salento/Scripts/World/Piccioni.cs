using System.Collections.Generic;
using System.IO;
using System.Text;
using Salento.Core;
using UnityEngine;
using UnityEngine.Rendering;

namespace Salento.World
{
    /// <summary>
    /// I piccioni delle piazze: pochi stormi attorno a chi gioca, di giorno e col tempo buono. Come si muovono lo decide StormoConti; qui c'è dove stanno, chi
    /// li spaventa, il rumore delle ali, e il disegno: le forme di ogni fotogramma sono mesh già pronte, disegnate in instancing tutte insieme.
    /// </summary>
    public class Piccioni
    {
        // ---------------------------------------------------------------- le forme
        class Mossa { public Mesh[] forme; public bool gira; public float alSecondo, velocita; }
        static readonly Dictionary<string, Mossa> s_mosse = new Dictionary<string, Mossa>();
        static readonly HashSet<string> s_volo = new HashSet<string>();
        static bool s_letto;

        static bool Pronti()
        {
            if (s_letto) return s_mosse.Count > 0;
            s_letto = true;
            var f = Resources.Load<TextAsset>("Salento/animali/piccione");
            if (f == null) return false;
            using var r = new BinaryReader(new MemoryStream(f.bytes));
            if (Encoding.ASCII.GetString(r.ReadBytes(4)) != "PICC") return false;
            int corpi = r.ReadByte();
            for (int c = 0; c < corpi; c++)
            {
                int nv = r.ReadUInt16(), nt = r.ReadUInt16();
                var uv = new Vector2[nv];
                for (int i = 0; i < nv; i++) uv[i] = new Vector2(r.ReadSingle(), r.ReadSingle());
                var t = new int[nt * 3];
                for (int i = 0; i < t.Length; i++) t[i] = r.ReadUInt16();
                int mosse = r.ReadByte();
                for (int m = 0; m < mosse; m++)
                {
                    string nome = Encoding.UTF8.GetString(r.ReadBytes(r.ReadByte()));
                    var x = new Mossa { gira = r.ReadByte() != 0, alSecondo = r.ReadSingle(), velocita = r.ReadSingle() };
                    x.forme = new Mesh[r.ReadUInt16()];
                    for (int k = 0; k < x.forme.Length; k++)
                    {
                        var p = new Vector3[nv];
                        var n = new Vector3[nv];
                        for (int i = 0; i < nv; i++) p[i] = new Vector3(r.ReadInt16(), r.ReadInt16(), r.ReadInt16()) * 0.0001f;
                        for (int i = 0; i < nv; i++) n[i] = new Vector3(r.ReadSByte(), r.ReadSByte(), r.ReadSByte()).normalized;
                        x.forme[k] = new Mesh { name = "piccione_" + nome + k, vertices = p, normals = n, uv = uv, triangles = t };
                        x.forme[k].UploadMeshData(true);
                    }
                    s_mosse[nome] = x;
                    if (c == 1) s_volo.Add(nome);
                }
            }
            return true;
        }

        // ---------------------------------------------------------------- gli stormi
        class Stormo
        {
            public StormoConti c;
            public bool[] scuro;
            public float tuba, ali, pensa;
            public bool via;                     // se ne va: niente più posti dove scendere
        }

        static readonly RaycastHit[] s_colpi = new RaycastHit[12];
        readonly List<Stormo> m_stormi = new List<Stormo>();
        readonly StormoConti.Paura[] m_paure = new StormoConti.Paura[24];
        readonly System.Random m_rng = new System.Random(41);
        readonly Dictionary<(Mesh, bool), List<Matrix4x4>> m_gruppi = new Dictionary<(Mesh, bool), List<Matrix4x4>>();
        Material[] m_mat;                        // a terra grigio, scuro; in volo grigio, scuro
        float m_cerca, m_vicini;
        int m_quante;

        const float Lontano = 130f, Via = 150f;
        static int Massimo => Cellulare.Attivo ? 1 : 3;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Azzera() { s_mosse.Clear(); s_volo.Clear(); s_letto = false; }

        static bool Giorno()
        {
            var a = SalentoAtmosphere.Instance;
            return a == null || (a.Hours > 6.5f && a.Hours < 19.3f && SalentoAtmosphere.Pioggia < 0.05f);
        }

        /// <summary>Il suolo sotto un punto: piano, all'aperto e non su un'auto o su una persona.</summary>
        static Vector3? Terra(Vector3 p)
        {
            Vector3 a = Rilievo.A(p);
            int n = Physics.RaycastNonAlloc(a + Vector3.up * 3f, Vector3.down, s_colpi, 4f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore);
            int su = -1;
            for (int i = 0; i < n; i++) if (su < 0 || s_colpi[i].point.y > s_colpi[su].point.y) su = i;
            if (su < 0) return null;
            var h = s_colpi[su];
            if (h.normal.y < 0.96f || h.rigidbody != null || h.collider is CharacterController || h.collider is CapsuleCollider || Mathf.Abs(h.point.y - a.y) > 0.4f) return null;
            return h.point;
        }

        static bool Passa(Vector3 a, Vector3 b)
        {
            Vector3 d = b - a;
            float l = d.magnitude;
            return l < 0.05f || (Mathf.Abs(d.y) < 0.5f && !Physics.Raycast(a + Vector3.up * 0.12f, d / l, l + 0.1f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore));
        }

        /// <summary>Un posto da piccioni: piazza o via pedonale, lontano da chi fa paura e dagli altri stormi.</summary>
        bool Posto(Vector3 focus, float da, float a, bool nascosto, StormoConti suo, out Vector3 dove)
        {
            dove = default;
            var net = TrafficManager.Network;
            var vicini = PedestrianManager.LocalSidewalks;
            if (net == null || vicini.Count == 0) return false;
            for (int i = 0; i < 20; i++)
            {
                int k = vicini[m_rng.Next(vicini.Count)];
                if (k >= net.sidewalks.Count) continue;
                var sw = net.sidewalks[k];
                if (sw.via.piazza == 0 && sw.via.kind != "pedestrian") continue;
                Vector3 lato = Vector3.Cross(Vector3.up, sw.dir).normalized * (m_rng.NextDouble() < 0.5 ? -1f : 1f);
                Vector3 p = Rilievo.A(sw.pos + lato * (sw.via.piazza != 0 ? sw.halfWidth + 3f : 0f));
                float d = Vector3.Distance(p, focus);
                if (d < da || d > a || (nascosto && d < 70f && PedestrianManager.SiVede(p))) continue;
                bool bene = true;
                foreach (var s in m_stormi) if (s.c != suo && (s.c.Centro - p).sqrMagnitude < 25f * 25f) bene = false;
                if (!bene) continue;
                int buoni = 0;
                for (int q = 0; q < 6; q++) { float x = q * Mathf.PI / 3f; if (Terra(p + new Vector3(Mathf.Cos(x), 0f, Mathf.Sin(x)) * 2.2f).HasValue) buoni++; }
                if (buoni < 4 || Physics.Raycast(p + Vector3.up * 0.5f, Vector3.up, 16f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore)) continue;
                dove = Terra(p) ?? p;
                return true;
            }
            return false;
        }

        void Nasce(Vector3 dove)
        {
            int n = Cellulare.Attivo ? m_rng.Next(5, 9) : m_rng.Next(6, 15);
            var s = new Stormo { c = new StormoConti(n, m_rng.Next()), scuro = new bool[n], tuba = Time.time + Random.Range(2f, 9f) };
            for (int i = 0; i < n; i++) s.scuro[i] = m_rng.NextDouble() < 0.3;
            var c = s.c;
            c.Centro = dove;
            c.Raggio = 1.6f + n * 0.17f;
            c.Terra = Terra;
            c.Passa = Passa;
            c.Tetti = Tetti(dove);
            c.Nuovo = () =>
            {
                var io = Ped.Instance;
                Vector3 f = io != null ? io.transform.position : c.Centro;
                if (s.via || !Giorno()) { s.via = true; return null; }
                if (!Posto(f, 12f, 80f, false, c, out var p)) return null;
                for (int i = 0; i < m_quante; i++) if (!m_paure[i].persona && (m_paure[i].pos - p).sqrMagnitude < 12f * 12f) return null;
                c.Tetti = Mathf.Max(c.Tetti, Tetti(p));
                return p;
            };
            c.ATerra();
            m_stormi.Add(s);
        }

        /// <summary>A che altezza si gira lì sopra: qualche metro più su del palazzo più alto attorno.</summary>
        static float Tetti(Vector3 p)
        {
            float alto = 8f;
            for (int i = 0; i < 8; i++)
            {
                float a = i * Mathf.PI / 4f;
                Vector3 q = p + new Vector3(Mathf.Cos(a), 0f, Mathf.Sin(a)) * 13f + Vector3.up * 45f;
                if (Physics.Raycast(q, Vector3.down, out var h, 44f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore)) alto = Mathf.Max(alto, h.point.y - p.y);
            }
            return Mathf.Min(alto + 4f, 34f);
        }

        /// <summary>Un botto: partono tutti quelli che lo sentono.</summary>
        public void Spavento(Vector3 dove, float raggio)
        {
            foreach (var s in m_stormi) if ((s.c.Centro - dove).sqrMagnitude < raggio * raggio) s.c.Via();
        }

        public void Passo(float dt)
        {
            var io = Ped.Instance;
            if (io == null || !Pronti()) return;
            Vector3 focus = io.transform.position;
            if (Time.time >= m_cerca)
            {
                m_cerca = Time.time + 1.3f;
                if (m_stormi.Count < Massimo && Giorno() && !Gym.Attiva && Posto(focus, 30f, 85f, true, null, out var p)) Nasce(p);
            }
            if (m_stormi.Count == 0) return;
            if (Time.time >= m_vicini) { m_vicini = Time.time + 0.1f; Paure(io, focus); }
            for (int i = m_stormi.Count - 1; i >= 0; i--)
            {
                var s = m_stormi[i];
                float d = (s.c.Centro - focus).magnitude;
                if (!Giorno() && !s.c.InVolo) { s.via = true; s.c.Via(1.5f); }
                // via del tutto: lontano, oppure in volo da un pezzo e fuori vista
                if (d > Via || (s.via && s.c.InVolo && s.c.DaQuando > 14f && (s.c.DaQuando > 60f || !Visto(s)))) { m_stormi.RemoveAt(i); continue; }
                s.c.Avanza(dt, m_paure, m_quante);
                if (s.c.Partiti > 0 && Time.time >= s.ali)
                {
                    bool tanti = s.c.InVolo;
                    s.ali = Time.time + (tanti ? 1.6f : 0.5f);
                    SalentoAudio.PlayVerso("ali", s.c.Centro + Vector3.up, tanti ? 0.75f : 0.28f, tanti ? Random.Range(0.94f, 1.06f) : Random.Range(1.15f, 1.3f));
                }
                if (Time.time >= s.tuba)
                {
                    s.tuba = Time.time + Random.Range(5f, 18f);
                    if (!s.c.InVolo && d < 28f) SalentoAudio.PlayVerso("tuba", s.c.Chi[m_rng.Next(s.c.Chi.Length)].pos, 0.3f, Random.Range(0.92f, 1.1f));
                }
            }
        }

        static bool Visto(Stormo s)
        {
            for (int i = 0; i < s.c.Chi.Length; i += 3) if (PedestrianManager.SiVede(s.c.Chi[i].pos)) return true;
            return false;
        }

        /// <summary>Chi può spaventarli, fra quelli vicini a uno stormo.</summary>
        void Paure(Ped io, Vector3 focus)
        {
            m_quante = 0;
            if (!io.IsInVehicle) Metti(focus, io.IsCrouching ? io.Andando * 0.4f : io.Andando, false);
            for (int i = 0; i < Car.All.Count; i++)
            {
                var c = Car.All[i];
                if (c == null || c.RigidBody == null || !Vicino(c.transform.position, 16f)) continue;
                Vector3 v = c.RigidBody.linearVelocity;
                if (v.sqrMagnitude < 0.3f) continue;
                Metti(c.transform.position + c.transform.forward * (Mathf.Sign(c.Speed) * c.BodySize.z * 0.4f), v, false);
            }
            foreach (var g in Guinzaglio.Tutti) if (Vicino(g.DoveCane, 12f)) Metti(g.DoveCane, g.transform.forward * 1.4f, false);
            var gente = PedestrianManager.Passanti;
            for (int i = 0; i < gente.Count; i++)
                if (gente[i] != null && gente[i].Ped != null && Vicino(gente[i].transform.position, 8f)) Metti(gente[i].transform.position, gente[i].Ped.Andando, true);
        }

        bool Vicino(Vector3 p, float r)
        {
            foreach (var s in m_stormi) { float l = r + s.c.Raggio; if (!s.c.InVolo && (s.c.Centro - p).sqrMagnitude < l * l) return true; }
            return false;
        }

        void Metti(Vector3 p, Vector3 v, bool persona)
        {
            if (m_quante < m_paure.Length) m_paure[m_quante++] = new StormoConti.Paura { pos = p, vel = v, persona = persona };
        }

        // ---------------------------------------------------------------- il disegno
        static Mesh Forma(in StormoConti.Uno u)
        {
            string n;
            float t = u.t;
            switch (u.fa)
            {
                case StormoConti.Fa.Becca: n = "becca"; break;
                case StormoConti.Fa.Passo: n = "passo"; t = u.t * (u.beccate < 0 ? StormoConti.Svelto : StormoConti.Passo) / 0.23f; break;
                case StormoConti.Fa.Parte: n = "parte"; break;
                case StormoConti.Fa.Posa: n = "posa"; break;
                case StormoConti.Fa.Vola: case StormoConti.Fa.Scende: n = u.plana ? "plana" : "batte"; t = Time.time + u.seme; break;
                default: n = "fermo"; break;
            }
            if (!s_mosse.TryGetValue(n, out var m)) return null;
            int k = (int)(Mathf.Max(0f, t) * m.alSecondo);
            return m.forme[m.gira ? k % m.forme.Length : Mathf.Min(k, m.forme.Length - 1)];
        }

        public void Disegna(Vector3 cam)
        {
            if (m_stormi.Count == 0) return;
            if (m_mat == null)
            {
                var mats = SalentoWorld.Instance != null ? SalentoWorld.Instance.Materials : null;
                if (mats == null) return;
                m_mat = new Material[4];
                string[] n = { "piccione_grigio", "piccione_scuro", "piccione_volo_grigio", "piccione_volo_scuro" };
                for (int i = 0; i < 4; i++) { m_mat[i] = mats.Get(n[i], Color.white, 0.1f, Animali.Foglio(n[i])); m_mat[i].enableInstancing = true; }
            }
            foreach (var l in m_gruppi.Values) l.Clear();
            foreach (var s in m_stormi)
                for (int i = 0; i < s.c.Chi.Length; i++)
                {
                    ref var u = ref s.c.Chi[i];
                    if ((u.pos - cam).sqrMagnitude > Lontano * Lontano) continue;
                    var f = Forma(u);
                    if (f == null) continue;
                    bool vola = u.fa >= StormoConti.Fa.Parte;
                    float muso = vola && u.fa != StormoConti.Fa.Posa ? Mathf.Clamp(-u.vel.y * 5f, -28f, 24f) : 0f;
                    var m = Matrix4x4.TRS(u.pos, Quaternion.Euler(muso, u.verso, u.rollio), Vector3.one * (0.94f + 0.12f * Mathf.Repeat(u.seme * 7.3f, 1f)));
                    if (!Inquadratura.Vede(m, 0.6f)) continue;
                    var chiave = (f, s.scuro[i]);
                    if (!m_gruppi.TryGetValue(chiave, out var l)) m_gruppi[chiave] = l = new List<Matrix4x4>();
                    l.Add(m);
                }
            foreach (var g in m_gruppi)
            {
                if (g.Value.Count == 0) continue;
                bool vola = s_mosse["batte"].forme[0].vertexCount == g.Key.Item1.vertexCount;
                var rp = new RenderParams(m_mat[(vola ? 2 : 0) + (g.Key.Item2 ? 1 : 0)])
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
