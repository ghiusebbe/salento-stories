using Salento.World;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Quello che un passante ha in mano o su cui si appoggia: scopa, chitarra, bastone, busta della spesa, zappa, pertica, pietre. Le pose le decide ArneseConti, le mani le chiude
    /// Presa, sopra l'animazione che c'è. Serve anche a chi sta seduto a mani vuote, per girare la testa (da seduti Movenze non lavora).
    /// </summary>
    [DefaultExecutionOrder(44)]      // dopo Movenze e Corpo, prima dell'ombrello: con la busta a destra, quello sta a sinistra
    public class Arnese : MonoBehaviour
    {
        const float Vicino = 32f;                    // più in là mani e schiena non si vedono: la cosa resta dov'era
        const float GiraTesta = 62f;
        static readonly string[] s_modelli = { null, "scopa", "chitarra", "bastone", "busta_1", null, "zappa", "pertica", "pietra_muro" };
        static readonly string[] s_nomi = { "DEF-spine.001", "DEF-spine.002", "DEF-spine.003", "DEF-neck", "DEF-head", "DEF-hips" };
        const int Collo = 3, Testa = 4, Anche = 5, Braccia = 5;      // m_ossa: le prime cinque le muove, poi le due braccia; le anche le legge e basta

        Ped m_ped;
        Animator m_anim;
        readonly ArneseConti m_conti = new ArneseConti();
        ArneseConti.Corpo m_corpo;
        readonly Transform[] m_schiena = new Transform[6], m_braccia = new Transform[ManiManubrio.Braccio * 2];
        readonly Quaternion[] m_letto = new Quaternion[Braccia + ManiManubrio.Braccio * 2];
        bool m_intero, m_mosso;
        Transform m_cosa, m_via;
        Bounds m_ingombro;
        AudioSource m_suono;
        float m_peso = 1f, m_lato, m_alto, m_caso;
        // posarla: da dove sta a dove deve restare
        Vector3 m_posaDove;
        Quaternion m_posaGiro;
        float m_posa = -1f;
        Pose m_posata;
        bool m_haPosato;

        public ArneseConti.Cosa Che => m_conti.Che;
        /// <summary>Ha in mano qualcosa.</summary>
        public bool InMano => m_cosa != null;
        public bool Lavora { set => m_conti.Lavora = value; }
        /// <summary>Vero nel fotogramma in cui la zappa entra nella terra o la pertica batte sul ramo.</summary>
        public bool Colpito => m_conti.Colpito;
        public float Voltato => m_conti.Voltato;
        /// <summary>Le pietre: dove le posa, nel sistema di chi le porta.</summary>
        public Vector3 PosaLi { get => m_conti.PosaLi; set => m_conti.PosaLi = value; }
        /// <summary>Ha appena posato una pietra: dove l'ha lasciata. Lo dice una volta sola.</summary>
        public bool HaPosato(out Pose dove) { dove = m_posata; bool si = m_haPosato; m_haPosato = false; return si; }
        /// <summary>La punta della cosa che ha in mano (della pertica: dove tocca i rami).</summary>
        public Vector3 Punta(float alta) => m_cosa != null ? m_cosa.TransformPoint(0f, alta, 0f) : transform.position;
        /// <summary>Il guinzaglio: dove sta il collare. Dà il punto della maniglia da cui parte la corda.</summary>
        public Vector3 Corda(Vector3 collare)
        {
            if (m_cosa == null) return transform.position + Vector3.up * 0.8f;
            m_conti.Tira = transform.InverseTransformDirection(collare - m_cosa.position) / CaneConti.Corda;
            return m_cosa.TransformPoint(Guinzaglio.Attacco);
        }
        public bool Seduto { set => m_conti.Seduto = value; }
        /// <summary>La musica che sta suonando: le mani vanno a tempo con lei.</summary>
        public AudioSource Suono { set => m_suono = value; }

        /// <summary>Gli mette in mano una cosa. modello: un'altra forma della stessa cosa (le buste sono due).</summary>
        public static Arnese Dai(Ped ped, ArneseConti.Cosa che, bool seduto = false, string modello = null)
        {
            var a = ped.GetComponent<Arnese>();
            if (a == null) a = ped.gameObject.AddComponent<Arnese>();
            a.m_ped = ped;
            a.m_conti.Che = che;
            a.m_conti.Seduto = seduto;
            a.m_corpo = seduto
                ? new ArneseConti.Corpo { spallaD = new Vector3(0.17f, 1.08f, -0.30f), spallaS = new Vector3(-0.17f, 1.08f, -0.30f), testa = new Vector3(0f, 1.2f, -0.15f), anche = new Vector3(0f, 0.54f, -0.33f), manoD = new Vector3(0.19f, 0.7f, -0.2f), braccio = 0.52f }
                : new ArneseConti.Corpo { spallaD = new Vector3(0.17f, 1.36f, 0f), spallaS = new Vector3(-0.17f, 1.36f, 0f), testa = new Vector3(0f, 1.5f, 0.05f), anche = new Vector3(0f, 0.92f, 0f), manoD = new Vector3(0.22f, 0.85f, 0.05f), braccio = 0.52f };
            a.Butta();
            modello ??= s_modelli[(int)che];
            var world = SalentoWorld.Instance;
            var fatto = modello != null && world != null ? OsmTownBuilder.Lib(world.Materials).CreaOggetto(modello, ped.transform) : null;
            if (fatto.HasValue) { a.m_cosa = fatto.Value.oggetto; a.m_ingombro = fatto.Value.bounds; }
            else if (che == ArneseConti.Cosa.Guinzaglio) { a.m_cosa = Guinzaglio.Maniglia(ped.transform); a.m_ingombro = default; }
            else a.m_conti.Che = ArneseConti.Cosa.Niente;
            if (che == ArneseConti.Cosa.Pietra && a.m_cosa != null) a.m_cosa.gameObject.SetActive(false);
            a.m_haPosato = false;
            a.m_peso = 1f;
            a.m_posa = -1f;
            a.enabled = true;
            return a;
        }

        void Awake() => m_caso = Random.value * 50f;
        void Butta() { if (m_cosa != null) Destroy(m_cosa.gameObject); m_cosa = null; }
        void OnDestroy() { if (m_via != null) Destroy(m_via.gameObject, 20f); }

        /// <summary>Gli scappa di mano: cade lì e dopo un po' sparisce.</summary>
        public void Molla()
        {
            if (m_cosa == null) return;
            var c = m_cosa;
            m_cosa = null;
            bool corda = m_conti.Che == ArneseConti.Cosa.Guinzaglio || !c.gameObject.activeSelf;      // il guinzaglio se lo trascina il cane; una pietra che non ha ancora preso non c'è
            m_conti.Che = ArneseConti.Cosa.Niente;
            if (corda || Ped.Instance == null || (Ped.Instance.transform.position - transform.position).sqrMagnitude > 60f * 60f) { Destroy(c.gameObject); return; }
            c.SetParent(null, true);
            c.gameObject.layer = CrolloMuretti.Livello;          // per le auto non pesa
            var scatola = c.gameObject.AddComponent<BoxCollider>();
            scatola.center = m_ingombro.center;
            scatola.size = m_ingombro.size * 0.94f;
            var rb = c.gameObject.AddComponent<Rigidbody>();
            rb.mass = 1.5f;
            rb.linearDamping = 0.2f;
            rb.angularDamping = 0.8f;
            rb.linearVelocity = (m_ped != null ? m_ped.Andando * 0.6f : Vector3.zero) + Random.insideUnitSphere * 0.4f;
            rb.angularVelocity = Random.insideUnitSphere * 1.5f;
            Destroy(c.gameObject, 30f);
        }

        /// <summary>La appoggia con calma da qualche parte e se ne va. La riprende chi distrugge quello che torna.</summary>
        public Transform Appoggia(Vector3 dove, Quaternion giro)
        {
            if (m_cosa == null || !m_cosa.gameObject.activeSelf) return null;
            m_via = m_cosa;
            m_cosa = null;
            m_via.SetParent(null, true);
            m_posaDove = dove;
            m_posaGiro = giro;
            m_posa = 0f;
            return m_via;
        }

        void Update()
        {
            // le ossa tornano com'erano prima che l'animazione le riscriva: se è ferma (fuori vista) la piega non si somma a sé stessa
            if (!m_mosso) return;
            m_mosso = false;
            if (!m_intero || m_ped.InBalia) return;
            for (int i = 0; i < m_letto.Length; i++) { var o = Osso(i); if (o != null) o.localRotation = m_letto[i]; }
        }

        Transform Osso(int i) => i < Braccia ? m_schiena[i] : m_braccia[i - Braccia];

        void LateUpdate()
        {
            float dt = Time.deltaTime;
            if (dt <= 0f || m_ped == null) return;
            if (m_posa >= 0f) Posa(dt);
            if (m_ped.IsDead || m_ped.InBalia || m_ped.ATerra || m_ped.IsSwimming || m_ped.IsInCraft) { Molla(); return; }
            if (m_cosa == null && !m_conti.Seduto)
            {
                // finito: la mano torna all'animazione e poi non serve più
                m_conti.Che = ArneseConti.Cosa.Niente;
                if (m_posa < 0f) enabled = false;
                return;
            }

            m_conti.Battito = m_suono != null && m_suono.isPlaying ? m_suono.time / SuonoChitarra.Ottavo : (Time.time + m_caso) / SuonoChitarra.Ottavo;
            m_conti.Avanza(dt, transform.InverseTransformDirection(m_ped.Andando));
            if (m_ped.Animatore != m_anim) Ossa();
            var cam = Camera.main;
            bool vicino = m_intero && cam != null && (cam.transform.position - transform.position).sqrMagnitude < Vicino * Vicino;
            if (vicino)
            {
                for (int i = 0; i < m_letto.Length; i++) m_letto[i] = Osso(i).localRotation;
                m_mosso = true;
                Quaternion terzo = Quaternion.AngleAxis(m_conti.Torce / 3f, transform.up) * Quaternion.AngleAxis(m_conti.Piega / 3f, transform.right) * Quaternion.AngleAxis(-m_conti.Pende / 3f, transform.forward);
                for (int i = 0; i < 3; i++) m_schiena[i].rotation = terzo * m_schiena[i].rotation;
                GiraLaTesta(dt);
                Transform sp = m_braccia[0], go = m_braccia[1], ma = m_braccia[2];
                m_corpo.spallaD = transform.InverseTransformPoint(sp.position);
                m_corpo.spallaS = transform.InverseTransformPoint(m_braccia[ManiManubrio.Braccio].position);
                m_corpo.testa = transform.InverseTransformPoint(m_schiena[Testa].position);
                m_corpo.anche = transform.InverseTransformPoint(m_schiena[Anche].position);
                m_corpo.manoD = transform.InverseTransformPoint(ma.position);
                m_corpo.braccio = Vector3.Distance(sp.position, go.position) + Vector3.Distance(go.position, ma.position);
            }
            if (m_cosa == null) return;
            m_conti.Posa(m_corpo, dt);
            var qui = new Pose(transform.TransformPoint(m_conti.Dove), Quaternion.LookRotation(transform.TransformDirection(m_conti.Davanti), transform.TransformDirection(m_conti.Su)));
            if (m_conti.Che == ArneseConti.Cosa.Pietra && m_cosa.gameObject.activeSelf != m_conti.Carica)
            {
                // la pietra c'è solo mentre la porta: quella posata resta al muretto (la tiene chi ha messo su la scena)
                if (!m_conti.Carica) { m_posata = new Pose(m_cosa.position, m_cosa.rotation); m_haPosato = true; }
                m_cosa.gameObject.SetActive(m_conti.Carica);
            }
            m_cosa.SetPositionAndRotation(qui.position, qui.rotation);
            if (!vicino) return;
            Mano(m_conti.Destra, 0);
            Mano(m_conti.Sinistra, ManiManubrio.Braccio);
        }

        void Mano(in ArneseConti.Mano m, int b)
        {
            if (m.peso <= 0f) return;
            Presa.Stringi(m_braccia, b, transform.TransformPoint(m.capo), transform.TransformPoint(m.punta), m.raggio, transform.TransformDirection(m.palmo), m.peso * m_peso, m.chiude, transform, transform.TransformDirection(m.gomito));
        }

        /// <summary>Chi sta in piedi lo fa Movenze; da seduti la testa la gira lui, verso quello che gli hanno detto di guardare (Ped.Guarda).</summary>
        void GiraLaTesta(float dt)
        {
            float lato = 0f, alto = m_conti.Capo;
            if (m_conti.Seduto && m_ped.Sguardo(out Vector3 verso))
            {
                verso = transform.InverseTransformDirection(verso + Vector3.up * 0.4f);      // da seduto gli occhi stanno più in basso
                float a = Mathf.Atan2(verso.x, verso.z) * Mathf.Rad2Deg;
                if (Mathf.Abs(a) < 115f)
                {
                    lato = Mathf.Clamp(a, -GiraTesta, GiraTesta);
                    alto = Mathf.Clamp(-Mathf.Atan2(verso.y, Mathf.Max(0.3f, new Vector2(verso.x, verso.z).magnitude)) * Mathf.Rad2Deg, -25f, 30f) - m_conti.Piega * 0.6f;
                }
            }
            float k = 1f - Mathf.Exp(-dt * 5f);
            m_lato += (lato - m_lato) * k;
            m_alto += (alto - m_alto) * k;
            if (Mathf.Abs(m_lato) < 0.1f && Mathf.Abs(m_alto) < 0.1f) return;
            Quaternion mezzo = Quaternion.AngleAxis(m_lato * 0.5f, transform.up);
            mezzo = mezzo * Quaternion.AngleAxis(m_alto * 0.5f, transform.right);
            m_schiena[Collo].rotation = mezzo * m_schiena[Collo].rotation;
            m_schiena[Testa].rotation = mezzo * m_schiena[Testa].rotation;
        }

        void Posa(float dt)
        {
            if (m_via == null) { m_posa = -1f; return; }
            float prima = Mathf.SmoothStep(0f, 1f, m_posa);
            m_posa = Mathf.Min(1f, m_posa + dt / 0.7f);
            float ora = Mathf.SmoothStep(0f, 1f, m_posa), passo = prima >= 1f ? 1f : (ora - prima) / (1f - prima);
            m_via.SetPositionAndRotation(Vector3.Lerp(m_via.position, m_posaDove, passo), Quaternion.Slerp(m_via.rotation, m_posaGiro, passo));
            if (m_posa >= 1f) { m_posa = -1f; m_via = null; }
        }

        void Ossa()
        {
            m_anim = m_ped.Animatore;
            m_mosso = false;
            System.Array.Clear(m_schiena, 0, m_schiena.Length);
            m_intero = m_anim != null && ManiManubrio.TrovaBraccia(m_anim, m_braccia, 0);
            if (!m_intero) return;
            foreach (var t in m_anim.GetComponentsInChildren<Transform>())
                for (int i = 0; i < s_nomi.Length; i++) if (t.name == s_nomi[i]) m_schiena[i] = t;
            foreach (var t in m_schiena) m_intero &= t != null;
        }
    }
}
