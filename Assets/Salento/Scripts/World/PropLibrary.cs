using System;
using System.Collections.Generic;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Oggetti ripetuti della campagna (ulivi, pajare...) da Resources/Salento/Props/*.json,
    /// esportati da Tools/modelli/props_campagna.py. Vengono copiati nelle mesh unite (MeshBatcher):
    /// migliaia di ulivi costano poche draw call. Un luogo può avere qui il suo modello intero (campo "modello" in
    /// world.json, es. stazione_lecce): materiali "deco_..." = senza collisione, "luci" = punti luce di notte (x, y, z).
    /// </summary>
    public class PropLibrary
    {
        // tex (facoltativo): texture in Resources/Salento/Textures/<tex>; uv (facoltativo): coordinate texture per vertice
        // mappa, riflessi, stanza, lucido, rilievo, uv2 (facoltativi): gli interni con la luce in un'immagine (Tools/modelli/luce_mappa.py)
        // come, cambia (facoltativi): la stessa stanza con altri colori e altri cartelli (Tools/modelli/varianti.py); dentro non c'è nessuna forma
        // luci (facoltativo): disegno in bianco dei vetri che di notte si accendono; celle = stanze per texture, accese = quante (0-1)
        [Serializable] class PropMat { public string name; public string tex; public bool cutout; public string luci; public List<float> celle = new List<float>(); public float accese = 0.35f; public List<float> color = new List<float>(); public List<float> lucido = new List<float>(); public string rilievo; }
        [Serializable] class PropPart { public int m; public List<float> v = new List<float>(); public List<float> n = new List<float>(); public List<float> uv = new List<float>(); public List<int> t = new List<int>(); public List<int> pietre = new List<int>(); public List<int> c = new List<int>(); public List<float> uv2 = new List<float>(); }
        [Serializable] class PropJson { public List<PropMat> materials = new List<PropMat>(); public List<PropPart> parts = new List<PropPart>(); public List<float> box = new List<float>(); public List<float> luci = new List<float>(); public string mappa, riflessi; public List<float> stanza = new List<float>(); public string come; public List<PropMat> cambia = new List<PropMat>(); }

        class Part
        {
            public Material mat;
            public bool solid;       // tronchi, pietre: con collider; foglie: senza
            public Vector3[] v, n;
            public Vector2[] uv;     // null: coordinate "a parete" calcolate al momento
            public int[] t;
            public Color32[] luce;   // solo gli interni: luci e ombre cotte nei vertici (Tools/modelli/luce_cotta.py)
            public Vector2[] uv2;    // o nell'immagine della stanza (luce_mappa.py): allora "luce" è tutta a zero, alfa compresa
            public int[] pietre;     // solo i muretti: quanti triangoli ha ogni pietra
            public Mesh mesh;        // per l'instancing, creata al primo uso
            public Bounds? ingombro; // calcolato una volta: lo chiede ogni albero, e sono mezzo milione
            public Part Copia() => (Part)MemberwiseClone();
        }

        readonly Dictionary<string, List<Part>> m_props = new Dictionary<string, List<Part>>();
        readonly Dictionary<string, List<float>> m_scatole = new Dictionary<string, List<float>>();
        readonly Dictionary<string, (string luce, string riflessi)> m_mappe = new Dictionary<string, (string, string)>();
        readonly Dictionary<string, Vector3[]> m_luci = new Dictionary<string, Vector3[]>();
        readonly Dictionary<string, List<(Mesh, Material)>> m_merged = new Dictionary<string, List<(Mesh, Material)>>();

        static Bounds PartBounds(Part p)
        {
            if (p.ingombro is Bounds pronto) return pronto;
            var b = new Bounds(p.v[0], Vector3.zero);
            foreach (var v in p.v) b.Encapsulate(v);
            p.ingombro = b;
            return b;
        }

        /// <summary>Le parti dell'oggetto unite in una mesh per materiale (uv "a parete" se il modello non le ha).</summary>
        static List<(Mesh, Material)> Merge(string name, List<Part> parts, bool scaricaRam = true)
        {
            var list = new List<(Mesh, Material)>();
            var byMat = new Dictionary<Material, MeshBuilder>();
            var cotte = new Dictionary<Material, List<Color32>>();
            var mappe = new Dictionary<Material, List<Vector2>>();
            foreach (var part in parts)
            {
                if (!byMat.TryGetValue(part.mat, out var mb)) byMat[part.mat] = mb = new MeshBuilder();
                int off = mb.vertices.Count;
                for (int i = 0; i < part.v.Length; i++)
                {
                    mb.vertices.Add(part.v[i]);
                    mb.normals.Add(part.n[i]);
                    mb.uvs.Add(part.uv != null ? part.uv[i] : new Vector2((part.v[i].x + part.v[i].z) * 0.5f, part.v[i].y));
                }
                foreach (int t in part.t) mb.triangles.Add(off + t);
                if (part.luce == null) continue;
                if (!cotte.TryGetValue(part.mat, out var cotta)) cotte[part.mat] = cotta = new List<Color32>();
                cotta.AddRange(part.luce);
                if (!mappe.TryGetValue(part.mat, out var mappa)) mappe[part.mat] = mappa = new List<Vector2>();
                if (part.uv2 != null) mappa.AddRange(part.uv2);
                else for (int i = 0; i < part.v.Length; i++) mappa.Add(Vector2.zero);
            }
            foreach (var kv in byMat)
            {
                var mesh = kv.Value.ToMesh(name);
                if (cotte.TryGetValue(kv.Key, out var luce) && luce.Count == mesh.vertexCount)
                {
                    mesh.SetColors(luce);
                    if (mappe[kv.Key].Exists(x => x != Vector2.zero)) mesh.SetUVs(1, mappe[kv.Key]);
                }
                if (scaricaRam) mesh.UploadMeshData(true);
                list.Add((mesh, kv.Key));
            }
            return list;
        }

        public static PropLibrary Load(SalentoMaterials mats)
        {
            var lib = new PropLibrary();
            Texture2D Tex(string t) => string.IsNullOrEmpty(t) ? null : Resources.Load<Texture2D>("Salento/Textures/" + t);
            var varianti = new List<(string nome, PropJson json)>();
            var stanze = new Dictionary<string, PropJson>();
            foreach (var ta in Resources.LoadAll<TextAsset>("Salento/Props"))
            {
                try
                {
                    var json = JsonUtility.FromJson<PropJson>(ta.text);
                    if (!string.IsNullOrEmpty(json.come)) { varianti.Add((ta.name, json)); continue; }
                    var parts = new List<Part>();
                    foreach (var p in json.parts)
                    {
                        var pm = json.materials[p.m];
                        var color = new Color(pm.color[0], pm.color[1], pm.color[2]);
                        bool ornamento = pm.name.StartsWith("deco_");      // cornici, cartelli, ante aperte: si passa attraverso
                        string nome = ornamento ? pm.name.Substring(5) : pm.name;
                        // le pietre a secco usano la texture delle pietre, i vetri dei lampioni il vetro caldo,
                        // gli oggetti da Poly Haven la loro texture, le altre parti il loro colore
                        Material mat;
                        if (nome.StartsWith("pietra_a_secco")) mat = mats.PietraSeccaTinta(nome, color);
                        else if (nome.StartsWith("lanterna")) mat = mats.Lanterna;
                        else if (nome.StartsWith("vetro_chiaro")) mat = mats.Get("vetro_chiaro", new Color(0.8f, 0.9f, 0.95f), 0.95f, null, 0.16f);      // ci si guarda attraverso
                        else if (nome.StartsWith("vetro")) mat = mats.Vetro;
                        else if (!string.IsNullOrEmpty(pm.tex))
                            mat = mats.Get("prop_" + nome, color, 0.1f, Resources.Load<Texture2D>("Salento/Textures/" + pm.tex), cutout: pm.cutout);
                        else mat = mats.Get("prop_" + nome, color);
                        if (!string.IsNullOrEmpty(pm.luci) && pm.celle.Count == 2) mats.ConFinestre(mat, pm.luci, pm.celle[0], pm.celle[1], pm.accese);
                        bool inMappa = p.uv2.Count > 0 && p.uv2.Count / 2 == p.v.Count / 3, cotta = inMappa || p.c.Count > 0 && p.c.Count == p.v.Count;
                        if (cotta && !string.IsNullOrEmpty(json.mappa))
                            mat = mats.Interno(ta.name, nome, color, Tex(pm.tex), pm.lucido, Tex(pm.rilievo), json.stanza);
                        else if (cotta) mat = mats.Interno(nome, color, Tex(pm.tex));
                        var part = new Part
                        {
                            mat = mat,
                            solid = !ornamento && !nome.Contains("foglie") && !nome.StartsWith("vetro"),
                            v = new Vector3[p.v.Count / 3],
                            n = new Vector3[p.n.Count / 3],
                            uv = p.uv.Count > 0 ? new Vector2[p.uv.Count / 2] : null,
                            t = p.t.ToArray(),
                            pietre = p.pietre.Count > 0 ? p.pietre.ToArray() : null,
                        };
                        if (cotta)
                        {
                            part.luce = new Color32[part.v.Length];
                            for (int i = 0; i < part.luce.Length && !inMappa; i++) part.luce[i] = new Color32((byte)p.c[i * 3], (byte)p.c[i * 3 + 1], (byte)p.c[i * 3 + 2], 255);
                        }
                        if (inMappa)
                        {
                            part.uv2 = new Vector2[part.v.Length];
                            for (int i = 0; i < part.uv2.Length; i++) part.uv2[i] = new Vector2(p.uv2[i * 2], p.uv2[i * 2 + 1]);
                        }
                        if (part.uv != null)
                            for (int i = 0; i < part.uv.Length; i++) part.uv[i] = new Vector2(p.uv[i * 2], p.uv[i * 2 + 1]);
                        for (int i = 0; i < part.v.Length; i++)
                        {
                            part.v[i] = new Vector3(p.v[i * 3], p.v[i * 3 + 1], p.v[i * 3 + 2]);
                            part.n[i] = new Vector3(p.n[i * 3], p.n[i * 3 + 1], p.n[i * 3 + 2]);
                        }
                        parts.Add(part);
                    }
                    lib.m_props[ta.name] = parts;
                    if (!string.IsNullOrEmpty(json.mappa)) { lib.m_mappe[ta.name] = (json.mappa, json.riflessi); stanze[ta.name] = json; }
                    if (json.box != null && json.box.Count > 0) lib.m_scatole[ta.name] = json.box;
                    var luci = new Vector3[json.luci.Count / 3];
                    for (int i = 0; i < luci.Length; i++) luci[i] = new Vector3(json.luci[i * 3], json.luci[i * 3 + 1], json.luci[i * 3 + 2]);
                    lib.m_luci[ta.name] = luci;
                }
                catch (Exception e)
                {
                    Debug.LogWarning($"[Salento] Oggetto '{ta.name}' non valido: {e.Message}");
                }
            }
            foreach (var (nome, json) in varianti)
            {
                if (!stanze.TryGetValue(json.come, out var madre)) { Debug.LogWarning($"[Salento] '{nome}': la stanza '{json.come}' non c'è"); continue; }
                // le forme e la luce sono le stesse, condivise: di suo la variante ha solo i materiali che cambiano
                var parti = new List<Part>();
                for (int i = 0; i < madre.parts.Count; i++)
                {
                    var p = lib.m_props[json.come][i].Copia();
                    var pm = json.cambia.Find(x => x.name == madre.materials[madre.parts[i].m].name);
                    if (pm != null)
                    {
                        var tinta = new Color(pm.color[0], pm.color[1], pm.color[2]);
                        // schermi e cartelli accesi non hanno la luce della stanza: il nome comincia uguale, perché è dal nome che si accendono
                        p.mat = p.luce != null ? mats.Interno(nome, pm.name, tinta, Tex(pm.tex), pm.lucido, Tex(pm.rilievo), madre.stanza) : mats.Get("prop_" + pm.name + "_" + nome, tinta, 0.1f, Tex(pm.tex));
                    }
                    parti.Add(p);
                }
                lib.m_props[nome] = parti;
                lib.m_mappe[nome] = (madre.mappa, madre.riflessi);
                lib.m_luci[nome] = lib.m_luci[json.come];
                if (lib.m_scatole.TryGetValue(json.come, out var scatole)) lib.m_scatole[nome] = scatole;
            }
            return lib;
        }

        public bool Has(string name) => m_props.ContainsKey(name);

        /// <summary>Punti luce del modello, nelle sue coordinate (vuoto se non ne ha).</summary>
        public Vector3[] Luci(string name) => m_luci.TryGetValue(name, out var l) ? l : Array.Empty<Vector3>();

        /// <summary>La mesh di un oggetto con un materiale solo (i pezzi di muretto), per chi lo disegna da sé; null se manca.</summary>
        public Mesh Forma(string name)
        {
            if (!m_props.TryGetValue(name, out var parts)) return null;
            if (!m_merged.TryGetValue(name, out var merged)) m_merged[name] = merged = Merge(name, parts);
            return merged[0].Item1;
        }

        /// <summary>Le pietre di un pezzo di muretto, una per una; null se il pezzo non c'è o non è un muretto.</summary>
        public (PietreMuretto.Pietra[] pietre, Vector3[] v, Vector3[] n, Vector2[] uv, int[] t, int[] gruppi)? Pietre(string name)
        {
            if (!m_props.TryGetValue(name, out var parts) || parts[0].pietre == null || parts[0].uv == null) return null;
            var p = parts[0];
            return (PietreMuretto.Dividi(p.v, p.n, p.uv, p.t, p.pietre), p.v, p.n, p.uv, p.t, p.pietre);
        }

        /// <summary>Le mesh del modello, una per materiale: per chi lo disegna da sé (Colture, Cascata). Null se non c'è.</summary>
        public List<(Mesh mesh, Material mat)> Pezzi(string name, bool leggibile = false)
        {
            if (!m_props.TryGetValue(name, out var parts)) return null;
            if (!m_merged.TryGetValue(name, out var merged) || (leggibile && !merged.TrueForAll(x => x.Item1 != null && x.Item1.isReadable)))
                m_merged[name] = merged = Merge(name, parts, !leggibile);
            return merged;
        }

        /// <summary>Scatole di collisione del modello, sei numeri l'una (centro x y z, lati x y z); null = ci si passa attraverso.</summary>
        public List<float> Scatole(string name) => m_scatole.TryGetValue(name, out var b) ? b : null;

        /// <summary>Un oggetto vero e a sé (non fuso nelle mesh del paese, non posato sul terreno): per i pezzi che si
        /// muovono, come la serranda di un'officina, o che stanno altrove, come un interno. Senza collider.</summary>
        public (Transform oggetto, Bounds bounds)? CreaOggetto(string name, Transform parent)
        {
            if (!m_props.TryGetValue(name, out var parts)) return null;
            if (!m_merged.TryGetValue(name, out var merged)) m_merged[name] = merged = Merge(name, parts);
            if (m_mappe.TryGetValue(name, out var mappa))              // la prima volta che la stanza serve: le sue due immagini
            {
                m_mappe.Remove(name);
                Texture2D luce = Resources.Load<Texture2D>("Salento/Textures/" + mappa.luce), riflessi = Resources.Load<Texture2D>("Salento/Textures/" + mappa.riflessi);
                foreach (var p in parts)
                    if (p.luce != null) { p.mat.SetTexture("_Luce", luce); if (riflessi != null) p.mat.SetTexture("_Riflessi", riflessi); }
            }
            var root = new GameObject(name).transform;
            root.SetParent(parent, false);
            var b = PartBounds(parts[0]);
            foreach (var p in parts) b.Encapsulate(PartBounds(p));
            foreach (var (mesh, mat) in merged)
            {
                var go = new GameObject(mat.name);
                go.transform.SetParent(root, false);
                go.AddComponent<MeshFilter>().sharedMesh = mesh;
                go.AddComponent<MeshRenderer>().sharedMaterial = mat;
            }
            return (root, b);
        }

        static bool Albero(string name) => name.StartsWith("ulivo_") || name.StartsWith("leccio_") || name.StartsWith("pino_") || name.StartsWith("palma_");

        const float TroncoSottile = 0.22f;

        /// <summary>Il tronco dell'albero (la prima parte del modello) diventa solido quando il giocatore è vicino.</summary>
        static void Tronco(string name, List<Part> parts, Vector3 pos, float scale)
        {
            Bounds b = PartBounds(parts[0]);
            float r = Mathf.Clamp(Mathf.Min(b.extents.x, b.extents.z) * scale * 0.6f, 0.15f, 0.6f);
            // l'ulivo ha il ceppo alto 70 cm e poi i fusti: la capsula sale comunque oltre la testa, non si scavalca
            float alto = Mathf.Max(b.size.y, 2.8f) * scale;
            // lecci giovani e palme sottili un'auto li butta giù; pini, ulivi e palme grosse no
            if (r <= TroncoSottile) Abbattibili.Add(Abbattibili.Tipo.Alberello, pos, r, alto, 0.3f, 0.3f);
            else DettagliCampagna.AddTronco(Rilievo.Su(pos), r, alto, ulivo: name.StartsWith("ulivo_") && !name.Contains("secco"));
        }

        /// <summary>Copia disegnata in instancing (una mesh per materiale), con scala anche non uniforme. Gli alberi hanno
        /// il tronco solido, il resto è senza collider.</summary>
        /// <param name="tinta">se c'è, cambia i materiali di questa copia (es. la pietra delle logge sul colore della casa)</param>
        public void AddInstanced(string name, Vector3 pos, float yawDeg, Vector3 scale, float drawDistance, bool ombre = true,
            Func<Material, Material> tinta = null)
        {
            if (!m_props.TryGetValue(name, out var parts)) return;
            if (!m_merged.TryGetValue(name, out var merged)) m_merged[name] = merged = Merge(name, parts);
            var trs = Matrix4x4.TRS(pos, Quaternion.Euler(0, yawDeg, 0), scale);
            foreach (var (mesh, mat) in merged) PropInstancer.Add(mesh, tinta != null ? tinta(mat) : mat, trs, drawDistance, ombre);
            if (Albero(name)) Tronco(name, parts, pos, scale.x);
        }

        /// <summary>Una copia con la sua matrice (es. inclinata come il terreno): la quota la aggiunge il rilievo.</summary>
        public void AddInstanced(string name, Matrix4x4 trs, float drawDistance, bool ombre, Func<Material, Material> tinta = null)
        {
            if (!m_props.TryGetValue(name, out var parts)) return;
            if (!m_merged.TryGetValue(name, out var merged)) m_merged[name] = merged = Merge(name, parts);
            foreach (var (mesh, mat) in merged) PropInstancer.Add(mesh, tinta != null ? tinta(mat) : mat, trs, drawDistance, ombre);
        }

        /// <summary>Tutte le varianti con questo prefisso (es. "ulivo_" → ulivo_1..4).</summary>
        public List<string> Variants(string prefix)
        {
            var list = new List<string>();
            foreach (var k in m_props.Keys)
                if (k.StartsWith(prefix)) list.Add(k);
            list.Sort(string.CompareOrdinal);
            return list;
        }

        /// <summary>Aggiunge una copia dell'oggetto: le parti solide in 'solid' (con collider), le altre in 'deco'.</summary>
        /// <param name="distanza">se c'è, oltre questa distanza le parti in instancing non si disegnano</param>
        /// <param name="fondi">niente instancing: per i modelli unici e lunghi (una stazione), che seguono il terreno pezzo per pezzo</param>
        public void Add(string name, MeshBatcher solid, MeshBatcher deco, Vector3 pos, float yawDeg, float scale, float distanza = 0f, bool fondi = false)
        {
            if (!m_props.TryGetValue(name, out var parts)) return;
            Quaternion r = Quaternion.Euler(0, yawDeg, 0);
            if (Albero(name) && !solid.HasCollider) Tronco(name, parts, pos, scale);
            foreach (var part in parts)
            {
                var target = part.solid ? solid : deco;
                // senza collider e con le sue coordinate texture: una sola mesh disegnata in instancing, non una copia per oggetto
                if (!fondi && !target.HasCollider && part.uv != null)
                {
                    if (part.mesh == null)
                    {
                        part.mesh = new Mesh { name = name, vertices = part.v, normals = part.n, uv = part.uv, triangles = part.t };
                        part.mesh.RecalculateBounds();
                        part.mesh.UploadMeshData(true);
                    }
                    if (distanza > 0f) PropInstancer.Add(part.mesh, part.mat, Matrix4x4.TRS(pos, r, Vector3.one * scale), distanza);
                    else PropInstancer.Add(part.mesh, part.mat, Matrix4x4.TRS(pos, r, Vector3.one * scale));
                    continue;
                }
                var mb = target.Get(part.mat);
                int off = mb.vertices.Count;
                for (int i = 0; i < part.v.Length; i++)
                {
                    Vector3 w = pos + r * (part.v[i] * scale);
                    mb.vertices.Add(w);
                    mb.normals.Add(r * part.n[i]);
                    // coordinate texture del modello, oppure "a parete" (vanno bene per le pietre delle pajare)
                    mb.uvs.Add(part.uv != null ? part.uv[i] : new Vector2((w.x + w.z) * 0.5f, w.y));
                }
                for (int i = 0; i < part.t.Length; i++)
                    mb.triangles.Add(off + part.t[i]);
            }
        }
    }

    /// <summary>
    /// Disegna in GPU instancing gli oggetti ripetuti senza collider (portoni, serrande, vasi, lampioni...):
    /// una mesh per tipo più una matrice per copia, invece di copiarne i vertici nelle mesh unite (erano GB di RAM).
    /// Divisi in zone: si disegnano solo quelle in vista e entro DrawDistance.
    /// </summary>
    public class PropInstancer : MonoBehaviour
    {
        const float TileSize = 300f;
        const float DrawDistance = 900f;
        const int MaxPerCall = 1023;

        class Batch { public Mesh mesh; public Material mat; public float maxSq = DrawDistance * DrawDistance, raggio; public bool ombre = true; public readonly List<Matrix4x4> m = new List<Matrix4x4>(); }
        class Tile { public Bounds bounds; public bool hasBounds; public readonly List<Batch> batches = new List<Batch>(); }

        static PropInstancer s_inst;
        // chiave: x, z della zona e il suo lato. I pezzi che si vedono solo da vicino stanno in zone piccole:
        // misurato a Lecce il 13/12/2026, con zone da 300 m si disegnavano 11.700 finestre "entro 170 m".
        const float TileVicino = 100f;
        readonly Dictionary<Vector3Int, Tile> m_tiles = new Dictionary<Vector3Int, Tile>();
        readonly Dictionary<(Mesh, Material, Vector3Int, int, int), Batch> m_batches = new Dictionary<(Mesh, Material, Vector3Int, int, int), Batch>();
        /// <summary>Proprietario delle copie aggiunte d'ora in poi (0 = mappa fissa, altrimenti l'hash del paese).</summary>
        public static int Owner;

        /// <summary>Toglie tutte le copie di un proprietario (paese scaricato).</summary>
        public static void RemoveOwner(int owner)
        {
            if (owner != 0) { DettagliCampagna.TogliTronchi(owner); Abbattibili.Dimentica(owner); CrolloMuretti.Dimentica(owner); Soglie.Dimentica(owner); }
            if (s_inst == null || owner == 0) return;
            var via = new List<(Mesh, Material, Vector3Int, int, int)>();
            foreach (var kv in s_inst.m_batches)
                if (kv.Key.Item4 == owner) { via.Add(kv.Key); s_inst.m_tiles[kv.Key.Item3].batches.Remove(kv.Value); }
            foreach (var k in via) s_inst.m_batches.Remove(k);
            s_inst.m_disegni.Clear();   // non tenere in vita mesh e materiali del paese scaricato
        }

        // misurato a Lecce il 13/12/2026: 125 forme di finestra per ogni zona = 1770 disegni e 9 ms a fotogramma
        class Disegno { public Mesh mesh; public Material mat; public bool ombre; public Bounds bounds; public int frame = -1; public readonly List<Matrix4x4> m = new List<Matrix4x4>(); }
        readonly Dictionary<(Mesh, Material, bool), Disegno> m_disegni = new Dictionary<(Mesh, Material, bool), Disegno>();
        readonly List<Disegno> m_attivi = new List<Disegno>();

        /// <param name="drawDistance">oltre questa distanza la copia non si disegna (pezzi piccoli: da lontano basta la texture)</param>
        public static void Add(Mesh mesh, Material mat, Matrix4x4 m, float drawDistance = DrawDistance, bool ombre = true)
        {
            if (s_inst == null) s_inst = new GameObject("Arredi (instancing)").AddComponent<PropInstancer>();
            mat.enableInstancing = true;
            // le copie arrivano "in piano" come il resto della geometria: qui salgono alla quota del terreno
            m.m13 += MeshBatcher.QuotaPosa(m.m03, m.m23);   // sul palazzo in costruzione: alla sua quota, come i muri
            Vector3 p = m.GetColumn(3);
            // arredi piccoli senza una distanza loro (panchine, vasi, tavolini): a 900 m sono un pixel
            if (drawDistance >= DrawDistance && mesh.bounds.size.magnitude * m.lossyScale.x < 3.5f) drawDistance = 250f;
            float lato = drawDistance <= MeshBatcher.DistanzaDettagli ? TileVicino : TileSize;
            var key = new Vector3Int(Mathf.FloorToInt(p.x / lato), Mathf.FloorToInt(p.z / lato), (int)lato);
            if (!s_inst.m_tiles.TryGetValue(key, out var tile)) s_inst.m_tiles[key] = tile = new Tile();
            var chiave = (mesh, mat, key, Owner, (int)drawDistance);   // copie con distanze diverse: gruppi diversi
            if (!s_inst.m_batches.TryGetValue(chiave, out var b))
            {
                s_inst.m_batches[chiave] = b = new Batch { mesh = mesh, mat = mat, maxSq = drawDistance * drawDistance, ombre = ombre };
                tile.batches.Add(b);
            }
            b.m.Add(m);
            b.raggio = Mathf.Max(b.raggio, Inquadratura.Raggio(mesh, m));
            var wb = new Bounds(p, Vector3.one * (mesh.bounds.extents.magnitude + mesh.bounds.center.magnitude) * 2f * m.lossyScale.x);
            if (tile.hasBounds) tile.bounds.Encapsulate(wb); else { tile.bounds = wb; tile.hasBounds = true; }
        }

        /// <summary>Toglie dal mondo le copie posate dentro una cosa abbattuta e le dà a chi la fa cadere.</summary>
        public static void Stacca(Abbattibili.Cosa cosa, List<Abbattibili.Presa> prese)
        {
            if (s_inst == null) return;
            Vector3 p = cosa.piede;
            float g = cosa.largo + cosa.fondo;
            for (int k = 0; k < 2; k++)
            {
                float lato = k == 0 ? TileVicino : TileSize;
                for (int x = Mathf.FloorToInt((p.x - g) / lato); x <= Mathf.FloorToInt((p.x + g) / lato); x++)
                    for (int z = Mathf.FloorToInt((p.z - g) / lato); z <= Mathf.FloorToInt((p.z + g) / lato); z++)
                    {
                        if (!s_inst.m_tiles.TryGetValue(new Vector3Int(x, z, (int)lato), out var tile)) continue;
                        foreach (var b in tile.batches)
                            for (int i = b.m.Count - 1; i >= 0; i--)
                            {
                                var m = b.m[i];
                                if (!cosa.Dentro(m.GetColumn(3))) continue;
                                prese.Add(new Abbattibili.Presa { mesh = b.mesh, mat = b.mat, m = m, lista = b.m });
                                b.m.RemoveAt(i);
                            }
                    }
            }
        }

        /// <summary>Toglie i pezzi di muretto posati proprio in quel punto (x, z) e li dà a chi li fa crollare.</summary>
        public static void StaccaMuretto(Vector3 p, List<Abbattibili.Presa> prese)
        {
            if (s_inst == null) return;
            var zona = new Vector3Int(Mathf.FloorToInt(p.x / TileVicino), Mathf.FloorToInt(p.z / TileVicino), (int)TileVicino);
            if (!s_inst.m_tiles.TryGetValue(zona, out var tile)) return;
            foreach (var b in tile.batches)
            {
                bool muretto = false, guardato = false;
                for (int i = b.m.Count - 1; i >= 0; i--)
                {
                    var m = b.m[i];
                    if (Mathf.Abs(m.m03 - p.x) > 0.01f || Mathf.Abs(m.m23 - p.z) > 0.01f) continue;
                    if (!guardato) { guardato = true; muretto = b.mesh.name.StartsWith("muretto_", StringComparison.Ordinal); }
                    if (!muretto) break;
                    prese.Add(new Abbattibili.Presa { mesh = b.mesh, mat = b.mat, m = m, lista = b.m });
                    b.m.RemoveAt(i);
                }
            }
        }

        void OnDestroy() { if (s_inst == this) s_inst = null; }

        void OnEnable() => Inquadratura.Disegna(Disegna);
        void OnDisable() => Inquadratura.Togli(Disegna);

        void Disegna(Vector3 cp)
        {
            float maxSq = DrawDistance * DrawDistance;
            // Ombre solo per le copie entro la distanza delle ombre (+30 m per quelle lunghe che entrano da fuori): più in
            // là Unity non disegna ombre, ma con un disegno unico per forma le metteva tutte nella mappa delle ombre.
            // Misurato a Lecce il 15/12/2026: 3,4 milioni di triangoli in ombra, 2 dei quali dai 1.700 lampioni.
            float ombraSq = (QualitySettings.shadowDistance + 30f) * (QualitySettings.shadowDistance + 30f);
            foreach (var tile in m_tiles.Values)
            {
                float dSq = tile.bounds.SqrDistance(cp);
                if (dSq > maxSq) continue;
                var vista = Inquadratura.Zona(tile.bounds);
                if (vista == Inquadratura.Parte.Niente) continue;
                bool tutta = vista == Inquadratura.Parte.Tutta;
                foreach (var b in tile.batches)
                {
                    if (dSq > b.maxSq) continue;
                    if (!b.ombre || dSq > ombraSq)
                    {
                        var d = Disegna(b.mesh, b.mat, false, tile.bounds).m;
                        if (tutta) d.AddRange(b.m); else Inquadratura.Scegli(b.m, d, b.raggio);
                        continue;
                    }
                    // zona a cavallo: copia per copia. Chi fa ombra resta anche fuori vista: l'ombra può entrare
                    var vicine = Disegna(b.mesh, b.mat, true, tile.bounds);
                    var lontane = Disegna(b.mesh, b.mat, false, tile.bounds);
                    foreach (var m in b.m)
                    {
                        float dx = m.m03 - cp.x, dz = m.m23 - cp.z;
                        if (dx * dx + dz * dz < ombraSq) vicine.m.Add(m);
                        else if (tutta || Inquadratura.Vede(m, b.raggio)) lontane.m.Add(m);
                    }
                }
            }
            foreach (var d in m_attivi)
            {
                var rp = new RenderParams(d.mat)
                {
                    worldBounds = d.bounds,
                    shadowCastingMode = d.ombre ? UnityEngine.Rendering.ShadowCastingMode.On : UnityEngine.Rendering.ShadowCastingMode.Off,
                    receiveShadows = true,
                };
                for (int s = 0; s < d.m.Count; s += MaxPerCall)
                    Graphics.RenderMeshInstanced(rp, d.mesh, 0, d.m, Mathf.Min(MaxPerCall, d.m.Count - s), s);
            }
            m_attivi.Clear();
        }

        /// <summary>Il disegno di questo fotogramma per una forma: le copie della stessa forma si raccolgono da tutte le
        /// zone in vista, un disegno per forma e non uno per zona.</summary>
        Disegno Disegna(Mesh mesh, Material mat, bool ombre, Bounds zona)
        {
            var k = (mesh, mat, ombre);
            if (!m_disegni.TryGetValue(k, out var d)) m_disegni[k] = d = new Disegno { mesh = mesh, mat = mat, ombre = ombre };
            if (d.frame != Time.frameCount) { d.frame = Time.frameCount; d.m.Clear(); d.bounds = zona; m_attivi.Add(d); }
            else d.bounds.Encapsulate(zona);
            return d;
        }
    }

    /// <summary>
    /// MeshBatcher divisi per blocchi di territorio: Unity può non disegnare i blocchi fuori dall'inquadratura.
    /// </summary>
    public class ChunkedBatcher
    {
        readonly Transform m_parent;
        readonly string m_name;
        readonly bool m_collider;
        readonly float m_cell;
        readonly Dictionary<Vector2Int, MeshBatcher> m_cells = new Dictionary<Vector2Int, MeshBatcher>();

        public ChunkedBatcher(Transform parent, string name, bool collider, float cellSize = 600f)
        {
            m_parent = parent;
            m_name = name;
            m_collider = collider;
            m_cell = cellSize;
        }

        public MeshBatcher At(Vector3 p)
        {
            var key = new Vector2Int(Mathf.FloorToInt(p.x / m_cell), Mathf.FloorToInt(p.z / m_cell));
            if (!m_cells.TryGetValue(key, out var b))
                m_cells[key] = b = new MeshBatcher(m_parent, $"{m_name}_{key.x}_{key.y}", m_collider);
            return b;
        }

        public void Flush()
        {
            foreach (var b in m_cells.Values) b.Flush();
        }

        public System.Collections.IEnumerator FlushSteps()
        {
            foreach (var b in m_cells.Values) yield return b.FlushSteps();
        }
    }
}
