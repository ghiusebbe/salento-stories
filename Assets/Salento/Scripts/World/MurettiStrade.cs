using System.Collections.Generic;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// I muretti a secco lungo le strade (SalentoWorld.Muretti): in tutta la mappa sono centinaia di chilometri, quindi
    /// esistono solo attorno alla camera, fin dove arriva la nebbia. All'avvio CountrysideGenerator prende nota di ogni
    /// pezzo (i due capi, lo stile, i giunti, il suo caso); qui le zone da 200 m si creano una per fotogramma e si buttano
    /// quando ci si allontana, sempre uguali. Nuclei con la collisione, pietre in instancing fino a Muretto.Vista:
    /// come MurettiCampi per i confini dei campi.
    /// </summary>
    public class MurettiStrade : MonoBehaviour
    {
        const float Zona = 200f;
        /// <summary>Zone attorno alla camera: fin dove si vede (900 m; sul telefono 600).</summary>
        static int Raggio => Mathf.CeilToInt(900f * Salento.Core.Cellulare.Vista / Zona);

        struct Tratto
        {
            public Vector3 a, b; public Muretto.Stile stile; public char giuntoA, fine; public bool testaA, testaB; public int seme;
        }
        class Pezzo { public Mesh mesh; public Material mat; public float raggio; public readonly List<Matrix4x4> m = new List<Matrix4x4>(); }
        class Blocco
        {
            public GameObject go; public MeshBatcher nuclei; public Bounds bounds; public bool pieno;
            public readonly List<(Pezzo pezzo, Matrix4x4 m)> pietre = new List<(Pezzo, Matrix4x4)>();
        }

        SalentoWorld m_world;
        SalentoMaterials m_mats;
        PropLibrary m_lib;
        readonly Dictionary<Vector2Int, List<Tratto>> m_tratti = new Dictionary<Vector2Int, List<Tratto>>();
        readonly Dictionary<Vector2Int, Blocco> m_blocchi = new Dictionary<Vector2Int, Blocco>();
        readonly Dictionary<(string, int), Pezzo> m_pezzi = new Dictionary<(string, int), Pezzo>();
        readonly List<Vector2Int> m_via = new List<Vector2Int>();

        static Vector2Int ZonaDi(Vector3 p) => new Vector2Int(Mathf.FloorToInt(p.x / Zona), Mathf.FloorToInt(p.z / Zona));

        /// <summary>Quello del mondo, creato se manca.</summary>
        public static MurettiStrade Su(SalentoWorld world, SalentoMaterials mats)
        {
            var s = world.GetComponent<MurettiStrade>();
            if (s == null) s = world.gameObject.AddComponent<MurettiStrade>();
            s.m_world = world; s.m_mats = mats;
            s.m_lib = OsmTownBuilder.Lib(mats);
            return s;
        }

        /// <summary>Prende nota di un pezzo dritto di muretto (in piano), da costruire quando la camera è vicina.</summary>
        /// <param name="fine">il giunto con cui deve finire, se il muretto continua nel pezzo dopo; altrimenti '\0'</param>
        public void Aggiungi(Vector3 a, Vector3 b, Muretto.Stile stile, char giuntoA, char fine, bool testaA, bool testaB, int seme)
        {
            var k = ZonaDi((a + b) * 0.5f);
            if (!m_tratti.TryGetValue(k, out var l)) m_tratti[k] = l = new List<Tratto>();
            l.Add(new Tratto { a = a, b = b, stile = stile, giuntoA = giuntoA, fine = fine, testaA = testaA, testaB = testaB, seme = seme });
        }

        void Update()
        {
            var cam = Camera.main;
            if (cam == null || m_world == null || !m_world.IsBuilt) return;
            Vector3 cp = cam.transform.position;
            var qui = ZonaDi(cp);
            int raggio = Raggio;

            m_via.Clear();
            foreach (var k in m_blocchi.Keys)
                if (Mathf.Abs(k.x - qui.x) > raggio + 1 || Mathf.Abs(k.y - qui.y) > raggio + 1) m_via.Add(k);
            foreach (var k in m_via) { Butta(m_blocchi[k]); m_blocchi.Remove(k); }

            while (Crea(qui, raggio) && SalentoWorld.FattoUnPezzo()) { }
        }

        void OnEnable() => Inquadratura.Disegna(Disegna);
        void OnDisable() => Inquadratura.Togli(Disegna);

        void Disegna(Vector3 cp)
        {
            if (m_world == null || !m_world.IsBuilt) return;
            const float VistaSq = Muretto.Vista * Muretto.Vista;
            foreach (var p in m_pezzi.Values) p.m.Clear();
            foreach (var b in m_blocchi.Values)
            {
                if (!b.pieno || b.bounds.SqrDistance(cp) > VistaSq) continue;
                var vista = Inquadratura.Zona(b.bounds);
                if (vista == Inquadratura.Parte.Niente) continue;
                foreach (var (pezzo, m) in b.pietre)
                {
                    float dx = m.m03 - cp.x, dy = m.m13 - cp.y, dz = m.m23 - cp.z;
                    if (dx * dx + dy * dy + dz * dz < VistaSq && (vista == Inquadratura.Parte.Tutta || Inquadratura.Vede(m, pezzo.raggio))) pezzo.m.Add(m);
                }
            }
            foreach (var p in m_pezzi.Values)
            {
                if (p.m.Count == 0) continue;
                var rp = new RenderParams(p.mat)
                {
                    worldBounds = new Bounds(cp, Vector3.one * (Muretto.Vista * 2f + 10f)),
                    shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off,   // l'ombra la fa il nucleo
                    receiveShadows = true,
                };
                for (int s = 0; s < p.m.Count; s += 1023)
                    Graphics.RenderMeshInstanced(rp, p.mesh, 0, p.m, Mathf.Min(1023, p.m.Count - s), s);
            }
        }

        /// <summary>Una zona nuova per fotogramma (di più allo schermo nero), dalla più vicina; quelle senza muretti non costano niente.</summary>
        bool Crea(Vector2Int qui, int raggio)
        {
            for (int r = 0; r <= raggio; r++)
                for (int dz = -r; dz <= r; dz++)
                    for (int dx = -r; dx <= r; dx++)
                    {
                        if (Mathf.Max(Mathf.Abs(dx), Mathf.Abs(dz)) != r) continue;
                        var k = new Vector2Int(qui.x + dx, qui.y + dz);
                        if (m_blocchi.ContainsKey(k) || !m_tratti.TryGetValue(k, out var tratti)) continue;
                        m_blocchi[k] = Riempi(k, tratti);
                        return true;
                    }
            return false;
        }

        static void Butta(Blocco b)
        {
            if (b.nuclei != null) foreach (var mesh in b.nuclei.Meshes) SalentoWorld.SafeDestroy(mesh);
            if (b.go != null) SalentoWorld.SafeDestroy(b.go);
        }

        Blocco Riempi(Vector2Int k, List<Tratto> tratti)
        {
            var b = new Blocco { go = new GameObject($"Muretti delle strade {k.x} {k.y}") };
            b.go.transform.SetParent(transform, false);
            b.nuclei = new MeshBatcher(b.go.transform, "Muretto", true) { Subito = true };
            foreach (var t in tratti)
            {
                var stile = t.stile.Da(t.giuntoA);
                int tinta = stile.tinta;
                Muretto.Tratto(b.nuclei, m_mats, t.a, t.b, new System.Random(t.seme), stile, t.testaA, t.testaB, t.fine,
                    (nome, m) => Pietra(b, nome, m, tinta));
            }
            b.nuclei.Flush();
            return b;
        }

        void Pietra(Blocco b, string nome, Matrix4x4 m, int tinta)
        {
            if (!m_pezzi.TryGetValue((nome, tinta), out var pezzo))
            {
                pezzo = new Pezzo { mesh = m_lib.Forma(nome), mat = Muretto.Materiale(m_mats, tinta) };
                pezzo.mat.enableInstancing = true;
                m_pezzi[(nome, tinta)] = pezzo;
            }
            if (pezzo.mesh == null) return;
            m.m13 += Rilievo.Quota(m.m03, m.m23);
            pezzo.raggio = Mathf.Max(pezzo.raggio, Inquadratura.Raggio(pezzo.mesh, m));
            b.pietre.Add((pezzo, m));
            var ingombro = new Bounds(m.GetColumn(3), new Vector3(3f, 4f, 3f));
            if (b.pieno) b.bounds.Encapsulate(ingombro); else { b.bounds = ingombro; b.pieno = true; }
        }
    }
}
