using System.Collections.Generic;
using System.Globalization;
using Salento.Core;
using Salento.Geo;
using UnityEngine;
using UnityEngine.Rendering;

namespace Salento.World
{
    /// <summary>
    /// Acqua viva nella vasca di un modello 3D, dal campo "fontana" del luogo in world.json: pelo dell'acqua increspato, zampilli
    /// a calice che salgono e ricadono (la forma viene dalla fisica del getto, il disegno ci scorre sopra alla velocità vera),
    /// gocce e cerchi, rumore d'acqua da vicino e, di notte, i fari sott'acqua. Lontano dalla telecamera si ferma tutto.
    /// Quello che serve solo alle fontane grandi (coppe, veli che cadono, archi, getti alti) è in Fontana.Coppe.cs; le fontane dei paesi in Fontana.Paesi.cs.
    /// </summary>
    public partial class Fontana : MonoBehaviour
    {
        const float SiVede = 140f, SiSchizza = 45f, SiSente = 30f;     // metri dalla telecamera
        const int Spicchi = 18, Fette = 14;                            // facce di un calice: attorno e lungo il getto
        const float Giro = 0.22f;                                      // secondi in cui l'acqua percorre un disegno intero

        static readonly Color LuceGiorno = new Color(0.96f, 0.98f, 1f), LuceNotte = new Color(0.50f, 0.72f, 0.66f);
        static readonly Color Faro = new Color(0.62f, 1f, 0.86f);

        static Material s_velo, s_alone, s_acceso;

        FontanaData m_dati;
        Transform[] m_getti;
        Mesh m_specchio;
        Forma m_aloni, m_acceso;
        readonly List<Forma> m_acque = new List<Forma>();              // tutto quello che scorre: cambia colore con l'ora
        readonly List<GameObject> m_scorre = new List<GameObject>();   // e si spegne da lontano
        Color m_faro = Faro, m_notte = LuceNotte;
        Renderer m_disegnoAloni, m_disegnoAcceso;
        Light[] m_luci = new Light[0];
        AudioSource m_suono;
        Transform m_cam;
        float m_salita, m_versoFuori, m_controllo, m_gocce, m_cerchi, m_buio = -1f;
        bool m_vicino = true, m_schizza;
        Color m_colore = LuceGiorno;

        /// <summary>Mette l'acqua nel modello appena posato. Senza dati (raggio 0) non fa niente.</summary>
        public static void Crea(Transform modello, FontanaData dati, SalentoMaterials m) =>
            Crea(modello.parent, modello.position, modello.rotation, dati, m);      // accanto al modello, non dentro: non ne eredita la scala

        static void Crea(Transform padre, Vector3 dove, Quaternion verso, FontanaData dati, SalentoMaterials m)
        {
            if (dati == null || dati.raggio <= 0f) return;
            var go = new GameObject("Fontana");
            go.transform.SetParent(padre, false);
            go.transform.SetPositionAndRotation(dove, verso);
            go.AddComponent<Fontana>().Prepara(dati, m);
        }

        void Prepara(FontanaData dati, SalentoMaterials m)
        {
            m_dati = dati;
            if (s_velo == null)
            {
                s_velo = Effetti.Materiale("acqua", false);
                s_velo.renderQueue = 3006;                              // sopra il pelo dell'acqua e i cerchi
                if (s_velo.mainTexture != null) s_velo.mainTexture.wrapMode = TextureWrapMode.Repeat;
            }
            if (s_alone == null) s_alone = Effetti.Materiale("alone", true);

            m_specchio = Specchio(dati.raggio + 0.02f, Punti(dati.specchio, 2));
            Pezzo("acqua", m_specchio, dati.limpida ? m.AcquaLimpida : m.AcquaVasca, new Vector3(0f, dati.acqua, 0f));

            // un getto lanciato in alto: sale di "alto", poi cade fino all'acqua, sempre allargandosi
            const float g = 9.81f;
            m_salita = Mathf.Sqrt(2f * dati.alto / g);
            float volo = m_salita + Mathf.Sqrt(2f * Mathf.Max(0.02f, dati.alto + dati.ugello - dati.acqua) / g);
            m_versoFuori = dati.largo / volo;
            var punti = Punti(dati.getti, 2);
            m_getti = new Transform[punti.Count];
            Mesh calice = null;
            if (m_getti.Length > 0)
            {
                var f = new Forma();
                Calice(f, dati.ugello - dati.acqua, dati.alto, dati.largo);
                calice = Scorre(f, "fontana_getto");
            }
            for (int i = 0; i < m_getti.Length; i++)
            {
                m_getti[i] = Acqua("getto", calice, new Vector3(punti[i][0], dati.acqua, -punti[i][1])).transform;
                m_getti[i].localRotation = Quaternion.Euler(0f, i * 97f, 0f);
            }
            Coppe(m);

            var fari = Punti(dati.fari, 3);
            if (fari.Count > 0)
            {
                if (Terna(dati.coloreFari, out var tinta))
                {
                    m_faro = new Color(tinta[0], tinta[1], tinta[2]);
                    m_notte = Color.Lerp(new Color(0.72f, 0.72f, 0.70f), m_faro, 0.35f);
                }
                m_aloni = Aloni(fari);
                m_disegnoAloni = Pezzo("aloni", m_aloni.Chiudi("fontana_aloni"), s_alone, new Vector3(0f, dati.acqua + 0.006f, 0f)).GetComponent<Renderer>();
                Acceso();
                var luci = Punti(dati.luce, 4);
                if (luci.Count == 0) luci.Add(new[] { fari[0][0], fari[0][1], dati.acqua + 0.2f, dati.raggio * 1.9f });
                m_luci = new Light[luci.Count];
                for (int i = 0; i < m_luci.Length; i++)
                {
                    var l = new GameObject("faro");
                    l.transform.SetParent(transform, false);
                    l.transform.localPosition = new Vector3(luci[i][0], luci[i][2], -luci[i][1]);
                    m_luci[i] = l.AddComponent<Light>();
                    m_luci[i].type = LightType.Point;
                    m_luci[i].range = luci[i][3];
                    m_luci[i].color = m_faro;
                    m_luci[i].shadows = LightShadows.None;
                    // in più d'una si calcolano sui vertici: ogni luce per pixel ridisegnerebbe da capo tutto il monumento
                    if (m_luci.Length > 1) m_luci[i].renderMode = LightRenderMode.ForceVertex;
                    m_luci[i].enabled = false;
                }
            }

            m_suono = gameObject.AddComponent<AudioSource>();
            m_suono.playOnAwake = false;
            m_suono.loop = true;
            m_suono.spatialBlend = 1f;
            m_suono.dopplerLevel = 0f;
            m_suono.rolloffMode = AudioRolloffMode.Linear;
            m_suono.minDistance = dati.raggio;
            m_suono.maxDistance = SiSenteDa;
            Colora(0f);
        }

        void OnDestroy()
        {
            foreach (var f in m_acque) SalentoWorld.SafeDestroy(f.mesh);
            if (m_aloni != null) SalentoWorld.SafeDestroy(m_aloni.mesh);
            if (m_acceso != null) SalentoWorld.SafeDestroy(m_acceso.mesh);
            if (m_specchio != null) SalentoWorld.SafeDestroy(m_specchio);
            if (m_specchi != null) SalentoWorld.SafeDestroy(m_specchi);
        }

        void Update()
        {
            m_controllo -= Time.deltaTime;
            if (m_controllo <= 0f)
            {
                m_controllo = 0.25f;
                Controlla();
            }
            if (!m_vicino) return;

            float t = Time.time;
            s_velo.mainTextureOffset = new Vector2(0f, -Mathf.Repeat(t / Giro, 1f));
            for (int i = 0; i < m_getti.Length; i++)                    // la pressione non è mai ferma: ogni getto respira per conto suo
            {
                float su = Mathf.PerlinNoise(t * 2.3f, i * 7.7f) - 0.5f, giu = Mathf.PerlinNoise(i * 3.1f, t * 1.7f) - 0.5f;
                m_getti[i].localScale = new Vector3(1f + giu * 0.12f, 1f + su * 0.16f, 1f + giu * 0.12f);
            }
            for (int i = 0; i < m_colonne.Count; i++)
                m_colonne[i].localScale = new Vector3(1f, 1f + (Mathf.PerlinNoise(t * 1.3f, 40f + i * 5.3f) - 0.5f) * 0.10f, 1f);
            if (m_schizza && m_getti.Length > 0) Schizza();
            if (m_schizza && m_giroVeli > 0f) SchizzaVeli();
        }

        /// <summary>Una fontana grande si sente da più lontano.</summary>
        float SiSenteDa => Mathf.Max(SiSente, m_dati.raggio * 4.5f);

        /// <summary>Quattro volte al secondo: distanza dalla telecamera, giorno o notte, volume.</summary>
        void Controlla()
        {
            if (m_cam == null)
            {
                var cam = Camera.main;
                if (cam == null) return;
                m_cam = cam.transform;
            }
            float dist = (m_cam.position - transform.position).magnitude;
            m_schizza = dist < SiSchizza;
            bool vicino = dist < SiVede;
            if (vicino != m_vicino)
            {
                m_vicino = vicino;
                foreach (var g in m_scorre) g.SetActive(vicino);
            }
            float buio = Mathf.Clamp01(Shader.GetGlobalFloat("_SalentoLampade"));      // lo stesso crepuscolo dei lampioni
            if (Mathf.Abs(buio - m_buio) > 0.02f || (buio != m_buio && (buio == 0f || buio == 1f))) Colora(buio);
            if (m_disegnoAloni != null) m_disegnoAloni.enabled = vicino && buio > 0.02f;
            if (m_disegnoAcceso != null) m_disegnoAcceso.enabled = vicino && buio > 0.02f;
            foreach (var l in m_luci) l.enabled = vicino && buio > 0.02f;

            bool siSente = dist < SiSenteDa && m_acque.Count > 0;      // un laghetto fermo non fa rumore
            if (siSente)
            {
                if (m_suono.clip == null) m_suono.clip = SalentoAudio.GetClip("fontana");
                m_suono.volume = Mathf.Clamp01(SalentoAudio.AmbienteVolume * 0.9f);
                if (!m_suono.isPlaying && m_suono.clip != null) m_suono.Play();
            }
            else if (m_suono.isPlaying) m_suono.Stop();
        }

        void Schizza()
        {
            m_gocce += Time.deltaTime * 16f * m_getti.Length;
            m_cerchi += Time.deltaTime * 7f * m_getti.Length;
            for (int n = 0; m_gocce >= 1f; m_gocce -= 1f)
            {
                if (++n > 6) { m_gocce = 0f; break; }                   // dopo uno scatto lungo niente raffiche
                float a = Random.value * 6.2832f, t = m_salita * Random.Range(0.75f, 1.25f), r = m_versoFuori * t;
                var fuori = new Vector3(Mathf.Cos(a), 0f, Mathf.Sin(a));
                var sotto = m_getti[Random.Range(0, m_getti.Length)].position;
                float h = m_dati.ugello - m_dati.acqua + m_dati.alto - 4.905f * (t - m_salita) * (t - m_salita);
                Effetti.Schizzo(sotto + fuori * r + Vector3.up * h,
                    fuori * m_versoFuori * Random.Range(0.8f, 1.7f) + Vector3.up * Random.Range(-0.2f, 0.7f),
                    h, new Color(m_colore.r, m_colore.g, m_colore.b, 0.85f));
            }
            for (int n = 0; m_cerchi >= 1f; m_cerchi -= 1f)
            {
                if (++n > 4) { m_cerchi = 0f; break; }
                float a = Random.value * 6.2832f, r = m_dati.largo * Random.Range(0.8f, 1.25f);
                var p = m_getti[Random.Range(0, m_getti.Length)].position;
                p += new Vector3(Mathf.Cos(a) * r, 0.008f, Mathf.Sin(a) * r);
                Effetti.CerchioAcqua(p, Random.Range(0.25f, 0.6f), new Color(m_colore.r, m_colore.g, m_colore.b, 0.45f));
            }
        }

        /// <summary>Veli e aloni non sentono le luci della scena: il colore glielo si dà qui quando cambia l'ora.</summary>
        void Colora(float buio)
        {
            m_buio = buio;
            m_colore = Color.Lerp(LuceGiorno, m_notte, buio);
            foreach (var f in m_acque) f.Colora(m_colore, 1f);
            if (m_aloni == null) return;
            m_aloni.Colora(m_faro, buio);
            if (m_acceso != null) m_acceso.Colora(m_faro, buio);
            foreach (var l in m_luci) l.intensity = 1.8f * buio;
        }

        // ------------------------------------------------------------------ forme

        GameObject Pezzo(string nome, Mesh mesh, Material mat, Vector3 dove)
        {
            var go = new GameObject(nome);
            go.transform.SetParent(transform, false);
            go.transform.localPosition = dove;
            go.AddComponent<MeshFilter>().sharedMesh = mesh;
            var r = go.AddComponent<MeshRenderer>();
            r.sharedMaterial = mat;
            r.shadowCastingMode = ShadowCastingMode.Off;
            r.receiveShadows = false;
            return go;
        }

        /// <summary>Pelo dell'acqua: un disco o, se la vasca non è tonda, la faccia chiusa dai punti (x, d) del suo contorno: un ventaglio dal
        /// centro se da lì si vedono tutti, se no (vasche a rene, canali curvi) triangoli ritagliati.</summary>
        static Mesh Specchio(float raggio, List<float[]> contorno)
        {
            bool tondo = contorno.Count < 3;
            if (!tondo && !DalCentro(contorno))
            {
                var giro = contorno.ConvertAll(q => new Vector2(q[0], -q[1]));
                var piatta = new Mesh { name = "fontana_acqua" };
                piatta.SetVertices(giro.ConvertAll(q => new Vector3(q.x, 0f, q.y)));
                piatta.SetNormals(giro.ConvertAll(_ => Vector3.up));
                piatta.SetTriangles(PolygonUtil.Triangulate(giro), 0);
                piatta.RecalculateBounds();
                return piatta;
            }
            int n = tondo ? 48 : contorno.Count;
            var v = new Vector3[n + 1];
            var su = new Vector3[n + 1];
            var t = new int[n * 3];
            su[n] = Vector3.up;                                         // il centro è l'ultimo
            float area = 0f;
            for (int i = 0; i < n; i++)
            {
                float a = i * 6.2832f / n;
                v[i] = tondo ? new Vector3(Mathf.Cos(a) * raggio, 0f, Mathf.Sin(a) * raggio) : new Vector3(contorno[i][0], 0f, -contorno[i][1]);
                su[i] = Vector3.up;
            }
            for (int i = 0; i < n; i++) area += v[i].x * v[(i + 1) % n].z - v[(i + 1) % n].x * v[i].z;
            for (int i = 0; i < n; i++)                                 // il lato che si vede guarda in su, in qualunque verso giri il contorno
            {
                int dopo = (i + 1) % n;
                t[i * 3] = n;
                t[i * 3 + 1] = area > 0f ? dopo : i;
                t[i * 3 + 2] = area > 0f ? i : dopo;
            }
            return new Mesh { name = "fontana_acqua", vertices = v, normals = su, triangles = t };
        }

        /// <summary>Dal centro si vede tutto il contorno? Girandogli attorno l'angolo deve andare sempre dalla stessa parte, per un giro solo.</summary>
        static bool DalCentro(List<float[]> contorno)
        {
            int versi = 0;
            float giro = 0f;
            for (int i = 0; i < contorno.Count; i++)
            {
                float[] a = contorno[i], b = contorno[(i + 1) % contorno.Count];
                float croce = a[0] * b[1] - a[1] * b[0];
                versi |= croce > 0f ? 1 : 2;
                giro += Mathf.Atan2(croce, a[0] * b[0] + a[1] * b[1]);
            }
            return versi != 3 && Mathf.Abs(giro) > 6f;
        }

        /// <summary>
        /// Zampillo a calice, con l'origine sul pelo dell'acqua, sotto l'ugello alto "bocca" (lì resta fermo quando il getto si alza e si abbassa): due veli uno dentro l'altro e, dove ricadono, la schiuma che si
        /// allarga. La V della texture è il tempo di volo: scorrendo a velocità costante l'acqua rallenta in cima e accelera cadendo.
        /// </summary>
        static void Calice(Forma f, float bocca, float alto, float largo)
        {
            const float g = 9.81f;
            float salita = Mathf.Sqrt(2f * alto / g), vy = g * salita, volo = salita + Mathf.Sqrt(2f * Mathf.Max(0.02f, alto + bocca) / g);
            float versoFuori = largo / volo;
            for (int velo = 0; velo < 3; velo++)
            {
                bool schiuma = velo == 2;
                int righe = schiuma ? 3 : Fette;
                for (int j = 0; j <= righe; j++)
                {
                    float u = (float)j / righe, s = u * volo;
                    float r = schiuma ? largo * Mathf.Lerp(0.75f, 1.75f, u) : 0.024f + versoFuori * s * (velo == 0 ? 1f : 0.86f);
                    float y = schiuma ? 0.010f : Mathf.Max(0f, bocca + vy * s - 0.5f * g * s * s) * (velo == 0 ? 1f : 0.95f);
                    if (j == 0 && !schiuma) y = bocca - 0.04f;            // parte da dentro l'ugello
                    // il velo è pieno alla bocca e sull'orlo, dove si arriccia, e si strappa cadendo
                    float a = schiuma ? 0.55f * (1f - u) * (j == 0 ? 0.6f : 1f)
                        : Mathf.Lerp(0.95f, 0.42f, u) + 0.30f * Mathf.Exp(-Mathf.Pow((s - salita) / 0.06f, 2f));
                    for (int i = 0; i <= Spicchi; i++)
                    {
                        float ang = i * 6.2832f / Spicchi;
                        f.Punto(new Vector3(Mathf.Cos(ang) * r, y, Mathf.Sin(ang) * r),
                            new Vector2((float)i / Spicchi * (velo == 1 ? 3f : 2f) + velo * 0.37f, (schiuma ? 0.12f * u : s) / Giro + velo * 0.5f), velo == 1 ? a * 0.7f : a);
                    }
                }
                f.Rete(Spicchi, righe);
            }
        }

        /// <summary>Chiarore dei fari visto attraverso l'acqua: un ventaglio per faro, tagliato dove incontra il muro della vasca.</summary>
        Forma Aloni(List<float[]> fari)
        {
            const int n = 20;
            var f = new Forma();
            for (int i = 0; i < fari.Count; i++)
            {
                int o = i * (n + 1);
                var c = new Vector2(fari[i][0], -fari[i][1]);
                for (int k = 0; k <= n; k++)                            // l'ultimo è il centro
                {
                    float a = k * 6.2832f / n, r = 0f;
                    var d = new Vector2(Mathf.Cos(a), Mathf.Sin(a));
                    if (k < n)
                    {
                        float lungo = Vector2.Dot(c, d);
                        float muro = Mathf.Sqrt(Mathf.Max(0f, lungo * lungo - c.sqrMagnitude + m_dati.raggio * m_dati.raggio)) - lungo;
                        r = Mathf.Min(fari[i][2], muro);
                    }
                    f.Punto(new Vector3(c.x + d.x * r, 0f, c.y + d.y * r), new Vector2(0.5f, 0.5f) + d * (0.5f * r / Mathf.Max(0.01f, fari[i][2])), 0.8f);
                    if (k < n) f.Faccia(o + n, o + (k + 1) % n, o + k);
                }
            }
            // bagliore di ogni faretto: tre quadretti incrociati, che si vede da ogni parte. La mesh è posata sul pelo dell'acqua
            int primo = fari.Count * (n + 1);
            foreach (var l in Punti(m_dati.lampade, 4))
                for (int piano = 0; piano < 3; piano++, primo += 4)
                {
                    var c = new Vector3(l[0], l[2] - m_dati.acqua - 0.006f, -l[1]);
                    Vector3 a = (piano == 2 ? Vector3.forward : Vector3.right) * l[3], b = (piano == 0 ? Vector3.forward : Vector3.up) * l[3];
                    f.Punto(c - a - b, new Vector2(0f, 0f), 0.7f);
                    f.Punto(c + a - b, new Vector2(1f, 0f), 0.7f);
                    f.Punto(c - a + b, new Vector2(0f, 1f), 0.7f);
                    f.Punto(c + a + b, new Vector2(1f, 1f), 0.7f);
                    f.Faccia(primo, primo + 2, primo + 1);
                    f.Faccia(primo + 1, primo + 2, primo + 3);
                }
            return f;
        }

        /// <summary>Quello che i faretti illuminano di notte: la texture del modello che si somma a sé stessa, quindi le tessere si schiariscono e non spariscono.</summary>
        void Acceso()
        {
            const int colonne = 5;
            var punti = Punti(m_dati.acceso, 6);
            int striscia = colonne * m_dati.accesoFile;
            if (m_dati.accesoFile < 2 || punti.Count < striscia) return;
            if (s_acceso == null)
            {
                s_acceso = Effetti.Materiale("alone", true);
                var tex = Resources.Load<Texture2D>("Salento/Textures/" + m_dati.accesoTex);
                if (tex != null) s_acceso.mainTexture = tex;
            }
            m_acceso = new Forma();
            for (int i = 0; i + striscia <= punti.Count; i += striscia)
            {
                for (int k = i; k < i + striscia; k++)
                    m_acceso.Punto(new Vector3(punti[k][0], punti[k][2], -punti[k][1]), new Vector2(punti[k][3], punti[k][4]), punti[k][5]);
                m_acceso.Rete(colonne - 1, m_dati.accesoFile - 1);
            }
            m_disegnoAcceso = Pezzo("acceso", m_acceso.Chiudi("fontana_acceso"), s_acceso, Vector3.zero).GetComponent<Renderer>();
        }

        /// <summary>"a,b;a,b;..." con almeno "quanti" numeri per voce; le voci sbagliate si saltano.</summary>
        static List<float[]> Punti(string testo, int quanti)
        {
            var punti = new List<float[]>();
            if (string.IsNullOrEmpty(testo)) return punti;
            foreach (string voce in testo.Split(';'))
            {
                string[] n = voce.Split(',');
                if (n.Length < quanti) continue;
                var p = new float[quanti];
                bool buona = true;
                for (int i = 0; i < quanti; i++)
                    buona &= float.TryParse(n[i], NumberStyles.Float, CultureInfo.InvariantCulture, out p[i]);
                if (buona) punti.Add(p);
            }
            return punti;
        }
    }
}
