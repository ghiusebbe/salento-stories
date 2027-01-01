using System.Collections.Generic;
using System.Linq;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Rete stradale per traffico, IA veicoli e pedoni: nodi agli incroci/curve, archi con velocità,
    /// larghezza e priorità stradale (statale/primary > secondary > residential). Agli incroci passano insieme
    /// quelli che non si tagliano la strada, con le precedenze di Precedenze.cs.
    /// </summary>
    public class RoadNetwork
    {
        public struct Edge
        {
            public int to;
            public float speed;
            public float width;
            public int priority; // 3 = statale/primary, 2 = provinciale/secondary, 1 = residential, 0 = living_street
            public bool unico;      // via a senso unico
            public bool contromano; // il verso vietato: lo usa solo chi insegue o non ha altre uscite
            public bool ztl;        // zona a traffico limitato
            public bool rotatoria;  // l'anello di una rotatoria: chi ci gira ha la precedenza
            public bool cieca;      // di là non si esce più (vicolo cieco, o senso unico tagliato al bordo del paese)
        }

        public class Node
        {
            public int id;
            public Vector3 pos;
            public bool inTown;
            public bool ponte;   // su un cavalcavia: sotto, a terra, c'è un'altra strada
            public readonly List<Edge> edges = new List<Edge>();

            // chi sta passando l'incrocio e chi sta per arrivarci (Passa e Annuncia)
            internal readonly List<Precedenze.Manovra> passaggi = new List<Precedenze.Manovra>(), arrivi = new List<Precedenze.Manovra>();

            /// <summary>Quante vie ci si incontrano, contando anche quelle a senso unico da cui si arriva soltanto (0 = non contate).</summary>
            internal int vie;
            public bool IsIntersection => (vie > 0 ? vie : edges.Count) > 2;

            /// <summary>Una curva dove in due non ci si passa (un gomito, o una piega in una via stretta).</summary>
            internal bool strettoia;
            /// <summary>Si passa solo dopo averlo chiesto: incroci e strettoie.</summary>
            public bool ATurno => strettoia || IsIntersection;
        }

        public readonly List<Node> nodes = new List<Node>();
        /// <summary>Punti sul bordo delle vie dei paesi, per i pedoni: posizione e direzione della via.</summary>
        public readonly List<(Vector3 pos, Vector3 dir, float halfWidth, OsmWay via)> sidewalks = new List<(Vector3, Vector3, float, OsmWay)>();
        readonly HashSet<(int, int, int)> m_svolte = new HashSet<(int, int, int)>();   // vietate: da, incrocio, a

        readonly Dictionary<Vector2Int, int> m_byKey = new Dictionary<Vector2Int, int>();
        readonly Dictionary<Vector2Int, List<int>> m_grid = new Dictionary<Vector2Int, List<int>>();
        readonly List<int> m_randBuf = new List<int>(64);
        const float GridCell = 50f;
        const float TempoMassimo = 9f;       // nessuno tiene un incrocio più di così

        static readonly HashSet<string> Drivable = new HashSet<string>
        {
            "trunk", "primary", "secondary", "tertiary", "unclassified", "residential", "living_street",
            "trunk_link", "primary_link", "secondary_link", "tertiary_link",
        };

        /// <summary>Un tipo di via di OSM dove passano le auto.</summary>
        public static bool Carrabile(string kind) => Drivable.Contains(kind);

        static float TownSpeed(string kind) =>
            kind.StartsWith("primary") || kind.StartsWith("trunk") ? 13f :
            kind.StartsWith("secondary") || kind.StartsWith("tertiary") ? 11f :
            kind == "living_street" ? 5f : 8f; // m/s (8 m/s ≈ 30 km/h)

        static int TownPriority(string kind) =>
            kind.StartsWith("primary") || kind.StartsWith("trunk") ? 3 :
            kind.StartsWith("secondary") || kind.StartsWith("tertiary") ? 2 :
            kind == "living_street" ? 0 : 1;

        public static RoadNetwork Build(SalentoWorld world)
        {
            var net = new RoadNetwork();

            // 1) Vie dei paesi (filtrando eventuali moli/punti finiti in acqua e superstrade dai marciapiedi)
            foreach (var town in world.Data.towns)
            {
                if (!world.TryGetOsmTown(town.id, out var osm)) continue;
                Vector3 c = world.TownCenter(town);
                Vector2 shift = world.Projection.RealMetersBetween(town.lat, town.lon, osm.centerLat, osm.centerLon);
                foreach (var way in osm.ways)
                {
                    if (way.points.Count < 4) continue;
                    var pts = new List<Vector3>(way.points.Count / 2);
                    for (int i = 0; i + 1 < way.points.Count; i += 2)
                        pts.Add(c + new Vector3(way.points[i] + shift.x, 0, way.points[i + 1] + shift.y));

                    bool goodSidewalk = way.kind != "rail" && way.kind != "track"
                        && !way.kind.StartsWith("trunk") && !way.kind.StartsWith("primary");
                    if (goodSidewalk)
                    {
                        for (int i = 0; i < pts.Count - 1; i++)
                        {
                            Vector3 d = pts[i + 1] - pts[i];
                            float len = d.magnitude;
                            if (len < 3f) continue;
                            Vector3 dir = d / len;
                            for (float t = 0; t < len; t += 12f)
                            {
                                Vector3 sp = pts[i] + dir * t;
                                if (world.IsOnLand(sp))
                                    net.sidewalks.Add((Rilievo.A(sp), dir, way.width * 0.5f, way));
                            }
                        }
                    }

                    if (!Drivable.Contains(way.kind)) continue;
                    if (way.piazza != 0)
                    {
                        for (int i = 0; i + 3 < way.attraversa.Count; i += 4)
                            net.AddPolyline(world, new List<Vector3> { c + new Vector3(way.attraversa[i] + shift.x, 0, way.attraversa[i + 1] + shift.y),
                                c + new Vector3(way.attraversa[i + 2] + shift.x, 0, way.attraversa[i + 3] + shift.y) }, 5f, 6f, 0, true);
                        continue;
                    }
                    if (way.senso < 0) pts.Reverse();
                    float v = TownSpeed(way.kind);
                    if (way.limite > 0) v = way.limite <= 50 ? Mathf.Min(v, way.limite / 3.6f) : Mathf.Min(way.limite / 3.6f, 20f);
                    net.AddPolyline(world, pts, v, way.width - way.stalli, TownPriority(way.kind), true, false, way.senso != 0, way.ztl != 0);
                }
                // sotto i viadotti la via continua; i capi stanno a un palmo dal fianco: non ci nasce nessuno
                foreach (var w in osm.sottovie)
                {
                    if (!Drivable.Contains(w.kind)) continue;
                    var pts = new List<Vector3>();
                    for (int i = 0; i + 1 < w.points.Count; i += 2) pts.Add(c + new Vector3(w.points[i] + shift.x, 0, w.points[i + 1] + shift.y));
                    if (w.senso < 0) pts.Reverse();
                    float v = TownSpeed(w.kind);
                    if (w.limite > 0) v = Mathf.Min(v, w.limite / 3.6f);
                    net.AddPolyline(world, new List<Vector3> { pts[0], pts[pts.Count - 1] }, v, w.width, TownPriority(w.kind), true, false, w.senso != 0);
                    foreach (var p in new[] { pts[0], pts[pts.Count - 1] }) net.nodes[net.NodeAt(p, true)].ponte = true;
                }
                var sv = osm.svolte;
                for (int i = 0; i + 5 < sv.Count; i += 6)
                {
                    int N(int k) => net.m_byKey.TryGetValue(Chiave(c + new Vector3(sv[k] + shift.x, 0f, sv[k + 1] + shift.y)), out int id) ? id : -1;
                    net.m_svolte.Add((N(i), N(i + 2), N(i + 4)));
                }
            }

            // 2) Strade extraurbane: tratti fuori dai paesi, agganciati solo se sicuri e su terraferma
            foreach (var piece in world.DrivablePieces)
            {
                var road = piece.road;
                var line = Confine.FinoAlCantiere(road, piece.line);      // oltre i lavori in corso non ci va nessuno
                if (line == null || line.Count < 2) continue;
                if (road.kind == "superstrada")
                {
                    // una linea per senso di marcia, unite solo ai capi
                    foreach (var l in new[] { line, new List<Vector3>(Enumerable.Reverse(line)) })
                    {
                        var corsia = Superstrada.Accanto(l, Superstrada.Asse);
                        corsia.Insert(0, l[0]); corsia.Add(l[l.Count - 1]);
                        net.AddPolyline(world, corsia, 25f, Superstrada.Corsie, 3, false, true);
                    }
                    continue;
                }
                if (road.kind == "rampa")
                {
                    foreach (var (l, _, _) in Rotatorie.Spezza(line))
                    {
                        net.AddPolyline(world, l, 12f, road.width, 1, false, true);
                        net.AgganciaRampa(l);
                    }
                    continue;
                }
                float speed = road.kind == "statale" ? 20f : road.kind == "sterrata" ? 9f : 16f;
                int priority = road.kind == "statale" ? 3 : road.kind == "sterrata" ? 1 : 2;
                foreach (var (l, daRotatoria, aRotatoria) in Rotatorie.Spezza(line))
                {
                    net.AddPolyline(world, Superstrada.Accanto(l, 0f), speed, road.width, priority, false);   // un nodo ogni 100 m almeno: lì nasce il traffico
                    if (Gym.Attiva) continue;       // lì le strade finiscono dove le ha disegnate chi le ha fatte: il paesino ha già i suoi punti in comune
                    if (!daRotatoria) net.LinkEndToTown(world, l[0], 90f);
                    if (!aRotatoria) net.LinkEndToTown(world, l[l.Count - 1], 90f);
                }
            }
            // le rotatorie fra i paesi: si gira in un verso solo, e ogni braccio ha la corsia che entra e quella che esce
            foreach (var c in Rotatorie.Corsie())
                net.AddPolyline(world, c.punti, c.velocita, c.larga, 2, false, true, c.inMezzo);

            foreach (var p in world.Ponti)
            {
                var l = Superstrada.Accanto(p.line, 0f);
                float tot = Superstrada.Lunga(l), s = 0f;
                for (int i = 0; i < l.Count; i++)
                {
                    if (i > 0) s += Vector3.Distance(l[i - 1], l[i]);
                    if (Mathf.Abs(s - p.s) < p.mezza + Superstrada.Salita(tot, p.s, p.mezza)) net.nodes[net.NodeAt(l[i], false)].ponte = true;
                }
            }
            net.SegnaCieche();
            net.ContaVie();
            net.SegnaRotatorie();
            net.SegnaStrettoie();
            Debug.Log($"[Salento] Rete stradale: {net.nodes.Count} nodi, {net.sidewalks.Count} punti di marciapiede");
            return net;
        }

        public bool TryGetEdge(int from, int to, out Edge edge)
        {
            if (from >= 0 && from < nodes.Count)
            {
                var edges = nodes[from].edges;
                for (int i = 0; i < edges.Count; i++)
                {
                    if (edges[i].to == to) { edge = edges[i]; return true; }
                }
            }
            edge = default;
            return false;
        }

        /// <summary>
        /// Sceglie il nodo successivo con preferenza realistica per proseguire dritto e su strade di pari/maggiore
        /// priorità (non fa mai inversione a U accidentale finché esiste un'uscita alternativa). Rispetta sensi unici e svolte
        /// vietate, e in zona a traffico limitato entra di rado.
        /// </summary>
        public int PickNextNode(int prev, int cur, System.Random rng)
        {
            if (cur < 0 || cur >= nodes.Count) return 0;
            var node = nodes[cur];
            if (node.edges.Count == 0) return cur;
            if (node.edges.Count == 1) return node.edges[0].to; // vicolo cieco: inversione

            Vector3 inDir = prev >= 0 && prev < nodes.Count ? (node.pos - nodes[prev].pos) : Vector3.forward;
            inDir.y = 0;
            if (inDir.sqrMagnitude > 0.001f) inDir.Normalize();

            bool giaInZtl = TryGetEdge(prev, cur, out var da) && da.ztl;
            float totalW = 0f;
            int chosen = -1, indietro = -1, altro = -1;
            for (int i = 0; i < node.edges.Count; i++)
            {
                var e = node.edges[i];
                if (e.to == prev) { if (!e.contromano) indietro = prev; continue; }
                if (e.contromano || m_svolte.Contains((prev, cur, e.to))) { altro = e.to; continue; }
                if (chosen < 0) chosen = e.to; // primo ramo valido: garantisce di non tornare indietro su Random.value == 1
                Vector3 outDir = nodes[e.to].pos - node.pos;
                outDir.y = 0;
                float align = outDir.sqrMagnitude > 0.001f ? Vector3.Dot(inDir, outDir.normalized) : 0f;
                float w = Mathf.Lerp(0.35f, 3.2f, (align + 1f) * 0.5f) * (0.7f + e.priority * 0.55f);
                bool vicoli = da.width < 5f && e.width < 5f && Vector3.Cross(inDir, outDir).y > 0f;      // a destra, da un vicolo a un altro: oltre l'angolo retto non ci si sta
                if (align < (vicoli ? -0.08f : -0.4f)) w *= 0.02f;   // quasi un'inversione (il ramo accanto di uno sbocco a due corsie): non ci si gira
                if (e.ztl && !giaInZtl) w *= 0.12f;
                if (e.cieca) w *= 0.0001f;   // solo se non c'è altro
                totalW += w;
                float roll = rng == null ? (Random.value * 0.9999f) : (float)rng.NextDouble();
                if (roll * totalW < w) chosen = e.to;
            }
            return chosen >= 0 ? chosen : indietro >= 0 ? indietro : altro >= 0 ? altro : node.edges[0].to;
        }

        /// <summary>L'unico nodo dove si può andare da 'cur' arrivando da 'prev', o -1 se c'è da scegliere (o è un vicolo cieco).</summary>
        public int UnicaUscita(int prev, int cur)
        {
            int sola = -1;
            var vie = nodes[cur].edges;
            for (int i = 0; i < vie.Count; i++)
            {
                var e = vie[i];
                if (e.to == prev || e.contromano || e.cieca || m_svolte.Contains((prev, cur, e.to))) continue;
                if (sola >= 0) return -1;
                sola = e.to;
            }
            return sola;
        }

        // ---- chi passa agli incroci (le regole sono in Precedenze.cs)

        /// <summary>Da che parte sta, visto dal centro dell'incrocio, il braccio che porta a un nodo vicino: gradi, antiorari da est.</summary>
        float Verso(int centro, int braccio)
        {
            if (centro == braccio) return 0f;
            Vector3 d = nodes[braccio].pos - nodes[centro].pos;
            return Mathf.Atan2(d.z, d.x) * Mathf.Rad2Deg;
        }

        bool SiTagliano(int nodo, in Precedenze.Manovra x, int da, int a) =>
            Precedenze.Incrociano(Verso(nodo, x.da), Verso(nodo, x.a), Verso(nodo, da), Verso(nodo, a), x.da == da, x.a == a)
            || nodes[nodo].strettoia && x.da == a && x.a == da
            || x.da != da && (Scarto(nodo, x.da, x.a) + Scarto(nodo, da, a) < 1.9f       // due sensi unici: tutti e due sul centro
                || x.a == da && Stretta(nodo, da, a, x.da) || x.da == a && Stretta(nodo, a, da, x.a));

        /// <summary>Quanto passa a destra del centro chi fa questa manovra.</summary>
        float Scarto(int nodo, int da, int a) =>
            (TryGetEdge(da, nodo, out var e) ? Itinerario.Corsia(e) * 0.5f : 0.9f) + (TryGetEdge(nodo, a, out var u) ? Itinerario.Corsia(u) * 0.5f : 0.9f);

        /// <summary>Due che si incrociano nello stesso braccio: se è stretto e uno dei due sta svoltando, o è un gomito, non ci passano insieme.</summary>
        bool Stretta(int nodo, int braccio, int mio, int suo)
        {
            float piega = Mathf.Max(Mathf.Abs(Precedenze.Svolta(Verso(nodo, braccio), Verso(nodo, mio))), Mathf.Abs(Precedenze.Svolta(Verso(nodo, braccio), Verso(nodo, suo))));
            return piega > Gomito || piega > Piega && TryGetEdge(nodo, braccio, out var e) && e.width < ViaStretta;
        }

        /// <summary>Gradi di una curva dove due auto non si incrociano: su ogni via, e su una più stretta di tanti metri.</summary>
        const float Gomito = 100f, Piega = 22f, ViaStretta = 5.7f;

        void SegnaStrettoie()
        {
            foreach (var n in nodes)
            {
                if (n.edges.Count != 2 || n.IsIntersection || n.edges[0].unico || n.edges[1].unico) continue;
                float g = Mathf.Abs(Precedenze.Svolta(Verso(n.id, n.edges[0].to), Verso(n.id, n.edges[1].to)));
                n.strettoia = g > Gomito || g > Piega && Mathf.Min(n.edges[0].width, n.edges[1].width) < ViaStretta
                    || g > 5f && Mathf.Abs(Giro(n.id, n.edges[0].to) - Giro(n.id, n.edges[1].to)) > Gomito;
            }
        }

        /// <summary>Di quanto gira la via da un nodo in poi, in una dozzina di metri, partendo verso un vicino: da sommare a quella dall'altra parte
        /// per riconoscere un gomito disegnato a pezzetti. La piega del nodo stesso è divisa a metà fra i due versi.</summary>
        float Giro(int nodo, int verso)
        {
            var n = nodes[nodo];
            int altro = n.edges[0].to == verso ? n.edges[1].to : n.edges[0].to;
            float giro = Vector3.SignedAngle(Piatto(altro, nodo), Piatto(nodo, verso), Vector3.up) * 0.5f, metri = 0f;
            for (int da = nodo, a = verso; ;)
            {
                metri += Piatto(da, a).magnitude;
                var q = nodes[a];
                if (metri > 13f || q.edges.Count != 2 || q.IsIntersection) return giro;
                int poi = q.edges[0].to == da ? q.edges[1].to : q.edges[0].to;
                giro += Vector3.SignedAngle(Piatto(da, a), Piatto(a, poi), Vector3.up);
                da = a; a = poi;
            }
        }

        Vector3 Piatto(int da, int a) { Vector3 d = nodes[a].pos - nodes[da].pos; d.y = 0f; return d; }

        /// <summary>Quanto conta la via da cui si arriva: chi gira in una rotatoria prima di tutti, chi ha lo stop o il triangolo dopo tutti.</summary>
        public int Rango(int da, int nodo, bool cede)
        {
            if (!TryGetEdge(da, nodo, out var e)) return 0;
            return e.rotatoria ? 10 : cede ? e.priority - 10 : e.priority;
        }

        /// <summary>Avvisa che si sta per arrivare a un incrocio: va ripetuto finché ci si avvicina (chi si ferma al rosso smette).</summary>
        public void Annuncia(int nodo, int chi, int da, int a, int rango, float arrivo, float ora)
        {
            var l = nodes[nodo].arrivi;
            var m = new Precedenze.Manovra { chi = chi, da = da, a = a, rango = rango, quando = arrivo, fino = ora + 0.5f };
            for (int i = 0; i < l.Count; i++) if (l[i].chi == chi) { l[i] = m; return; }
            l.Add(m);
        }

        /// <summary>Si può impegnare l'incrocio? Sì se nessuno che lo sta passando taglia la strada, e se nessuno che ha la precedenza sta
        /// arrivando. Chi ottiene il sì lo tiene finché non chiama Lascia (al massimo TempoMassimo). attesaDa: da quando è fermo, -1 se non aspetta.</summary>
        public bool Passa(int nodo, int chi, int da, int a, int rango, float ora, float attesaDa = -1f)
        {
            var n = nodes[nodo];
            for (int i = n.passaggi.Count - 1; i >= 0; i--)
            {
                var p = n.passaggi[i];
                if (p.chi == chi)
                {
                    if (ora - p.dal < TempoMassimo) { p.fino = ora + 2.5f; n.passaggi[i] = p; return true; }
                    n.passaggi.RemoveAt(i);      // bloccato lì in mezzo da troppo: libera gli altri
                    return false;
                }
                if (ora > p.fino) n.passaggi.RemoveAt(i);
            }
            foreach (var p in n.passaggi) if (SiTagliano(nodo, p, da, a)) return false;

            float aspettato = attesaDa < 0f ? 0f : ora - attesaDa;
            float margine = aspettato > Precedenze.Pazienza ? 1.2f : Precedenze.Margine;
            float mioDa = Verso(nodo, da), mioA = Verso(nodo, a);
            for (int i = n.arrivi.Count - 1; i >= 0; i--)
            {
                var x = n.arrivi[i];
                if (ora > x.fino) { n.arrivi.RemoveAt(i); continue; }
                if (x.chi == chi || x.quando - ora > margine || !SiTagliano(nodo, x, da, a)) continue;
                if (aspettato > Precedenze.Pazienza * 2f) continue;
                // un braccio stretto: prima esce chi c'è dentro, poi ci si infila chi svolta (se no si trovano muso contro muso)
                bool escePrima = x.da == a && Stretta(nodo, a, da, x.a), escoPrima = x.a == da && Stretta(nodo, da, a, x.da);
                if (escePrima != escoPrima) { if (escePrima) return false; continue; }
                if (Precedenze.PassaPrima(x.rango, Verso(nodo, x.da), Verso(nodo, x.a), rango, mioDa, mioA)) return false;
            }
            n.passaggi.Add(new Precedenze.Manovra { chi = chi, da = da, a = a, rango = rango, dal = ora, fino = ora + 2.5f });
            return true;
        }

        /// <summary>Qualcuno sta svoltando dentro a questo braccio, e non ci si passa in due?</summary>
        public bool EntraDiTraverso(int nodo, int braccio, int chi, int mioA)
        {
            foreach (var p in nodes[nodo].passaggi)
                if (p.chi != chi && p.a == braccio && p.da != braccio && Stretta(nodo, braccio, p.da, mioA)) return true;
            return false;
        }

        /// <summary>È già in mezzo all'incrocio, permesso o no: gli altri aspettano.</summary>
        public void Occupa(int nodo, int chi, int da, int a, int rango, float ora)
        {
            Lascia(nodo, chi);
            nodes[nodo].passaggi.Add(new Precedenze.Manovra { chi = chi, da = da, a = a, rango = rango, dal = ora, fino = ora + 2.5f });
        }

        /// <summary>Tiene l'incrocio finché la coda dell'auto non è fuori.</summary>
        public void Tieni(int nodo, int chi, float ora)
        {
            var l = nodes[nodo].passaggi;
            for (int i = 0; i < l.Count; i++)
                if (l[i].chi == chi && ora - l[i].dal < TempoMassimo) { var p = l[i]; p.fino = ora + 1f; l[i] = p; return; }
        }

        public void Lascia(int nodo, int chi)
        {
            if (nodo < 0 || nodo >= nodes.Count) return;
            var n = nodes[nodo];
            for (int i = n.passaggi.Count - 1; i >= 0; i--) if (n.passaggi[i].chi == chi) n.passaggi.RemoveAt(i);
            for (int i = n.arrivi.Count - 1; i >= 0; i--) if (n.arrivi[i].chi == chi) n.arrivi.RemoveAt(i);
        }

        static Vector2Int Chiave(Vector3 p) => new Vector2Int(Mathf.RoundToInt(p.x), Mathf.RoundToInt(p.z));

        int NodeAt(Vector3 p, bool inTown)
        {
            var key = Chiave(p);
            if (m_byKey.TryGetValue(key, out int id)) return id;
            id = nodes.Count;
            nodes.Add(new Node { id = id, pos = new Vector3(p.x, Rilievo.Quota(p.x, p.z), p.z), inTown = inTown });   // alla quota del terreno
            m_byKey[key] = id;
            var g = new Vector2Int(Mathf.FloorToInt(p.x / GridCell), Mathf.FloorToInt(p.z / GridCell));
            if (!m_grid.TryGetValue(g, out var list)) m_grid[g] = list = new List<int>();
            list.Add(id);
            return id;
        }

        /// <summary>Il capo di una rampa che sta sulla superstrada si lega al punto più vicino della carreggiata che va dalla
        /// stessa parte (l'altro capo cade già sul vertice della strada che scavalca).</summary>
        void AgganciaRampa(List<Vector3> rampa)
        {
            bool trovata = false;
            for (int capo = 0; capo < 2; capo++)
            {
                Vector3 p = capo == 0 ? rampa[0] : rampa[rampa.Count - 1], d = capo == 0 ? rampa[1] - p : p - rampa[rampa.Count - 2];
                int mio = NodeAt(p, false), best = -1;
                float bestD = 12f;
                foreach (int id in Near(p, 12f))
                {
                    var n = nodes[id];
                    if (id == mio || n.edges.Count == 0 || n.edges[0].priority != 3 || n.inTown) continue;
                    Vector3 q = n.pos - p, dir = nodes[n.edges[0].to].pos - n.pos; q.y = 0f;
                    if (Vector3.Dot(dir, d) > 0f && q.magnitude < bestD) { bestD = q.magnitude; best = id; }
                }
                if (best < 0) continue;
                trovata = true;
                if (capo == 0) Link(best, mio, 12f, 6f, 1, true); else Link(mio, best, 16f, 6f, 1, true);
            }
            if (!trovata) Debug.LogWarning($"[Salento] Rampa senza superstrada vicino a {rampa[0]}");
        }

        /// <summary>senso: solo l'arco a -> b (superstrade, rampe). unico: anche il ritorno, ma segnato contromano.</summary>
        void Link(int a, int b, float speed, float width, int priority, bool senso = false, bool unico = false, bool ztl = false)
        {
            if (a == b) return;
            Arco(nodes[a].edges, new Edge { to = b, speed = speed, width = width, priority = priority, unico = unico, ztl = ztl });
            if (!senso) Arco(nodes[b].edges, new Edge { to = a, speed = speed, width = width, priority = priority, unico = unico, contromano = unico, ztl = ztl });
        }

        /// <summary>Segna gli archi da cui non si esce più senza tornare indietro o andare contromano: lì il traffico si incastrava.</summary>
        void SegnaCieche()
        {
            for (bool cambiato = true; cambiato;)
            {
                cambiato = false;
                for (int a = 0; a < nodes.Count; a++)
                {
                    var edges = nodes[a].edges;
                    for (int i = 0; i < edges.Count; i++)
                    {
                        var e = edges[i];
                        if (e.cieca || e.contromano) continue;
                        bool esce = false;
                        foreach (var x in nodes[e.to].edges) if (x.to != a && !x.contromano && !x.cieca) { esce = true; break; }
                        if (esce) continue;
                        e.cieca = true; edges[i] = e; cambiato = true;
                    }
                }
            }
        }

        void ContaVie()
        {
            var vicini = new HashSet<int>[nodes.Count];
            for (int a = 0; a < nodes.Count; a++)
                foreach (var e in nodes[a].edges)
                {
                    (vicini[a] ??= new HashSet<int>()).Add(e.to);
                    (vicini[e.to] ??= new HashSet<int>()).Add(a);
                }
            for (int a = 0; a < nodes.Count; a++) nodes[a].vie = vicini[a]?.Count ?? 0;
        }

        /// <summary>Un giro di vie a senso unico, antiorario, tondo e corto è una rotatoria (nei dati dei paesi non c'è scritto).</summary>
        void SegnaRotatorie()
        {
            var giro = new List<int>();
            for (int a = 0; a < nodes.Count; a++)
                for (int i = 0; i < nodes[a].edges.Count; i++)
                {
                    var e = nodes[a].edges[i];
                    if (e.rotatoria || !SoloDiLa(a, e)) continue;
                    giro.Clear(); giro.Add(a); giro.Add(e.to);
                    if (!Chiudi(giro, (nodes[e.to].pos - nodes[a].pos).magnitude, 0f)) continue;
                    for (int k = 0; k + 1 < giro.Count; k++)
                    {
                        var ee = nodes[giro[k]].edges;
                        for (int j = 0; j < ee.Count; j++) if (ee[j].to == giro[k + 1]) { var r = ee[j]; r.rotatoria = true; ee[j] = r; }
                    }
                }
        }

        /// <summary>Una via che si fa in un verso solo.</summary>
        bool SoloDiLa(int da, in Edge e) => !e.contromano && e.speed < 15f && (!TryGetEdge(e.to, da, out var torna) || torna.contromano);

        bool Chiudi(List<int> giro, float metri, float girato)
        {
            if (metri > 380f || giro.Count > 60) return false;
            int p = giro[giro.Count - 2], n = giro[giro.Count - 1];
            Vector3 v = nodes[n].pos - nodes[p].pos;
            // nell'anello si resta piegando meno possibile, sempre a sinistra: chi esce va a destra
            for (int prova = 0; prova < 2; prova++)
            {
                int meglio = -1; float gradi = prova == 0 ? 75f : -12f;
                foreach (var e in nodes[n].edges)
                {
                    if (e.to == p || !SoloDiLa(n, e)) continue;
                    float g = -Vector3.SignedAngle(new Vector3(v.x, 0f, v.z), Piano(nodes[e.to].pos - nodes[n].pos), Vector3.up);
                    if (prova == 0 ? g > 1f && g < gradi : g <= 1f && g > gradi) { gradi = g; meglio = e.to; }
                }
                if (meglio < 0) continue;
                float tot = girato + gradi;
                if (meglio == giro[0])
                {
                    float ultimo = -Vector3.SignedAngle(Piano(nodes[meglio].pos - nodes[n].pos), Piano(nodes[giro[1]].pos - nodes[meglio].pos), Vector3.up);
                    if (Mathf.Abs(tot + ultimo - 360f) > 5f || ultimo > 80f) return false;
                    giro.Add(meglio);
                    return true;
                }
                if (giro.Contains(meglio) || tot > 400f) return false;
                giro.Add(meglio);
                if (Chiudi(giro, metri + (nodes[meglio].pos - nodes[n].pos).magnitude, tot)) return true;
                giro.RemoveAt(giro.Count - 1);
            }
            return false;
        }

        static Vector3 Piano(Vector3 v) => new Vector3(v.x, 0f, v.z);

        static void Arco(List<Edge> edges, Edge e)
        {
            for (int i = 0; i < edges.Count; i++)
            {
                if (edges[i].to != e.to) continue;
                // due vie sullo stesso tratto: vale la più larga e importante, e il verso permesso da una delle due
                var v = edges[i];
                v.speed = Mathf.Max(v.speed, e.speed); v.width = Mathf.Max(v.width, e.width); v.priority = Mathf.Max(v.priority, e.priority);
                v.unico &= e.unico; v.contromano &= e.contromano; v.ztl &= e.ztl;
                edges[i] = v;
                return;
            }
            edges.Add(e);
        }

        void AddPolyline(SalentoWorld world, List<Vector3> pts, float speed, float width, int priority, bool inTown, bool senso = false,
            bool unico = false, bool ztl = false)
        {
            int prev = -1;
            for (int i = 0; i < pts.Count; i++)
            {
                if (world != null && !world.IsOnLand(pts[i])) { prev = -1; continue; }
                int cur = NodeAt(pts[i], inTown);
                if (prev >= 0) Link(prev, cur, speed, width, priority, senso, unico, ztl);
                prev = cur;
            }
        }

        void LinkEndToTown(SalentoWorld world, Vector3 end, float maxDist)
        {
            if (world != null && !world.IsOnLand(end)) return;
            int from = NodeAt(end, false);
            int best = -1;
            float bestD = maxDist;
            foreach (int id in Near(end, maxDist))
            {
                var n = nodes[id];
                if (!n.inTown || n.edges.Count == 0) continue;
                float d = Vector3.Distance(n.pos, end);
                if (d >= bestD) continue;
                // Non creare ponti fantasma sopra il mare
                if (world != null && (!world.IsOnLand(Vector3.Lerp(end, n.pos, 0.5f))
                    || !world.IsOnLand(Vector3.Lerp(end, n.pos, 0.25f))
                    || !world.IsOnLand(Vector3.Lerp(end, n.pos, 0.75f))))
                    continue;
                bestD = d;
                best = id;
            }
            if (best >= 0) Link(from, best, 8f, 7f, 2);
        }

        public IEnumerable<int> Near(Vector3 p, float radius)
        {
            int r = Mathf.CeilToInt(radius / GridCell);
            int gx = Mathf.FloorToInt(p.x / GridCell), gz = Mathf.FloorToInt(p.z / GridCell);
            List<int> list;
            for (int x = gx - r; x <= gx + r; x++)
            for (int z = gz - r; z <= gz + r; z++)
                if (m_grid.TryGetValue(new Vector2Int(x, z), out list))
                    foreach (int id in list)
                        yield return id;
        }

        readonly Dictionary<int, float> m_fin = new Dictionary<int, float>();
        readonly Queue<int> m_daVedere = new Queue<int>();

        /// <summary>Metri di strada da un punto all'altro, coi sensi unici; -1 se non ci si arriva entro 'max'. Costa qualche millesimo di secondo:
        /// si chiede una volta per meta, non ogni fotogramma (la linea sulla mappa la fa <see cref="Percorso"/>).</summary>
        public float Lunghezza(Vector3 da, Vector3 a, float max)
        {
            int inizio = Vicino(da), fine = Vicino(a);
            if (inizio < 0 || fine < 0) return -1f;
            m_fin.Clear();
            m_daVedere.Clear();
            m_fin[inizio] = 0f;
            m_daVedere.Enqueue(inizio);
            float meglio = max;
            while (m_daVedere.Count > 0)
            {
                int id = m_daVedere.Dequeue();
                float qui = m_fin[id];
                foreach (var e in nodes[id].edges)
                {
                    if (e.contromano) continue;
                    float d = qui + (nodes[e.to].pos - nodes[id].pos).magnitude;
                    if (d > meglio || (m_fin.TryGetValue(e.to, out float prima) && prima <= d)) continue;
                    m_fin[e.to] = d;
                    if (e.to == fine) meglio = d;
                    else m_daVedere.Enqueue(e.to);
                }
            }
            return m_fin.TryGetValue(fine, out float metri) ? metri : -1f;
        }

        int Vicino(Vector3 p)
        {
            int meglio = -1; float md = 80f * 80f;
            foreach (int id in Near(p, 80f))
            {
                float d = (nodes[id].pos - p).sqrMagnitude;
                if (d < md && nodes[id].edges.Count > 0) { md = d; meglio = id; }
            }
            return meglio;
        }

        /// <summary>Chi sta in p e va verso 'avanti' ha preso un senso unico al contrario?</summary>
        public bool Contromano(Vector3 p, Vector3 avanti)
        {
            avanti.y = 0f; avanti.Normalize();
            float vietato = 1f, permesso = 1f;                  // quanto è vicina la via, in parti della sua mezza larghezza
            foreach (int id in Near(p, 60f))
                foreach (var e in nodes[id].edges)
                {
                    Vector3 v = nodes[e.to].pos - nodes[id].pos, d = p - nodes[id].pos;
                    v.y = d.y = 0f;
                    float lungo = v.magnitude;
                    if (lungo < 1f) continue;
                    v /= lungo;
                    float t = Vector3.Dot(d, v);
                    if (t < 0f || t > lungo || Vector3.Dot(v, avanti) < 0.75f) continue;
                    float fuori = (d - v * t).magnitude / (e.width * 0.5f + 1f);
                    if (e.contromano) vietato = Mathf.Min(vietato, fuori);
                    else permesso = Mathf.Min(permesso, fuori);
                }
            return vietato < permesso;
        }

        /// <summary>Il tratto di strada più vicino a p, entro 'max' metri e largo almeno 'larga': i suoi capi e il punto della via davanti a p.</summary>
        public bool TrattoVicino(Vector3 p, float max, float larga, out int a, out int b, out Vector3 punto)
        {
            a = b = -1; punto = p;
            p.y = 0f;
            float meglio = max * max;
            foreach (int id in Near(p, max + 90f))      // largo: conta la distanza dal tratto, e un tratto lungo ha i capi lontani
            {
                if (nodes[id].ponte) continue;
                Vector3 da = nodes[id].pos; da.y = 0f;
                foreach (var e in nodes[id].edges)
                {
                    if (e.width < larga || nodes[e.to].ponte) continue;
                    Vector3 v = nodes[e.to].pos - da; v.y = 0f;
                    float len2 = v.sqrMagnitude;
                    if (len2 < 1f) continue;
                    Vector3 q = da + v * Mathf.Clamp01(Vector3.Dot(p - da, v) / len2);
                    float d = (q - p).sqrMagnitude + (e.contromano ? 0.01f : 0f);     // a pari distanza, il verso giusto
                    if (d < meglio) { meglio = d; a = id; b = e.to; punto = q; }
                }
            }
            return a >= 0;
        }

        /// <summary>Un nodo collegato a distanza fra min e max da p (zero allocazioni per chiamata).</summary>
        /// <param name="peso">se c'è, i nodi che pesano di più escono più spesso</param>
        public int RandomNodeAround(Vector3 p, float min, float max, System.Random rng, System.Func<Node, float> peso = null)
        {
            m_randBuf.Clear();
            float somma = 0f;
            int scelto = -1;
            float minSq = min * min, maxSq = max * max;
            foreach (int id in Near(p, max))
            {
                var n = nodes[id];
                if (n.edges.Count == 0 || n.ponte) continue;   // chi nasce qui si appoggia a terra: sotto il cavalcavia no
                float dSq = (n.pos - p).sqrMagnitude;
                if (dSq < minSq || dSq > maxSq) continue;
                if (peso == null) { m_randBuf.Add(id); continue; }
                float w = peso(n);
                somma += w;
                if (w > 0f && rng.NextDouble() * somma < w) scelto = id;
            }
            if (peso != null) return scelto;
            return m_randBuf.Count == 0 ? -1 : m_randBuf[rng.Next(m_randBuf.Count)];
        }
    }
}
