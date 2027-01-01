using Salento.World;
using UnityEngine;
using UnityEngine.Rendering;

namespace Salento.Core
{
    /// <summary>
    /// La lancia antincendio in mano a un pompiere: una pistola da naspo tenuta al fianco con tutte e due le mani (Core/Presa.cs), il tubo che
    /// si srotola per terra dietro di lui fino all'autopompa (Core/Tubo.cs), e il getto, un arco d'acqua vero che finisce dov'è puntato e bagna il fuoco.
    /// Chi la usa dice solo dove e quando: World/Pompieri.cs con <see cref="Fuoco"/> e <see cref="Aperta"/>, chi gioca
    /// (World/LanciaGiocatore.cs) con <see cref="Libera"/> e <see cref="Punta"/>.
    /// </summary>
    public partial class Lancia : MonoBehaviour
    {
        const float Pressione = 17f;                 // velocità dell'acqua alla bocca, m/s: arriva a una ventina di metri
        const float Lunga = 0.44f;                   // dal manico alla bocca
        const int Fette = 16;                        // pezzi dell'arco d'acqua
        static readonly Vector3 s_fianco = new Vector3(0.19f, 1.12f, 0.10f);      // dove il manico si attacca alla canna, dai piedi del pompiere: più avanti la mano sinistra non arriva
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
        Vector3 m_punto, m_dir;                      // dove si punta; il verso della lancia
        float m_apre, m_gocce, m_battuta;
        AudioSource m_suono;

        GameObject m_getto;
        Mesh m_mesh;
        readonly Vector3[] m_v = new Vector3[(Fette + 1) * 2];
        readonly Vector2[] m_uv = new Vector2[(Fette + 1) * 2];
        readonly Color[] m_c = new Color[(Fette + 1) * 2];

        /// <summary>La muove Core/PrendeLancia.cs (la sta prendendo o riponendo): qui non si fa niente.</summary>
        internal bool Guidata;
        /// <summary>I metri di tubo fuori dal rullo.</summary>
        public float Steso => m_tubo.Steso;

        /// <summary>La prende dall'autopompa.</summary>
        public static Lancia InMano(Ped ped, Transform mezzo)
        {
            var l = ped.gameObject.AddComponent<Lancia>();
            l.m_ped = ped;
            l.m_mezzo = mezzo;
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
            Forma();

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

        void OnDestroy()
        {
            if (m_anim != null) m_anim.cullingMode = m_culling;
            if (m_lancia != null) Destroy(m_lancia.gameObject);
            TogliTubo();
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
            Vector3 voluta = Aperta || Pronta ? v0.normalized : (transform.forward * 0.8f - transform.right * 0.41f - Vector3.up * 0.09f).normalized;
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
            Segue(true);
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
            m_lancia.SetPositionAndRotation(transform.TransformPoint(s_fianco), Quaternion.LookRotation(m_dir));
            if (!m_mani) return;
            Manico(true, out var capo, out var punta, out var palmo);
            Presa.Stringi(m_ossa, 0, capo, punta, 0.019f, palmo, 1f, 1f, transform);
            Manico(false, out capo, out punta, out palmo);
            Presa.Stringi(m_ossa, ManiManubrio.Braccio, capo, punta, 0.024f, palmo, 1f, 1f, transform);
        }

        /// <summary>Dove la si impugna: la destra il manico, la sinistra la canna da sotto. capo dalla parte dell'indice; palmo: dove guarda.</summary>
        internal void Manico(bool destra, out Vector3 capo, out Vector3 punta, out Vector3 palmo)
        {
            Vector3 p = m_lancia.position, su = m_lancia.up, avanti = m_lancia.forward, lato = m_lancia.right;
            capo = destra ? p - su * 0.035f : p + avanti * 0.255f;
            punta = destra ? p - su * 0.115f - avanti * 0.020f : p + avanti * 0.165f;
            palmo = destra ? -lato : su * 0.94f + lato * 0.35f;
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

        // ------------------------------------------------------------------ presa e riposta (Core/PrendeLancia.cs)

        internal void Mettila(Vector3 dove, Vector3 verso)
        {
            m_dir = verso;
            m_lancia.SetPositionAndRotation(dove, Quaternion.LookRotation(verso));
        }
    }
}
