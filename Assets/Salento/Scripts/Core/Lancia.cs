using System.Collections.Generic;
using Salento.World;
using UnityEngine;
using UnityEngine.Rendering;

namespace Salento.Core
{
    /// <summary>
    /// La lancia antincendio in mano a un pompiere: tenuta al fianco con tutte e due le mani (stessi conti di ManiManubrio), la manichetta che
    /// si srotola per terra dietro di lui fino all'autopompa, e il getto, un arco d'acqua vero che finisce dov'è puntato e bagna il fuoco.
    /// Chi la usa dice solo dove e quando: World/Pompieri.cs con <see cref="Fuoco"/> e <see cref="Aperta"/>, chi gioca
    /// (World/LanciaGiocatore.cs) con <see cref="Libera"/> e <see cref="Punta"/>.
    /// </summary>
    public class Lancia : MonoBehaviour
    {
        const float Pressione = 17f;                 // velocità dell'acqua alla bocca, m/s: arriva a una ventina di metri
        const float Lunga = 0.60f;                    // dalla presa di dietro alla bocca
        const int Fette = 16;                        // pezzi dell'arco d'acqua
        const float Passo = 0.55f;                   // ogni quanti metri la manichetta si segna un punto
        static readonly Vector3 s_fianco = new Vector3(0.19f, 1.12f, 0.08f);      // la presa di dietro, dai piedi del pompiere: più avanti la mano sinistra non arriva
        static readonly Color s_rosso = new Color(0.62f, 0.07f, 0.07f), s_ottone = new Color(0.72f, 0.58f, 0.30f), s_tela = new Color(0.78f, 0.74f, 0.64f);
        static Material s_acqua;

        /// <summary>Il fuoco da bagnare; se è spento si continua a raffreddare lo stesso punto.</summary>
        public IFuoco Fuoco { get => m_fuoco; set { m_fuoco = value; if (value != null) m_punto = value.Punto; } }
        public bool Aperta;
        /// <summary>In mano a chi gioca: si punta dove dice <see cref="Punta"/> e l'acqua si ferma su quello che incontra.</summary>
        public bool Libera;
        public Vector3 Punta;
        /// <summary>Puntata anche con l'acqua chiusa.</summary>
        public bool Pronta;

        IFuoco m_fuoco;
        Ped m_ped;
        Animator m_anim;
        AnimatorCullingMode m_culling;
        readonly Transform[] m_ossa = new Transform[ManiManubrio.Braccio * 2];
        bool m_mani;
        Transform m_lancia, m_mezzo;
        Vector3 m_bocca, m_punto, m_dir;             // dove la manichetta esce dall'autopompa; dove si punta; il verso della lancia
        float m_apre, m_gocce, m_battuta;
        LineRenderer m_tubo;
        readonly List<Vector3> m_traccia = new List<Vector3>();
        AudioSource m_suono;

        GameObject m_getto;
        Mesh m_mesh;
        readonly Vector3[] m_v = new Vector3[(Fette + 1) * 2];
        readonly Vector2[] m_uv = new Vector2[(Fette + 1) * 2];
        readonly Color[] m_c = new Color[(Fette + 1) * 2];

        /// <summary>La muove Core/PrendeLancia.cs (la sta prendendo o riponendo): qui non si fa niente.</summary>
        internal bool Guidata;
        /// <summary>I metri di tubo fuori dal rullo.</summary>
        public float Steso { get; private set; }

        /// <summary>La prende dall'autopompa. bocca = dove è attaccata la manichetta, in metri sul mezzo.</summary>
        public static Lancia InMano(Ped ped, Transform mezzo, Vector3 bocca)
        {
            var l = ped.gameObject.AddComponent<Lancia>();
            l.m_ped = ped;
            l.m_mezzo = mezzo;
            l.m_bocca = bocca;
            l.m_dir = ped.transform.forward;
            l.Prepara();
            return l;
        }

        void Prepara()
        {
            m_anim = m_ped.Animatore;
            m_mani = m_anim != null && ManiManubrio.TrovaBraccia(m_anim, m_ossa, 0);
            if (m_anim != null)
            {
                m_culling = m_anim.cullingMode;
                m_anim.cullingMode = AnimatorCullingMode.AlwaysAnimate;      // le braccia si piegano sopra l'animazione di adesso, non sopra quella di prima
            }

            m_lancia = new GameObject("Lancia").transform;                   // +Z = da dove esce l'acqua
            Pezzo("tubo", 0.10f, 0.40f, 0.040f, Looks.Material("lancia_rossa", s_rosso));
            Pezzo("raccordo", -0.12f, -0.04f, 0.066f, Looks.Material("lancia_ottone", s_ottone));
            Pezzo("impugnatura", -0.04f, 0.10f, 0.044f, Looks.Material("lancia_nera", new Color(0.07f, 0.07f, 0.08f)));
            Pezzo("corpo", 0.40f, 0.52f, 0.062f, Looks.Material("lancia_nera", new Color(0.07f, 0.07f, 0.08f)));
            Pezzo("bocchello", 0.52f, Lunga, 0.048f, Looks.Material("lancia_ottone", s_ottone));

            m_tubo = m_lancia.gameObject.AddComponent<LineRenderer>();
            m_tubo.useWorldSpace = true;
            m_tubo.widthMultiplier = 0.045f;
            m_tubo.numCornerVertices = 2;
            m_tubo.generateLightingData = true;
            m_tubo.sharedMaterial = Looks.Material("manichetta", s_tela);
            m_tubo.shadowCastingMode = ShadowCastingMode.Off;

            if (s_acqua == null)
            {
                s_acqua = Effetti.Materiale("cascata", false);
                if (s_acqua.mainTexture != null) s_acqua.mainTexture.wrapMode = TextureWrapMode.Repeat;
                s_acqua.renderQueue = 3006;
            }
            m_getto = new GameObject("Getto");
            m_mesh = new Mesh { name = "getto" };
            m_mesh.MarkDynamic();
            var t = new int[Fette * 6];
            for (int i = 0; i < Fette; i++)
            {
                int a = i * 2, k = i * 6;
                t[k] = a; t[k + 1] = a + 2; t[k + 2] = a + 1;
                t[k + 3] = a + 1; t[k + 4] = a + 2; t[k + 5] = a + 3;
            }
            m_mesh.vertices = m_v;
            m_mesh.triangles = t;
            m_getto.AddComponent<MeshFilter>().sharedMesh = m_mesh;
            var r = m_getto.AddComponent<MeshRenderer>();
            r.sharedMaterial = s_acqua;
            r.shadowCastingMode = ShadowCastingMode.Off;
            r.receiveShadows = false;
            m_getto.SetActive(false);

            m_suono = m_lancia.gameObject.AddComponent<AudioSource>();
            m_suono.playOnAwake = false;
            m_suono.loop = true;
            m_suono.spatialBlend = 1f;
            m_suono.dopplerLevel = 0f;
            m_suono.rolloffMode = AudioRolloffMode.Linear;
            m_suono.minDistance = 4f;
            m_suono.maxDistance = 45f;
            m_suono.pitch = 1.35f;                   // più teso di una fontana
            m_suono.clip = SalentoAudio.GetClip("fontana");
            Tieni();
        }

        void Pezzo(string nome, float da, float a, float largo, Material mat)
        {
            var go = GameObject.CreatePrimitive(PrimitiveType.Cylinder);     // alto 2 m lungo y
            go.name = nome;
            Destroy(go.GetComponent<Collider>());
            go.transform.SetParent(m_lancia, false);
            go.transform.localPosition = new Vector3(0f, 0f, (da + a) * 0.5f);
            go.transform.localRotation = Quaternion.Euler(90f, 0f, 0f);
            go.transform.localScale = new Vector3(largo, (a - da) * 0.5f, largo);
            go.GetComponent<Renderer>().sharedMaterial = mat;
        }

        void OnDestroy()
        {
            if (m_anim != null) m_anim.cullingMode = m_culling;
            if (m_lancia != null) Destroy(m_lancia.gameObject);
            if (m_getto != null) Destroy(m_getto);
            if (m_mesh != null) Destroy(m_mesh);
        }

        void LateUpdate()
        {
            if (m_ped == null || m_ped.IsDead || m_ped.IsInCraft || m_mezzo == null) { Destroy(this); return; }
            if (Libera) m_punto = Punta;
            else if (m_fuoco != null && m_fuoco.Arde) m_punto = m_fuoco.Punto;

            if (Guidata)
            {
                if (m_getto.activeSelf) m_getto.SetActive(false);
                if (m_suono.isPlaying) m_suono.Stop();
                m_apre = 0f;
                return;
            }

            Vector3 bocchello = m_lancia.position + m_lancia.forward * Lunga;
            Vector3 v0 = Lancio(bocchello, m_punto, out float volo);
            // chiusa, si porta con la punta in basso; aperta, segue l'arco che serve per arrivare al fuoco
            Vector3 voluta = Aperta || Pronta ? v0.normalized : (transform.forward * 0.8f - transform.right * 0.55f - Vector3.up * 0.25f).normalized;
            m_dir = Vector3.RotateTowards(m_dir, voluta, (Libera ? 4.5f : 2.2f) * Time.deltaTime, 0f);
            Tieni();

            bool puntata = Vector3.Angle(m_dir, v0) < (Libera ? 35f : 6f);      // chi gioca la gira con l'acqua aperta
            m_apre = Mathf.MoveTowards(m_apre, Aperta && puntata ? 1f : 0f, Time.deltaTime * (Aperta ? 1.6f : 4f));
            bocchello = m_lancia.position + m_lancia.forward * Lunga;
            v0 = m_dir * v0.magnitude;
            Collider preso = null;
            bool batte = true;
            if (Libera && m_apre > 0.01f) batte = Cade(bocchello, v0, out volo, out preso);
            Acqua(bocchello, v0, volo, batte, preso);
            Manichetta();
        }

        /// <summary>La velocità con cui deve uscire l'acqua per cadere sul punto (l'arco basso), e quanto ci mette ad arrivarci. Fuori portata: 45 gradi.</summary>
        static Vector3 Lancio(Vector3 da, Vector3 a, out float volo)
        {
            Vector3 piano = a - da;
            float h = piano.y;
            piano.y = 0f;
            float d = Mathf.Max(0.5f, piano.magnitude), g = -Physics.gravity.y, v2 = Pressione * Pressione;
            float dentro = v2 * v2 - g * (g * d * d + 2f * h * v2);
            float tan = dentro > 0f ? (v2 - Mathf.Sqrt(dentro)) / (g * d) : 1f;
            float cos = 1f / Mathf.Sqrt(1f + tan * tan);
            volo = d / (Pressione * cos);
            return (piano / d + Vector3.up * tan) * (Pressione * cos);
        }

        /// <summary>La lancia al fianco e le due mani attorno: la destra dietro, la sinistra avanti.</summary>
        void Tieni()
        {
            Vector3 destra = transform.right, su = transform.up, avanti = transform.forward;
            m_lancia.SetPositionAndRotation(transform.TransformPoint(s_fianco), Quaternion.LookRotation(m_dir));
            if (!m_mani) return;
            Vector3 p = m_lancia.position, z = m_lancia.forward;
            ManiManubrio.Stringi(m_ossa, 0, 1f, p + z * 0.08f, p - z * 0.02f, destra, su, avanti);
            ManiManubrio.Stringi(m_ossa, ManiManubrio.Braccio, -1f, p + z * 0.25f, p + z * 0.15f, destra, su, avanti);
        }

        const float VoloMax = 3.6f, PassoVolo = 0.1f;

        /// <summary>Segue l'arco finché tocca qualcosa, l'acqua del mare o un albero che brucia (le chiome non hanno collisione). Falso se non tocca niente.</summary>
        bool Cade(Vector3 da, Vector3 v0, out float volo, out Collider preso)
        {
            preso = null;
            volo = 0f;
            // il primo tratto parte dall'impugnatura: con la lancia contro un muro l'acqua non esce dall'altra parte
            if (Physics.Linecast(m_lancia.position, da, out var h, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore)) { preso = h.collider; volo = 0.02f; return true; }
            Vector3 prima = da;
            for (float t = PassoVolo; t <= VoloMax; t += PassoVolo)
            {
                Vector3 p = da + v0 * t + Physics.gravity * (0.5f * t * t);
                if (Physics.Linecast(prima, p, out h, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore))
                {
                    preso = h.collider;
                    volo = t - PassoVolo + PassoVolo * h.distance / Mathf.Max(0.01f, Vector3.Distance(prima, p));
                    return true;
                }
                volo = t;
                if (p.y < Boat.WaterY) return true;
                for (int i = 0; i < Fuochi.Accesi.Count; i++)
                    if (!(Fuochi.Accesi[i] is Car) && Addosso(Fuochi.Accesi[i], p, 0f)) return true;
                prima = p;
            }
            return false;
        }

        static bool Addosso(IFuoco f, Vector3 p, float largo)
        {
            Vector3 d = p - f.Punto;
            return Mathf.Abs(d.y) < 2f && d.x * d.x + d.z * d.z < (f.Raggio + largo) * (f.Raggio + largo);
        }

        /// <summary>Quello che l'acqua di chi gioca fa dove arriva: spegne, raffredda un motore in fiamme, spinge via la gente. Vero se lì brucia.</summary>
        bool Bagna(Vector3 dove, Vector3 verso, Collider preso)
        {
            bool brucia = false;
            for (int i = Fuochi.Accesi.Count - 1; i >= 0; i--)      // all'indietro: chi si spegne si toglie dall'elenco
            {
                var f = Fuochi.Accesi[i];
                if (!f.Arde || !Addosso(f, dove, 1f)) continue;
                brucia = true;
                f.Bagna(Time.deltaTime);
            }
            if (preso == null) return brucia;
            var car = preso.GetComponentInParent<Car>();
            if (car != null && car.IsBurning) { brucia = true; car.Raffredda(Time.deltaTime); }
            if (Time.time < m_spinge) return brucia;
            var ped = preso.GetComponentInParent<Ped>();
            if (ped == null || ped == m_ped || ped.IsDead || ped.IsInCraft) return brucia;
            var passante = ped.GetComponent<SalentoWalker>();
            if (passante == null && ped.GetComponent<PedAI>() == null) return brucia;       // chi dà le missioni resta al suo posto
            m_spinge = Time.time + 0.25f;
            ped.Spingi(verso, 0.6f, 0.25f);
            if (passante != null) passante.PanicFrom(transform.position, 6f);
            return brucia;
        }
        float m_spinge;

        void Acqua(Vector3 da, Vector3 v0, float volo, bool batte, Collider preso)
        {
            bool esce = m_apre > 0.01f;
            if (m_getto.activeSelf != esce) m_getto.SetActive(esce);
            if (esce != m_suono.isPlaying && m_suono.clip != null) { if (esce) m_suono.Play(); else m_suono.Stop(); }
            if (!esce) return;
            m_suono.volume = Mathf.Clamp01(SalentoAudio.SfxVolume * 0.8f * m_apre);

            // il nastro d'acqua guarda la telecamera; esce compatto e si sfrangia arrivando
            var cam = Camera.main;
            Vector3 occhio = cam != null ? cam.transform.position : da - v0;
            Color luce = Effetti.LuceAcqua;
            float fin = volo * m_apre, metri = v0.magnitude, scorre = Mathf.Repeat(Time.time * metri / 3.2f, 1f);
            Bounds b = new Bounds(da, Vector3.one);
            for (int i = 0; i <= Fette; i++)
            {
                float k = (float)i / Fette, t = fin * k;
                Vector3 g = Physics.gravity, p = da + v0 * t + g * (0.5f * t * t), verso = v0 + g * t;
                float trema = 0.10f * t;             // la pressione non è mai ferma
                p += new Vector3(Mathf.PerlinNoise(Time.time * 5f, t * 6f) - 0.5f, Mathf.PerlinNoise(t * 6f, Time.time * 5f) - 0.5f, 0f) * trema;
                Vector3 lato = Vector3.Cross(verso, p - occhio).normalized * Mathf.Lerp(0.022f, 0.26f, k);
                m_v[i * 2] = p - lato;
                m_v[i * 2 + 1] = p + lato;
                float lungo = t * metri / 3.2f - scorre;
                m_uv[i * 2] = new Vector2(0f, -lungo);
                m_uv[i * 2 + 1] = new Vector2(Mathf.Lerp(0.10f, 0.45f, k), -lungo);
                m_c[i * 2] = m_c[i * 2 + 1] = new Color(luce.r, luce.g, luce.b, Mathf.Lerp(1f, 0.55f, k));
                b.Encapsulate(p);
            }
            b.Expand(0.8f);
            m_mesh.vertices = m_v;
            m_mesh.uv = m_uv;
            m_mesh.colors = m_c;
            m_mesh.bounds = b;

            Effetti.Getto(da, v0, fin, ref m_gocce);
            if (m_apre < 0.95f || !batte) return;
            Vector3 fine = da + v0 * volo + Physics.gravity * (0.5f * volo * volo);
            Vector3 arriva = (v0 + Physics.gravity * volo).normalized;
            bool brucia = Libera ? Bagna(fine, arriva, preso) : m_fuoco != null && m_fuoco.Arde;
            Effetti.Battuta(fine, arriva, brucia, ref m_battuta);
            if (!Libera && brucia && (fine - m_punto).sqrMagnitude < 4f) m_fuoco.Bagna(Time.deltaTime);
        }

        const int TracciaMax = 110;                  // una sessantina di metri di giri per terra

        /// <summary>Tutta srotolata: chi la porta la tira, e si raddrizza dove faceva il giro più largo.</summary>
        void Tende()
        {
            int via = 1;
            float largo = -1f;
            for (int i = 1; i < m_traccia.Count - 1; i++)
            {
                Vector3 a = m_traccia[i - 1], b = m_traccia[i], c = m_traccia[i + 1];
                float giro = Vector3.Distance(a, b) + Vector3.Distance(b, c) - Vector3.Distance(a, c);
                if (giro > largo) { largo = giro; via = i; }
            }
            m_traccia.RemoveAt(via);
        }

        /// <summary>La manichetta segue i passi di chi porta la lancia, e tornando indietro si raccoglie.</summary>
        void Manichetta()
        {
            Vector3 qui = transform.position + Vector3.up * 0.04f - transform.forward * 0.35f + transform.right * 0.3f;
            int n = m_traccia.Count;
            if (n == 0) { m_traccia.Add(Appoggia(m_mezzo.TransformPoint(s_sotto))); n = 1; }
            if ((m_traccia[n - 1] - qui).sqrMagnitude > Passo * Passo)
            {
                // è ripassato vicino a un punto di prima: da lì in poi è già raccolta
                int torna = -1;
                for (int i = 0; i < n - 3 && torna < 0; i++) if ((m_traccia[i] - qui).sqrMagnitude < 0.8f * 0.8f) torna = i;
                if (torna >= 0) m_traccia.RemoveRange(torna + 1, n - torna - 1);
                else m_traccia.Add(qui);
                if (m_traccia.Count > TracciaMax) Tende();
            }
            s_punti.Clear();
            s_punti.Add(m_mezzo.TransformPoint(m_bocca));
            s_punti.Add(m_mezzo.TransformPoint(Naspo.Soglia));
            s_punti.AddRange(m_traccia);
            s_punti.Add(qui);
            Vector3 coda = m_lancia.position - m_lancia.forward * 0.12f;
            s_punti.Add(Vector3.Lerp(qui, coda, 0.55f) - transform.forward * 0.22f);
            s_punti.Add(coda);
            Disegna();
        }

        static readonly List<Vector3> s_punti = new List<Vector3>();
        static Vector3[] s_linea = new Vector3[256];

        /// <summary>Il tubo per i punti di s_punti: curvo ai due capi, che si vedono da vicino; il lungo tratto per terra è già fitto.</summary>
        void Disegna()
        {
            const int capo = 5, parti = 6;
            int n = s_punti.Count, k = 0, quanti = n + 2 * capo * parti + 8;
            if (s_linea.Length < quanti) s_linea = new Vector3[quanti * 2];
            for (int i = 0; i < n - 1; i++)
            {
                Vector3 b = s_punti[i], c = s_punti[i + 1];
                s_linea[k++] = b;
                if (i >= capo && i < n - 1 - capo) continue;
                Vector3 a = s_punti[Mathf.Max(i - 1, 0)], d = s_punti[Mathf.Min(i + 2, n - 1)];
                for (int j = 1; j < parti; j++)
                {
                    float u = (float)j / parti;
                    Vector3 p = 0.5f * (2f * b + (c - a) * u + (2f * a - 5f * b + 4f * c - d) * (u * u) + (3f * b - a - 3f * c + d) * (u * u * u));
                    p.y = Mathf.Max(p.y, Mathf.Min(b.y, c.y));       // mai sotto terra
                    s_linea[k++] = p;
                }
            }
            s_linea[k++] = s_punti[n - 1];
            m_tubo.positionCount = k;
            m_tubo.SetPositions(s_linea);
            float metri = 0f;
            for (int i = 1; i < k; i++) metri += Vector3.Distance(s_linea[i - 1], s_linea[i]);
            Steso = metri;
        }

        // ------------------------------------------------------------------ presa e riposta (Core/PrendeLancia.cs)

        /// <summary>Alla quota di chi tira: accanto al mezzo il terreno è lo stesso, anche su un ponte.</summary>
        Vector3 Appoggia(Vector3 p) { p.y = Mathf.Min(p.y, transform.position.y + 0.035f); return p; }

        internal void Mettila(Vector3 dove, Vector3 verso)
        {
            m_dir = verso;
            m_lancia.SetPositionAndRotation(dove, Quaternion.LookRotation(verso));
        }

        // dove si posa il tubo, dai piedi di chi lo tira; il primo sta sotto la serranda, in metri sul mezzo
        static readonly Vector3 s_sotto = new Vector3(-1.42f, 0.035f, -2.79f);
        static readonly Vector3[] s_terra = { new Vector3(-0.40f, 0.035f, 0.10f), new Vector3(-0.05f, 0.035f, -0.50f), new Vector3(0.42f, 0.035f, -0.28f) };
        static readonly float[] s_teso = { 0.15f, 0.45f, 0.75f }, s_pende = { 0.05f, 0.10f, 0.07f };

        /// <summary>
        /// Il tubo mentre lo si tira fuori (gli stessi punti di "tubo" in Tools/prende_lancia.py). mano, tira: dove lo tiene la sinistra, e quanto;
        /// cala: quello già tirato si posa a terra dietro di lui; posa: anche il tratto fino al mezzo. raccoglie = torna sul rullo.
        /// </summary>
        internal void Stendi(Vector3 mano, float tira, float cala, float posa, bool raccoglie)
        {
            Vector3 a = m_mezzo.TransformPoint(m_bocca), coda = m_lancia.position - m_lancia.forward * 0.12f;
            Vector3 h = Vector3.Lerp(Vector3.Lerp(a, coda, 0.5f) - Vector3.up * 0.10f, mano, tira);
            Vector3 sotto = Appoggia(m_mezzo.TransformPoint(s_sotto)), soglia = m_mezzo.TransformPoint(Naspo.Soglia);
            Vector3 primo = Vector3.Lerp(a, h, 0.33f);
            primo.y = Mathf.Max(primo.y, soglia.y);
            s_punti.Clear();
            s_punti.Add(a);
            s_punti.Add(Vector3.Lerp(Vector3.Lerp(a, h, 0.2f), soglia, posa));
            s_punti.Add(Vector3.Lerp(primo, sotto, posa));
            Vector3 lato = transform.TransformPoint(s_terra[0]);
            s_punti.Add(Vector3.Lerp(h, Vector3.Lerp(sotto, lato, 0.5f), posa));
            for (int i = 0; i < 3; i++)
                s_punti.Add(Vector3.Lerp(Vector3.Lerp(h, coda, s_teso[i]) - Vector3.up * s_pende[i], transform.TransformPoint(s_terra[i]), cala));
            if (raccoglie && posa > 0f)
            {
                // i giri fatti in strada rientrano: ogni punto va a mettersi sulla strada che il tubo fa da qui al rullo
                int n = m_traccia.Count;
                for (int i = 0; i < n; i++)
                {
                    float f = 2f + 4f * (i + 1f) / (n + 1f);
                    int k = Mathf.Min((int)f, 5);
                    m_traccia[i] = Vector3.Lerp(Vector3.Lerp(s_punti[k], s_punti[k + 1], f - k), m_traccia[i], posa);
                }
                s_punti.RemoveRange(2, 5);
                s_punti.InsertRange(2, m_traccia);
            }
            else
            {
                // finita la mossa si riparte da questi: il tubo per terra resta dov'è
                m_traccia.Clear();
                for (int i = 2; i < 7; i++) m_traccia.Add(s_punti[i]);
            }
            Vector3 ultimo = s_punti[s_punti.Count - 1];
            s_punti.Add(Vector3.Lerp(ultimo, coda, 0.55f) - Vector3.up * 0.02f - transform.forward * 0.12f);
            s_punti.Add(coda);
            Disegna();
        }
    }
}
