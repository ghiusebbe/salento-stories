using Salento.World;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Le piccole cose che chi gioca fa da solo: il fiatone dopo una lunga corsa, le braccia aperte quando sta su qualcosa di stretto, la mano sugli occhi
    /// se guarda verso il sole basso, la schiena contro il muro dopo un po' che sta fermo. Al primo comando smette. Qui si decide quando e si muovono le
    /// mani; bacino, busto e piede li piega <see cref="Movenze"/>; pose e tempi sono in Abitudini.Conti.cs (Tools/prova_abitudini.py).
    /// </summary>
    [DefaultExecutionOrder(-10)]      // dopo Movenze e Corpo, prima di chi le mani le mette su una cosa (SpingePorta, Spuntino)
    public class Abitudini : MonoBehaviour
    {
        const float DopoCorsa = 0.3f, DopoSole = 1.5f, DopoMuro = 8f;      // secondi da fermo prima di cominciare
        const float Vede = 0.75f, Accosta = 0.38f, Largo = 0.2f;          // metri dal centro del corpo: muro più lontano, dove si mette, quanto muro serve di lato
        const float Stretto = 0.72f, Salto = 0.4f, Fuori = 0.55f;         // metri: quanto è largo al massimo quello su cui sta, quanto vuoto ha ai lati, fin dove lo cerca
        const float SoleBasso = 4f, SoleAlto = 30f, InFaccia = 30f;       // gradi

        readonly AbitudiniConti m_conti = new AbitudiniConti();
        readonly Transform[] m_braccia = new Transform[ManiManubrio.Braccio * 2], m_corpo = new Transform[5];      // testa, ginocchia, anche
        readonly Quaternion[] m_letto = new Quaternion[ManiManubrio.Braccio * 2], m_scritto = new Quaternion[ManiManubrio.Braccio * 2];
        static readonly string[] s_nomi = { "DEF-head", "DEF-shin.R", "DEF-shin.L", "DEF-thigh.R", "DEF-thigh.L" };
        static readonly int S_Braccia = Animator.StringToHash("Braccia");
        Ped m_ped;
        Animator m_anim;
        bool m_intero, m_mosso, m_stretto, m_alMuro, m_conserte;
        float m_fermoDa, m_prossimoStretto, m_prossimoMuro, m_prossimoSole, m_soleFino;
        Vector3 m_norma, m_punto;

        void Awake() => m_ped = GetComponent<Ped>();

        void Update()
        {
            float dt = Time.deltaTime;
            if (dt <= 0f) return;
            bool via = m_ped.Movement.sqrMagnitude > 0.01f || m_ped.Heading.sqrMagnitude > 0.01f || m_ped.JumpRequested;
            bool puo = m_ped == Ped.Instance && m_ped.InPiedi && !m_ped.InBalia && !m_ped.ATerra && !m_ped.Armato && !m_ped.Basso && !m_ped.IsCrouching
                && !m_ped.IsTalking && !m_ped.StaInGuardia && !m_ped.ColCibo && !m_ped.ColTelefono && !m_ped.AlTelefono
                && !PlayerController.Seduto && !PlayerController.CutsceneActive && !PlayerController.TelefonoAperto;
            float va = m_ped.Andando.magnitude;
            bool fermo = puo && !via && va < 0.15f && m_ped.Appoggiato;
            m_fermoDa = fermo ? m_fermoDa + dt : 0f;

            var fa = AbitudiniConti.Cosa.Niente;
            if (puo && SulloStretto()) fa = AbitudiniConti.Cosa.Equilibrio;
            else if (m_fermoDa > DopoCorsa && m_conti.Sfinito && !m_alMuro) fa = AbitudiniConti.Cosa.Fiatone;
            else if (m_fermoDa > DopoMuro && AlMuro(dt)) fa = AbitudiniConti.Cosa.Muro;
            else if (m_fermoDa > DopoSole && !m_alMuro && ColSoleInFaccia()) fa = AbitudiniConti.Cosa.Sole;
            if (m_alMuro && (!fermo || fa == AbitudiniConti.Cosa.Equilibrio)) LasciaIlMuro();

            m_conti.LiberaD = m_ped.DestraLibera ? 1f : 0f;
            m_conti.LiberaS = m_ped.SinistraLibera ? 1f : 0f;
            if (!m_ped.InPiedi || m_ped.InBalia) { m_conti.Azzera(); m_conti.Avanza(dt, 0f, AbitudiniConti.Cosa.Niente, true); }
            else m_conti.Avanza(dt, m_ped.Appoggiato ? va : 0f, fa, via || !puo);
            m_ped.PosaSua = fa != AbitudiniConti.Cosa.Niente || m_alMuro;
            if (m_ped.Movenze != null) m_ped.Movenze.Posato = m_conti.Atteggiamento();
        }

        // ------------------------------------------------ quando
        /// <summary>Su un muretto, un cordolo alto, una trave: il vuoto a destra e a sinistra, comunque sia girato.</summary>
        bool SulloStretto()
        {
            if (Time.time < m_prossimoStretto) return m_stretto;
            m_prossimoStretto = Time.time + 0.12f;
            if (!m_ped.Appoggiato) return m_stretto = m_stretto && m_ped.Cadendo > -2.5f;
            Vector3 io = transform.position;
            bool prima = m_stretto;
            m_stretto = false;
            if (!Physics.Raycast(io + Vector3.up * 0.25f, Vector3.down, 0.45f, ~0, QueryTriggerInteraction.Ignore)) return false;
            float largo = prima ? Stretto + 0.1f : Stretto;      // una volta aperte, le braccia non vanno su e giù a ogni pietra
            for (int i = 0; i < 4 && !m_stretto; i++)
            {
                float a = i * Mathf.PI / 4f;
                Vector3 d = new Vector3(Mathf.Cos(a), 0f, Mathf.Sin(a));
                m_stretto = Vuoto(io + d * Fuori) && Vuoto(io - d * Fuori) && Ciglio(io, d) + Ciglio(io, -d) < largo;
            }
            return m_stretto;
        }

        /// <summary>A quanti metri comincia il vuoto da quella parte (chi sta su un muretto non è mai proprio nel mezzo).</summary>
        static float Ciglio(Vector3 io, Vector3 d)
        {
            float s = 0.15f;
            while (s < Fuori && !Vuoto(io + d * s)) s += 0.1f;
            return s;
        }

        static bool Vuoto(Vector3 p) => !Physics.Raycast(p + Vector3.up * 0.3f, Vector3.down, 0.3f + Salto, ~0, QueryTriggerInteraction.Ignore);

        /// <summary>Il sole è basso, non c'è niente davanti, e lui guarda da quella parte: per qualche secondo si fa ombra con la mano, poi per un po' no.</summary>
        bool ColSoleInFaccia()
        {
            float ora = Time.time;
            if (ora < m_soleFino) return true;
            if (ora < m_prossimoSole) return false;
            m_prossimoSole = ora + 0.5f;
            var cielo = SalentoAtmosphere.Instance;
            var cam = Camera.main;
            if (cielo == null || cam == null || !m_ped.DestraLibera || !cielo.SoleVivo(out Vector3 sole, out float alto) || alto < SoleBasso || alto > SoleAlto) return false;
            Vector3 piano = new Vector3(sole.x, 0f, sole.z), guarda = cam.transform.forward;
            guarda.y = 0f;
            if (Vector3.Angle(transform.forward, piano) > InFaccia || Vector3.Angle(guarda, piano) > InFaccia) return false;
            if (Physics.Raycast(transform.position + Vector3.up * 1.6f + transform.forward * 0.35f, sole, 300f, ~0, QueryTriggerInteraction.Ignore)) return false;
            m_soleFino = ora + Random.Range(3f, 5f);
            m_prossimoSole = m_soleFino + Random.Range(25f, 50f);
            return true;
        }

        /// <summary>Fermo da un pezzo con un muro vicino: gli volta le spalle, ci si accosta e ci si appoggia. Vero quando ci è arrivato.</summary>
        bool AlMuro(float dt)
        {
            if (!m_alMuro)
            {
                if (Time.time < m_prossimoMuro) return false;
                m_prossimoMuro = Time.time + 2f;
                if ((WantedSystem.Instance != null && WantedSystem.Instance.Stars > 0) || !CercaMuro()) return false;
                m_alMuro = true;
                m_conserte = false;
            }
            // il muro dietro c'è ancora? (un muretto crolla, una porta si apre)
            if (Time.time >= m_prossimoMuro)
            {
                m_prossimoMuro = Time.time + 0.5f;
                if (!Parete(transform.position, -m_norma, 1f, Vede + 0.15f, out _)) { LasciaIlMuro(); return false; }
            }
            float storto = Vector3.Angle(transform.forward, m_norma), lontano = Vector3.Dot(transform.position - m_punto, m_norma);
            if (storto > 1f) m_ped.VoltaVerso(m_norma);
            if (storto < 70f && lontano > Accosta + 0.01f) m_ped.Scosta(-m_norma * Mathf.Min(lontano - Accosta, dt * 0.6f));
            if (!m_conserte)
            {
                if (storto > 6f || lontano > Accosta + 0.05f) return false;
                m_conserte = true;
                if (m_ped.DestraLibera && m_ped.SinistraLibera) m_ped.Gesto("Braccia", 0f, 0.4f);
            }
            m_conti.Muro = Mathf.Clamp(lontano, 0.28f, 0.46f);
            return true;
        }

        void LasciaIlMuro()
        {
            m_alMuro = false;
            m_prossimoMuro = Time.time + 2f;
            if (!m_conserte) return;
            m_conserte = false;
            var a = m_ped.Animatore;
            if (a == null || !a.isActiveAndEnabled) return;
            bool cambia = a.IsInTransition(0);
            if ((cambia ? a.GetNextAnimatorStateInfo(0) : a.GetCurrentAnimatorStateInfo(0)).shortNameHash == S_Braccia) m_ped.Gesto("A piedi", 0f, 0.2f);
        }

        /// <summary>Il muro dritto più vicino, largo almeno quanto le spalle e alto almeno quanto lui, col suolo in piano lì davanti.</summary>
        bool CercaMuro()
        {
            Vector3 io = transform.position;
            float vince = Vede;
            bool trovato = false;
            for (int i = 0; i < 8; i++)
            {
                float a = i * Mathf.PI / 4f;
                if (!Parete(io, new Vector3(Mathf.Sin(a), 0f, Mathf.Cos(a)), 1f, Vede * 1.1f, out var h)) continue;
                Vector3 norma = new Vector3(h.normal.x, 0f, h.normal.z).normalized;
                float d = Vector3.Dot(io - h.point, norma);
                if (d >= vince || d < 0.2f) continue;
                Vector3 lato = Vector3.Cross(Vector3.up, norma) * Largo;
                if (!Liscia(io + lato, norma, d) || !Liscia(io - lato, norma, d) || !Liscia(io, norma, d)) continue;
                Vector3 la = io - norma * Mathf.Max(0f, d - Accosta);
                if (!Physics.Raycast(la + Vector3.up * 0.4f, Vector3.down, out var terra, 0.6f, ~0, QueryTriggerInteraction.Ignore) || Mathf.Abs(terra.point.y - io.y) > 0.06f) continue;
                vince = d;
                m_norma = norma;
                m_punto = h.point;
                trovato = true;
            }
            return trovato;
        }

        static bool Liscia(Vector3 da, Vector3 norma, float d)
        {
            for (int i = 0; i < 3; i++)      // dove poggiano il piede, la schiena e le spalle
                if (!Parete(da, -norma, i == 0 ? 0.4f : i == 1 ? 0.95f : 1.45f, d + 0.1f, out var h) || Mathf.Abs(Vector3.Dot(da - h.point, norma) - d) > 0.035f) return false;
            return true;
        }

        static bool Parete(Vector3 io, Vector3 verso, float alta, float lunga, out RaycastHit h)
            => Physics.Raycast(io + Vector3.up * alta, verso, out h, lunga, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore)
                && Mathf.Abs(h.normal.y) < 0.12f && h.rigidbody == null && !(h.collider is CharacterController);

        // ------------------------------------------------ le mani
        void LateUpdate()
        {
            if (Time.deltaTime <= 0f) return;
            if (m_ped.Animatore != m_anim) Ossa();
            if (!m_intero || m_ped.InBalia) { m_mosso = false; return; }
            if (m_mosso)
                for (int i = 0; i < m_braccia.Length; i++)
                    if (m_braccia[i].localRotation.Equals(m_scritto[i])) m_braccia[i].localRotation = m_letto[i];
            m_mosso = false;
            if (!m_ped.InPiedi || m_conti.Peso(AbitudiniConti.Cosa.Equilibrio) + m_conti.Peso(AbitudiniConti.Cosa.Fiatone) + m_conti.Peso(AbitudiniConti.Cosa.Sole) <= 0f) return;

            const int S = ManiManubrio.Braccio;
            var c = new AbitudiniConti.Corpo
            {
                spallaD = Da(m_braccia[0]), spallaS = Da(m_braccia[S]), testa = Da(m_corpo[0]),
                ginocchioD = Da(m_corpo[1]), ginocchioS = Da(m_corpo[2]), ancaD = Da(m_corpo[3]), ancaS = Da(m_corpo[4]),
                braccio = Vector3.Distance(m_braccia[0].position, m_braccia[1].position) + Vector3.Distance(m_braccia[1].position, m_braccia[2].position)
            };
            m_conti.Mani(c, out var destra, out var sinistra);
            for (int i = 0; i < m_braccia.Length; i++) m_letto[i] = m_braccia[i].localRotation;
            Metti(destra, 0);
            Metti(sinistra, S);
            for (int i = 0; i < m_braccia.Length; i++) m_scritto[i] = m_braccia[i].localRotation;
            m_mosso = true;
        }

        Vector3 Da(Transform t) => transform.InverseTransformPoint(t.position);

        void Metti(in AbitudiniConti.Mano m, int b)
        {
            if (m.peso <= 0f) return;
            Presa.Appoggia(m_braccia, b, transform.TransformPoint(m.punto), transform.TransformDirection(m.palmo), transform.TransformDirection(m.dita), m.peso, transform, transform.TransformDirection(m.gomito));
        }

        void Ossa()
        {
            m_anim = m_ped.Animatore;
            m_mosso = false;
            System.Array.Clear(m_corpo, 0, m_corpo.Length);
            m_intero = m_anim != null && ManiManubrio.TrovaBraccia(m_anim, m_braccia, 0);
            if (!m_intero) return;
            foreach (var t in m_anim.GetComponentsInChildren<Transform>())
                for (int i = 0; i < s_nomi.Length; i++) if (t.name == s_nomi[i]) m_corpo[i] = t;
            foreach (var t in m_corpo) m_intero &= t != null;
        }
    }
}
