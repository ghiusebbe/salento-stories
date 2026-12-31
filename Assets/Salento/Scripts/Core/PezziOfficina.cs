using System.Collections.Generic;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>La zona di un pezzo dell'officina: due pezzi della stessa zona non stanno insieme (VehicleCustomizer.SetModule).</summary>
    public sealed class PezzoMontato : MonoBehaviour
    {
        public string zona;
    }

    /// <summary>
    /// I pezzi da tuning fatti su misura per ogni auto dal "sarto" (Modelli/tuning.py, comando esporta), un file per modello:
    /// Resources/Salento/VeicoliPezzi/&lt;numero&gt;.bytes. Si costruiscono solo sull'auto che entra in officina o che esce dal garage:
    /// il traffico resta di serie e non pesa niente. Appena fatti sono spenti: li accende VehicleCustomizer, come i Mod_Opt_* dei modelli.
    /// </summary>
    public static class PezziOfficina
    {
        const string Cartella = "Salento/VeicoliPezzi/";

        sealed class Pezzo
        {
            public string nome, zona, padre;
            public Mesh mesh;
            public byte[] materiali;
        }

        static readonly Dictionary<int, List<Pezzo>> s_pezzi = new Dictionary<int, List<Pezzo>>();   // null = per quest'auto non ce ne sono
        static Material s_nero, s_cromo, s_lente;

        /// <summary>
        /// Aggiunge all'auto i suoi pezzi, spenti. "ruote" è il centro delle quattro ruote nello spazio dell'auto. Falso se non ce ne sono.
        /// Il paraurti deve essere dritto: i fari ci stanno attaccati e si storcono con lui.
        /// </summary>
        public static bool Attacca(Transform car, Transform visual, int model, Vector3 ruote)
        {
            if (car == null || visual == null) return false;
            var pezzi = Prendi(model);
            if (pezzi == null) return false;

            Material vernice = null;
            foreach (var r in visual.GetComponentsInChildren<Renderer>(true))
            {
                foreach (var m in r.sharedMaterials)
                    if (m != null && m.name.StartsWith("vernice")) { vernice = m; break; }
                if (vernice != null) break;
            }
            if (vernice == null) return false;

            Color tinta = Looks.PaintOf(car);
            var nuovi = new List<Renderer>(pezzi.Count);
            foreach (var p in pezzi)
            {
                var go = new GameObject(p.nome);
                go.transform.SetPositionAndRotation(car.TransformPoint(ruote), car.rotation);
                go.transform.SetParent(Trova(visual, p.padre) ?? visual, true);
                go.layer = visual.gameObject.layer;
                go.AddComponent<PezzoMontato>().zona = p.zona;
                go.AddComponent<MeshFilter>().sharedMesh = p.mesh;
                var mr = go.AddComponent<MeshRenderer>();
                var mats = new Material[p.materiali.Length];
                for (int i = 0; i < mats.Length; i++) mats[i] = p.materiali[i] == 0 ? vernice : Materiale(p.materiali[i]);
                mr.sharedMaterials = mats;
                go.SetActive(false);
                nuovi.Add(mr);
            }
            Looks.Paint(car, tinta);

            // da lontano si vede l'auto semplificata, senza pezzi: spariscono insieme alla carrozzeria intera
            var lg = car.GetComponent<LODGroup>();
            if (lg != null)
            {
                var livelli = lg.GetLODs();
                if (livelli.Length > 0)
                {
                    var tutti = new List<Renderer>(livelli[0].renderers);
                    tutti.AddRange(nuovi);
                    livelli[0].renderers = tutti.ToArray();
                    lg.SetLODs(livelli);
                }
            }
            return true;
        }

        static Transform Trova(Transform t, string nome)
        {
            if (string.IsNullOrEmpty(nome)) return null;
            foreach (var c in t.GetComponentsInChildren<Transform>(true))
                if (c.name == nome) return c;
            return null;
        }

        /// <summary>Stesso ordine di MATERIALI in Tools/pezzi_officina.py (0 è la vernice dell'auto).</summary>
        static Material Materiale(byte quale)
        {
            if (quale == 1) return s_nero != null ? s_nero : s_nero = Fai("plastica_tuning", new Color(0.13f, 0.13f, 0.14f), 0f, 0.35f);
            if (quale == 2) return s_cromo != null ? s_cromo : s_cromo = Fai("cromo_tuning", new Color(0.80f, 0.82f, 0.84f), 0.80f, 0.82f);
            if (s_lente == null)
            {
                s_lente = Fai("lente_tuning", Color.white, 0.1f, 0.85f);
                s_lente.mainTexture = Resources.Load<Texture2D>(Cartella + "lente");
            }
            return s_lente;
        }

        static Material Fai(string nome, Color c, float metallo, float lucido)
        {
            var m = Looks.Material(nome, c);
            if (m.HasProperty("_Metallic")) m.SetFloat("_Metallic", metallo);
            if (m.HasProperty("_Glossiness")) m.SetFloat("_Glossiness", lucido);
            return m;
        }

        static List<Pezzo> Prendi(int model)
        {
            if (s_pezzi.TryGetValue(model, out var l) && (l == null || l[0].mesh != null)) return l;
            var ta = Resources.Load<TextAsset>(Cartella + model);
            l = ta != null ? Leggi(ta.bytes, model) : null;
            if (ta != null) Resources.UnloadAsset(ta);
            s_pezzi[model] = l;
            return l;
        }

        /// <summary>Formato scritto da Tools/pezzi_officina.py ("scrivi"): se cambia uno, cambia l'altro.</summary>
        static List<Pezzo> Leggi(byte[] dati, int model)
        {
            using (var r = new System.IO.BinaryReader(new System.IO.MemoryStream(dati)))
            {
                if (r.ReadByte() != 'S' || r.ReadByte() != 'P' || r.ReadByte() != 'E' || r.ReadByte() != 'Z' || r.ReadByte() != 1)
                {
                    Debug.LogWarning($"[Salento] VeicoliPezzi/{model}: formato sconosciuto, rilancia Modelli/tuning.py esporta");
                    return null;
                }
                r.ReadBytes(32);   // impronta del modello dell'auto: la controlla Tools/validate_salento.py
                float scala = r.ReadSingle() / 32767f;
                int quanti = r.ReadByte();
                var lista = new List<Pezzo>(quanti);
                for (int q = 0; q < quanti; q++)
                {
                    var p = new Pezzo { nome = Testo(r), zona = Testo(r), padre = Testo(r) };
                    int nv = r.ReadUInt16();
                    bool conUv = r.ReadByte() != 0;
                    int sotto = r.ReadByte();
                    p.materiali = new byte[sotto];
                    var conta = new int[sotto];
                    for (int i = 0; i < sotto; i++) { p.materiali[i] = r.ReadByte(); conta[i] = (int)r.ReadUInt32(); }

                    var v = new Vector3[nv];
                    var n = new Vector3[nv];
                    for (int i = 0; i < nv; i++) v[i] = new Vector3(r.ReadInt16(), r.ReadInt16(), r.ReadInt16()) * scala;
                    for (int i = 0; i < nv; i++) n[i] = new Vector3(r.ReadSByte(), r.ReadSByte(), r.ReadSByte()).normalized;
                    p.mesh = new Mesh { name = p.nome + "_" + model };
                    p.mesh.SetVertices(v);
                    p.mesh.SetNormals(n);
                    if (conUv)
                    {
                        var uv = new Vector2[nv];
                        for (int i = 0; i < nv; i++) uv[i] = new Vector2(r.ReadSingle(), r.ReadSingle());
                        p.mesh.SetUVs(0, uv);
                    }
                    p.mesh.subMeshCount = sotto;
                    for (int k = 0; k < sotto; k++)
                    {
                        var t = new ushort[conta[k]];
                        for (int i = 0; i < t.Length; i++) t[i] = r.ReadUInt16();
                        p.mesh.SetTriangles(t, k);
                    }
                    p.mesh.UploadMeshData(true);
                    lista.Add(p);
                }
                return lista.Count > 0 ? lista : null;
            }
        }

        static string Testo(System.IO.BinaryReader r) => System.Text.Encoding.UTF8.GetString(r.ReadBytes(r.ReadByte()));
    }
}
