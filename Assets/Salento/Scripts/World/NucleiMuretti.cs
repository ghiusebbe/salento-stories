using System.Collections.Generic;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// I nuclei dei muretti di un <see cref="MeshBatcher"/> (il trapezio solido sotto le pietre). Dei moduli si tiene solo la
    /// ricetta, pochi numeri l'uno (nel Salento sono più di centomila): le mesh, divise in riquadri, si rifanno da lì. Così
    /// quando un'auto sfonda un muretto (<see cref="CrolloMuretti"/>) si rifà un riquadro solo, e nessuna mesh resta in RAM.
    /// </summary>
    public class NucleiMuretti
    {
        /// <summary>Un modulo di muretto, in piano: centro, giro (z = lungo il muro), misure, casella della texture.</summary>
        public struct Modulo
        {
            public float x, z, gradi, lungo, alto;
            public byte k;
        }

        /// <summary>Chi disegna le pietre per conto suo (i muretti dei campi) e non con PropInstancer.</summary>
        public interface IPietre
        {
            /// <summary>Toglie dal mondo i pezzi posati in quel punto (x, z) e li aggiunge alla lista.</summary>
            void Stacca(Vector3 p, List<Abbattibili.Presa> prese);
            void Rimetti(List<Abbattibili.Presa> prese);
        }

        /// <summary>I moduli di una stessa pietra in un riquadro: un oggetto, una mesh, un collider.</summary>
        public class Blocco
        {
            public NucleiMuretti di;
            public Material mat;
            public readonly List<Modulo> moduli = new List<Modulo>();
            public float x0 = float.MaxValue, z0 = float.MaxValue, x1 = float.MinValue, z1 = float.MinValue;
            public GameObject go;
            public Mesh mesh;
            public MeshCollider urto;       // arriva quando la fisica ha finito di prepararlo

            public bool Solido => urto != null || go != null && go.TryGetComponent(out urto);

            /// <summary>Rifà subito mesh e collider coi moduli che ha adesso.</summary>
            public void Rifai()
            {
                if (go == null) return;
                var vecchia = mesh;
                s_mb.Clear();
                foreach (var m in moduli) Muretto.Nucleo(s_mb, m, null);
                Rilievo.Posa(s_mb);
                mesh = s_mb.ToMesh(go.name);
                go.GetComponent<MeshFilter>().sharedMesh = mesh;
                if (Solido) { urto.sharedMesh = null; urto.sharedMesh = moduli.Count > 0 ? mesh : null; }
                if (Application.isPlaying) mesh.UploadMeshData(true);
                di.m_batcher.Meshes.Remove(vecchia);
                di.m_batcher.Meshes.Add(mesh);
                SalentoWorld.SafeDestroy(vecchia);
            }
        }

        internal static readonly MeshBuilder s_mb = new MeshBuilder();

        readonly MeshBatcher m_batcher;
        readonly Transform m_parent;
        readonly string m_nome;
        readonly float m_lato;          // lato dei riquadri; 0 = uno solo
        readonly Dictionary<(int, int, Material), Blocco> m_blocchi = new Dictionary<(int, int, Material), Blocco>();
        readonly List<Blocco> m_nuovi = new List<Blocco>();
        /// <summary>Il paese che li ha messi (PropInstancer.Owner); 0 = se ne vanno solo col loro batcher.</summary>
        public int owner;
        public IPietre pietre;

        public NucleiMuretti(MeshBatcher batcher, Transform parent, string nome, float lato)
        {
            m_batcher = batcher; m_parent = parent; m_nome = nome; m_lato = lato;
            owner = PropInstancer.Owner;
        }

        public void Add(Material mat, Modulo m)
        {
            var k = m_lato > 0f ? (Mathf.FloorToInt(m.x / m_lato), Mathf.FloorToInt(m.z / m_lato), mat) : (0, 0, mat);
            if (!m_blocchi.TryGetValue(k, out var b))
            {
                m_blocchi[k] = b = new Blocco { di = this, mat = mat };
                m_nuovi.Add(b);
            }
            b.moduli.Add(m);
            float r = m.lungo * 0.5f + 0.5f;
            b.x0 = Mathf.Min(b.x0, m.x - r); b.x1 = Mathf.Max(b.x1, m.x + r);
            b.z0 = Mathf.Min(b.z0, m.z - r); b.z1 = Mathf.Max(b.z1, m.z + r);
        }

        public void Flush()
        {
            var passi = FlushSteps();
            while (passi.MoveNext()) { }
        }

        /// <summary>Le mesh dei riquadri aggiunti dall'ultima volta, qualcuna per passo.</summary>
        public System.Collections.IEnumerator FlushSteps()
        {
            int fatti = 0;
            foreach (var b in m_nuovi)
            {
                s_mb.Clear();
                foreach (var m in b.moduli) Muretto.Nucleo(s_mb, m, null);
                Rilievo.Posa(s_mb);
                b.go = new GameObject($"{m_nome}_{b.mat.name}");
                b.go.transform.SetParent(m_parent, false);
                b.go.isStatic = true;
                b.mesh = s_mb.ToMesh(b.go.name);
                b.go.AddComponent<MeshFilter>().sharedMesh = b.mesh;
                b.go.AddComponent<MeshRenderer>().sharedMaterial = b.mat;
                if (m_batcher.Subito)
                {
                    m_batcher.Meshes.Add(b.mesh);
                    MeshBatcher.AddBakedCollider(b.go, b.mesh);
                }
                else m_batcher.AccodaCollider(b.go, b.mesh);
                if (Application.isPlaying) CrolloMuretti.Segna(b);
                if ((++fatti & 7) == 0) yield return null;
            }
            m_nuovi.Clear();
            m_blocchi.Clear();       // un modulo aggiunto dopo va in un riquadro nuovo
        }
    }
}
