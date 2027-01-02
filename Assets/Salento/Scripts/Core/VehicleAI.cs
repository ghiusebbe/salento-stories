using System.Collections.Generic;
using Salento.World;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// IA modulare e riusabile per qualsiasi veicolo (traffico civile, fuga in panico, inseguimenti,
    /// pattuglie Carabinieri, gare e scorte):
    /// - La strada davanti (curve, incroci, precedenze, frecce) la tiene World/Itinerario.cs; qui ci sono occhi, sterzo e pedali;
    /// - Sensing multi-raggio (fronte + baffi laterali): car-following morbido, precedenza ai pedoni anche sulle strisce,
    ///   aggiramento di auto parcheggiate o ostacoli fermi, sorpasso dei lenti in superstrada, clacson a chi si pianta;
    /// - Rosso ai semafori (Semafori), stop e triangoli (Segnaletica);
    /// - Sblocco automatico in retromarcia quando incastrata;
    /// - Personalità di guida randomizzabile (prudente, normale, frettoloso).
    /// </summary>
    public class VehicleAI : MonoBehaviour
    {
        public enum Mode { Traffic, PanicFlee, Pursuit, Waypoint }

        public struct DriverProfile
        {
            public float speedFactor;   // 0.82 .. 1.18
            public float caution;       // 0.75 .. 1.35 (distanza di sicurezza e frenata in curva)
            public float aggression;    // 0 .. 1 (propensione al sorpasso e fuga)

            public static DriverProfile Random(System.Random rng)
            {
                float r1 = (float)rng.NextDouble();
                float r2 = (float)rng.NextDouble();
                float r3 = (float)rng.NextDouble();
                return new DriverProfile
                {
                    speedFactor = Mathf.Lerp(0.84f, 1.16f, r1),
                    caution = Mathf.Lerp(0.78f, 1.32f, r2),
                    aggression = r3
                };
            }

            public static DriverProfile Default => new DriverProfile { speedFactor = 1f, caution = 1f, aggression = 0.5f };
        }

        public Car Vehicle { get; private set; }
        public Ped Driver => m_driver;
        public Mode CurrentMode => m_mode;

        static int s_nextId = 1;
        int m_aiId;
        Mode m_mode = Mode.Traffic;
        DriverProfile m_profile = DriverProfile.Default;
        RoadNetwork m_net;
        Itinerario m_via;        // la strada che ha davanti
        float m_edgeWidth = 7f;

        Ped m_driver;
        Rigidbody m_rb;
        Transform m_pursuitTarget;
        Ped m_targetPed;
        List<Vector3> m_waypoints;
        int m_waypointIndex;
        bool m_loopWaypoints;

        System.Random m_rng;
        float m_lastHealth;
        float m_panicUntil;
        float m_blockedSince = -1f;
        float m_stuckSince = -1f;
        float m_reverseUntil = -1f;
        float m_reverseSteer;
        int m_unstickAttempts;
        float m_laneShift;       // offset laterale per aggirare auto ferme/ostacoli
        float m_laneShiftTarget;
        float m_steerSmoothed;
        int m_deciso = -1;       // il fotogramma in cui ha guardato la strada l'ultima volta
        float m_daAllora, m_passo;   // secondi di fisica passati da allora, e fra le ultime due decisioni
        bool m_rosso;            // in attesa a un semaforo o a un incrocio: niente sorpassi né manovre
        float m_guardaAlle;
        bool m_estraneo;         // sta attraversando qualcuno che non è del traffico
        float m_spazio = float.PositiveInfinity, m_davanti;   // l'auto davanti, vista al passo prima
        bool m_inCoda;           // dietro a qualcuno che sta aspettando il suo turno
        bool m_sorpassa;         // sulla corsia di sinistra per superare uno lento
        float m_codaDa = -1f, m_fermaDa = -1f, m_strisceAlle, m_suonaAlle;
        bool m_strisce; Vector3 m_strisciaDi; float m_strisciaDa = -1f;
        /// <summary>Più di così non corre, in m/s: chi porta l'auto a qualcuno non arriva come una volante.</summary>
        [System.NonSerialized] public float alMassimo = float.MaxValue;
        float m_shiftHoldUntil;  // tiene lo scarto laterale finché ha superato l'ostacolo

        // di corsa a un intervento (Corri)
        static readonly List<int> s_rotta = new List<int>();
        bool m_corsa;
        Vector3 m_meta;
        float m_distanza;

        enum Block { None, Pedestrian, Car, Static }
        Block m_blockKind;

        // inseguimento: percorso sulla NavMesh (aggira i palazzi invece di andarci contro)
        readonly List<Vector3> m_chasePath = new List<Vector3>();
        float m_chasePathAt = -10f;
        int m_chaseCorner;
        static readonly RaycastHit[] s_hits = new RaycastHit[32];
        static readonly Collider[] s_vicini = new Collider[64];

        public static float LaneOffset(float roadWidth) => Itinerario.Corsia(new RoadNetwork.Edge { width = roadWidth });
        /// <summary>Quanto sta a destra dell'asse: nelle vie a senso unico in mezzo, fra le auto parcheggiate.</summary>
        public static float Corsia(in RoadNetwork.Edge e) => Itinerario.Corsia(e);

        /// <summary>Sta fermo o rallenta perché tocca ad altri (rosso, precedenza, coda): non è un'auto piantata da aggirare.</summary>
        public bool Attende => enabled && m_mode == Mode.Traffic && (m_rosso || m_inCoda);

        /// <summary>La freccia da accendere: -1 sinistra, 1 destra, 0 niente (la disegna Frecce).</summary>
        public int Freccia { get; private set; }

        /// <summary>Tutte quelle accese adesso (le guarda Frecce).</summary>
        public static readonly List<VehicleAI> InGiro = new List<VehicleAI>();

        void Awake() => m_aiId = s_nextId++;
        void OnEnable() => InGiro.Add(this);
        void OnDisable() => InGiro.Remove(this);

        public void InitTraffic(RoadNetwork net, int from, int to, Ped driver, DriverProfile profile, int seed = 0)
        {
            if (m_aiId == 0) m_aiId = s_nextId++;
            m_net = net;
            m_driver = driver;
            m_profile = profile;
            m_mode = Mode.Traffic;
            m_rng = new System.Random(seed != 0 ? seed : m_aiId * 7919);
            BindVehicle();

            Parti(from, to);
        }

        void Parti(int da, int a)
        {
            if (m_net == null) return;
            m_via?.Lascia();
            m_via = new Itinerario(m_net, m_aiId, m_rng);
            m_via.Parti(da, a);
        }

        public void SetPursuit(Transform target, float aggression = 0.9f)
        {
            BindVehicle();
            FineCorsa();
            m_mode = Mode.Pursuit;
            m_pursuitTarget = target;
            m_targetPed = target != null ? target.GetComponent<Ped>() : null;
            m_profile.aggression = Mathf.Clamp01(aggression);
            m_profile.speedFactor = Mathf.Max(m_profile.speedFactor, 1.25f);
            ReleaseReserved();
        }

        public void SetWaypoints(List<Vector3> waypoints, bool loop = false, float speedFactor = 1.15f)
        {
            BindVehicle();
            FineCorsa();
            m_mode = Mode.Waypoint;
            m_waypoints = waypoints;
            m_waypointIndex = 0;
            m_loopWaypoints = loop;
            m_profile.speedFactor = speedFactor;
            ReleaseReserved();
        }

        public void TriggerPanic(float duration = 18f)
        {
            m_panicUntil = Mathf.Max(m_panicUntil, Time.time + duration);
            if (m_mode == Mode.Traffic) m_mode = Mode.PanicFlee;
            FineCorsa();
            ReleaseReserved();
        }

        /// <summary>Di corsa a sirena accesa fin vicino a 'meta' (l'autopompa che va a un incendio): prende la via più corta, passa col rosso e agli
        /// stop, e si ferma a 'distanza' metri. Falso se non c'è una strada che ci arriva. Quando si è fermata, <see cref="Arrivata"/>.</summary>
        public bool Corri(Vector3 meta, float distanza)
        {
            BindVehicle();
            FineCorsa();
            if ((m_via == null || !m_via.Valido || m_mode != Mode.Traffic) && !ResumeTraffic()) return false;
            if (!m_net.TrattoVicino(meta, 60f, CarRoadWidth, out int a, out int b, out Vector3 punto)) return false;
            int da = m_via.Da, verso = m_via.A;
            s_rotta.Clear();
            float dopo;                             // quanto è più lungo il giro, fino al suo ultimo nodo, della strada fino al punto
            if ((da == a && verso == b) || (da == b && verso == a))
            {
                // è già sulla via giusta: se il punto è rimasto indietro ma vicino si ferma dov'è, senza girarsi in mezzo alla strada
                Vector3 qui = transform.position, fine = m_net.nodes[verso].pos;
                bool passato = Vector3.Dot(punto - qui, fine - m_net.nodes[da].pos) < 0f;
                if (passato && Piano(punto, qui) > 30f) return false;
                dopo = Piano(fine, passato ? qui : punto);
            }
            else
            {
                if (verso != a)
                {
                    if (!Cerca(verso, a, da, true)) return false;
                    for (int n = a; n != verso; n = s_from[n]) s_rotta.Add(n);
                    s_rotta.Reverse();
                }
                int prima = s_rotta.Count > 1 ? s_rotta[s_rotta.Count - 2] : s_rotta.Count == 1 ? verso : da;
                if (prima != b) s_rotta.Add(b);      // se ad 'a' ci arriva da 'b' il punto l'ha già incontrato
                dopo = Piano(m_net.nodes[s_rotta.Count > 0 ? s_rotta[s_rotta.Count - 1] : verso].pos, punto);
            }
            float fuori = Piano(meta, punto);       // quanto sta lontano dalla strada: di fianco ci si arriva solo a quella distanza
            if (!m_via.Segui(s_rotta, dopo + Mathf.Sqrt(Mathf.Max(0f, distanza * distanza - fuori * fuori)))) return false;
            m_meta = meta;
            m_distanza = distanza;
            m_profile = new DriverProfile { speedFactor = 1.35f, caution = 0.9f, aggression = 1f };
            m_corsa = true;
            return true;
        }

        /// <summary>Sta correndo a un intervento, o ci è arrivata.</summary>
        public bool InCorsa => m_corsa;
        /// <summary>Si è fermata dove le aveva detto <see cref="Corri"/>.</summary>
        public bool Arrivata { get; private set; }

        void FineCorsa() => m_corsa = Arrivata = false;

        static float Piano(Vector3 a, Vector3 b) { a.y = b.y = 0f; return Vector3.Distance(a, b); }

        /// <summary>Rilascia il controllo (es. quando il giocatore ruba l'auto).</summary>
        public void Release()
        {
            ReleaseReserved();
            // i civili scesi diventano pedoni come gli altri; agenti e personaggi delle missioni (PedAI) restano a chi li gestisce
            if (m_driver != null && !m_driver.IsInVehicle && m_driver.GetComponent<PedAI>() == null)
            {
                Salento.World.SalentoWalker.Diventa(m_driver);
            }
            if (Vehicle != null) Vehicle.calma = false;
            enabled = false;   // smette subito di toccare i comandi (Destroy vale solo a fine frame)
            Destroy(this);
        }

        /// <summary>Torna a girare nel traffico dall'arco più vicino. false = nessuna strada entro 300 m (campi, spiaggia, pista):
        /// in quel caso l'arco di prima non vale più e chi chiama deve fermare l'auto.</summary>
        public bool ResumeTraffic()
        {
            BindVehicle();
            FineCorsa();
            m_pursuitTarget = null;
            m_mode = Mode.Traffic;
            m_profile = DriverProfile.Default;
            if (m_net == null) m_net = TrafficManager.Network;
            if (m_net == null) return false;
            // arco più vicino nella direzione del muso
            int best = -1, bestTo = -1;
            float bestScore = float.MaxValue;
            Vector3 fwd = transform.forward; fwd.y = 0f;
            for (float raggio = 60f; best < 0 && raggio <= 300f; raggio += 240f)   // prima vicino, poi largo
            foreach (int id in m_net.Near(transform.position, raggio))
            {
                var n = m_net.nodes[id];
                foreach (var e in n.edges)
                {
                    Vector3 d = m_net.nodes[e.to].pos - n.pos; d.y = 0f;
                    if (d.sqrMagnitude < 1f) continue;
                    float score = Vector3.Distance(n.pos, transform.position) - Vector3.Dot(d.normalized, fwd) * 15f + (e.contromano ? 25f : 0f);
                    if (score < bestScore) { bestScore = score; best = id; bestTo = e.to; }
                }
            }
            if (best < 0) return false;
            if (m_rng == null) m_rng = new System.Random(m_aiId * 7919);
            Parti(best, bestTo);
            return m_via.Valido;
        }

        public void DestroyCar()
        {
            ReleaseReserved();
            if (m_driver != null) Destroy(m_driver.gameObject);
            if (Vehicle != null) Destroy(Vehicle.gameObject);
        }

        void BindVehicle()
        {
            if (Vehicle == null) Vehicle = GetComponent<Car>();
            if (m_rb == null && Vehicle != null) m_rb = Vehicle.RigidBody;
            if (Vehicle != null) m_lastHealth = Vehicle.Health;
        }

        void OnDestroy()
        {
            ReleaseReserved();
            if (Vehicle != null) Vehicle.calma = false;
        }

        void ReleaseReserved() => m_via?.Lascia();

        void SetInput(float acc, float steer, bool brake)
        {
            Vehicle.accelerator = Mathf.Clamp(acc, -1f, 1f);
            Vehicle.steering = Mathf.Clamp(steer, -1f, 1f);
            Vehicle.handBrake = brake;
        }

        void FixedUpdate()
        {
            if (Vehicle == null) return;
            // Nel traffico si guarda la strada e si decide una volta per fotogramma: se la fisica fa due passi (telefono a 30) o ne recupera
            // cinque, in mezzo restano i pedali e lo sterzo di prima. Sul PC, con un passo per fotogramma, non cambia niente.
            m_daAllora += Time.fixedDeltaTime;
            if (m_mode == Mode.Traffic && !m_corsa && Time.frameCount == m_deciso) return;
            m_deciso = Time.frameCount;
            m_passo = m_daAllora;
            m_daAllora = 0f;
            // nel traffico normale i pali li sfiora; in fuga, all'inseguimento o appena tamponata li butta giù (Abbattibili)
            Vehicle.calma = m_mode == Mode.Traffic && m_driver != null && Vehicle.Driver == m_driver && !m_driver.IsDead && Time.time - Vehicle.LastCrash > 4f;

            // Qualcun altro al volante (il giocatore l'ha rubata): via subito, altrimenti tiene il freno a mano tirato
            if (Vehicle.Driver != null && Vehicle.Driver != m_driver)
            {
                Release();
                return;
            }

            // Danni subiti: passa in fuga (PanicFlee) invece di bloccarsi in mezzo alla strada
            // (non per i tamponamenti leggeri del traffico: un colpetto a 8 m/s toglie ~15 e scatenava ingorghi a catena)
            if (Vehicle.Health < m_lastHealth - 40f)
                TriggerPanic(20f);
            m_lastHealth = Vehicle.Health;

            if (Vehicle.IsWrecked || m_driver == null || m_driver.IsDead || m_driver.CurrentVehicle != Vehicle)
            {
                ReleaseReserved();
                SetInput(0f, 0f, true);
                return;
            }

            if (m_mode == Mode.PanicFlee && Time.time > m_panicUntil)
                m_mode = Mode.Traffic;

            float speed = m_rb != null ? Vector3.Dot(m_rb.linearVelocity, transform.forward) : 0f;

            // 1) Manovra di sblocco in retromarcia attiva
            if (Time.time < m_reverseUntil)
            {
                // non a occhi chiusi: se dietro c'è qualcosa entro 2,5 m (un'auto in arrivo, un muro) la manovra finisce lì
                Vector3 coda = transform.position + Vector3.up * 0.9f - transform.forward * (Vehicle.BodySize.z * 0.5f);
                if (Physics.SphereCast(coda, 0.6f, -transform.forward, out var dietro, 2.5f, Salento.World.Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore)
                    && dietro.collider.transform.root != transform.root)
                    m_reverseUntil = -1f;
                else
                {
                    SetInput(-0.65f, m_reverseSteer, false);
                    return;
                }
            }

            // 2) Calcola punto bersaglio (Pure Pursuit) e velocità desiderata
            Vector3 targetPoint;
            float targetSpeed;
            bool shouldYield = false;
            m_rosso = false;
            Freccia = 0;

            if (m_mode == Mode.Pursuit && m_pursuitTarget != null)
            {
                targetPoint = ComputePursuitTarget(out targetSpeed);
            }
            else if (m_mode == Mode.Waypoint && m_waypoints != null && m_waypoints.Count > 0)
            {
                targetPoint = ComputeWaypointTarget(out targetSpeed);
            }
            else
            {
                if (m_via == null || !m_via.Valido) { SetInput(0f, 0f, true); return; }
                targetPoint = ComputeRoadTarget(speed, out targetSpeed, out shouldYield);
            }

            targetSpeed = Mathf.Min(targetSpeed, alMassimo);

            // 3) Sterzo fluido Pure Pursuit (evita di lanciarsi in mare durante inseguimenti vicino ai porti)
            Vector3 fwd = transform.forward; fwd.y = 0;
            if (fwd.sqrMagnitude < 0.0001f) fwd = Vector3.forward; else fwd.Normalize();
            // velocità voluta dal percorso, prima che sensori e mare la azzerino: serve a capire se è incastrata
            bool wantsToMove = targetSpeed > 1.2f && !shouldYield;
            m_blockKind = Block.None;
            var world = SalentoWorld.Instance;
            if (world != null && !world.IsOnLand(transform.position + fwd * 6.5f))
            {
                targetSpeed = 0f;
                m_blockKind = Block.Static;
            }
            if (m_mode == Mode.Traffic && !m_corsa) Strisce(ref targetSpeed);
            Vector3 toTarget = targetPoint - transform.position;
            toTarget.y = 0;

            float angle = Vector3.SignedAngle(fwd, toTarget, Vector3.up);
            float steerGain = Mathf.Lerp(26f, 44f, Mathf.Clamp01(Mathf.Abs(speed) / 22f));
            float rawSteer = Mathf.Clamp(angle / steerGain, -1f, 1f);
            m_steerSmoothed = Mathf.MoveTowards(m_steerSmoothed, rawSteer, m_passo * 4.5f);

            // Rallenta in curva stretta (nel traffico la velocità in curva la dà già l'itinerario: qui solo se è finita di traverso)
            float absAngle = Mathf.Abs(angle);
            if (absAngle > 45f) targetSpeed = Mathf.Min(targetSpeed, 5.5f);
            else if (absAngle > 22f && m_mode != Mode.Traffic) targetSpeed *= Mathf.Lerp(1f, 0.52f, (absAngle - 22f) / 23f);

            // 4) Sensing multi-raggio: pedoni, auto in coda (IDM), ostacoli fissi (sorpasso)
            ApplyObstacleSensing(fwd, speed, ref targetSpeed, shouldYield);

            // 5) Controllo acceleratore / freno morbido
            float acc;
            if (targetSpeed <= 0.1f)
                acc = speed > 0.6f ? -0.85f : 0f;
            else
                acc = Mathf.Clamp((targetSpeed - speed) * 0.34f, -0.9f, 1f);

            bool handBrake = targetSpeed <= 0.1f && Mathf.Abs(speed) < 1.2f;
            SetInput(acc, m_steerSmoothed, handBrake);

            // 6) Rilevazione incastramento -> manovra automatica in retromarcia.
            //    Davanti a un pedone si aspetta; in coda dietro un'auto si aspetta di più prima di fare manovra.
            bool stuckCandidate = wantsToMove && Mathf.Abs(speed) < 0.45f && m_blockKind != Block.Pedestrian
                && (m_blockKind != Block.Car || (m_blockedSince > 0f && Time.time - m_blockedSince > 8f));
            if (stuckCandidate)
            {
                if (m_stuckSince < 0f) m_stuckSince = Time.time;
                if (Time.time - m_stuckSince > 2.4f)
                {
                    m_stuckSince = -1f;
                    m_unstickAttempts++;
                    if (m_unstickAttempts <= 4)
                    {
                        m_reverseUntil = Time.time + 1.5f;
                        // Sterza dal lato opposto per staccarsi dal muro/ostacolo
                        m_reverseSteer = m_steerSmoothed >= 0f ? -0.85f : 0.85f;
                        m_laneShiftTarget = 0f;
                    }
                    else
                    {
                        // Ultima risorsa dopo troppi blocchi consecutivi: si riaggancia alla via più vicina (passando solo al nodo
                        // dopo, a ogni giro il bersaglio si allontanava e l'auto puntava dritta contro le case)
                        m_unstickAttempts = 0;
                        bool corsa = m_corsa;
                        if (m_mode == Mode.Traffic) ResumeTraffic();
                        if (corsa) Corri(m_meta, m_distanza);
                    }
                }
            }
            else
            {
                m_stuckSince = -1f;
                if (speed > 2.5f) m_unstickAttempts = 0;
            }
        }

        Vector3 ComputeRoadTarget(float speed, out float targetSpeed, out bool shouldYield)
        {
            shouldYield = false;
            Vector3 pos = transform.position;
            float mezza = Vehicle.BodySize.z * 0.5f;
            m_via.Avanza(pos, transform.forward, mezza);
            m_edgeWidth = m_via.Via.width;
            bool panic = m_mode == Mode.PanicFlee;
            if (panic)
                targetSpeed = m_via.Fuga();      // né semafori né precedenze
            else if (m_corsa)
            {
                targetSpeed = m_via.Corsa(Time.time);
                if (m_via.Mancano < 2.5f && Mathf.Abs(speed) < 0.6f) Arrivata = true;
                if (Arrivata) targetSpeed = 0f;
                Freccia = Arrivata ? 0 : m_via.Freccia(18f + speed * 2f);
            }
            else
            {
                Vector3 muso = pos + transform.forward * mezza;
                var o = new Itinerario.Vista
                {
                    ora = Time.time, velocita = speed, mezza = mezza, fattore = m_profile.speedFactor, spazio = m_spazio, davanti = m_davanti,
                    rosso = Semafori.Arresto(muso, transform.forward, speed),
                    linea = Segnaletica.Davanti(muso, transform.forward, out _, out bool stop)
                };
                o.stop = stop;
                if (Time.time >= m_guardaAlle) { m_guardaAlle = Time.time + 0.25f; m_estraneo = PassaUnEstraneo(); }
                o.estraneo = m_estraneo;
                targetSpeed = m_via.Velocita(o);
                m_rosso = m_via.Aspetta;
                shouldYield = m_rosso && targetSpeed < 1.2f;
                Freccia = m_sorpassa ? (m_laneShiftTarget < 0f ? -1 : 1) : m_via.Freccia(18f + speed * 2f);
            }

            m_laneShift = Mathf.MoveTowards(m_laneShift, m_laneShiftTarget, m_passo * 2.4f);
            if (m_sorpassa && m_laneShiftTarget == 0f && m_laneShift == 0f) m_sorpassa = false;
            Vector3 p = m_via.Punto(pos, m_via.Sguardo(speed), m_laneShift, Vehicle.HalfWidth);
            p.y = pos.y;
            return p;
        }

        /// <summary>All'incrocio davanti sta arrivando di traverso qualcuno che non segue le regole del traffico: chi gioca, una pattuglia, chi scappa.</summary>
        bool PassaUnEstraneo()
        {
            if (!m_via.Incrocio(40f, out Vector3 c)) return false;
            c.y = transform.position.y;
            Vector3 fwd = transform.forward;
            int n = Physics.OverlapSphereNonAlloc(c, 18f, s_vicini, Salento.World.Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore);
            for (int i = 0; i < n; i++)
            {
                var rb = s_vicini[i].attachedRigidbody;
                if (rb == null || rb == m_rb) continue;
                if (rb.TryGetComponent<VehicleAI>(out var altro) && altro.enabled && altro.m_mode == Mode.Traffic) continue;   // con lui decide la rete
                Vector3 v = rb.linearVelocity; v.y = 0f;
                float mod = v.magnitude;
                if (mod < 1.5f || Mathf.Abs(Vector3.Dot(v / mod, fwd)) > 0.7f) continue;   // ferma, o sulla mia stessa via
                Vector3 verso = c - rb.position; verso.y = 0f;
                if (verso.magnitude < 5f || Vector3.Dot(verso, v) > 0f) return true;
            }
            return false;
        }

        /// <summary>Qualcuno a piedi sulle strisce, o sul bordo che aspetta: ci si ferma prima. Dopo otto secondi si riparte (chi sta lì fermo chiacchiera).</summary>
        void Strisce(ref float targetSpeed)
        {
            Vector3 muso = transform.position + transform.forward * (Vehicle.BodySize.z * 0.5f);
            float d = Segnaletica.Strisce(muso, transform.forward, out var centro, out float mezza);
            if (d == float.PositiveInfinity) { m_strisce = false; m_strisciaDa = -1f; return; }
            if (centro != m_strisciaDi) { m_strisciaDi = centro; m_strisciaDa = -1f; m_strisceAlle = 0f; }
            if (Time.time >= m_strisceAlle)
            {
                m_strisceAlle = Time.time + 0.2f;
                m_strisce = false;
                Vector3 avanti = transform.forward; avanti.y = 0f; avanti.Normalize();
                for (int i = 0; i < Ped.All.Count && !m_strisce; i++)
                {
                    var p = Ped.All[i];
                    if (p == null || p.IsDead || p.IsInCraft || p == m_driver) continue;
                    Vector3 q = p.transform.position - centro; q.y = 0f;
                    if (q.sqrMagnitude > 200f) continue;
                    float lungo = Vector3.Dot(q, avanti), lato = Mathf.Abs(q.x * avanti.z - q.z * avanti.x);
                    m_strisce = Mathf.Abs(lungo) < 2.2f && (lato < mezza || lato < mezza + 0.8f && p.Movement.sqrMagnitude > 0.01f
                        && Vector3.Dot(p.Movement, -q) > 0.5f * q.magnitude * p.Movement.magnitude);
                }
            }
            float linea = d - 2.5f;                       // le strisce sono lunghe tre metri: un metro prima
            float v = m_rb != null ? m_rb.linearVelocity.magnitude : 0f;
            if (!m_strisce || linea < -1.5f || linea < v * v / 14f - 1f) return;      // troppo tardi per frenare: chi attraversa lo vede il sensore
            if (v < 0.5f && m_strisciaDa < 0f) m_strisciaDa = Time.time;
            if (m_strisciaDa >= 0f && Time.time - m_strisciaDa > 8f) return;
            targetSpeed = linea < 0.4f ? 0f : Mathf.Min(targetSpeed, Precedenze.Verso(0f, linea));
            m_blockKind = Block.Pedestrian;
            m_rosso = true;
        }

        Vector3 ComputePursuitTarget(out float targetSpeed)
        {
            Vector3 here = transform.position;
            Vector3 tp = m_pursuitTarget.position;
            Vector3 vel = Vector3.zero;
            var tCar = m_targetPed != null ? m_targetPed.CurrentVehicle : null;
            if (tCar != null && tCar.RigidBody != null) vel = tCar.RigidBody.linearVelocity;
            vel.y = 0f;
            float d = Vector3.Distance(new Vector3(here.x, 0f, here.z), new Vector3(tp.x, 0f, tp.z));

            // mira a dove sarà, non a dove è
            Vector3 aim = tp + vel * Mathf.Clamp(d / 25f, 0f, 1.2f);
            if (tCar != null)
                targetSpeed = d > 25f ? 30f * m_profile.speedFactor : Mathf.Max(vel.magnitude + 5f, Mathf.Lerp(8f, 26f, d / 25f));
            else   // a piedi: arriva vicino e si ferma, così l'agente scende
                targetSpeed = d < 14f ? 0f : Mathf.Lerp(7f, 30f * m_profile.speedFactor, Mathf.Clamp01((d - 14f) / 40f));

            // se un palazzo copre la linea diretta segue la rete stradale (solo vie dove passa un'auto), altrimenti punta dritto
            if (Time.time - m_chasePathAt > 1.2f)
            {
                m_chasePathAt = Time.time;
                m_chasePath.Clear();
                m_chaseCorner = 0;
                if (m_net != null && !LineClear(here + Vector3.up, aim + Vector3.up))
                    RoadPath(NearestCarNode(here), NearestCarNode(aim), m_chasePath);
            }
            while (m_chaseCorner < m_chasePath.Count && Vector3.Distance(m_chasePath[m_chaseCorner], here) < 8f) m_chaseCorner++;
            if (m_chaseCorner < m_chasePath.Count)
            {
                targetSpeed = Mathf.Min(targetSpeed, 18f);   // agli incroci non a tavoletta
                return m_chasePath[m_chaseCorner];
            }
            return aim;
        }

        const float CarRoadWidth = 3.5f;   // sotto, è un vicolo pedonale

        int NearestCarNode(Vector3 p)
        {
            int best = -1; float bd = float.MaxValue;
            foreach (int id in m_net.Near(p, 60f))
            {
                var n = m_net.nodes[id];
                bool drivable = false;
                foreach (var e in n.edges) if (e.width >= CarRoadWidth) { drivable = true; break; }
                if (!drivable) continue;
                float d = (n.pos - p).sqrMagnitude;
                if (d < bd) { bd = d; best = id; }
            }
            return best;
        }

        static readonly Dictionary<int, float> s_g = new Dictionary<int, float>();
        static readonly Dictionary<int, int> s_from = new Dictionary<int, int>();
        static readonly List<int> s_open = new List<int>();

        /// <summary>A* sui nodi della rete stradale, solo archi larghi abbastanza per un'auto.
        /// ponytail: lista aperta con ricerca lineare e limite di 2500 nodi; heap se le pattuglie diventano tante.</summary>
        void RoadPath(int start, int goal, List<Vector3> path)
        {
            if (!Cerca(start, goal, -1, false)) return;
            for (int n = goal; n != start; n = s_from[n]) path.Add(m_net.nodes[n].pos);
            path.Reverse();
        }

        /// <summary>Riempie s_from, da leggere all'indietro dal traguardo. prima = il nodo da cui si arriva: tornarci subito vuol dire girarsi in mezzo
        /// alla strada. comoda = meglio le vie larghe e nel verso giusto, se il giro non è molto più lungo.</summary>
        bool Cerca(int start, int goal, int prima, bool comoda)
        {
            if (start < 0 || goal < 0 || start == goal) return false;
            Vector3 gp = m_net.nodes[goal].pos;
            s_g.Clear(); s_from.Clear(); s_open.Clear();
            s_g[start] = 0f; s_open.Add(start);
            for (int it = 0; it < 2500 && s_open.Count > 0; it++)
            {
                int bi = 0; float bf = float.MaxValue;
                for (int i = 0; i < s_open.Count; i++)
                {
                    int id = s_open[i];
                    float f = s_g[id] + Vector3.Distance(m_net.nodes[id].pos, gp);
                    if (f < bf) { bf = f; bi = i; }
                }
                int cur = s_open[bi];
                s_open[bi] = s_open[s_open.Count - 1]; s_open.RemoveAt(s_open.Count - 1);
                if (cur == goal) return true;
                var cn = m_net.nodes[cur];
                foreach (var e in cn.edges)
                {
                    if (e.width < CarRoadWidth) continue;
                    float lungo = Vector3.Distance(cn.pos, m_net.nodes[e.to].pos);
                    if (comoda) lungo = lungo * (e.contromano ? 6f : 1f) * (e.width < 5f ? 1.5f : 1f) + (cur == start && e.to == prima ? 200f : 0f);
                    float g = s_g[cur] + lungo;
                    if (s_g.TryGetValue(e.to, out float old) && old <= g) continue;
                    if (!s_g.ContainsKey(e.to)) s_open.Add(e.to);
                    s_g[e.to] = g; s_from[e.to] = cur;
                }
            }
            return false;
        }

        /// <summary>Niente muri tra a e b (ignora se stessa, il bersaglio e le persone).</summary>
        bool LineClear(Vector3 a, Vector3 b)
        {
            Vector3 d = b - a;
            float len = d.magnitude;
            if (len < 0.1f) return true;
            int n = Physics.RaycastNonAlloc(a, d / len, s_hits, len, Salento.World.Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore);
            for (int i = 0; i < n; i++)
            {
                var c = s_hits[i].collider;
                var root = c.transform.root;
                if (root == transform.root || (m_pursuitTarget != null && root == m_pursuitTarget.root)) continue;
                if (c.GetComponentInParent<Ped>() != null || c.GetComponentInParent<Car>() != null) continue;
                return false;
            }
            return true;
        }

        Vector3 ComputeWaypointTarget(out float targetSpeed)
        {
            Vector3 wp = m_waypoints[m_waypointIndex];
            Vector3 to = wp - transform.position; to.y = 0;
            if (to.magnitude < 7f)
            {
                if (m_waypointIndex + 1 < m_waypoints.Count) m_waypointIndex++;
                else if (m_loopWaypoints) m_waypointIndex = 0;
            }
            targetSpeed = 18f * m_profile.speedFactor;
            return m_waypoints[m_waypointIndex];
        }

        void ApplyObstacleSensing(Vector3 fwd, float speed, ref float targetSpeed, bool alreadyYielding)
        {
            bool panic = m_mode == Mode.PanicFlee;
            bool pursuit = m_mode == Mode.Pursuit && m_pursuitTarget != null;
            bool traffico = m_mode == Mode.Traffic && m_via != null && m_via.Valido;
            if (m_rosso) m_blockedSince = -1f;   // l'attesa al rosso non conta come blocco
            m_spazio = float.PositiveInfinity; m_davanti = 0f; m_inCoda = false;
            float v0 = Mathf.Max(0f, speed);
            float lookDist = traffico ? Mathf.Min(6f + v0 * 1.4f * m_profile.caution + v0 * v0 / 8f, 90f)
                : Mathf.Clamp((5.2f + v0 * 1.35f) * m_profile.caution, 5.2f, 28f);
            // parte appena davanti al muso vero (bus e camion sono lunghi, non larghi)
            Vector3 origin = transform.position + Vector3.up * 0.9f + fwd * (Vehicle.BodySize.z * 0.5f + 0.55f);
            Quaternion rot = Quaternion.LookRotation(fwd);

            // Raggio centrale leggermente ruotato verso lo sterzo (segue la curva!), primo ostacolo che non sia se stessa
            Vector3 probeDir = Quaternion.Euler(0f, m_steerSmoothed * 14f, 0f) * fwd;
            // nel traffico segue la corsia: un primo tratto fino a una quindicina di metri, poi un altro oltre la curva
            float primo = lookDist;
            Vector3 meta = default;
            if (traffico)
            {
                float mezza = Vehicle.BodySize.z * 0.5f + 0.55f;
                primo = Mathf.Min(lookDist, 14f);
                meta = m_via.Punto(transform.position, mezza + primo, m_laneShift, Vehicle.HalfWidth);
                meta.y = Rilievo.Quota(meta.x, meta.z) + 0.9f;
                if (Mathf.Abs(meta.y - origin.y) > 3f) meta.y = origin.y;       // su un ponte: il terreno è quello di sotto
                Vector3 verso = meta - origin;
                if (Vector3.Dot(verso, fwd) > 0.5f * verso.magnitude) { probeDir = verso.normalized; primo = verso.magnitude; }
            }
            bool hitCenter = Guarda(origin, probeDir, rot, primo, out RaycastHit hit);
            if (!hitCenter && lookDist > primo + 3f)
            {
                Vector3 poi = m_via.Punto(transform.position, Vehicle.BodySize.z * 0.5f + 0.55f + lookDist, m_laneShift, Vehicle.HalfWidth);
                poi.y = Rilievo.Quota(poi.x, poi.z) + 0.9f;
                if (Mathf.Abs(poi.y - meta.y) > 6f) poi.y = meta.y;
                Vector3 verso = poi - meta;
                // da lontano contano solo auto e persone: i muri in fondo alla via li evita la strada
                if (verso.sqrMagnitude > 1f && Guarda(meta, verso.normalized, Quaternion.LookRotation(verso), verso.magnitude, out hit) && hit.rigidbody != null)
                { hit.distance += primo; hitCenter = true; }
            }

            // l'inseguitore non frena dietro al bersaglio: lo sperona
            if (hitCenter && pursuit && hit.collider.transform.root == m_pursuitTarget.root && m_targetPed != null && m_targetPed.IsInVehicle)
                hitCenter = false;

            if (!hitCenter)
            {
                m_blockedSince = m_fermaDa = -1f;
                Rientra();
                return;
            }

            // 1) Pedone davanti: frenata decisa (anche in panico cerca di rallentare un po')
            var ped = hit.collider.GetComponentInParent<Ped>();
            if (ped != null && !ped.IsDead && !ped.IsInVehicle)
            {
                if (!panic)
                {
                    targetSpeed = hit.distance < 3f ? 0f : Mathf.Min(targetSpeed, Precedenze.Verso(0f, hit.distance - 2.5f, 3.5f));
                    m_blockedSince = m_blockedSince < 0f ? Time.time : m_blockedSince;
                    m_blockKind = Block.Pedestrian;
                }
                return;
            }

            // 2) Altro veicolo davanti: distingue tra auto in marcia (IDM) e auto ferma/parcheggiata (sorpasso!)
            var otherCar = hit.collider.GetComponentInParent<Car>();
            if (otherCar != null && otherCar != Vehicle)
            {
                m_blockKind = Block.Car;
                float otherSpeed = otherCar.RigidBody != null ? Vector3.Dot(otherCar.RigidBody.linearVelocity, fwd) : 0f;
                // ferma davvero, non solo ferma nel mio senso di marcia: un'auto che attraversa non è un'auto parcheggiata da superare
                bool otherStopped = otherCar.RigidBody == null || otherCar.RigidBody.linearVelocity.sqrMagnitude < 0.49f;

                m_spazio = hit.distance; m_davanti = otherSpeed;
                otherCar.TryGetComponent<VehicleAI>(out var altro);
                // solo dietro a uno che va dalla mia parte, e non in eterno: se no due che si guardano si aspetterebbero a vicenda
                bool coda = !m_corsa && altro != null && altro.Attende && hit.distance < 12f && Vector3.Dot(altro.transform.forward, fwd) > 0.5f;
                m_codaDa = !coda ? -1f : m_codaDa < 0f ? Time.time : m_codaDa;
                m_inCoda = coda && Time.time - m_codaDa < 40f;
                if (m_inCoda) m_blockedSince = -1f;
                bool inCarreggiata = altro != null || otherCar.Driver != null;
                m_fermaDa = !otherStopped || m_inCoda || !inCarreggiata || hit.distance > 9f ? -1f : m_fermaDa < 0f ? Time.time : m_fermaDa;
                float ferma = m_fermaDa < 0f ? 0f : Time.time - m_fermaDa;
                // uno col guidatore piantato in mezzo alla strada: prima gli si suona, poi gli si gira attorno
                if (!panic && !pursuit && !m_rosso && ferma > 3.5f && Time.time > m_suonaAlle)
                {
                    m_suonaAlle = Time.time + 4f + (float)m_rng.NextDouble() * 5f;
                    SalentoAudio.PlayHorn(transform.position);
                    Salento.World.SalentoWalker.Clacson(Vehicle, false);
                }
                if (traffico && !m_rosso && Sorpasso(otherCar, otherSpeed, hit.distance, targetSpeed, speed)) return;

                if (otherStopped && !alreadyYielding && !m_rosso && !m_inCoda && (!inCarreggiata || panic || pursuit || m_corsa || ferma > 5f) && m_edgeWidth >= 4.5f && hit.distance < 12f)
                {
                    // Verifica se la corsia sinistra (opposta) è libera per aggirare l'auto parcheggiata/ferma
                    Vector3 leftOrigin = origin - transform.right * (Vehicle.HalfWidth * 2.1f);
                    bool leftClear = !Physics.BoxCast(leftOrigin, new Vector3(Vehicle.HalfWidth * 0.75f, 0.5f, 0.35f),
                        fwd, Quaternion.LookRotation(fwd), lookDist * 0.85f, Salento.World.Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore);
                    if (leftClear && (panic || pursuit || m_profile.aggression > 0.25f || (m_blockedSince > 0f && Time.time - m_blockedSince > 1.8f)))
                    {
                        Shift(-Mathf.Clamp(Vehicle.HalfWidth * 2.2f, 2.2f, 3.4f));
                        targetSpeed = Mathf.Min(targetSpeed, 6.5f);
                        return;
                    }
                }

                // Car-following morbido (adegua la velocità alla distanza dall'auto davanti)
                if (traffico) targetSpeed = Mathf.Min(targetSpeed, Precedenze.InCoda(hit.distance, otherSpeed, speed, m_profile.caution));
                float safeGap = traffico ? 0f : 4.2f + Mathf.Max(0f, speed) * 0.55f * m_profile.caution;
                if (hit.distance < safeGap)
                {
                    float ratio = Mathf.Clamp01((hit.distance - 2.6f) / Mathf.Max(1f, safeGap - 2.6f));
                    float followSpeed = Mathf.Max(0f, otherSpeed) * ratio;
                    targetSpeed = Mathf.Min(targetSpeed, followSpeed);
                }

                if (m_blockedSince < 0f && !m_inCoda) m_blockedSince = Time.time;
                // Anti-deadlock tra due auto dell'IA bloccate faccia a faccia
                if (otherStopped && !m_inCoda && !m_rosso && Time.time - m_blockedSince > 6f && altro != null)
                {
                    Shift(-2.0f);
                    targetSpeed = Mathf.Max(targetSpeed, 2.4f);
                }
                else if (!otherStopped)
                    Rientra();   // in coda dietro un'auto che si muove: resta nella sua corsia
                return;
            }

            // 3) Ostacolo statico (muro, palo, edificio): prova a scartare lateralmente e rallenta
            if (hit.distance < 6f)
            {
                m_blockKind = Block.Static;
                Vector3 rightOrigin = origin + transform.right * 1.4f;
                Vector3 leftOrigin = origin - transform.right * 1.4f;
                bool rightBlocked = Physics.Raycast(rightOrigin, fwd, 6f, Salento.World.Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore);
                bool leftBlocked = Physics.Raycast(leftOrigin, fwd, 6f, Salento.World.Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore);
                if (!leftBlocked && rightBlocked) Shift(-2.2f);
                else if (!rightBlocked && leftBlocked) Shift(1.6f);
                targetSpeed = Mathf.Min(targetSpeed, hit.distance < 2.8f ? 0f : 3.5f);
            }
        }

        void Shift(float target)
        {
            m_laneShiftTarget = target;
            m_shiftHoldUntil = Time.time + 1.5f;   // finisce di superare l'ostacolo prima di rientrare
        }

        /// <summary>Il primo ostacolo lungo una direzione che non sia se stessa.</summary>
        bool Guarda(Vector3 da, Vector3 verso, Quaternion rot, float metri, out RaycastHit hit)
        {
            hit = default;
            bool trovato = false;
            int n = Physics.BoxCastNonAlloc(da, new Vector3(Vehicle.HalfWidth * 0.82f, 0.52f, 0.35f), verso, s_hits, rot, metri,
                Salento.World.Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore);
            for (int i = 0; i < n; i++)
            {
                if (s_hits[i].collider.transform.root == transform.root || s_hits[i].distance <= 0f) continue;
                if (s_hits[i].normal.y > 0.7f && s_hits[i].rigidbody == null) continue;   // la strada che sale (cavalcavia, dossi) non è un muro
                if (!trovato || s_hits[i].distance < hit.distance) { hit = s_hits[i]; trovato = true; }
            }
            return trovato;
        }

        /// <summary>Superstrada: due corsie per verso. Chi trova uno lento passa a sinistra se da dietro non arriva nessuno.</summary>
        bool Sorpasso(Car lui, float suaVelocita, float spazio, float voluta, float speed)
        {
            if (m_via.Via.speed < 24f || m_laneShiftTarget < 0f || suaVelocita < 4f || suaVelocita > voluta - 2.5f || spazio > 12f + speed * 1.6f) return false;
            float corsia = m_edgeWidth * 0.5f;
            if (!Libera(-corsia, -35f, 45f)) return false;
            m_sorpassa = true;
            Shift(-corsia);
            return false;          // intanto resta dietro: accelera quando ha la strada libera
        }

        /// <summary>Nessuna auto di fianco, spostati di 'lato' metri (negativi a sinistra), da 'dietro' ad 'avanti'.</summary>
        bool Libera(float lato, float dietro, float avanti)
        {
            Vector3 c = transform.position + transform.right * lato + transform.forward * ((dietro + avanti) * 0.5f) + Vector3.up * 0.9f;
            int n = Physics.OverlapBoxNonAlloc(c, new Vector3(1.3f, 0.8f, (avanti - dietro) * 0.5f), s_vicini, transform.rotation,
                Salento.World.Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore);
            for (int i = 0; i < n; i++)
            {
                var rb = s_vicini[i].attachedRigidbody;
                if (rb != null && rb != m_rb && rb.TryGetComponent<Car>(out _)) return false;
            }
            return true;
        }

        /// <summary>Torna nella sua corsia, quando quello che ha superato è dietro.</summary>
        void Rientra()
        {
            if (m_laneShiftTarget == 0f || Time.time <= m_shiftHoldUntil) return;
            float mezza = Vehicle.BodySize.z * 0.5f;
            if (m_laneShift < -1f && !Libera(-m_laneShift, -mezza - (m_sorpassa ? 9f : 1.5f), mezza + 3f)) { m_shiftHoldUntil = Time.time + 0.3f; return; }
            m_laneShiftTarget = 0f;
        }
    }
}
