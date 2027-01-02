using System;
using System.Collections.Generic;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Capelli e barba di Uccio, quelli che fa il barbiere: la testa rasata (forma "Corpo_Cranio", la aggiunge CranioUccio quando Unity importa il modello),
    /// il viso ridipinto (viso rasato, più il velo dei capelli e quello della barba) e le ciocche appese all'osso della testa. Ogni taglio va con ogni barba
    /// e con ogni vestito. Senza taglio (stringa vuota) restano i capelli del modello, che sono i suoi di sempre.
    /// I file sono in Resources/Salento/Tagli e li scrive Tools/tagli_in_gioco.py; nomi e prezzi sono in barbiere.json (Missions/Barbiere.cs).
    /// </summary>
    public class Taglio : MonoBehaviour
    {
        public const string Cranio = "Corpo_Cranio", Punto = "Taglio", CapelliDa = "capelli_", BarbaDa = "barba_";
        const string Cartella = "Salento/Tagli/";

        /// <summary>Che cosa ha in testa e in faccia Uccio: gli id di barbiere.json, vuoto = come sempre.</summary>
        public static string Capelli { get; private set; } = "";
        public static string Barba { get; private set; } = "";

        static readonly Dictionary<string, Mesh> s_ciocche = new Dictionary<string, Mesh>();
        static Material s_mescola, s_ciocca;

        SkinnedMeshRenderer m_smr;
        Transform m_punto;
        int m_cranio, m_viso;
        Material m_era, m_mio;          // il materiale della testa com'è nel modello, e quello col viso ridipinto
        Texture2D m_dipinto;
        GameObject m_capelli, m_barba;
        bool m_coperto;

        /// <summary>Dal salvataggio, prima che Uccio compaia.</summary>
        public static void Ricorda(string capelli, string barba) { Capelli = capelli ?? ""; Barba = barba ?? ""; }

        /// <summary>Uccio appena comparso, o appena cambiato d'abito: gli rimette taglio e barba.</summary>
        public static void Vesti(Transform aspetto)
        {
            if (Capelli == "" && Barba == "") return;
            Di(aspetto)?.Metti(Capelli, Barba);
        }

        /// <summary>Cambia taglio e barba a chi gioca. 'prova' = solo per farglieli vedere allo specchio: se si alza così, torna quello che aveva.</summary>
        public static bool Scegli(string capelli, string barba, bool prova = false)
        {
            if (!prova) Ricorda(capelli, barba);
            var ped = Ped.Instance;
            var aspetto = ped != null ? ped.transform.Find("Aspetto") : null;
            var t = Looks.PlayerModel == 0 && aspetto != null ? Di(aspetto) : null;
            if (t == null) return false;
            t.Metti(capelli ?? "", barba ?? "");
            return true;
        }

        /// <summary>Sotto il passamontagna ciocche e barba non si disegnano: spunterebbero dalla lana.</summary>
        public static void Copri(Transform aspetto, bool si)
        {
            var t = aspetto != null ? aspetto.GetComponent<Taglio>() : null;
            if (t == null) return;
            t.m_coperto = si;
            t.Mostra(t.m_capelli);
            t.Mostra(t.m_barba);
        }

        static Taglio Di(Transform aspetto)
        {
            var t = aspetto.GetComponent<Taglio>();
            if (t != null) return t.m_smr != null ? t : null;
            t = aspetto.gameObject.AddComponent<Taglio>();
            if (t.Lega()) return t;
            Debug.LogWarning("[Salento] Il modello di Uccio non ha ancora il cranio per i tagli: in Unity, clic destro su Resources/Salento/Personaggi/uccio*.fbx e poi Reimport");
            return null;
        }

        bool Lega()
        {
            foreach (var x in GetComponentsInChildren<Transform>(true)) if (x.name == Punto) { m_punto = x; break; }
            if (m_punto == null) return false;
            foreach (var r in GetComponentsInChildren<SkinnedMeshRenderer>(true))
            {
                var m = r.sharedMesh;
                if (m == null) continue;
                m_cranio = -1;
                for (int i = m.blendShapeCount - 1; i >= 0 && m_cranio < 0; i--) if (m.GetBlendShapeName(i).EndsWith(Cranio, StringComparison.Ordinal)) m_cranio = i;
                if (m_cranio < 0) continue;
                var mat = r.sharedMaterials;
                m_viso = Array.FindIndex(mat, q => q != null && q.name.IndexOf("head", StringComparison.OrdinalIgnoreCase) >= 0);
                if (m_viso < 0) continue;
                m_era = mat[m_viso];
                m_smr = r;
                return true;
            }
            return false;
        }

        void Metti(string capelli, string barba)
        {
            bool suoi = capelli == "";
            m_smr.SetBlendShapeWeight(m_cranio, suoi ? 0f : 100f);
            Dipingi(capelli, barba);
            Appendi(ref m_capelli, suoi ? null : CapelliDa + capelli, "Capelli");
            Appendi(ref m_barba, barba == "" ? null : BarbaDa + barba, "Barba");
            var f = GetComponentInParent<Faccia>();
            if (f != null) f.Rilega();                   // la barba segue la bocca
        }

        /// <summary>La barba che si muove con la bocca (Faccia), se ne ha una.</summary>
        public static SkinnedMeshRenderer BarbaDi(Transform aspetto)
        {
            var t = aspetto != null ? aspetto.GetComponentInChildren<Taglio>() : null;
            return t != null && t.m_barba != null ? t.m_barba.GetComponent<SkinnedMeshRenderer>() : null;
        }

        /// <summary>Il viso: sotto il suo (o quello rasato), sopra il velo dei capelli e poi quello della barba. Una volta sola, a ogni cambio.</summary>
        void Dipingi(string capelli, string barba)
        {
            if (capelli == "" && barba == "") { Materiale(m_era); return; }
            Texture sotto = capelli == "" ? m_era.mainTexture : Resources.Load<Texture2D>(Cartella + "viso_rasato");
            if (s_mescola == null) s_mescola = new Material(Resources.Load<Shader>("Salento/Taglio")) { name = "taglio" };
            Strato("_Capelli", capelli == "" ? null : CapelliDa + capelli);
            Strato("_Barba", barba == "" ? null : BarbaDa + barba);
            const int Lato = 512;
            var rt = RenderTexture.GetTemporary(Lato, Lato, 0, RenderTextureFormat.ARGB32);
            Graphics.Blit(sotto, rt, s_mescola);
            if (m_dipinto == null) m_dipinto = new Texture2D(Lato, Lato, TextureFormat.RGBA32, true) { name = "viso_uccio", wrapMode = TextureWrapMode.Clamp, anisoLevel = 2 };
            var prima = RenderTexture.active;
            RenderTexture.active = rt;
            m_dipinto.ReadPixels(new Rect(0, 0, Lato, Lato), 0, 0);
            m_dipinto.Apply(true);
            RenderTexture.active = prima;
            RenderTexture.ReleaseTemporary(rt);
            if (m_mio == null) m_mio = new Material(m_era) { name = m_era.name + "_taglio" };
            m_mio.mainTexture = m_dipinto;
            Materiale(m_mio);
        }

        static void Strato(string dove, string file)
        {
            var t = file != null ? Resources.Load<Texture2D>(Cartella + file) : null;
            s_mescola.SetTexture(dove, t);
            s_mescola.SetFloat(dove + "Si", t != null ? 1f : 0f);
        }

        void Materiale(Material m)
        {
            var tutti = m_smr.sharedMaterials;
            if (tutti[m_viso] == m) return;
            tutti[m_viso] = m;
            m_smr.sharedMaterials = tutti;
        }

        void Appendi(ref GameObject ogg, string file, string nome)
        {
            var mesh = file != null ? Ciocche(file) : null;
            if (mesh == null)                            // a zero, macchinetta, barba corta: sono solo dipinti
            {
                if (ogg != null) { ogg.SetActive(false); Destroy(ogg); }
                ogg = null;
                return;
            }
            if (ogg == null)
            {
                ogg = new GameObject(nome) { layer = m_smr.gameObject.layer };
                ogg.transform.SetParent(m_punto, false);
                Renderer r = mesh.blendShapeCount > 0 ? ogg.AddComponent<SkinnedMeshRenderer>() : ogg.AddComponent<MeshRenderer>();
                if (mesh.blendShapeCount == 0) ogg.AddComponent<MeshFilter>();
                if (s_ciocca == null)
                    s_ciocca = new Material(Resources.Load<Shader>("Salento/Ciocche")) { name = "ciocche_uccio", mainTexture = Resources.Load<Texture2D>(Cartella + "ciocche") };
                r.sharedMaterial = s_ciocca;
                r.shadowCastingMode = m_smr.shadowCastingMode;
                r.receiveShadows = m_smr.receiveShadows;
            }
            if (ogg.TryGetComponent<MeshFilter>(out var mf)) mf.sharedMesh = mesh;
            else
            {
                var smr = ogg.GetComponent<SkinnedMeshRenderer>();
                smr.sharedMesh = mesh;
                var b = mesh.bounds;
                b.Expand(0.04f);                         // la bocca che si apre
                smr.localBounds = b;
            }
            Mostra(ogg);
        }

        void Mostra(GameObject ogg)
        {
            if (ogg == null) return;
            ogg.SetActive(!m_coperto);
            var r = ogg.GetComponent<Renderer>();
            r.enabled = m_smr.enabled;                   // in un'auto chiusa il corpo è spento
            r.forceRenderingOff = m_smr.forceRenderingOff;
        }

        void OnDestroy()
        {
            if (m_mio != null) Destroy(m_mio);
            if (m_dipinto != null) Destroy(m_dipinto);
        }

        // ------------------------------------------------------------------ le ciocche (il formato è spiegato in Tools/tagli_in_gioco.py)

        static Mesh Ciocche(string file)
        {
            if (s_ciocche.TryGetValue(file, out var mesh) && mesh != null) return mesh;
            var dati = Resources.Load<TextAsset>(Cartella + file);
            if (dati == null) return null;
            var b = dati.bytes;
            int dove = 4;
            int Intero() { int x = BitConverter.ToInt32(b, dove); dove += 4; return x; }
            float Corto() { short x = BitConverter.ToInt16(b, dove); dove += 2; return x; }
            int Numero() { int x = BitConverter.ToUInt16(b, dove); dove += 2; return x; }
            int n = Intero(), nt = Intero(), forme = Intero();
            var v = new Vector3[n];
            for (int i = 0; i < n; i++) v[i] = new Vector3(Corto(), Corto(), Corto()) * 1e-4f;
            var normali = new Vector3[n];
            for (int i = 0; i < n; i++, dove += 3) normali[i] = new Vector3((sbyte)b[dove], (sbyte)b[dove + 1], (sbyte)b[dove + 2]).normalized;
            var uv = new Vector2[n];
            for (int i = 0; i < n; i++) uv[i] = new Vector2(Numero(), Numero()) / 65535f;
            var tri = new int[nt * 3];
            for (int i = 0; i < tri.Length; i++) tri[i] = Numero();
            mesh = new Mesh { name = file, vertices = v, normals = normali, uv = uv, triangles = tri };
            for (int f = 0; f < forme; f++)
            {
                int lungo = b[dove++];
                string nome = System.Text.Encoding.ASCII.GetString(b, dove, lungo);
                dove += lungo;
                var chi = new int[Intero()];
                for (int i = 0; i < chi.Length; i++) chi[i] = Numero();
                var d = new Vector3[n];
                foreach (int i in chi) d[i] = new Vector3(Corto(), Corto(), Corto()) * 1e-5f;
                mesh.AddBlendShapeFrame(nome, 100f, d, null, null);
            }
            mesh.RecalculateBounds();
            mesh.UploadMeshData(false);
            s_ciocche[file] = mesh;
            Resources.UnloadAsset(dati);
            return mesh;
        }
    }
}
