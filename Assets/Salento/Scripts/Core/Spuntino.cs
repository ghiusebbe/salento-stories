using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Che cosa si mangia o si beve con la mano destra, e come. L'asse della cosa va verso la bocca (il bicchiere: verso l'orlo), l'origine è dove la
    /// si stringe: i modelli li fanno Tools/modelli/panino.py e spuntini_bar.py, che rileggono Lungo da qui. Tempi in secondi; pose coi versi di
    /// chi mangia (destra, su, avanti): davanti al petto si parte dalla spalla, alla bocca dalla bocca.
    /// </summary>
    public class Cibo
    {
        public string Prop;                       // i pezzi: Prop_0 (incartato), _1 (intero), uno dopo ogni boccone, e la carta; il bicchiere è uno solo
        public bool Beve;
        public float[] Lungo;                     // dalla mano alla punta, prima di ogni boccone; il bicchiere: dalla mano all'orlo
        public float[] Inclina;                   // solo per bere: gradi del bicchiere a ogni sorso
        public float[] Vaso;                      // l'interno della tazzina (fondo, orlo, raggio al fondo, raggio all'orlo, pieno, resto); null = il bicchiere col ghiaccio
        public bool Piattino;                     // ci sta sotto un piattino (Prop_piattino), che resta sul banco
        public Color Colore;                      // di quello che si beve
        public float Raggio, RaggioFine;          // quanto è grosso, e quello che resta in mano alla fine
        public float Apre, Aspetta, Sale, Morde, Scende, Mastica, Via;
        public Vector3 PettoDove, PettoAsse, PettoPalmo, BoccaAsse, BoccaPalmo;
        public float Dentro;                      // quanto entra in bocca
        public float ChinaCollo, ChinaTesta;      // gradi: la testa gli va incontro
        public int Bocconi => Lungo.Length;
        public float Giro => Sale + Morde + Scende + Mastica;

        public static readonly Cibo Panino = new Cibo
        {
            Prop = "panino", Lungo = new[] { 0.150f, 0.125f, 0.100f, 0.075f }, Raggio = 0.034f, RaggioFine = 0.020f,
            Apre = 0.60f, Aspetta = 0.45f, Sale = 0.42f, Morde = 0.26f, Scende = 0.40f, Mastica = 1.25f, Via = 0.55f,
            PettoDove = new Vector3(-0.07f, -0.19f, 0.29f), PettoAsse = new Vector3(-0.35f, 0.85f, -0.25f), PettoPalmo = new Vector3(-1f, 0f, -0.15f),
            BoccaAsse = new Vector3(-0.30f, 0.32f, -0.90f), BoccaPalmo = new Vector3(-1f, 0.15f, 0.25f),
            Dentro = 0.018f, ChinaCollo = 7f, ChinaTesta = 9f,
        };

        public static readonly Cibo Pasticciotto = new Cibo
        {
            Prop = "pasticciotto", Lungo = new[] { 0.082f, 0.064f, 0.046f }, Raggio = 0.028f, RaggioFine = 0.017f,
            Apre = 0.60f, Aspetta = 0.45f, Sale = 0.42f, Morde = 0.26f, Scende = 0.40f, Mastica = 1.15f, Via = 0.55f,
            PettoDove = new Vector3(-0.07f, -0.19f, 0.27f), PettoAsse = new Vector3(-0.35f, 0.85f, -0.25f), PettoPalmo = new Vector3(-1f, 0f, -0.15f),
            BoccaAsse = new Vector3(-0.38f, 0.42f, -0.82f), BoccaPalmo = new Vector3(-1f, 0.15f, 0.35f),
            Dentro = 0.016f, ChinaCollo = 7f, ChinaTesta = 9f,
        };

        public static readonly Cibo Caffe = new Cibo
        {
            Prop = "caffe_ghiaccio", Beve = true, Colore = new Color(0.52f, 0.29f, 0.13f), Lungo = new[] { 0.050f, 0.050f, 0.050f }, Inclina = new[] { 46f, 60f, 74f }, Raggio = 0.033f, RaggioFine = 0.033f,
            Apre = 0.55f, Aspetta = 0.35f, Sale = 0.50f, Morde = 0.95f, Scende = 0.45f, Mastica = 0.85f, Via = 1.25f,
            PettoDove = new Vector3(-0.07f, -0.21f, 0.28f), PettoAsse = new Vector3(0f, 1f, 0f), PettoPalmo = new Vector3(-1f, 0f, 0.10f),
            BoccaAsse = new Vector3(-0.15f, 0f, -1f), BoccaPalmo = new Vector3(-1f, 0f, 0.15f),
            Dentro = 0.004f, ChinaCollo = -3f, ChinaTesta = -7f,
        };

        /// <summary>Il caffè caldo nella tazzina: due sorsi.</summary>
        public static readonly Cibo Tazzina = new Cibo
        {
            Prop = "caffe_tazzina", Beve = true, Piattino = true, Colore = new Color(0.13f, 0.065f, 0.03f), Lungo = new[] { 0.030f, 0.030f }, Inclina = new[] { 52f, 78f },
            Vaso = new[] { -0.032f, 0.029f, 0.0180f, 0.0305f, 0.55f, 0.04f }, Raggio = 0.033f, RaggioFine = 0.033f,
            Apre = 0.55f, Aspetta = 0.45f, Sale = 0.50f, Morde = 0.80f, Scende = 0.45f, Mastica = 0.95f, Via = 1.25f,
            PettoDove = new Vector3(-0.07f, -0.19f, 0.28f), PettoAsse = new Vector3(0f, 1f, 0f), PettoPalmo = new Vector3(-1f, 0f, 0.10f),
            BoccaAsse = new Vector3(-0.15f, 0f, -1f), BoccaPalmo = new Vector3(-1f, 0f, 0.15f),
            Dentro = 0.004f, ChinaCollo = -3f, ChinaTesta = -7f,
        };
    }

    /// <summary>
    /// Mangiare e bere con la cosa in mano. Chi la porge o la prende lo muove la scena, un fotogramma alla volta, con <see cref="Tieni"/>
    /// (Missions/AlBanco.cs); poi <see cref="Mangia"/> va avanti da solo sopra l'animazione che c'è, fermo o camminando: davanti al petto, alla bocca,
    /// un morso o un sorso, e da capo. Ogni boccone ridà un po' di vita. Si smette quando serve la mano o non si può più: mira, spari, telefono, scene,
    /// acqua, auto, una botta che butta a terra (<see cref="Ped.ColCibo"/> torna falso). Pose e tempi li rilegge Tools/mangia_panino.py: cambiati
    /// qui, si rilancia e si guarda.
    /// </summary>
    [DefaultExecutionOrder(40)]      // dopo chi muove testa e braccia per conto suo (Corpo, SpingePorta)
    public class Spuntino : MonoBehaviour
    {
        // rimettere il bicchiere sul banco, istanti dentro Via: ci arriva, apre la mano, la tira indietro, il braccio torna giù
        const float ViaPosa = 0.50f, ViaApre = 0.64f, ViaIndietro = 0.92f;
        const float ChinaPosa = 40f, Comodo = 0.61f, GradiAlMetro = 115f;

        /// <summary>Quanto ci si china per arrivare a un punto del banco: i gradi di sempre, e di più se è oltre quanto si arriva comodi.</summary>
        public static float Sporge(float gradi, float lontano) => gradi + GradiAlMetro * Mathf.Max(0f, lontano - Comodo);
        static readonly Vector3 BoccaOsso = new Vector3(0f, 0.025f, -0.122f);   // dall'osso della testa, coi versi dell'osso (ha il davanti dietro)

        static readonly string[] s_nomi = { "DEF-spine.001", "DEF-spine.002", "DEF-neck", "DEF-head" };
        const int Schiena = 0, Schiena2 = 1, Collo = 2, Testa = 3;

        Ped m_ped;
        Animator m_anim;
        bool m_intero;
        readonly Transform[] m_braccia = new Transform[ManiManubrio.Braccio * 2], m_busto = new Transform[4];
        readonly Quaternion[] m_letto = new Quaternion[ManiManubrio.Braccio + 4], m_scritto = new Quaternion[ManiManubrio.Braccio + 4];
        bool m_scritte;

        // dove lo tiene adesso, rispetto a lui
        Vector3 m_dove, m_asse, m_palmo;
        float m_peso, m_chiude, m_raggio, m_china;
        int m_tieniFino = -1;

        // chi lo mangia
        bool m_mangia;
        Transform m_cosa;
        GameObject[] m_forme;
        Cibo m_cibo = Cibo.Panino;
        Liquido m_liquido;
        System.Action m_finito;
        Vector3? m_banco;             // dove si rimette il bicchiere vuoto, nel mondo; null = si porta via
        float m_t, m_vita, m_daChina;
        int m_morsi;
        Vector3 m_daDove, m_daAsse, m_daPalmo;

        public static Spuntino Di(Ped ped)
        {
            var p = ped.GetComponent<Spuntino>();
            return p != null ? p : ped.gameObject.AddComponent<Spuntino>();
        }

        void Awake() => m_ped = GetComponent<Ped>();

        /// <summary>
        /// La mano destra su un punto del mondo, per questo fotogramma. asse: da che parte sta il pollice; palmo: da che parte guarda il palmo;
        /// peso: 0 il braccio com'è, 1 la mano lì; chiude: 0 aperta, 1 stretta; china: gradi di busto in avanti.
        /// </summary>
        public void Tieni(Vector3 dove, Vector3 asse, Vector3 palmo, float raggio, float peso, float chiude, float china)
        {
            m_dove = transform.InverseTransformPoint(dove);
            m_asse = transform.InverseTransformDirection(asse);
            m_palmo = transform.InverseTransformDirection(palmo);
            m_peso = peso;
            m_chiude = chiude;
            m_china = china;
            m_raggio = raggio;
            m_tieniFino = Time.frameCount + 1;
            enabled = true;
        }

        /// <summary>
        /// Ce l'ha in mano: se lo mangia. forme: incartato, intero, dopo ogni boccone, e per ultima la carta (il bicchiere: null). vita: quella che
        /// ridà. banco: dove rimettere il bicchiere, se alla fine è ancora lì davanti. finito: quando l'ha mandato giù, anche se l'hanno interrotto.
        /// </summary>
        public void Mangia(Cibo cibo, Transform cosa, GameObject[] forme, float vita, Vector3? banco = null, System.Action finito = null)
        {
            m_cibo = cibo;
            m_cosa = cosa;
            m_forme = forme;
            m_vita = vita;
            m_banco = banco;
            m_finito = finito;
            m_liquido = cosa.GetComponentInChildren<Liquido>(true);
            m_t = 0f;
            m_morsi = 0;
            m_daDove = m_dove; m_daAsse = m_asse; m_daPalmo = m_palmo; m_daChina = m_china;
            m_mangia = true;
            m_cosa.SetParent(transform, true);
            m_ped.ColCibo = true;
            enabled = true;
        }

        void Mostra(int quale)
        {
            if (m_forme == null) return;
            for (int i = 0; i < m_forme.Length; i++) if (m_forme[i] != null) m_forme[i].SetActive(i == quale);
        }

        void LateUpdate()
        {
            if (m_ped.Animatore != m_anim || !m_scritte) Ossa();      // il primo giro, o si è cambiato vestito
            if (m_mangia && !(m_ped.ColCibo && m_intero && !m_ped.IsDead && !m_ped.ATerra && !m_ped.IsInCraft && !m_ped.IsSwimming && !m_ped.ColTelefono && !m_ped.ArmaVia)) Finisce();
            if (!m_mangia && Time.frameCount > m_tieniFino) { enabled = false; return; }
            if (!m_intero) return;
            Rimetti();
            float testa = 0f;
            if (m_mangia) testa = Avanti();
            if (!m_mangia && Time.frameCount > m_tieniFino) return;   // ha finito proprio adesso

            Vector3 destra = transform.right;
            if (m_china > 0f)
            {
                Gira(m_busto[Schiena], m_china * 0.5f, destra);
                Gira(m_busto[Schiena2], m_china * 0.5f, destra);
                Gira(m_busto[Testa], -m_china * 0.6f, destra);        // gli occhi restano davanti
            }
            if (testa > 0f)
            {
                Gira(m_busto[Collo], m_cibo.ChinaCollo * testa, destra);
                Gira(m_busto[Testa], m_cibo.ChinaTesta * testa, destra);
            }
            if (m_mangia) Posa(testa);

            Vector3 dove = transform.TransformPoint(m_dove), asse = transform.TransformDirection(m_asse).normalized;
            Presa.Stringi(m_braccia, 0, dove + asse * 0.05f, dove - asse * 0.05f, m_raggio, transform.TransformDirection(m_palmo), m_peso, m_chiude, transform);
            if (m_mangia && m_cosa != null && m_cosa.parent == transform)
            {
                Vector3 palmo = Vector3.ProjectOnPlane(transform.TransformDirection(m_palmo), asse);
                m_cosa.SetPositionAndRotation(dove, Quaternion.LookRotation(Vector3.Cross(palmo, asse), asse));      // le fette di traverso al palmo
            }
            for (int i = 0; i < ManiManubrio.Braccio; i++) m_scritto[i] = m_braccia[i].localRotation;
            for (int i = 0; i < 4; i++) m_scritto[ManiManubrio.Braccio + i] = m_busto[i].localRotation;
        }

        // quanto è vicino alla bocca: 0 davanti al petto, 1 il morso
        static float Alla(Cibo c, float t, out int giro, out float nelGiro)
        {
            t -= c.Apre + c.Aspetta;
            giro = Mathf.Clamp(Mathf.FloorToInt(t / c.Giro), 0, c.Bocconi - 1);
            nelGiro = t - giro * c.Giro;
            if (t < 0f) return 0f;
            return nelGiro < c.Sale ? Mathf.SmoothStep(0f, 1f, nelGiro / c.Sale) : nelGiro < c.Sale + c.Morde ? 1f : 1f - Mathf.SmoothStep(0f, 1f, (nelGiro - c.Sale - c.Morde) / c.Scende);
        }

        // quanto è inclinato il bicchiere, da 0 a 1: finisce di inclinarsi sulle labbra e si raddrizza appena si stacca
        static float Versa(Cibo c, float nelGiro) => Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(c.Sale * 0.55f, c.Sale + c.Morde * 0.45f, nelGiro))
            * (1f - Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(c.Sale + c.Morde * 0.85f, c.Sale + c.Morde + c.Scende * 0.75f, nelGiro)));

        float Avanti()
        {
            var c = m_cibo;
            // di corsa si tiene davanti al petto: il morso aspetta che si rallenti
            float prima = m_t, dt = Time.deltaTime;
            float q = (m_t - c.Apre - c.Aspetta) / c.Giro;
            if (!(m_ped.IsRunOn && m_t > c.Apre && (q < 0f || q - Mathf.Floor(q) > (c.Sale + c.Morde + c.Scende) / c.Giro) && m_morsi < c.Bocconi)) m_t += dt;

            if (!c.Beve && prima < c.Apre * 0.7f && m_t >= c.Apre * 0.7f) { Mostra(1); SalentoAudio.PlayMorso(transform.position, true); }      // scartato
            m_china = m_daChina * (1f - Mathf.SmoothStep(0f, 1f, m_t / c.Apre));      // si raddrizza
            float quanto = Alla(c, m_t, out int giro, out float nelGiro);
            if (m_morsi <= giro && nelGiro > c.Sale + c.Morde * 0.5f)
            {
                m_morsi++;
                Mostra(1 + m_morsi);
                if (c.Beve) SalentoAudio.PlaySorso(transform.position); else SalentoAudio.PlayMorso(transform.position, false);
                Cura(m_vita / (c.Bocconi + 1 - m_morsi));
                if (m_morsi == c.Bocconi) Giu();
            }
            if (m_liquido != null) m_liquido.Livello = 1f - (giro + Mathf.Clamp01((nelGiro - c.Sale - c.Morde * 0.25f) / (c.Morde * 0.6f))) / c.Bocconi;
            // la bocca si apre arrivando, si chiude sul pane, poi mastica; sul bicchiere resta appena aperta
            var faccia = Faccia.Of(m_ped);
            if (faccia != null)
                faccia.Bocca = c.Beve ? (nelGiro > c.Sale * 0.7f && nelGiro < c.Sale + c.Morde ? 0.22f : 0f)
                    : nelGiro < c.Sale * 0.45f ? 0f : nelGiro < c.Sale + c.Morde * 0.45f ? 0.95f : nelGiro < c.Sale + c.Morde ? 0.15f
                    : nelGiro < c.Giro - 0.15f ? 0.16f + 0.16f * Mathf.Sin(nelGiro * 11f) : 0f;
            if (m_t > c.Apre + c.Aspetta + c.Bocconi * c.Giro + c.Via) Finisce();
            return quanto;
        }

        void Posa(float quanto)
        {
            var c = m_cibo;
            Alla(c, m_t, out int giro, out float nelGiro);
            Vector3 petto = transform.InverseTransformPoint(m_braccia[0].position) + c.PettoDove;
            Vector3 bocca = transform.InverseTransformPoint(m_busto[Testa].position + m_busto[Testa].rotation * BoccaOsso), asse = c.BoccaAsse.normalized;
            if (c.Beve)
            {
                // si versa verso la bocca: il labbro sta sull'orlo, dalla parte più bassa
                float g = c.Inclina[giro] * Mathf.Deg2Rad * Mathf.Max(Versa(c, nelGiro), 0.65f * quanto);
                Vector3 verso = asse;
                asse = Vector3.up * Mathf.Cos(g) + verso * Mathf.Sin(g);
                Vector3 labbro = verso * Mathf.Cos(g) - Vector3.up * Mathf.Sin(g);
                m_dove = Vector3.Lerp(petto, bocca - asse * c.Lungo[giro] - labbro * (c.Raggio - c.Dentro), quanto);
                m_asse = asse;
            }
            else
            {
                m_dove = Vector3.Lerp(petto, bocca - asse * (c.Lungo[giro] - c.Dentro), quanto);
                m_asse = Vector3.Slerp(c.PettoAsse.normalized, asse, quanto);
            }
            m_palmo = Vector3.Slerp(c.PettoPalmo.normalized, c.BoccaPalmo.normalized, quanto);
            m_peso = m_chiude = 1f;
            m_raggio = c.Raggio;
            if (m_t < c.Apre)
            {
                float u = Mathf.SmoothStep(0f, 1f, m_t / c.Apre);
                m_dove = Vector3.Lerp(m_daDove, m_dove, u);
                m_asse = Vector3.Slerp(m_daAsse, m_asse, u);
                m_palmo = Vector3.Slerp(m_daPalmo, m_palmo, u);
            }
            float fine = m_t - (c.Apre + c.Aspetta + c.Bocconi * c.Giro);
            if (m_morsi >= c.Bocconi) m_raggio = Mathf.Lerp(c.Raggio, c.RaggioFine, Mathf.Clamp01((m_t - (c.Apre + c.Aspetta + (c.Bocconi - 1) * c.Giro + c.Sale + c.Morde)) / c.Scende));
            if (fine <= 0f) return;
            if (m_banco.HasValue && m_cosa.parent == transform)
            {
                // è ancora davanti al banco?
                Vector3 b = transform.InverseTransformPoint(m_banco.Value);
                if (b.z < 0.25f || b.z > 0.75f || Mathf.Abs(b.x) > 0.45f || b.y < 0.6f || b.y > 1.5f) m_banco = null;
            }
            if (m_banco.HasValue) { Rimette(fine, petto); return; }
            m_peso = 1f - Mathf.SmoothStep(0f, 1f, fine / Mathf.Min(c.Via, 0.55f));       // la carta finisce in tasca
            if (m_cosa.gameObject.activeSelf && fine > Mathf.Min(c.Via, 0.55f) * 0.45f) m_cosa.gameObject.SetActive(false);
        }

        /// <summary>Il bicchiere vuoto torna sul banco: ci arriva, apre la mano e la tira indietro prima di abbassarla.</summary>
        void Rimette(float t, Vector3 petto)
        {
            Vector3 b = transform.InverseTransformPoint(m_banco.Value);
            m_china = Sporge(ChinaPosa, b.z) * Mathf.SmoothStep(0f, 1f, t / ViaPosa) * (1f - Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(ViaApre, ViaIndietro, t)));
            m_dove = Vector3.Lerp(petto, b, Mathf.SmoothStep(0f, 1f, t / ViaPosa));
            m_dove.y += 0.05f * Mathf.Sin(Mathf.PI * Mathf.Clamp01(t / ViaPosa));
            m_chiude = 1f - Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(ViaPosa, ViaApre, t));
            if (t > ViaPosa && m_cosa.parent == transform)
            {
                m_cosa.SetParent(null, true);
                m_cosa.SetPositionAndRotation(m_banco.Value, Quaternion.LookRotation(transform.forward));
                SalentoAudio.PlayTocco(m_cosa.position);
            }
            m_dove = Vector3.Lerp(m_dove, petto, Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(ViaApre, ViaIndietro, t)));
            m_peso = 1f - Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(ViaIndietro - 0.08f, m_cibo.Via, t));
        }

        /// <summary>L'ha mandato giù: fa il suo effetto, una volta sola.</summary>
        void Giu()
        {
            var f = m_finito;
            m_finito = null;
            f?.Invoke();
        }

        void Cura(float quanto)
        {
            m_vita -= quanto;
            if (!m_ped.IsDead) m_ped.Health = Mathf.Min(m_ped.MaxHealth, m_ped.Health + quanto);
        }

        /// <summary>Non ce l'ha più in mano. Se smette a metà l'ultimo boccone va giù in fretta: è pagato, la vita arriva tutta.</summary>
        void Finisce()
        {
            m_mangia = false;
            m_peso = 0f;
            m_ped.ColCibo = false;
            if (m_vita > 0f) Cura(m_vita);
            Giu();
            var faccia = Faccia.Of(m_ped);
            if (faccia != null) faccia.Bocca = 0f;
            if (m_cosa != null && m_cosa.parent == transform) Destroy(m_cosa.gameObject);      // se l'ha posato resta lì
            m_cosa = null;
        }

        void OnDestroy() { if (m_cosa != null && m_cosa.parent == transform) Destroy(m_cosa.gameObject); }

        static void Gira(Transform t, float gradi, Vector3 asse) => t.rotation = Quaternion.AngleAxis(gradi, asse) * t.rotation;

        /// <summary>Se l'animazione non ha riscritto le ossa (gioco in pausa, fuori vista) si riparte da com'erano.</summary>
        void Rimetti()
        {
            for (int i = 0; i < m_letto.Length; i++)
            {
                var o = i < ManiManubrio.Braccio ? m_braccia[i] : m_busto[i - ManiManubrio.Braccio];
                if (o.localRotation.Equals(m_scritto[i])) o.localRotation = m_letto[i];
                else m_letto[i] = o.localRotation;
            }
        }

        void Ossa()
        {
            m_scritte = true;
            m_anim = m_ped.Animatore;
            m_intero = m_anim != null && ManiManubrio.TrovaBraccia(m_anim, m_braccia, 0);
            System.Array.Clear(m_busto, 0, m_busto.Length);
            System.Array.Clear(m_scritto, 0, m_scritto.Length);       // non sono rotazioni vere: il primo confronto è sempre diverso
            if (!m_intero) return;
            foreach (var t in m_anim.GetComponentsInChildren<Transform>())
            {
                int i = System.Array.IndexOf(s_nomi, t.name);
                if (i >= 0) m_busto[i] = t;
            }
            foreach (var t in m_busto) m_intero &= t != null;
        }
    }
}
