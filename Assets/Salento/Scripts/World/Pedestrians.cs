using System.Collections.Generic;
using Salento.Core;
using Salento.Geo;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Gente per strada nei paesi: nasce sui marciapiedi delle vie vere attorno al giocatore,
    /// passeggia da un punto all'altro (percorso sulla NavMesh), si ferma a chiacchierare in due o tre (Chiacchiera.cs), scappa se colpita.
    /// Quanti sono e dove stanno dipende dal posto e dall'ora (Affluenza.cs).
    /// Il numero "model" sceglie l'aspetto (vedi Core/Looks.cs).
    /// </summary>
    public class PedestrianManager : MonoBehaviour
    {
        /// <summary>I passanti nell'ora di punta in un centro pieno; altrove e nelle altre ore sono meno.</summary>
        public int maxPeds;
        // A piedi la gente sta raccolta attorno a chi gioca: sparsa fino a 105 m, dei 28 ne restavano 3 o 4 entro 40 m e le vie
        // sembravano vuote (01/01/2027, conti in DA_FARE.md). Coi mezzi si va veloci: il cerchio resta largo.
        public float spawnMin = 18f;
        static bool s_coiMezzi;
        static float SpawnMax => s_coiMezzi ? 105f : 75f;
        /// <summary>Oltre questa distanza sparisce chi è fuori vista; oltre <see cref="Troppo"/> chiunque (è dietro alle case).</summary>
        static float Lontano => s_coiMezzi ? 130f : 90f;
        static float Troppo => s_coiMezzi ? 200f : 140f;
        /// <summary>Più vicino di così nessuno compare davanti agli occhi: solo dietro a un angolo o alle spalle.</summary>
        const float Scoperto = 60f;
        public float checkInterval = 0.35f;
        // semi per l'aspetto (o id dei prefab in Resources/Salento/Persone)
        public int[] models = { 7, 9, 10, 11, 12, 13, 14, 15, 31, 32, 33, 34, 35, 38, 39, 40, 41, 43, 44, 55, 56, 57, 58, 59, 60,
                                69, 72, 76, 88, 89, 93, 94, 95, 98, 128, 129, 130, 131, 132, 133, 141, 150, 151, 157, 158, 159,
                                160, 161, 196, 197, 198, 199, 206, 210, 211, 214, 215, 216, 218, 219, 224, 225, 226, 231, 232, 233 };

        readonly List<SalentoWalker> m_peds = new List<SalentoWalker>(), m_insieme = new List<SalentoWalker>();
        /// <summary>I passanti che ci sono adesso; vuota se non c'è chi li crea.</summary>
        public static List<SalentoWalker> Passanti => s_instance != null ? s_instance.m_peds : s_nessuno;
        static readonly List<SalentoWalker> s_nessuno = new List<SalentoWalker>();
        readonly System.Random m_rng = new System.Random(77);
        float m_next;
        static PedestrianManager s_instance;

        void Awake()
        {
            s_instance = this;
            maxPeds = Cellulare.Passanti;
            if (GetComponent<Sorvolo>() == null) gameObject.AddComponent<Sorvolo>();
            if (GetComponent<Animali>() == null) gameObject.AddComponent<Animali>();
        }

        /// <summary>Un pedone nato altrove (es. automobilista derubato) sparisce come gli altri: solo lontano e fuori vista.</summary>
        public static void Adopt(SalentoWalker w)
        {
            if (s_instance != null && w != null && !s_instance.m_peds.Contains(w)) s_instance.m_peds.Add(w);
            else if (s_instance == null && w != null) Destroy(w.gameObject, 30f);
        }

        /// <summary>Via tutti i passanti, subito.</summary>
        public void Svuota()
        {
            foreach (var w in m_peds) if (w != null) Destroy(w.gameObject);
            m_peds.Clear();
        }

        static float RaggioVie => s_coiMezzi ? 120f : 85f;
        static float s_raggioFatto;
        /// <summary>Dove sta chi gioca: i passanti scelgono più volentieri le mete dalla sua parte.</summary>
        public static Vector3 Attorno { get; private set; }

        /// <summary>Indici dei marciapiedi attorno al giocatore: pescare in tutta la provincia lasciava i paesi vuoti.</summary>
        public static readonly List<int> LocalSidewalks = new List<int>();
        static Vector3 s_localCenter = new Vector3(1e9f, 0f, 0f);

        static readonly List<float> s_somme = new List<float>();     // affluenza sommata fin qui, punto per punto: serve a Pesca
        static float s_media, s_oraFatta = -1f;

        static void RefreshLocal(SalentoWorld world, RoadNetwork net, TownData town, Vector3 focus)
        {
            float raggio = RaggioVie, ora = SalentoAtmosphere.Instance != null ? SalentoAtmosphere.Instance.Hours : 12f;
            if (raggio == s_raggioFatto && Mathf.Abs(ora - s_oraFatta) < 0.2f && (focus - s_localCenter).sqrMagnitude < 20f * 20f) return;
            s_localCenter = focus;
            s_raggioFatto = raggio;
            s_oraFatta = ora;
            LocalSidewalks.Clear();
            s_somme.Clear();
            bool conta = !Gym.Attiva && Affluenza.Pronta(world);
            var adesso = conta ? Affluenza.Ora(ora) : default;
            float somma = 0f, gente = 0f;
            for (int i = 0; i < net.sidewalks.Count; i++)
            {
                var sw = net.sidewalks[i];
                Vector3 d = sw.pos - focus; d.y = 0f;
                if (d.sqrMagnitude >= raggio * raggio) continue;
                float peso = 1f;
                if (conta)
                {
                    float qui = Affluenza.Gente(Affluenza.Attorno(new Vector2(sw.pos.x, sw.pos.z), sw.via.kind, sw.via.piazza != 0, sw.via.ztl != 0, town.id), adesso);
                    peso = Affluenza.Morbida(qui);
                    gente += peso * qui;
                }
                LocalSidewalks.Add(i);
                s_somme.Add(somma += peso);
            }
            // la media di dove la gente sta davvero: una piazza piena conta più delle dieci vie vuote attorno
            s_media = !conta ? -1f : somma > 0f ? gente / somma : 0f;
        }

        /// <summary>Un punto di marciapiede a caso qui attorno: più spesso dove a quest'ora c'è gente. -1 se non ce n'è.</summary>
        public static int Pesca(System.Random rng)
        {
            if (LocalSidewalks.Count == 0) return -1;
            float x = (float)rng.NextDouble() * s_somme[s_somme.Count - 1];
            int i = s_somme.BinarySearch(x);
            return LocalSidewalks[Mathf.Min(i < 0 ? ~i : i, LocalSidewalks.Count - 1)];
        }

        void OnDestroy() { LocalSidewalks.Clear(); s_localCenter = new Vector3(1e9f, 0f, 0f); s_somme.Clear(); }

        void Update()
        {
            var world = SalentoWorld.Instance;
            if (world == null || !world.IsBuilt) return;
            var net = TrafficManager.Network;
            bool buio = world.AlBuio;       // schermo nero dell'arrivo: si riempie la via prima di riaccendere
            if (net == null || (!buio && Time.time < m_next)) return;
            m_next = Time.time + checkInterval;

            var player = Ped.Instance;
            if (player == null) return;
            Vector3 focus = player.transform.position;
            Attorno = focus;
            s_coiMezzi = player.IsInCraft;
            Vicini.Scegli(focus);
            // il jet rubato che passa basso sulle case
            var jet = player.CurrentPlane;
            if (jet != null && !jet.ATerra && jet.Altezza < 220f) SalentoWalker.Cielo(jet.transform, focus, 4f, false);

            for (int i = m_peds.Count - 1; i >= 0; i--)
            {
                var w = m_peds[i];
                if (w == null) { m_peds.RemoveAt(i); continue; }
                float lontano = Vector3.Distance(w.transform.position, focus);
                if (w.Scenetta != null && w.Scenetta.InCampagna) lontano -= 50f;      // in aperta campagna si vede più in là
                if (lontano > Troppo || (lontano > Lontano && !IsVisible(w.transform.position)))
                {
                    Destroy(w.gameObject);
                    m_peds.RemoveAt(i);
                }
            }

            Scenetta.Riordina(focus);
            if (Scenetta.CercaCampagna(focus, m_rng, buio, s_coiMezzi)) return;
            // solo in paese (in campagna non c'è nessuno a passeggio)
            var town = world.GetNearestTown(focus, out _);
            if (town == null || world.FuoriPaese(town, focus) > 30f) return;
            RefreshLocal(world, net, town, focus);
            if (Scenetta.Cerca(world, net, focus, m_rng, buio, buio ? 4f : spawnMin, SpawnMax)) return;
            int quanti = (s_media < 0f ? maxPeds : Affluenza.Quanti(maxPeds, s_media)) + Scenetta.Gente;
            // l'ora di punta è passata, o si è usciti dal centro: uno per volta se ne va chi non si vede
            for (int i = m_peds.Count - 1; i >= 0 && m_peds.Count > quanti + 1; i--)
            {
                Vector3 p = m_peds[i].transform.position;
                if (m_peds[i].Scenetta != null || Vector3.Distance(p, focus) < 35f || SiVede(p)) continue;
                m_peds[i].Chiacchiera?.Lascia(m_peds[i]);
                Destroy(m_peds[i].gameObject);
                m_peds.RemoveAt(i);
                break;
            }
            if (m_peds.Count >= quanti || LocalSidewalks.Count == 0) return;

            int spawnBudget = buio ? 4 : m_peds.Count < quanti / 2 ? 2 : 1;
            for (int attempt = 0; attempt < 55 && spawnBudget > 0 && m_peds.Count < quanti; attempt++)
            {
                var sw = net.sidewalks[Pesca(m_rng)];
                float d = Vector3.Distance(sw.pos, focus);
                if (d < spawnMin || d > SpawnMax) continue;
                Vector3 side = Vector3.Cross(Vector3.up, sw.dir) * (m_rng.NextDouble() < 0.5 ? -1f : 1f);
                Vector3 pos = Rilievo.A(sw.pos + side * (sw.halfWidth + 1.1f));
                if (!buio && d < Scoperto && SiVede(pos)) continue;
                if (!Posto(world, pos)) continue;
                // uno su cinque sta già parlando con qualcuno, in due o ogni tanto in tre
                int insieme = m_rng.NextDouble() >= 0.2 ? 1 : m_rng.NextDouble() < 0.25 ? 3 : 2;
                if (m_peds.Count + insieme > quanti) insieme = 1;
                for (int k = 0; k < insieme && insieme > 1; k++)
                    if (!Posto(world, Rilievo.A(Chiacchiera.Posto(pos, sw.dir, k, insieme)))) insieme = 1;
                try
                {
                    m_insieme.Clear();
                    for (int k = 0; k < insieme; k++)
                    {
                        Vector3 q = insieme > 1 ? Rilievo.A(Chiacchiera.Posto(pos, sw.dir, k, insieme)) : pos;
                        int pedModel = CharacterCatalog.PickPedestrianModel(m_rng, models);
                        var ped = Ped.Spawn(pedModel, q + Vector3.up * 0.3f,   // sopra il marciapiede rialzato
                            Quaternion.LookRotation(insieme > 1 ? new Vector3(pos.x - q.x, 0f, pos.z - q.z) : sw.dir));
                        var walker = ped.gameObject.AddComponent<SalentoWalker>();
                        walker.Init(ped, m_rng.Next());
                        walker.PortaQualcosa(m_rng);
                        m_peds.Add(walker);
                        m_insieme.Add(walker);
                    }
                    if (insieme > 1) Chiacchiera.Insieme(m_insieme, pos);
                    spawnBudget--;
                }
                catch (System.Exception e)
                {
                    Debug.LogWarning("[Salento] Pedone non creato: " + e.Message);
                    break;
                }
            }
        }

        /// <summary>Ci sta una persona in piedi?</summary>
        static bool Posto(SalentoWorld world, Vector3 p) =>
            world.IsOnLand(p) && !Physics.CheckCapsule(p + Vector3.up * 0.5f, p + Vector3.up * 1.6f, 0.4f, ~0, QueryTriggerInteraction.Ignore);

        /// <summary>È nell'inquadratura e non c'è un muro in mezzo? Una persona o un mezzo davanti non contano: si spostano.</summary>
        internal static bool SiVede(Vector3 p)
        {
            if (!IsVisible(p)) return false;
            return !Physics.Linecast(Camera.main.transform.position, p + Vector3.up * 1.6f, out var h, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore)
                || h.rigidbody != null || h.collider is CharacterController;
        }

        static bool IsVisible(Vector3 p)
        {
            var cam = Camera.main;
            if (cam == null) return false;
            Vector3 v = cam.WorldToViewportPoint(p + Vector3.up);
            return v.z > 0 && v.x > -0.1f && v.x < 1.1f && v.y > -0.1f && v.y < 1.1f;
        }
    }

    /// <summary>Passeggiata di un pedone: meta sul marciapiede, pausa, nuova meta.</summary>
    public partial class SalentoWalker : MonoBehaviour
    {
        Ped m_ped;
        System.Random m_rng;
        Vector3? m_dest;
        float m_pauseUntil, m_giveUpAt, m_fleeUntil, m_nextCarCheck, m_lastNearMissAt, m_coverUntil;
        static readonly string[] s_pose = { "Telefono", "Braccia", "Fuma" };
        Vector3 m_lungo;        // da che parte va il marciapiede verso cui cammina
        public Ped Ped => m_ped;
        /// <summary>Con chi sta parlando; null se va per i fatti suoi.</summary>
        public Chiacchiera Chiacchiera;
        /// <summary>La scena in cui sta (seduto in panchina, a spazzare, a suonare, nei campi); null se va per i fatti suoi.</summary>
        public Scenetta Scenetta;
        /// <summary>Il cane che porta al guinzaglio; null se non ce l'ha.</summary>
        public Guinzaglio Cane;
        /// <summary>Cammina senza fretta: se qualcuno lo chiama si ferma.</summary>
        public bool Libero => enabled && m_ped != null && Chiacchiera == null && Scenetta == null && !InFuga && !m_riparo.HasValue && Time.time >= m_pauseUntil && Time.time >= m_coverUntil && Time.time >= m_assisteFino
            && !m_ped.IsDead && !m_ped.IsInCraft && !m_ped.ATerra && !m_ped.IsSwimming;
        static float s_lastFight;
        float m_lastHealth;

        /// <summary>Da adesso è un passante come gli altri (chi è stato tirato giù da un mezzo e non lo comanda più nessuno).</summary>
        public static SalentoWalker Diventa(Ped p)
        {
            var w = p.GetComponent<SalentoWalker>();
            if (w == null)
            {
                w = p.gameObject.AddComponent<SalentoWalker>();
                w.Init(p, UnityEngine.Random.Range(1, int.MaxValue));
            }
            PedestrianManager.Adopt(w);
            return w;
        }

        public void Init(Ped ped, int seed)
        {
            m_ped = ped;
            m_rng = new System.Random(seed);
            m_lastHealth = ped.Health;
        }

        /// <summary>Sta scappando? Chi è spento (un bagnante steso al sole) lo guarda per sapere quando alzarsi.</summary>
        public bool InFuga => Time.time < m_fleeUntil;

        /// <summary>Fa scappare il pedone da una minaccia (es. spari nelle vicinanze).</summary>
        public void PanicFrom(Vector3 threatPos, float duration = 11f)
        {
            Chiacchiera?.Lascia(this);
            Scenetta?.Lascia(this, true);
            MollaLaSpesa();
            if (m_ped != null) SmetteDiGuardare();
            m_fleeUntil = Mathf.Max(m_fleeUntil, Time.time + duration);
            m_pauseUntil = 0f;
            Vector3 away = transform.position - threatPos;
            away.y = 0f;
            if (away.sqrMagnitude < 0.01f) away = transform.forward;
            away.Normalize();
            // via dalla minaccia, ma su terraferma: prova a girare un po' se dritto c'è il mare
            var world = SalentoWorld.Instance;
            Vector3 here = transform.position;
            m_dest = here + away * 48f;
            foreach (float a in s_fleeAngles)
            {
                Vector3 p = here + Quaternion.Euler(0f, a, 0f) * away * 40f;
                if (world == null || world.IsOnLand(p)) { m_dest = p; break; }
            }
            m_giveUpAt = Time.time + duration;
        }

        /// <summary>Spari vicini: si butta giù con le mani sulla testa per qualche secondo, poi scappa.</summary>
        public void Riparati(Vector3 threatPos)
        {
            PanicFrom(threatPos, 16f);
            if (!enabled) return;                // un bagnante: prima si alza
            m_coverUntil = Time.time + 2.5f + (float)m_rng.NextDouble() * 2.5f;
            m_ped.IsTalking = false;
            m_ped.Gesto("Riparati");
        }

        /// <summary>Una rissa: chi passa vicino (e non scappa già) si ferma a guardare.</summary>
        public static void FightNearby(Vector3 pos, Ped a, Ped b)
        {
            if (Time.time - s_lastFight < 1f) return;
            s_lastFight = Time.time;
            foreach (var p in Ped.All)
            {
                if (p == null || p == a || p == b || p.IsDead || p.IsInVehicle) continue;
                var w = p.GetComponent<SalentoWalker>();
                if (w == null || !w.enabled || w.Scenetta != null || Time.time < w.m_fleeUntil || Flat(p.transform.position - pos).magnitude > 14f || w.m_rng.NextDouble() > 0.6) continue;
                w.Chiacchiera?.Lascia(w);
                w.m_pauseUntil = Time.time + 5f + (float)w.m_rng.NextDouble() * 5f;
                w.m_dest = null;
                w.Stand();
                p.IsTalking = false;
                Vector3 to = Flat(pos - p.transform.position);
                p.VoltaVerso(to);
                p.Guarda(a != null ? a.transform : b.transform, 6f);
                p.Gesto("Guarda");
            }
        }

        static readonly float[] s_fleeAngles = { 0f, 30f, -30f, 60f, -60f, 90f, -90f };

        void Update()
        {
            if (m_ped == null) return;
            if (m_ped.Health <= 0 || m_ped.IsInVehicle) return;

            // colpito: scappa lontano dal giocatore
            if (m_ped.Health < m_lastHealth - 0.5f)
            {
                var attacker = m_ped.LastAttacker != null ? m_ped.LastAttacker : Ped.Instance;
                PanicFrom(attacker != null ? attacker.transform.position : transform.position - transform.forward, 12f);
                m_coverUntil = 0f;
            }
            if (Time.time < m_coverUntil) { Stand(); return; }
            m_lastHealth = m_ped.Health;
            if (Scenetta != null && Scenetta.Segui(this)) return;      // seduto, a spazzare, a suonare, nei campi

            // schivata e protesta se un'auto veloce sfiora il pedone
            if (Time.time >= m_nextCarCheck)
            {
                m_nextCarCheck = Time.time + 0.35f;
                for (int i = 0; i < Car.All.Count; i++)
                {
                    var car = Car.All[i];
                    float spd = car != null ? car.Speed : 0f;
                    if (car == null || car.IsWrecked || Mathf.Abs(spd) < 4.5f) continue;
                    Vector3 rel = transform.position - car.transform.position;
                    rel.y = 0f;
                    // direzione in cui si muove davvero (anche in retromarcia), e zona lunga quanto il mezzo + 0,7 s di corsa
                    Vector3 vdir = car.transform.forward * Mathf.Sign(spd); vdir.y = 0f; vdir.Normalize();
                    Vector3 side = Vector3.Cross(Vector3.up, vdir);
                    float ahead = Vector3.Dot(vdir, rel), lat = Vector3.Dot(side, rel);
                    float halfLen = car.BodySize.z * 0.5f;
                    if (ahead > -halfLen && ahead < halfLen + 1.5f + Mathf.Abs(spd) * 0.7f && Mathf.Abs(lat) < car.HalfWidth + 1.3f)
                    {
                        if (lat < 0f) side = -side;
                        m_dest = transform.position + side * 6f;
                        m_giveUpAt = Time.time + 2.2f;   // altrimenti una meta scaduta cancella subito la schivata
                        m_fleeUntil = Mathf.Max(m_fleeUntil, Time.time + 2.2f);
                        if (Time.time - m_lastNearMissAt > 6f)
                        {
                            m_lastNearMissAt = Time.time;
                            SalentoChatter.SayNearMiss(transform);
                        }
                        break;
                    }
                }
            }

            bool fleeing = Time.time < m_fleeUntil;
            Bada(fleeing);
            bool alRiparo = Piove(fleeing);
            if (Assiste(fleeing) || alRiparo) return;

            if (Chiacchiera != null)
            {
                if (!fleeing) { Chiacchiera.Segui(this); return; }
                Chiacchiera.Lascia(this);
            }

            if (!fleeing && Time.time < m_pauseUntil)
            {
                Stand();
                return;
            }

            if (!fleeing && Cane != null && Cane.Aspetta) { m_giveUpAt += Time.deltaTime; Stand(); return; }      // il cane annusa

            if (m_dest == null || Time.time > m_giveUpAt || Flat(m_dest.Value - transform.position).magnitude < 1.5f)
            {
                if (m_dest != null && !fleeing && !SiBagna && m_rng.NextDouble() < 0.35)
                {
                    // si ferma un po': se passa qualcuno che conosce ci parla, se no telefono, braccia conserte, sigaretta, o guarda in giro
                    bool arrivato = Flat(m_dest.Value - transform.position).magnitude < 1.5f;
                    m_pauseUntil = Time.time + 3f + (float)m_rng.NextDouble() * 6f;
                    double r = m_rng.NextDouble();
                    m_ped.IsTalking = false;
                    m_dest = null;
                    Stand();
                    if (r < 0.5 && arrivato && Chiacchiera.Incontra(this, PedestrianManager.Passanti, m_lungo)) return;
                    if (r < 0.8) {
                        if (!m_ped.DestraLibera) return;                          // ha la spesa o il bastone
                        m_ped.Gesto(ColOmbrello ? s_pose[0] : s_pose[m_rng.Next(s_pose.Length)]);      // con l'ombrello in mano, al massimo telefona
                    }
                    return;
                }
                PickDestination();
            }

            m_ped.IsTalking = false;
            Vector3 dir = m_dest.HasValue ? Scansa(m_ped.PathDirection(m_dest.Value)) : Vector3.zero;
            bool fretta = !fleeing && SiBagna;
            m_ped.IsWalkOn = !fleeing && !fretta;
            m_ped.IsRunOn = fleeing || fretta;
            if (fretta) m_ped.Frena(Trotta);
            m_ped.Movement = dir;
            m_ped.Heading = Vector3.zero;
        }

        /// <summary>Appena nato: chi ha fatto la spesa ha la busta, chi cammina da vecchio spesso ha il bastone.</summary>
        internal void PortaQualcosa(System.Random rng)
        {
            float ora = SalentoAtmosphere.Instance != null ? SalentoAtmosphere.Instance.Hours : 12f;
            string passo = m_ped.Andatura?.id;
            if ((passo == "vecchio" && rng.NextDouble() < 0.45) || (passo == "zoppo" && rng.NextDouble() < 0.7)) { Arnese.Dai(m_ped, ArneseConti.Cosa.Bastone); return; }
            if (passo != "manidietro" && passo != "telefono" && passo != "tasche" && Guinzaglio.Esce(rng, ora)) { Guinzaglio.Dai(this, rng); return; }
            bool spesa = (ora > 8f && ora < 13.3f) || (ora > 17f && ora < 20.7f);
            if (!spesa || passo == "manidietro" || passo == "telefono" || passo == "tasche" || rng.NextDouble() > (m_ped.Donna ? 0.2 : 0.1)) return;
            Arnese.Dai(m_ped, ArneseConti.Cosa.Busta, false, rng.NextDouble() < 0.6 ? "busta_1" : "busta_2");
        }

        void MollaLaSpesa() { if (TryGetComponent<Arnese>(out var a) && a.InMano && Cane == null) a.Molla(); }

        /// <summary>Finito di parlare: un attimo, e si rimette in cammino.</summary>
        public void Riparte(float fra)
        {
            m_dest = null;
            m_pauseUntil = Time.time + fra;
        }

        public void Stand()
        {
            m_ped.IsWalkOn = false;
            m_ped.IsRunOn = false;
            m_ped.Movement = Vector3.zero;
        }

        void PickDestination()
        {
            var net = TrafficManager.Network;
            Vector3 here = transform.position;
            m_lungo = Vector3.zero;
            var local = PedestrianManager.LocalSidewalks;
            if (net != null && local.Count > 0)
            {
                // fra tre mete possibili quella più vicina a chi gioca: così la gente passa dove si guarda
                int viste = 0;
                float meno = float.MaxValue;
                for (int i = 0; i < 30 && viste < 3; i++)
                {
                    var sw = net.sidewalks[PedestrianManager.Pesca(m_rng)];
                    float d = Flat(sw.pos - here).magnitude;
                    if (d < 12f || d > 70f) continue;
                    viste++;
                    float da = Flat(sw.pos - PedestrianManager.Attorno).sqrMagnitude;
                    if (da >= meno) continue;
                    meno = da;
                    Vector3 side = Vector3.Cross(Vector3.up, sw.dir) * (m_rng.NextDouble() < 0.5 ? -1f : 1f);
                    m_dest = Rilievo.A(sw.pos + side * (sw.halfWidth + 1.1f));
                    m_lungo = Flat(sw.dir);
                    m_giveUpAt = Time.time + 45f;
                }
                if (viste > 0) return;
            }
            // niente marciapiedi vicini: due passi a caso, ma non in mare né dentro un muro
            var world = SalentoWorld.Instance;
            for (int i = 0; i < 8; i++)
            {
                Vector3 dir = Quaternion.Euler(0, (float)m_rng.NextDouble() * 360f, 0) * Vector3.forward;
                Vector3 p = Rilievo.A(here + dir * 15f);
                if (world != null && !world.IsOnLand(p)) continue;
                if (Physics.Raycast(here + Vector3.up, dir, 15f, ~0, QueryTriggerInteraction.Ignore)) continue;
                m_dest = p;
                m_giveUpAt = Time.time + 20f;
                return;
            }
            m_dest = null;                                // resta dov'è e riprova più tardi
            m_pauseUntil = Time.time + 4f;
        }

        static Vector3 Flat(Vector3 v) { v.y = 0; return v; }
    }
}
