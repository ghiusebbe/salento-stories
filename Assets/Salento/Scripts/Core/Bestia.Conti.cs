using System.IO;
using System.Text;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Un animale con le ossa, letto da Resources/Salento/animali (li scrive Tools/modelli/animali.py): la forma e le mosse, già in metri e col muso
    /// verso +z. Nessun oggetto di Unity: la prova in sessione cloud è Tools/prova_animali.py.
    /// </summary>
    public class BestiaDati
    {
        public class Mossa { public string nome; public bool gira; public float alSecondo, velocita; public int quanti; public Quaternion[] q; public Vector3[] p; public float Dura => quanti / alSecondo; }

        public string[] nomi;
        public int[] padri;
        public Quaternion[] q0;                 // com'è a riposo, rispetto all'osso padre
        public Vector3[] p0;
        public Vector3[] punti, normali;
        public Vector2[] uv;
        public byte[] ossa, pesi;               // quattro per punto
        public int[][] facce;                   // una lista per materiale
        public int collare;                     // dove si attacca il guinzaglio: l'osso, e il punto nel suo sistema
        public Vector3 collareDove;
        public Mossa[] mosse;

        public int Osso(string nome) => System.Array.IndexOf(nomi, nome);
        public Mossa Cerca(string nome) { foreach (var m in mosse) if (m.nome == nome) return m; return null; }

        static string Testo(BinaryReader r) => Encoding.UTF8.GetString(r.ReadBytes(r.ReadByte()));
        static Vector3 V(BinaryReader r) => new Vector3(r.ReadSingle(), r.ReadSingle(), r.ReadSingle());

        public static BestiaDati Leggi(byte[] file)
        {
            using var r = new BinaryReader(new MemoryStream(file));
            if (Encoding.ASCII.GetString(r.ReadBytes(4)) != "ANIM") return null;
            var d = new BestiaDati();
            int n = r.ReadByte();
            d.nomi = new string[n]; d.padri = new int[n]; d.q0 = new Quaternion[n]; d.p0 = new Vector3[n];
            for (int i = 0; i < n; i++) { d.nomi[i] = Testo(r); d.padri[i] = r.ReadSByte(); }
            for (int i = 0; i < n; i++) { d.q0[i] = new Quaternion(r.ReadSingle(), r.ReadSingle(), r.ReadSingle(), r.ReadSingle()); d.p0[i] = V(r); }
            int v = r.ReadUInt16();
            d.punti = new Vector3[v]; d.normali = new Vector3[v]; d.uv = new Vector2[v]; d.ossa = new byte[v * 4]; d.pesi = new byte[v * 4];
            for (int i = 0; i < v; i++)
            {
                d.punti[i] = V(r); d.normali[i] = V(r); d.uv[i] = new Vector2(r.ReadSingle(), r.ReadSingle());
                for (int k = 0; k < 4; k++) d.ossa[i * 4 + k] = r.ReadByte();
                for (int k = 0; k < 4; k++) d.pesi[i * 4 + k] = r.ReadByte();
            }
            d.facce = new int[r.ReadByte()][];
            for (int m = 0; m < d.facce.Length; m++)
            {
                var t = d.facce[m] = new int[r.ReadUInt16() * 3];
                for (int i = 0; i < t.Length; i++) t[i] = r.ReadUInt16();
            }
            d.collare = d.Osso(Testo(r));
            d.collareDove = V(r);
            d.mosse = new Mossa[r.ReadByte()];
            for (int m = 0; m < d.mosse.Length; m++)
            {
                var x = d.mosse[m] = new Mossa { nome = Testo(r), gira = r.ReadByte() != 0, alSecondo = r.ReadSingle(), velocita = r.ReadSingle(), quanti = r.ReadUInt16() };
                x.q = new Quaternion[x.quanti * n]; x.p = new Vector3[x.quanti * n];
                for (int i = 0; i < x.q.Length; i++)
                {
                    x.q[i] = new Quaternion(r.ReadInt16() / 32767f, r.ReadInt16() / 32767f, r.ReadInt16() / 32767f, r.ReadInt16() / 32767f);
                    x.p[i] = new Vector3(r.ReadInt16(), r.ReadInt16(), r.ReadInt16()) * 0.0001f;
                }
            }
            return d;
        }
    }

    /// <summary>Le mosse di un animale: va avanti con quella che c'è, e passa a un'altra partendo dalla posa in cui sta.</summary>
    public class BestiaMosse
    {
        public readonly BestiaDati Dati;
        public readonly Quaternion[] Q;
        public readonly Vector3[] P;
        readonly Quaternion[] m_daQ;
        readonly Vector3[] m_daP;
        BestiaDati.Mossa m_ora;
        float m_t, m_passa = 1f, m_dura = 0.3f;

        public BestiaMosse(BestiaDati d)
        {
            Dati = d;
            Q = (Quaternion[])d.q0.Clone(); P = (Vector3[])d.p0.Clone();
            m_daQ = (Quaternion[])d.q0.Clone(); m_daP = (Vector3[])d.p0.Clone();
        }

        public string Che => m_ora?.nome;
        /// <summary>A quanto va se la mossa gira alla sua velocità, in metri al secondo.</summary>
        public float Velocita => m_ora != null ? m_ora.velocita : 0f;
        /// <summary>Una mossa che non gira è arrivata in fondo.</summary>
        public bool Finita => m_ora == null || (!m_ora.gira && m_t >= m_ora.Dura);

        /// <summary>dissolvenza: in quanti secondi ci arriva. da: da che punto parte, da 0 a 1.</summary>
        public void Fai(string nome, float dissolvenza = 0.3f, float da = 0f)
        {
            if (m_ora != null && m_ora.nome == nome) return;
            var m = Dati.Cerca(nome);
            if (m == null) return;
            System.Array.Copy(Q, m_daQ, Q.Length);
            System.Array.Copy(P, m_daP, P.Length);
            m_passa = m_ora == null ? 1f : 0f;
            m_ora = m;
            m_dura = Mathf.Max(0.01f, dissolvenza);
            m_t = da * m.Dura;
        }

        static Quaternion Mezza(Quaternion a, Quaternion b, float k)
        {
            float s = a.x * b.x + a.y * b.y + a.z * b.z + a.w * b.w < 0f ? -k : k, r = 1f - k;
            var q = new Quaternion(a.x * r + b.x * s, a.y * r + b.y * s, a.z * r + b.z * s, a.w * r + b.w * s);
            float l = 1f / Mathf.Sqrt(Mathf.Max(1e-9f, q.x * q.x + q.y * q.y + q.z * q.z + q.w * q.w));
            return new Quaternion(q.x * l, q.y * l, q.z * l, q.w * l);
        }

        /// <summary>ritmo: 1 = com'è fatta; 2 = il doppio più svelta.</summary>
        public void Avanza(float dt, float ritmo = 1f)
        {
            if (m_ora == null) return;
            m_t += dt * ritmo;
            m_passa = Mathf.Min(1f, m_passa + dt / m_dura);
            float f = m_t * m_ora.alSecondo;
            int a, b;
            if (m_ora.gira) { f -= Mathf.Floor(f / m_ora.quanti) * m_ora.quanti; a = (int)f % m_ora.quanti; b = (a + 1) % m_ora.quanti; }
            else { f = Mathf.Min(f, m_ora.quanti - 1f); a = (int)f; b = Mathf.Min(a + 1, m_ora.quanti - 1); }
            float u = f - Mathf.Floor(f), k = m_passa * m_passa * (3f - 2f * m_passa);
            int n = Q.Length;
            for (int i = 0; i < n; i++)
            {
                var q = Mezza(m_ora.q[a * n + i], m_ora.q[b * n + i], u);
                var p = m_ora.p[a * n + i] + (m_ora.p[b * n + i] - m_ora.p[a * n + i]) * u;
                Q[i] = k >= 1f ? q : Mezza(m_daQ[i], q, k);
                P[i] = k >= 1f ? p : m_daP[i] + (p - m_daP[i]) * k;
            }
        }
    }
}
