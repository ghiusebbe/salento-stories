using System.Collections.Generic;
using Salento.Missions;
using Salento.Core;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Gestore del traffico stradale: genera e rimuove auto guidate da VehicleAI lungo la rete stradale
    /// (vie vere dei paesi + statali/provinciali) con guidatori e personalità randomizzati.
    /// </summary>
    public class TrafficManager : MonoBehaviour
    {
        public int maxCars = 16;
        public float spawnMin = 65f, spawnMax = 240f, despawnDistance = 330f;
        public float checkInterval = 1.0f;
        public bool soloInPaese;        // nella Gym: solo sulle vie del paesino, non sul viale e sull'anello
        public int[] driverModels = { 7, 14, 15, 17, 20, 23, 29, 32, 33, 34, 43, 44, 46, 47, 48, 57, 58, 59, 60, 72, 98, 128, 132, 133, 158, 161, 184, 185, 202, 206 };

        public static RoadNetwork Network { get; private set; }

        /// <summary>Il prossimo mezzo che nasce nel traffico è questo, poi torna a 0 (AutoSuCommissione: l'auto cercata deve passare davvero).</summary>
        public static int Chiesto;

        readonly List<TrafficDriver> m_cars = new List<TrafficDriver>();
        readonly System.Random m_rng = new System.Random(4242);
        float m_nextCheck, m_soccorsoAlle = -1f;    // da che ora può passare il prossimo mezzo di soccorso
        const float SoccorsoMin = 60f, SoccorsoMax = 170f;

        // quanto traffico porta ogni nodo: che via è e che cosa c'è attorno (Affluenza.cs). Il posto non cambia e si tiene, l'ora sì
        readonly Dictionary<int, Affluenza.Posto> m_posti = new Dictionary<int, Affluenza.Posto>();
        Affluenza.Posto m_adesso;
        System.Func<RoadNetwork.Node, float> m_peso;
        float m_luogo = 1f, m_luogoAlle;
        const float ViaPiena = 0.85f;       // peso medio delle vie dove girano tutte le auto possibili

        float Peso(RoadNetwork.Node n)
        {
            if (!m_posti.TryGetValue(n.id, out var posto))
                m_posti[n.id] = posto = n.inTown ? Affluenza.Attorno(new Vector2(n.pos.x, n.pos.z), "", false, false, null) : default;
            float max = 0f;
            foreach (var e in n.edges)
                if (!e.contromano && !e.cieca) max = Mathf.Max(max, Affluenza.Auto(posto, m_adesso, e.priority, e.ztl));
            return max;
        }

        /// <summary>Da 0 a 1: quanto traffico c'è da queste parti. Sul viale tutto, fra i vicoli o su una stradina di campagna poco.</summary>
        float Luogo(Vector3 focus)
        {
            float somma = 0f, quadrati = 0f;
            foreach (int id in Network.Near(focus, 200f))
            {
                float w = Peso(Network.nodes[id]);
                somma += w;
                quadrati += w * w;
            }
            return somma > 0f ? Mathf.Pow(Mathf.Clamp01(quadrati / somma / ViaPiena), 0.7f) : 0f;
        }

        void Update()
        {
            var world = SalentoWorld.Instance;
            if (world == null || !world.IsBuilt) return;
            if (Network == null) Network = RoadNetwork.Build(world);
            if (Time.time < m_nextCheck) return;
            m_nextCheck = Time.time + checkInterval;

            var ped = Ped.Instance;
            if (ped == null) return;
            Vector3 focus = ped.transform.position;

            // via le auto lontane o finite fuori servizio
            for (int i = m_cars.Count - 1; i >= 0; i--)
            {
                var car = m_cars[i];
                if (car == null || car.Vehicle == null) { m_cars.RemoveAt(i); continue; }
                bool takenByPlayer = ped.CurrentVehicle == car.Vehicle;
                if (takenByPlayer) { ParkedVehicles.Abbandonata(car.Vehicle); car.Release(); m_cars.RemoveAt(i); continue; }
                // oltre 420 m anche se è nell'inquadratura: se no le auto lontane dietro alle case restavano, e vicino non ne nascevano
                float dist = Vector3.Distance(car.transform.position, focus);
                if (dist > despawnDistance && (dist > 420f || !IsVisible(car.transform.position)))
                {
                    car.DestroyCar();
                    m_cars.RemoveAt(i);
                }
            }

            // di notte e nella controra gira meno gente: quelle in più spariscono lontano da chi gioca
            int quante = maxCars;
            if (!soloInPaese && SalentoAtmosphere.Instance != null)
            {
                float ora = SalentoAtmosphere.Instance.Hours;
                if (!Affluenza.Pronta(world)) m_peso = null;
                else if (m_peso == null || Time.time >= m_luogoAlle)
                {
                    m_peso = m_peso ?? Peso;
                    m_luogoAlle = Time.time + 3f;
                    m_adesso = Affluenza.Ora(ora);
                    m_luogo = Luogo(focus);
                }
                quante = Mathf.Clamp(Mathf.RoundToInt(maxCars * Precedenze.Traffico(ora) * m_luogo), Mathf.Min(1, maxCars), maxCars);
            }
            for (int i = m_cars.Count - 1; i >= 0 && m_cars.Count > quante + 1; i--)
                if (Vector3.Distance(m_cars[i].transform.position, focus) > 130f && !IsVisible(m_cars[i].transform.position))
                {
                    m_cars[i].DestroyCar();
                    m_cars.RemoveAt(i);
                    break;
                }

            // nuove auto, una per volta, fuori dallo sguardo
            if (m_cars.Count < quante + (Chiesto > 0 ? 1 : 0))
                TrySpawn(focus);
        }

        void TrySpawn(Vector3 focus)
        {
            var net = Network;
            for (int attempt = 0; attempt < 12; attempt++)
            {
                int from = net.RandomNodeAround(focus, spawnMin, spawnMax, m_rng, m_peso);
                if (from < 0) return;
                var node = net.nodes[from];
                if (IsVisible(node.pos) && Vector3.Distance(node.pos, focus) < 160f) continue;
                var edge = node.edges[m_rng.Next(node.edges.Count)];
                // a un incrocio fra il viale e un vicolo, quasi sempre sul viale
                if (m_peso != null && m_rng.NextDouble() * m_peso(node) > Affluenza.Auto(m_posti[from], m_adesso, edge.priority, edge.ztl)) continue;
                if (edge.contromano || edge.cieca || (m_peso == null && edge.ztl && m_rng.NextDouble() < 0.7)) continue;
                if (soloInPaese && (!node.inTown || net.nodes[edge.to].edges.Exists(e => !net.nodes[e.to].inTown))) continue;      // né fuori, né sul punto di uscirne
                Vector3 dir = net.nodes[edge.to].pos - node.pos;
                dir.y = 0;
                if (dir.sqrMagnitude < 4f) continue;
                Vector3 right = Vector3.Cross(Vector3.up, dir.normalized);
                // Car.Create alza già di 0.3 m: niente salto di un metro all'arrivo
                Vector3 pos = Rilievo.A(node.pos + right * VehicleAI.Corsia(edge));
                if (!SalentoWorld.Instance.IsOnLand(pos)) continue;
                int soccorso = Chiesto > 0 || edge.width < 5f || !ToccaAlSoccorso() ? 0 : VehicleCatalog.MezzoDiSoccorso(m_rng);
                int model = Chiesto > 0 ? Chiesto : soccorso > 0 ? soccorso : VehicleCatalog.RandomParkedModel(m_rng, 410);
                if (!FitsAt(model, pos, Quaternion.LookRotation(dir)) || ArrivaQualcuno(pos, dir.normalized)) continue;
                if (Crea(model, from, edge.to, pos, Quaternion.LookRotation(dir)) != null) Chiesto = 0;
                return;
            }
        }

        /// <summary>Sta arrivando un'auto del traffico, o chi gioca, che se la troverebbe ferma davanti?</summary>
        bool ArrivaQualcuno(Vector3 pos, Vector3 dir)
        {
            foreach (var c in m_cars)
                if (c != null && c.Vehicle != null && c.Vehicle.RigidBody != null && Precedenze.TagliaLaStrada(pos, dir, c.transform.position, c.Vehicle.RigidBody.linearVelocity)) return true;
            var sua = Ped.Instance != null ? Ped.Instance.CurrentVehicle : null;
            return sua != null && sua.RigidBody != null && Precedenze.TagliaLaStrada(pos, dir, sua.transform.position, sua.RigidBody.linearVelocity);
        }

        /// <summary>Un mezzo col suo guidatore, già in marcia sulla via da -> a. Quelli di soccorso partono con l'equipaggio e i lampeggianti accesi.
        /// Null se non si è potuto creare.</summary>
        public TrafficDriver Crea(int model, int da, int a, Vector3 pos, Quaternion rot)
        {
            try
            {
                var v = Car.Create(model, pos, rot);
                var voce = VehicleCatalog.GetEntry(model);
                bool soccorso = voce != null && voce.soccorso > 0;
                int driverModel = soccorso && voce.equipaggio != null && voce.equipaggio.Length > 0 ? voce.equipaggio[0]
                    : CharacterCatalog.PickDriverModel(m_rng, driverModels);
                var driver = Ped.Spawn(driverModel, pos + rot * Vector3.right * 3f, Quaternion.identity, m_rng.Next());
                driver.EnterVehicle(v);

                var td = v.gameObject.AddComponent<TrafficDriver>();
                td.Init(Network, da, a, driver, VehicleAI.DriverProfile.Random(m_rng), m_rng.Next());
                m_cars.Add(td);
                // ogni tanto non è solo: uno accanto, ma solo dove si vede dentro
                if (!soccorso && v.VedeAccanto && m_rng.Next(100) < InDue && Accompagnati() < InDueMax)
                    InViaggio.DiPassaggio(v, CharacterCatalog.PickPedestrianModel(m_rng, driverModels), m_rng.Next());
                if (soccorso)
                {
                    v.gameObject.AddComponent<MezzoSoccorso>().Prepara(voce, driver);
                    m_soccorsoAlle = Time.time + Mathf.Lerp(SoccorsoMin, SoccorsoMax, (float)m_rng.NextDouble());
                }
                return td;
            }
            catch (System.Exception e)
            {
                Debug.LogWarning("[Salento] Traffico: auto non creata: " + e.Message);
                return null;
            }
        }

        const int InDue = 35, InDueMax = 5;      // auto su cento con qualcuno accanto a chi guida, e quante insieme al massimo

        static int Accompagnati()
        {
            int n = 0;
            foreach (var p in Ped.All) if (p != null && p.DaPasseggero) n++;
            return n;
        }

        /// <summary>Uno per volta, e mai due di fila: un'ambulanza ogni tanto si nota, un corteo no.</summary>
        bool ToccaAlSoccorso()
        {
            if (m_soccorsoAlle < 0f) m_soccorsoAlle = Time.time + SoccorsoMin * 0.5f;
            if (Time.time < m_soccorsoAlle) return false;
            foreach (var m in MezzoSoccorso.Tutti) if (m.Car != null && m.Car.Driver == m.Autista) return false;
            return true;
        }

        /// <summary>Via tutte le auto del traffico, subito.</summary>
        public void Svuota()
        {
            foreach (var car in m_cars) if (car != null) car.DestroyCar();
            m_cars.Clear();
        }

        void OnDestroy() { Network = null; Chiesto = 0; }   // statica: non deve sopravvivere al mondo che l'ha costruita

        /// <summary>C'è posto per questo modello (bus e camion sono ben più lunghi di un'utilitaria)?</summary>
        public static bool FitsAt(int model, Vector3 pos, Quaternion rot)
        {
            var size = VehicleSpec.For(VehicleCatalog.GetKind(model), model).size;
            Vector3 half = new Vector3(size.x * 0.5f + 0.2f, size.y * 0.5f, size.z * 0.5f + 0.3f);
            return !Physics.CheckBox(pos + Vector3.up * (half.y + 0.35f), half, rot, ~0, QueryTriggerInteraction.Ignore);
        }

        /// <summary>Da dove far spuntare un'auto che cerca qualcuno: una via fra min e max metri, verso di lui e dove non sta guardando.
        /// da e a sono i capi della via; falso se in pochi tentativi non si trova posto.</summary>
        public static bool ArrivaDa(Vector3 chi, float min, float max, int model, System.Random rng, out int da, out int a, out Vector3 pos, out Quaternion rot)
        {
            da = a = -1; pos = Vector3.zero; rot = Quaternion.identity;
            var net = Network;
            if (net == null) return false;
            for (int prova = 0; prova < 8; prova++)
            {
                da = net.RandomNodeAround(chi, min, max, rng);
                if (da < 0) return false;
                var node = net.nodes[da];
                if (node.edges.Count == 0) continue;

                // fra le vie che partono di lì, quella che punta più verso di lui
                float meglio = -2f;
                Vector3 verso = (chi - node.pos).normalized;
                foreach (var e in node.edges)
                {
                    float dot = Vector3.Dot((net.nodes[e.to].pos - node.pos).normalized, verso);
                    if (dot > meglio) { meglio = dot; a = e.to; }
                }
                Vector3 dir = net.nodes[a].pos - node.pos;
                dir.y = 0f;
                if (dir.sqrMagnitude < 4f) continue;
                dir.Normalize();
                pos = Rilievo.A(node.pos + Vector3.Cross(Vector3.up, dir) * 1.8f);
                rot = Quaternion.LookRotation(dir);
                if (!IsVisible(pos) && SalentoWorld.Instance.IsOnLand(pos) && FitsAt(model, pos, rot)) return true;
            }
            return false;
        }

        /// <summary>Rotazione di un'auto ferma in p, messa nel senso della via più vicina (entro 40 m); 'altrimenti' se non ce n'è.</summary>
        public static Quaternion LungoLaVia(Vector3 p, Quaternion altrimenti)
        {
            var net = Network;
            if (net == null) return altrimenti;
            float bestD = float.MaxValue;
            Vector3 best = Vector3.zero;
            foreach (int id in net.Near(p, 150f))   // largo: conta la distanza dal tratto, e un tratto lungo ha i capi lontani
            {
                var n = net.nodes[id];
                Vector3 a = n.pos; a.y = 0f;
                foreach (var e in n.edges)
                {
                    Vector3 b = net.nodes[e.to].pos; b.y = 0f;
                    Vector3 ab = b - a;
                    float len2 = ab.sqrMagnitude;
                    if (len2 < 1f) continue;
                    // distanza in piano dal tratto, non dal nodo: una via lunga ha i nodi lontani
                    Vector3 q = new Vector3(p.x, 0f, p.z);
                    float d = (a + ab * Mathf.Clamp01(Vector3.Dot(q - a, ab) / len2) - q).sqrMagnitude;
                    if (d < bestD) { bestD = d; best = e.contromano ? -ab : ab; }   // senso unico: nel verso giusto
                }
            }
            return bestD <= 40f * 40f ? Quaternion.LookRotation(best) : altrimenti;
        }

        /// <summary>Inquadrato e senza niente in mezzo: lì un'auto non deve comparire dal nulla.</summary>
        public static bool InVista(Vector3 p)
        {
            var cam = Camera.main;
            return cam != null && IsVisible(p)
                && !Physics.Linecast(cam.transform.position, p + Vector3.up * 1.5f, ~0, QueryTriggerInteraction.Ignore);
        }

        public static bool IsVisible(Vector3 p)
        {
            var cam = Camera.main;
            if (cam == null) return false;
            Vector3 v = cam.WorldToViewportPoint(p + Vector3.up);
            return v.z > 0 && v.x > -0.1f && v.x < 1.1f && v.y > -0.1f && v.y < 1.1f;
        }
    }

    /// <summary>
    /// Wrapper retrocompatibile del traffico civile: delega tutta la guida al componente modulare VehicleAI.
    /// </summary>
    public class TrafficDriver : MonoBehaviour
    {
        public Car Vehicle => AI != null ? AI.Vehicle : GetComponent<Car>();
        public VehicleAI AI { get; private set; }

        public static float LaneOffset(float roadWidth) => VehicleAI.LaneOffset(roadWidth);

        public void Init(RoadNetwork net, int from, int to, Ped driver)
            => Init(net, from, to, driver, VehicleAI.DriverProfile.Default, 0);

        public void Init(RoadNetwork net, int from, int to, Ped driver, VehicleAI.DriverProfile profile, int seed)
        {
            AI = GetComponent<VehicleAI>() ?? gameObject.AddComponent<VehicleAI>();
            AI.InitTraffic(net, from, to, driver, profile, seed);
        }

        public void Release()
        {
            if (AI != null) AI.Release();
            Destroy(this);
        }

        public void DestroyCar()
        {
            if (AI != null) AI.DestroyCar();
            else Destroy(gameObject);
        }
    }
}
