using System.Collections.Generic;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Una verniciatura dell'officina (due colori, strisce, grafiche) stesa su un'auto. I disegni li fa il "sarto" sulle linee di
    /// ogni modello (Modelli/verniciature.py, comando esporta): Resources/Salento/VeicoliVernici/&lt;numero&gt;.bytes. Si leggono solo per
    /// l'auto che entra in officina o torna dal garage: il traffico resta a tinta unita, col materiale di sempre.
    /// Il materiale è uno per tutte; colori, fogli e posizione di ogni pezzo stanno nel suo MaterialPropertyBlock.
    /// </summary>
    public sealed class Verniciatura
    {
        const string Cartella = "Salento/VeicoliVernici/";

        sealed class Disegno
        {
            public string nome;
            public int segni, strati, sopra;     // strati del foglio di lato e di quello dall'alto
            public float riga;
            public Color terzo;
            public byte[] dati;                  // ancora compressi: i fogli si aprono quando il disegno si vede
            public Texture2D lato, alto;
        }

        sealed class Modello
        {
            public Vector4 posto, largo;
            public int punti, righe;
            public readonly List<Disegno> disegni = new List<Disegno>();
        }

        struct Posto
        {
            public Renderer r;
            public int i;
            public Material prima;
        }

        static readonly Dictionary<int, Modello> s_modelli = new Dictionary<int, Modello>();   // null = per quest'auto non ce ne sono
        static readonly int IdARiposo = Shader.PropertyToID("_ARiposo"), IdMainTex = Shader.PropertyToID("_MainTex"), IdColor = Shader.PropertyToID("_Color"),
            IdLato = Shader.PropertyToID("_DisegnoLato"), IdAlto = Shader.PropertyToID("_DisegnoAlto"), IdPosto = Shader.PropertyToID("_DisegnoPosto"),
            IdLargo = Shader.PropertyToID("_DisegnoLargo"), IdSegni = Shader.PropertyToID("_DisegnoSegni"),
            IdDue = Shader.PropertyToID("_DisegnoDue"), IdTre = Shader.PropertyToID("_DisegnoTre");
        static readonly MaterialPropertyBlock s_mpb = new MaterialPropertyBlock();
        static Material s_mat;

        readonly Transform m_car;
        readonly CarParts m_parti;
        readonly AutoLontana m_lontana;
        readonly Vector3 m_ruote;
        readonly int m_model;
        readonly List<Posto> m_posti = new List<Posto>();
        Disegno m_disegno;

        public string Nome => m_disegno != null ? m_disegno.nome : "";
        public Color Due { get; private set; }

        internal Verniciatura(Transform car, CarParts parti, AutoLontana lontana, int model, Vector3 ruote)
        {
            m_car = car;
            m_parti = parti;
            m_lontana = lontana;
            m_model = model;
            m_ruote = ruote;
        }

        /// <summary>C'è questo disegno per questo modello?</summary>
        public static bool Ha(int model, string nome) => Cerca(model, nome) != null;

        /// <summary>Questo secondo colore si confonderebbe col terzo, quello fisso del disegno (un numero bianco sul tondo bianco)?</summary>
        public static bool Confuso(int model, string nome, Color due)
        {
            var d = Cerca(model, nome);
            if (d == null || (d.strati < 2 && d.sopra < 2)) return false;
            Vector4 c = d.terzo - due;
            return new Vector3(c.x, c.y, c.z).magnitude < 0.35f;
        }

        static Disegno Cerca(int model, string nome)
        {
            var m = string.IsNullOrEmpty(nome) ? null : Prendi(model);
            return m?.disegni.Find(d => d.nome == nome);
        }

        /// <summary>Stende il disegno col suo secondo colore; un nome vuoto, o che per l'auto non c'è, rimette la tinta unita.</summary>
        public void Metti(string nome, Color due)
        {
            Due = due;
            var d = Cerca(m_model, nome);
            if (d == null) { Togli(); return; }
            m_disegno = d;
            Stendi();
        }

        /// <summary>Rimette i materiali di prima. Il colore di base resta quello che c'è.</summary>
        public void Togli()
        {
            foreach (var p in m_posti)
            {
                if (p.r == null) continue;
                var mats = p.r.sharedMaterials;
                if (p.i >= mats.Length || mats[p.i] != s_mat) continue;    // bruciata, o cambiata da altri
                mats[p.i] = p.prima;
                p.r.sharedMaterials = mats;
            }
            m_posti.Clear();
            m_disegno = null;
            if (m_lontana != null) m_lontana.Decora(null);
        }

        /// <summary>Lo stende su tutti i pezzi verniciati che ha l'auto adesso. Si può richiamare: chi l'ha già si aggiorna.</summary>
        public void Stendi()
        {
            if (m_disegno == null) return;
            var modello = Prendi(m_model);
            if (modello == null) return;
            if (s_mat == null) s_mat = new Material(Resources.Load<Shader>("Salento/Carrozzeria")) { name = "vernice_disegno" };
            Apri(modello, m_disegno);

            Color tinta = Looks.PaintOf(m_car);
            foreach (var r in m_car.GetComponentsInChildren<Renderer>(true))
            {
                var mats = r.sharedMaterials;
                bool cambiato = false, conMatrice = false;
                Matrix4x4 aRiposo = Matrix4x4.identity;
                for (int i = 0; i < mats.Length; i++)
                {
                    var prima = mats[i];
                    if (prima == null || !prima.name.StartsWith("vernice")) continue;
                    r.GetPropertyBlock(s_mpb, i);
                    if (prima != s_mat)
                    {
                        s_mpb.SetColor(IdColor, tinta);
                        if (prima.mainTexture != null) s_mpb.SetTexture(IdMainTex, prima.mainTexture);
                        m_posti.RemoveAll(p => p.r == r && p.i == i);
                        m_posti.Add(new Posto { r = r, i = i, prima = prima });
                        mats[i] = s_mat;
                        cambiato = true;
                    }
                    if (!conMatrice) { aRiposo = Matrix4x4.Translate(-m_ruote) * DalPezzo(r.transform); conMatrice = true; }
                    s_mpb.SetMatrix(IdARiposo, aRiposo);
                    Riempi(s_mpb, modello);
                    r.SetPropertyBlock(s_mpb, i);
                }
                if (cambiato) r.sharedMaterials = mats;
            }
            if (m_lontana != null) m_lontana.Decora(b => Riempi(b, modello));
        }

        /// <summary>Dal pezzo all'auto, come se sportelli e paraurti fossero al loro posto.</summary>
        Matrix4x4 DalPezzo(Transform t)
        {
            var m = Matrix4x4.identity;
            for (; t != null && t != m_car; t = t.parent)
                m = (m_parti != null ? m_parti.ARiposo(t) : Matrix4x4.TRS(t.localPosition, t.localRotation, t.localScale)) * m;
            return m;
        }

        void Riempi(MaterialPropertyBlock b, Modello modello)
        {
            var d = m_disegno;
            if (d == null) return;
            b.SetTexture(IdLato, d.lato != null ? d.lato : Texture2D.blackTexture);
            b.SetTexture(IdAlto, d.alto != null ? d.alto : Texture2D.blackTexture);
            b.SetVector(IdPosto, modello.posto);
            b.SetVector(IdLargo, new Vector4(modello.largo.x, modello.largo.y, d.strati, d.sopra));
            b.SetVector(IdSegni, new Vector4((d.segni & 4) != 0 ? 1f : 0f, (d.segni & 8) != 0 ? 1f : 0f, d.riga, (d.segni & 16) != 0 ? 1f : 0f));
            b.SetColor(IdDue, Due);
            b.SetColor(IdTre, d.terzo);
        }

        // ------------------------------------------------------------------ file

        static Modello Prendi(int model)
        {
            if (s_modelli.TryGetValue(model, out var m)) return m;
            var ta = Resources.Load<TextAsset>(Cartella + model);
            m = ta != null ? Leggi(ta.bytes, model) : null;
            if (ta != null) Resources.UnloadAsset(ta);
            s_modelli[model] = m;
            return m;
        }

        /// <summary>Formato scritto da Tools/vernici_officina.py ("scrivi"): se cambia uno, cambia l'altro.</summary>
        static Modello Leggi(byte[] dati, int model)
        {
            using (var r = new System.IO.BinaryReader(new System.IO.MemoryStream(dati)))
            {
                if (r.ReadByte() != 'S' || r.ReadByte() != 'V' || r.ReadByte() != 'E' || r.ReadByte() != 'R' || r.ReadByte() != 1)
                {
                    Debug.LogWarning($"[Salento] VeicoliVernici/{model}: formato sconosciuto, rilancia Modelli/verniciature.py esporta");
                    return null;
                }
                r.ReadBytes(32);   // impronta del modello dell'auto: la controlla Tools/validate_salento.py
                var m = new Modello
                {
                    posto = new Vector4(r.ReadSingle(), r.ReadSingle(), r.ReadSingle(), r.ReadSingle()),
                    largo = new Vector4(r.ReadSingle(), r.ReadSingle(), 0f, 0f),
                    punti = r.ReadUInt16(),
                    righe = r.ReadUInt16(),
                };
                int quanti = r.ReadByte();
                for (int q = 0; q < quanti; q++)
                {
                    var d = new Disegno { nome = System.Text.Encoding.UTF8.GetString(r.ReadBytes(r.ReadByte())), segni = r.ReadByte(), riga = r.ReadSingle() };
                    d.terzo = new Color32(r.ReadByte(), r.ReadByte(), r.ReadByte(), 255);
                    d.strati = r.ReadByte();
                    d.sopra = r.ReadByte();
                    d.dati = r.ReadBytes((int)r.ReadUInt32());
                    m.disegni.Add(d);
                }
                return m;
            }
        }

        static void Apri(Modello m, Disegno d)
        {
            if ((d.strati == 0 || d.lato != null) && (d.sopra == 0 || d.alto != null)) return;
            int n = m.punti * m.righe;
            var crudo = new byte[n * (d.strati + d.sopra)];
            using (var z = new System.IO.Compression.DeflateStream(new System.IO.MemoryStream(d.dati), System.IO.Compression.CompressionMode.Decompress))
                for (int fatti = 0, k; fatti < crudo.Length && (k = z.Read(crudo, fatti, crudo.Length - fatti)) > 0;) fatti += k;
            // ogni punto è scritto come differenza da quello prima
            for (int s = 0; s < crudo.Length; s += n)
                for (int i = 1; i < n; i++) crudo[s + i] += crudo[s + i - 1];
            d.lato = Foglio(m, crudo, 0, d.strati, d.nome + "_lato");
            d.alto = Foglio(m, crudo, d.strati * n, d.sopra, d.nome + "_alto");
        }

        static Texture2D Foglio(Modello m, byte[] crudo, int da, int strati, string nome)
        {
            if (strati == 0) return null;
            int n = m.punti * m.righe, passo = strati == 1 ? 1 : 4;
            var punti = new byte[n * passo];
            for (int s = 0; s < strati; s++)
                for (int i = 0; i < n; i++) punti[i * passo + s] = crudo[da + s * n + i];
            // sono distanze, non colori: linear
            var t = new Texture2D(m.punti, m.righe, passo == 1 ? TextureFormat.R8 : TextureFormat.RGBA32, true, true)
                { name = nome, wrapMode = TextureWrapMode.Clamp, filterMode = FilterMode.Trilinear, anisoLevel = 4 };
            t.SetPixelData(punti, 0);
            t.Apply(true, true);
            return t;
        }
    }
}
