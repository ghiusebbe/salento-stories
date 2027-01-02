using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Il peso del corpo di chi gioca, sopra l'animazione che c'è: si butta in avanti quando parte, indietro quando frena, di lato in curva; piega le
    /// ginocchia quando atterra; mette ogni piede alla quota del gradino o del marciapiede che ha sotto; volta la testa dove guarda la visuale o
    /// verso chi gli passa vicino; accusa colpi e spallate dalla parte giusta e zoppica se è ferito. I conti sono in Movenze.Conti.cs e si provano senza Unity (Tools/prova_movenze.py). La velocità che cresce e
    /// cala la tiene Ped (<see cref="Ped.Andando"/>). Lo aggiunge PlayerController; ai passanti e agli altri, finché sono vicini, World/Vicini.cs.
    /// </summary>
    [DefaultExecutionOrder(-30)]      // prima di chi mette le mani da qualche parte (Corpo, SpingePorta, Spuntino, Telefonino)
    public class Movenze : MonoBehaviour
    {
        const float GiraMax = 65f, Dietro = 105f;              // gradi: fin dove arriva il collo, e da dove non ci prova nemmeno
        const float Vicino = 4.5f;                             // metri: chi passa entro qui si prende un'occhiata
        const float Gradino = 0.45f;                     // più alto di così non è un gradino

        readonly MovenzeConti m_conti = new MovenzeConti();
        readonly Transform[] m_ossa = new Transform[MovenzeConti.Quante];
        readonly Vector3[] m_p = new Vector3[MovenzeConti.Quante];
        readonly Quaternion[] m_r = new Quaternion[MovenzeConti.Quante], m_letto = new Quaternion[MovenzeConti.Quante], m_scritto = new Quaternion[MovenzeConti.Quante];
        Vector3 m_anche;
        static readonly RaycastHit[] s_colpi = new RaycastHit[8];
        Ped m_ped;
        Animator m_anim;
        bool m_intero, m_toccato;
        float m_peso, m_pende = 1f, m_sguardo, m_cadeva, m_aria;
        Vector3 m_velPrima, m_dove;

        Ped m_chi, m_ultimo;                                   // chi sta guardando, e chi ha già guardato
        float m_chiFino, m_prossimo, m_ultimoFino;

        void Awake() { m_ped = GetComponent<Ped>(); m_ped.Movenze = this; m_conti.Quota = p => Sotto(p, m_dove.y, out _); }

        /// <summary>Spento, torna piano all'animazione e poi si ferma: serve per chi si allontana.</summary>
        public bool Acceso { get => m_acceso; set { m_acceso = value; if (value) enabled = true; } }
        bool m_acceso = true;
        /// <summary>Sta muovendo il corpo in questo momento.</summary>
        public bool Attiva => enabled && m_intero && m_peso > 0.5f;

        /// <summary>La posa delle piccole abitudini di chi gioca (Abitudini), sopra a tutto il resto.</summary>
        public MovenzeConti.Atteggiamento Posato { set => m_conti.Posato = value; }

        /// <summary>Un colpo o una spallata (MovenzeConti.Botta).</summary>
        public void Botta(Vector3 verso, float forza, float gira) => m_conti.Botta(verso, forza, gira);

        void LateUpdate()
        {
            float dt = Time.deltaTime;
            if (dt <= 0f) return;                              // in pausa la posa resta quella di prima
            if (m_ped.Animatore != m_anim) Prendi();           // il primo giro, o si è cambiato vestito
            if (m_ped.InBalia) { m_toccato = false; return; }   // le ossa le muove la caduta (Fantoccio)
            if (!m_intero) return;
            // se l'animazione non ha riscritto le ossa si riparte da com'erano, se no la piega si sommerebbe a sé stessa
            bool ferme = m_toccato && m_ossa[0].localRotation.Equals(m_scritto[0]) && m_ossa[1].localRotation.Equals(m_scritto[1]);
            if (ferme)
            {
                m_ossa[0].localPosition = m_anche;
                for (int i = 0; i < m_ossa.Length; i++) m_ossa[i].localRotation = m_letto[i];
            }
            m_toccato = false;

            Vector3 io = transform.position, vel = m_ped.Andando;
            if ((io - m_dove).sqrMagnitude > 9f) { m_conti.Azzera(); m_velPrima = vel; }       // spostato da una scena o da un taxi
            m_dove = io;

            bool gioca = m_ped == Ped.Instance, inPiedi = m_ped.InPiedi && m_acceso && !(gioca && PlayerController.Seduto), aTerra;
            // scendendo una scala il controller si stacca per qualche fotogramma a ogni gradino: non è un salto
            m_aria = m_ped.Appoggiato ? 0f : m_aria + dt;
            aTerra = m_aria <= 0f || (m_aria < 0.14f && m_ped.Cadendo < 0.5f);
            m_peso = inPiedi ? Mathf.MoveTowards(m_peso, 1f, dt * 5f) : Mathf.MoveTowards(m_peso, 0f, dt * 9f);
            if (m_peso <= 0f) { m_conti.Azzera(); m_velPrima = vel; m_cadeva = 0f; if (!m_acceso) enabled = false; return; }

            bool mira = m_ped.Heading.sqrMagnitude > 0.01f;
            m_pende = Mathf.MoveTowards(m_pende, mira || m_ped.Armato ? 0.35f : 1f, dt * 4f);  // chi punta un'arma tiene il busto fermo
            Vector3 spinta = (vel - m_velPrima) / dt;
            m_velPrima = vel;
            m_conti.Zoppica = m_ped.Ferito;
            m_conti.Frenata = vel.sqrMagnitude > 0.01f ? Mathf.Max(0f, -Vector3.Dot(spinta, vel.normalized)) : 0f;

            Scale(dt, io, vel);
            float suoloD = Suolo(MovenzeConti.GambaD, io, out Vector3 normaD, out float puntaD), suoloS = Suolo(MovenzeConti.GambaS, io, out Vector3 normaS, out float puntaS);
            Guarda(gioca, mira, dt, out float lato, out float alto);
            m_conti.Avanza(dt, io.y, spinta, m_cadeva, aTerra, suoloD, suoloS, puntaD, puntaS, lato, alto);
            m_cadeva = m_ped.Cadendo;

            m_anche = m_ossa[0].localPosition;
            for (int i = 0; i < m_ossa.Length; i++)
            {
                m_letto[i] = m_ossa[i].localRotation;
                m_ossa[i].GetPositionAndRotation(out m_p[i], out m_r[i]);
            }
            m_conti.Posa(m_p, m_r, io, transform.forward, normaD, normaS, Mathf.SmoothStep(0f, 1f, m_peso), m_pende);
            m_ossa[0].position = m_p[0];
            for (int i = 0; i < m_ossa.Length; i++)            // dalla radice alle punte: ogni figlio trova il padre già a posto
            {
                m_ossa[i].rotation = m_r[i];
                m_scritto[i] = m_ossa[i].localRotation;
            }
            m_toccato = true;
        }

        void Prendi()
        {
            m_anim = m_ped.Animatore;
            m_toccato = m_intero = false;
            m_peso = 0f;
            System.Array.Clear(m_ossa, 0, m_ossa.Length);
            if (m_anim == null) return;
            foreach (var t in m_anim.GetComponentsInChildren<Transform>())
                for (int i = 0; i < m_ossa.Length; i++) if (t.name == MovenzeConti.Ossa[i]) m_ossa[i] = t;
            m_intero = true;
            foreach (var t in m_ossa) m_intero &= t != null;   // un altro scheletro: resta l'animazione e basta
        }

        /// <summary>La quota del suolo sotto un piede. Sul bordo di un gradino conta la parte più alta su cui poggia; nel vuoto, quella del corpo.</summary>
        float Suolo(int gamba, Vector3 io, out Vector3 norma, out float punta)
        {
            Vector3 caviglia = m_conti.Accorcia(gamba == MovenzeConti.GambaD ? 0 : 1, m_ossa[gamba + 2].position, io, transform.forward);
            float q = Sotto(caviglia, io.y, out norma);
            punta = q;
            if (norma.y < 0.985f) return q;                    // su una salita la punta segue l'inclinazione, non un altro gradino
            Vector3 verso = m_ossa[gamba + 3].position - m_ossa[gamba + 2].position, dita = caviglia + verso;
            verso.y = 0f;
            q = Mathf.Max(q, Sotto(dita, io.y, out _));
            punta = Sotto(dita + verso.normalized * MovenzeConti.Scarpa + m_ped.Andando * 0.05f, io.y, out _);
            return q;
        }

        /// <summary>Di quanto accorcia il passo su una scala (1 = niente): Ped ci rallenta chi cammina.</summary>
        public float Passo => Attiva ? m_conti.Passo : 1f;
        float m_giro, m_cadenza, m_prossimaScala, m_dietro, m_davanti;

        void Scale(float dt, Vector3 io, Vector3 vel)
        {
            // la cadenza vera dell'animazione: quanti giri (due passi) al secondo
            float giro = m_anim.GetCurrentAnimatorStateInfo(0).normalizedTime, fatto = giro - m_giro;
            m_giro = giro;
            if (fatto > 0f && fatto < 0.3f) m_cadenza += (fatto / dt - m_cadenza) * Mathf.Min(1f, dt * 6f);
            float va = vel.magnitude;
            if (va < 0.2f) { m_dietro = m_davanti; m_prossimaScala = 0f; }
            else if (Time.time >= m_prossimaScala)
            {
                m_prossimaScala = Time.time + 0.08f;
                Vector3 d = vel / va;
                m_dietro = Sotto(io - d * MovenzeConti.ScalaDietro, io.y, out Vector3 n1);
                m_davanti = Sotto(io + d * MovenzeConti.ScalaDavanti, io.y, out Vector3 n2);
                if (n1.y < 0.985f || n2.y < 0.985f) m_dietro = m_davanti;      // una salita liscia non ha gradini da contare
            }
            float piena = va / m_conti.Passo;
            m_conti.Scale(dt, m_dietro, m_davanti, piena, m_cadenza > 0.2f ? piena / (2f * m_cadenza) : 0f);
        }

        float Sotto(Vector3 p, float quota, out Vector3 norma)
        {
            norma = Vector3.up;
            p.y = quota + Gradino;
            int n = Physics.RaycastNonAlloc(p, Vector3.down, s_colpi, Gradino * 2f, ~0, QueryTriggerInteraction.Ignore);
            float alto = float.MinValue;
            for (int i = 0; i < n; i++)
            {
                var c = s_colpi[i];
                if (c.point.y <= alto || c.normal.y < 0.6f || c.collider is CharacterController || c.rigidbody != null) continue;   // non si sale su persone e auto
                alto = c.point.y;
                norma = c.normal;
            }
            return alto > float.MinValue ? alto : quota;
        }

        /// <summary>Di quanti gradi voltare la testa: verso chi gli passa vicino, se no dove guarda la visuale.</summary>
        void Guarda(bool gioca, bool mira, float dt, out float lato, out float alto)
        {
            lato = alto = 0f;
            bool libera = !mira && !PlayerController.CutsceneActive && !PlayerController.TelefonoAperto && !m_ped.ColCibo && !m_ped.Basso;
            m_sguardo = Mathf.MoveTowards(m_sguardo, libera ? 1f : 0f, dt * 3f);
            if (m_sguardo <= 0f) { m_chi = null; return; }
            if (!gioca)
            {
                // gli altri guardano solo quello che qualcuno gli ha detto di guardare (Ped.Guarda)
                if (m_ped.Sguardo(out Vector3 verso)) Gradi(verso, out lato, out alto);
                if (Mathf.Abs(lato) > Dietro) lato = alto = 0f;
                lato = Mathf.Clamp(lato, -GiraMax, GiraMax) * m_sguardo;
                alto = Mathf.Clamp(alto, -25f, 45f) * m_sguardo;
                return;
            }
            Curiosa();
            if (m_chi != null)
            {
                Vector3 d = m_chi.transform.position + Vector3.up * 0.05f - transform.position;      // altezza degli occhi con altezza degli occhi
                Gradi(d, out lato, out alto);
                if (Mathf.Abs(lato) > Dietro) { m_chi = null; lato = alto = 0f; }
            }
            if (m_chi == null)
            {
                var cam = Camera.main;
                if (cam != null) Gradi(cam.transform.forward, out lato, out alto);
                alto = (alto + 8f) * 0.6f;                     // la visuale sta un po' in alto e guarda in giù: lui guarda dritto
                if (Mathf.Abs(lato) > Dietro) lato = alto = 0f;
            }
            lato = Mathf.Clamp(lato, -GiraMax, GiraMax) * m_sguardo;
            alto = Mathf.Clamp(alto, -22f, 28f) * m_sguardo;
        }

        void Gradi(Vector3 d, out float lato, out float alto)
        {
            Vector3 v = transform.InverseTransformDirection(d);
            lato = Mathf.Atan2(v.x, v.z) * Mathf.Rad2Deg;
            alto = Mathf.Atan2(v.y, new Vector2(v.x, v.z).magnitude) * Mathf.Rad2Deg;
        }

        /// <summary>Ogni tanto un'occhiata a chi passa vicino, un secondo o due; la stessa persona non la fissa due volte di fila. Di corsa no.</summary>
        void Curiosa()
        {
            float ora = Time.time;
            if (m_chi != null)
            {
                if (ora < m_chiFino && !m_chi.IsDead && (m_chi.transform.position - transform.position).sqrMagnitude < Vicino * Vicino * 2f) return;
                m_chi = null;
                m_prossimo = ora + Random.Range(2.5f, 6f);
            }
            if (ora < m_prossimo) return;
            m_prossimo = ora + 0.3f;
            if (m_ped.Andando.sqrMagnitude > 4f * 4f) return;
            float vince = Vicino * Vicino;
            Ped chi = null;
            foreach (var p in Ped.All)
            {
                if (p == null || p == m_ped || p.IsDead || p.IsInCraft || (p == m_ultimo && ora < m_ultimoFino)) continue;
                Vector3 d = p.transform.position - transform.position;
                if (d.sqrMagnitude > vince || Mathf.Abs(d.y) > 1.5f || d.sqrMagnitude < 0.3f) continue;
                if (Vector3.Dot(d.normalized, transform.forward) < 0.2f) continue;
                vince = d.sqrMagnitude;
                chi = p;
            }
            if (chi == null) return;
            m_chi = m_ultimo = chi;
            m_chiFino = ora + Random.Range(1.1f, 2.3f);
            m_ultimoFino = ora + 14f;
        }
    }
}
