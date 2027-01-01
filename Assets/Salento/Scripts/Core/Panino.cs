using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Il panino in mano. Chi lo porge o lo prende lo muove la scena, un fotogramma alla volta, con <see cref="Tieni"/> (Missions/Tabacchi.Panino.cs);
    /// poi <see cref="Mangia"/> va avanti da solo sopra l'animazione che c'è, fermo o camminando: davanti al petto, alla bocca, un morso, si mastica.
    /// Ogni boccone ridà un po' di vita. Si smette quando serve la mano o non si può più: mira, spari, telefono, scene, acqua, auto, una botta che
    /// butta a terra (<see cref="Ped.ColPanino"/> torna falso). Pose e tempi li rilegge Tools/mangia_panino.py: cambiati qui, si rilancia e si guarda.
    /// </summary>
    [DefaultExecutionOrder(40)]      // dopo chi muove testa e braccia per conto suo (Corpo, SpingePorta)
    public class Panino : MonoBehaviour
    {
        // ---- il modello (Tools/modelli/panino.py): l'asse va verso il morso, l'origine è dove lo stringe chi mangia
        public const int Bocconi = 4;
        const float Raggio = 0.034f, RaggioCarta = 0.020f;            // quanto è grosso, e la carta appallottolata alla fine
        static readonly float[] s_lungo = { 0.150f, 0.125f, 0.100f, 0.075f };   // dalla mano alla punta, prima di ogni boccone

        // ---- tempi, in secondi
        const float Apre = 0.60f, Aspetta = 0.45f, Sale = 0.42f, Morde = 0.26f, Scende = 0.40f, Mastica = 1.25f, Via = 0.55f;
        const float Giro = Sale + Morde + Scende + Mastica;

        // ---- pose, coi versi di chi mangia (destra, su, avanti): davanti al petto si parte dalla spalla, alla bocca dalla bocca
        static readonly Vector3 PettoDove = new Vector3(-0.07f, -0.19f, 0.29f), PettoAsse = new Vector3(-0.35f, 0.85f, -0.25f), PettoPalmo = new Vector3(-1f, 0f, -0.15f);
        static readonly Vector3 BoccaAsse = new Vector3(-0.30f, 0.32f, -0.90f), BoccaPalmo = new Vector3(-1f, 0.15f, 0.25f);
        const float Dentro = 0.018f;                                  // quanto entra in bocca
        const float ChinaCollo = 7f, ChinaTesta = 9f;                 // gradi: la testa gli va incontro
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
        float m_t, m_vita, m_daChina;
        int m_morsi;
        Vector3 m_daDove, m_daAsse, m_daPalmo;

        public static Panino Di(Ped ped)
        {
            var p = ped.GetComponent<Panino>();
            return p != null ? p : ped.gameObject.AddComponent<Panino>();
        }

        void Awake() => m_ped = GetComponent<Ped>();

        /// <summary>
        /// La mano destra su un punto del mondo, per questo fotogramma. asse: da che parte sta il pollice; palmo: da che parte guarda il palmo;
        /// peso: 0 il braccio com'è, 1 la mano lì; chiude: 0 aperta, 1 stretta; china: gradi di busto in avanti.
        /// </summary>
        public void Tieni(Vector3 dove, Vector3 asse, Vector3 palmo, float peso, float chiude, float china)
        {
            m_dove = transform.InverseTransformPoint(dove);
            m_asse = transform.InverseTransformDirection(asse);
            m_palmo = transform.InverseTransformDirection(palmo);
            m_peso = peso;
            m_chiude = chiude;
            m_china = china;
            m_raggio = Raggio;
            m_tieniFino = Time.frameCount + 1;
            enabled = true;
        }

        /// <summary>Ce l'ha in mano: lo scarta e se lo mangia. forme: incartato, intero, dopo ogni boccone, e per ultima la carta. vita: quella che ridà.</summary>
        public void Mangia(Transform cosa, GameObject[] forme, float vita)
        {
            m_cosa = cosa;
            m_forme = forme;
            m_vita = vita;
            m_t = 0f;
            m_morsi = 0;
            m_daDove = m_dove; m_daAsse = m_asse; m_daPalmo = m_palmo; m_daChina = m_china;
            m_mangia = true;
            m_cosa.SetParent(transform, true);
            m_ped.ColPanino = true;
            enabled = true;
        }

        void Mostra(int quale)
        {
            for (int i = 0; i < m_forme.Length; i++) if (m_forme[i] != null) m_forme[i].SetActive(i == quale);
        }

        void LateUpdate()
        {
            if (m_ped.Animatore != m_anim || !m_scritte) Ossa();      // il primo giro, o si è cambiato vestito
            if (m_mangia && !(m_ped.ColPanino && m_intero && !m_ped.IsDead && !m_ped.ATerra && !m_ped.IsInCraft && !m_ped.IsSwimming && !m_ped.ColTelefono && !m_ped.ArmaVia)) Finisce();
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
                Gira(m_busto[Collo], ChinaCollo * testa, destra);
                Gira(m_busto[Testa], ChinaTesta * testa, destra);
            }
            if (m_mangia) Posa(testa);

            Vector3 dove = transform.TransformPoint(m_dove), asse = transform.TransformDirection(m_asse).normalized;
            Presa.Stringi(m_braccia, 0, dove + asse * 0.05f, dove - asse * 0.05f, m_raggio, transform.TransformDirection(m_palmo), m_peso, m_chiude, transform);
            if (m_mangia)
            {
                Vector3 palmo = Vector3.ProjectOnPlane(transform.TransformDirection(m_palmo), asse);
                m_cosa.SetPositionAndRotation(dove, Quaternion.LookRotation(Vector3.Cross(palmo, asse), asse));      // le fette di traverso al palmo
            }
            for (int i = 0; i < ManiManubrio.Braccio; i++) m_scritto[i] = m_braccia[i].localRotation;
            for (int i = 0; i < 4; i++) m_scritto[ManiManubrio.Braccio + i] = m_busto[i].localRotation;
        }

        // quanto è vicino alla bocca: 0 davanti al petto, 1 il morso
        static float Alla(float t, out int giro)
        {
            t -= Apre + Aspetta;
            giro = Mathf.Clamp(Mathf.FloorToInt(t / Giro), 0, Bocconi - 1);
            if (t < 0f) return 0f;
            t -= giro * Giro;
            return t < Sale ? Mathf.SmoothStep(0f, 1f, t / Sale) : t < Sale + Morde ? 1f : 1f - Mathf.SmoothStep(0f, 1f, (t - Sale - Morde) / Scende);
        }

        float Avanti()
        {
            // di corsa si tiene davanti al petto: il morso aspetta che si rallenti
            float prima = m_t, dt = Time.deltaTime;
            float q = (m_t - Apre - Aspetta) / Giro;
            if (!(m_ped.IsRunOn && m_t > Apre && (q < 0f || q - Mathf.Floor(q) > (Sale + Morde + Scende) / Giro) && m_morsi < Bocconi)) m_t += dt;

            if (prima < Apre * 0.7f && m_t >= Apre * 0.7f) { Mostra(1); SalentoAudio.PlayMorso(transform.position, true); }      // scartato
            m_china = m_daChina * (1f - Mathf.SmoothStep(0f, 1f, m_t / Apre));      // si raddrizza
            float quanto = Alla(m_t, out int giro);
            float nelGiro = m_t - Apre - Aspetta - giro * Giro;
            if (m_morsi <= giro && nelGiro > Sale + Morde * 0.5f)
            {
                m_morsi++;
                Mostra(1 + m_morsi);
                SalentoAudio.PlayMorso(transform.position, false);
                Cura(m_vita / Bocconi);
            }
            // la bocca si apre arrivando, si chiude sul pane, poi mastica
            var faccia = Faccia.Of(m_ped);
            if (faccia != null)
                faccia.Bocca = nelGiro < Sale * 0.45f ? 0f : nelGiro < Sale + Morde * 0.45f ? 0.95f : nelGiro < Sale + Morde ? 0.15f
                    : nelGiro < Giro - 0.15f ? 0.16f + 0.16f * Mathf.Sin(nelGiro * 11f) : 0f;
            if (m_t > Apre + Aspetta + Bocconi * Giro + Via) Finisce();
            return quanto;
        }

        void Posa(float quanto)
        {
            Transform spalla = m_braccia[0];
            Vector3 petto = transform.InverseTransformPoint(spalla.position) + PettoDove;
            Vector3 bocca = transform.InverseTransformPoint(m_busto[Testa].position + m_busto[Testa].rotation * BoccaOsso), asse = BoccaAsse.normalized;
            int punta = Mathf.Min(Mathf.FloorToInt(Mathf.Max(0f, m_t - Apre - Aspetta) / Giro), Bocconi - 1);
            m_dove = Vector3.Lerp(petto, bocca - asse * (s_lungo[punta] - Dentro), quanto);
            m_asse = Vector3.Slerp(PettoAsse.normalized, asse, quanto);
            m_palmo = Vector3.Slerp(PettoPalmo.normalized, BoccaPalmo.normalized, quanto);
            m_peso = m_chiude = 1f;
            m_raggio = Raggio;
            if (m_t < Apre)
            {
                float u = Mathf.SmoothStep(0f, 1f, m_t / Apre);
                m_dove = Vector3.Lerp(m_daDove, m_dove, u);
                m_asse = Vector3.Slerp(m_daAsse, m_asse, u);
                m_palmo = Vector3.Slerp(m_daPalmo, m_palmo, u);
            }
            float fine = m_t - (Apre + Aspetta + Bocconi * Giro);
            if (m_morsi >= Bocconi) m_raggio = Mathf.Lerp(Raggio, RaggioCarta, Mathf.Clamp01((m_t - (Apre + Aspetta + (Bocconi - 1) * Giro + Sale + Morde)) / Scende));
            if (fine <= 0f) return;
            m_peso = 1f - Mathf.SmoothStep(0f, 1f, fine / Via);       // la carta finisce in tasca
            if (m_cosa.gameObject.activeSelf && fine > Via * 0.45f) m_cosa.gameObject.SetActive(false);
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
            m_ped.ColPanino = false;
            if (m_vita > 0f) Cura(m_vita);
            var faccia = Faccia.Of(m_ped);
            if (faccia != null) faccia.Bocca = 0f;
            if (m_cosa != null) Destroy(m_cosa.gameObject);
            m_cosa = null;
        }

        void OnDestroy() { if (m_cosa != null) Destroy(m_cosa.gameObject); }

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
