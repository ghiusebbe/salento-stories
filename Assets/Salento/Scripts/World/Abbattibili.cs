using System.Collections.Generic;
using Salento.Core;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Pali, segnali e arredi sottili delle strade che un mezzo butta giù: lampioni, semafori, cartelli, delineatori, coni,
    /// cestini, dissuasori, vasi, fioriere, panchine, fontanelle, alberelli e pali della luce di legno.
    /// Chi li costruisce li segna qui con <see cref="Add"/>. A ogni passo di fisica l'auto chiede (<see cref="Urta"/>) se sta
    /// per prenderne uno: se la botta basta, il palo si stacca prima del contatto e cade per conto suo, e l'auto perde solo la
    /// velocità che serve a romperlo; se non basta, resta il suo collider e l'auto ci si ferma contro.
    /// Quello che si vede cadere è la geometria vera: tolta dall'instancing (<see cref="PropInstancer.Stacca"/>) o ritagliata
    /// dalle mesh unite di <see cref="MeshBatcher.Arredi"/>. Tutto torna in piedi quando la camera è lontana.
    /// </summary>
    public class Abbattibili : MonoBehaviour
    {
        /// <summary>Il livello "Breakable" del progetto: pali in piedi e pezzi caduti. Telecamera e traffico non ci badano.</summary>
        public const int Livello = 8;
        public const int TuttoMenoPali = ~(1 << Livello | 1 << CrolloMuretti.Livello);

        const float Cella = 32f;
        const float Lontano = 350f;      // oltre, quello che è caduto torna in piedi
        const float Riposo = 7f;         // dopo tanti secondi un pezzo caduto resta com'è: niente più fisica

        public enum Tipo
        {
            Lampione, LampioneTre, Semaforo, Segnale, CartelloPaese, Delineatore, Cono, Cestino, Dissuasore, Vaso, Fioriera,
            Panchina, Fontanella, Alberello, PaloLegno
        }

        readonly struct Dati
        {
            /// <summary>Quanto regge prima di cedere, in kg·m/s: un'auto da 1200 kg butta giù un lampione da circa 10 km/h.</summary>
            public readonly float regge;
            public readonly float massa, vola, danno;
            public readonly bool metallo, solido;
            /// <param name="vola">quanta della velocità dell'auto si porta via</param>
            /// <param name="danno">parte del danno di un muro preso alla stessa velocità</param>
            /// <param name="solido">ha un collider: chi va piano (o a piedi) ci si ferma contro</param>
            public Dati(float regge, float massa, float vola, float danno, bool metallo, bool solido)
            { this.regge = regge; this.massa = massa; this.vola = vola; this.danno = danno; this.metallo = metallo; this.solido = solido; }
        }

        static readonly Dati[] s_dati =
        {
            new Dati(3200f, 90f, 0.45f, 0.35f, true, true),      // Lampione
            new Dati(3500f, 110f, 0.45f, 0.35f, true, true),     // LampioneTre
            new Dati(2600f, 70f, 0.5f, 0.30f, true, true),       // Semaforo
            new Dati(350f, 18f, 0.85f, 0.08f, true, true),       // Segnale
            new Dati(700f, 35f, 0.7f, 0.12f, true, true),        // CartelloPaese
            new Dati(40f, 3f, 1.05f, 0f, false, false),          // Delineatore
            new Dati(30f, 3f, 1.1f, 0f, false, false),           // Cono
            new Dati(80f, 15f, 1f, 0.04f, true, false),          // Cestino
            new Dati(2500f, 25f, 0.8f, 0.30f, true, true),       // Dissuasore
            new Dati(120f, 40f, 0.8f, 0.05f, false, false),      // Vaso
            new Dati(900f, 260f, 0.45f, 0.25f, false, false),    // Fioriera
            new Dati(350f, 50f, 0.8f, 0.15f, true, false),       // Panchina
            new Dati(2500f, 90f, 0.6f, 0.30f, true, true),       // Fontanella
            new Dati(0f, 150f, 0.35f, 0.35f, false, true),       // Alberello: quanto regge dipende dal tronco
            new Dati(9000f, 260f, 0.25f, 0.55f, false, true),    // PaloLegno
        };

        /// <summary>Una cosa che si può abbattere.</summary>
        public class Cosa
        {
            public Tipo tipo;
            public Vector3 piede;        // alla quota vera
            public Vector3 lato;         // dal centro all'estremo delle cose larghe (panchine, cartelli su due pali); zero per i pali
            public Vector3 destra;       // da che parte è girata (la x della scatola)
            public float raggio, alto, regge;
            public float largo, fondo;   // mezze misure della scatola che contiene tutta la sua geometria
            public int owner;            // il paese che l'ha messa (PropInstancer.Owner)
            public bool giu;
            public float riprova;        // non aveva ancora niente da far cadere (paese in costruzione): si riprova dopo
            public Collider urto;        // la capsula in DettagliCampagna, se la zona è viva

            /// <summary>Il punto è dentro la scatola della cosa.</summary>
            public bool Dentro(Vector3 p)
            {
                p -= piede;
                return p.y > -0.6f && p.y < alto + 0.35f
                    && Mathf.Abs(p.x * destra.x + p.z * destra.z) < largo && Mathf.Abs(p.x * destra.z - p.z * destra.x) < fondo;
            }
        }

        /// <summary>Un pezzo di geometria staccato dal mondo, con quello che serve a rimetterlo.</summary>
        public struct Presa
        {
            public Mesh mesh;
            public Material mat;
            public Matrix4x4 m;                 // nel mondo
            public List<Matrix4x4> lista;       // da dove viene la copia in instancing (null: la rimette chi l'ha data)
            public Mesh da;                     // o la mesh unita da cui è stata ritagliata
            public int[] tolti;                 // coi suoi triangoli
        }

        class Caduta
        {
            public Cosa cosa;
            public GameObject go;
            public Rigidbody corpo;
            public Collider urto;
            public float da;
            public readonly List<Presa> prese = new List<Presa>();
            public (string paese, int i, Vector3 testa) luce;
        }

        static readonly Dictionary<Vector2Int, List<Cosa>> s_celle = new Dictionary<Vector2Int, List<Cosa>>();
        static readonly List<(MeshFilter mf, Bounds bounds)> s_unite = new List<(MeshFilter, Bounds)>();
        static readonly List<Caduta> s_cadute = new List<Caduta>();
        static Abbattibili s_inst;

        static Vector2Int CellaDi(Vector3 p) => new Vector2Int(Mathf.FloorToInt(p.x / Cella), Mathf.FloorToInt(p.z / Cella));

        // ---- registro

        /// <summary>Segna una cosa che si può buttare giù. Il piede è "in piano" come nei costruttori (y = altezza dal suolo).</summary>
        /// <param name="raggio">del palo, per l'urto</param>
        /// <param name="largo">mezza larghezza della scatola che contiene tutta la geometria, lungo la destra della cosa</param>
        /// <param name="fondo">mezza profondità</param>
        /// <param name="lunga">è larga davvero: si prende anche ai due estremi, non solo nel mezzo</param>
        /// <param name="solido">per togliere il collider a chi di solito ce l'ha</param>
        public static Cosa Add(Tipo tipo, Vector3 p, float raggio, float alto, float largo, float fondo, float yaw = 0f, bool lunga = false, bool solido = true)
        {
            if (!Application.isPlaying) return null;
            float a = yaw * Mathf.Deg2Rad;
            var destra = new Vector3(Mathf.Cos(a), 0f, -Mathf.Sin(a));
            var d = s_dati[(int)tipo];
            var c = new Cosa
            {
                tipo = tipo, piede = Rilievo.Su(p), destra = destra, lato = lunga ? destra * Mathf.Max(0f, largo - raggio) : Vector3.zero,
                raggio = raggio, alto = alto, largo = largo, fondo = fondo, owner = PropInstancer.Owner,
                regge = tipo == Tipo.Alberello ? 5e5f * raggio * raggio * raggio : d.regge,
            };
            if (s_inst == null) s_inst = new GameObject("Abbattuti").AddComponent<Abbattibili>();
            var k = CellaDi(c.piede);
            if (!s_celle.TryGetValue(k, out var l)) s_celle[k] = l = new List<Cosa>();
            l.Add(c);
            if (d.solido && solido) DettagliCampagna.AddTronco(c.piede, raggio, alto, c);
            return c;
        }

        /// <summary>Le panchine in piedi attorno a un punto. Ci si siede guardando verso Cross(destra, su).</summary>
        public static void Panchine(Vector3 p, float raggio, List<Cosa> dentro)
        {
            dentro.Clear();
            var c = CellaDi(p);
            int r = Mathf.CeilToInt(raggio / Cella);
            for (int x = -r; x <= r; x++)
                for (int z = -r; z <= r; z++)
                    if (s_celle.TryGetValue(new Vector2Int(c.x + x, c.y + z), out var l))
                        foreach (var q in l) if (q.tipo == Tipo.Panchina && !q.giu && (q.piede - p).sqrMagnitude < raggio * raggio) dentro.Add(q);
        }

        /// <summary>Una mesh unita da cui si possono ritagliare gli arredi (MeshBatcher.Arredi).</summary>
        public static void Unita(MeshFilter mf, Bounds bounds) => s_unite.Add((mf, bounds));

        /// <summary>Paese scaricato: via le sue cose e i pezzi caduti, senza rimettere niente a posto.</summary>
        public static void Dimentica(int owner)
        {
            for (int i = s_cadute.Count - 1; i >= 0; i--)
                if (s_cadute[i].cosa.owner == owner) { Butta(s_cadute[i]); s_cadute.RemoveAt(i); }
            foreach (var l in s_celle.Values) l.RemoveAll(c => c.owner == owner);
            s_unite.RemoveAll(u => u.mf == null);
        }

        void OnDestroy()
        {
            if (s_inst != this) return;
            foreach (var c in s_cadute) Butta(c);
            s_inst = null;
            s_cadute.Clear(); s_celle.Clear(); s_unite.Clear();
        }

        // ---- l'urto

        /// <summary>Da Car.FixedUpdate: quello che la carrozzeria sta per toccare in questo passo cade, se la botta basta.</summary>
        public static void Urta(Car car, BoxCollider corpo, float dt)
        {
            if (s_celle.Count == 0) return;
            var rb = car.RigidBody;
            Vector3 v = rb.linearVelocity;
            float giro = rb.angularVelocity.y, vel = Mathf.Sqrt(v.x * v.x + v.z * v.z);
            if (vel < 0.3f && Mathf.Abs(giro) < 0.3f) return;

            Quaternion q = rb.rotation;
            Vector3 c = rb.position + q * corpo.center, avanti = q * Vector3.forward;
            avanti.y = 0f;
            if (avanti.sqrMagnitude < 0.01f) return;          // sta in piedi sul muso
            avanti.Normalize();
            var destra = new Vector3(avanti.z, 0f, -avanti.x);
            float mx = corpo.size.x * 0.5f + 0.03f, mz = corpo.size.z * 0.5f + 0.06f;
            float sotto = rb.position.y + 0.15f, sopra = rb.position.y + corpo.center.y + corpo.size.y * 0.5f;

            float giroMax = mx + mz + vel * dt * Anticipo + 1.5f;       // 1,5 = la cosa più larga
            int x0 = Mathf.FloorToInt((c.x - giroMax) / Cella), x1 = Mathf.FloorToInt((c.x + giroMax) / Cella);
            int z0 = Mathf.FloorToInt((c.z - giroMax) / Cella), z1 = Mathf.FloorToInt((c.z + giroMax) / Cella);
            for (int x = x0; x <= x1; x++)
                for (int z = z0; z <= z1; z++)
                {
                    if (!s_celle.TryGetValue(new Vector2Int(x, z), out var l)) continue;
                    for (int i = 0; i < l.Count; i++)
                    {
                        var cosa = l[i];
                        if (cosa.giu) continue;
                        float dx = cosa.piede.x - c.x, dz = cosa.piede.z - c.z;
                        if (dx * dx + dz * dz > giroMax * giroMax || cosa.piede.y > sopra || cosa.piede.y + cosa.alto < sotto) continue;
                        if (car.calma)
                        {
                            // il traffico che va per i fatti suoi non demolisce il paese: lo sfiora e passa, come ha sempre fatto
                            if (cosa.urto != null && cosa.urto.enabled) car.Scansa(cosa.urto);
                            continue;
                        }
                        if (Time.time < cosa.riprova) continue;
                        int capi = cosa.lato == Vector3.zero ? 0 : 1;
                        for (int k = -capi; k <= capi; k++)
                        {
                            Vector3 p = cosa.piede + cosa.lato * k, r = p - c;
                            // la velocità di quel punto della carrozzeria, giro compreso
                            var vp = new Vector3(v.x + giro * r.z, 0f, v.z - giro * r.x);
                            if (!Tocca(r, vp, avanti, destra, mx + cosa.raggio, mz + cosa.raggio, dt * Anticipo, out var n, out float forza)) continue;
                            if (rb.mass * forza < cosa.regge) continue;      // regge: ci pensa il suo collider
                            if (!Abbatti(cosa, car, n, vp, r, forza)) { cosa.riprova = Time.time + 1f; break; }
                            v = rb.linearVelocity; giro = rb.angularVelocity.y;
                            break;
                        }
                    }
                }
        }

        const float Anticipo = 1.3f;     // si guarda un po' oltre il passo: il palo deve sparire prima che la fisica lo tocchi

        /// <summary>Il punto r (dal centro del mezzo) entra nella carrozzeria entro dt secondi? n = da che lato, verso il punto;
        /// forza = con che velocità la carrozzeria gli va addosso (strisciando conta poco).</summary>
        public static bool Tocca(Vector3 r, Vector3 vp, Vector3 avanti, Vector3 destra, float mx, float mz, float dt, out Vector3 n, out float forza)
        {
            n = default; forza = 0f;
            float px = r.x * destra.x + r.z * destra.z, pz = r.x * avanti.x + r.z * avanti.z;
            // visto dal mezzo è il palo che viene incontro
            float ux = -(vp.x * destra.x + vp.z * destra.z) * dt, uz = -(vp.x * avanti.x + vp.z * avanti.z) * dt;
            float tutta = Mathf.Sqrt(vp.x * vp.x + vp.z * vp.z);
            if (Mathf.Abs(px) < mx && Mathf.Abs(pz) < mz)
            {
                // già dentro (cosa senza collider presa troppo piano, o mezzo appena spuntato lì): conta tutta la velocità
                if (tutta < 0.3f) return false;
                n = new Vector3(vp.x / tutta, 0f, vp.z / tutta);
                forza = tutta;
                return true;
            }
            float entra = 0f, esce = 1f;
            int asse = 0;
            for (int k = 0; k < 2; k++)
            {
                float p = k == 0 ? px : pz, u = k == 0 ? ux : uz, m = k == 0 ? mx : mz;
                if (Mathf.Abs(u) < 1e-6f) { if (Mathf.Abs(p) >= m) return false; continue; }
                float a = (-m - p) / u, b = (m - p) / u;
                if (a > b) { float t = a; a = b; b = t; }
                if (a > entra) { entra = a; asse = k + 1; }
                if (b < esce) esce = b;
                if (entra > esce) return false;
            }
            if (asse == 0) return false;
            n = asse == 1 ? destra * Mathf.Sign(px) : avanti * Mathf.Sign(pz);
            float dritta = vp.x * n.x + vp.z * n.z;
            if (dritta <= 0f) return false;
            forza = dritta + 0.15f * Mathf.Sqrt(Mathf.Max(0f, tutta * tutta - dritta * dritta));
            return true;
        }

        static bool Abbatti(Cosa cosa, Car car, Vector3 n, Vector3 vp, Vector3 r, float forza)
        {
            var d = s_dati[(int)cosa.tipo];
            var caduta = new Caduta { cosa = cosa, da = Time.time };
            Stacca(cosa, caduta.prese);
            if (caduta.prese.Count == 0) return false;

            cosa.giu = true;
            if (cosa.urto != null) cosa.urto.enabled = false;
            if (cosa.tipo == Tipo.Lampione || cosa.tipo == Tipo.LampioneTre) caduta.luce = Lampioni.Spegni(cosa.piede);
            else if (cosa.tipo == Tipo.Semaforo) Semafori.Rompi(cosa.piede, true);

            // l'auto perde quello che serve a romperlo e a portarselo via, mai tutta la velocità: tira dritto
            var rb = car.RigidBody;
            float m = rb.mass, spinta = Mathf.Min(cosa.regge + d.vola * d.massa * forza, 0.9f * m * forza);
            rb.linearVelocity -= n * (spinta / m);
            float momento = (r.x * n.z - r.z * n.x) * spinta;           // preso di lato la fa girare un po'
            var misure = car.BodySize;
            float inerzia = m * (misure.x * misure.x + misure.z * misure.z) / 12f;
            rb.angularVelocity += Vector3.up * Mathf.Clamp(momento * 0.35f / inerzia, -1.2f, 1.2f);

            Cade(caduta, d, car, n, vp, r, forza);
            s_cadute.Add(caduta);

            Vector3 punto = cosa.piede + Vector3.up * Mathf.Min(0.7f, cosa.alto * 0.6f) - n * cosa.raggio;
            car.HaAbbattuto(punto, n, forza, d.danno, d.metallo);
            return true;
        }

        /// <summary>Il pezzo staccato diventa un oggetto vero, che cade davanti all'auto e di lato.</summary>
        static void Cade(Caduta caduta, Dati d, Car car, Vector3 n, Vector3 vp, Vector3 r, float forza)
        {
            var cosa = caduta.cosa;
            var go = caduta.go = new GameObject("Abbattuto " + cosa.tipo) { layer = Livello };
            go.transform.SetParent(s_inst.transform, false);
            go.transform.SetPositionAndRotation(cosa.piede, Quaternion.LookRotation(new Vector3(-cosa.destra.z, 0f, cosa.destra.x)));
            var mats = SalentoWorld.Instance != null ? SalentoWorld.Instance.Materials : null;
            foreach (var p in caduta.prese)
            {
                var pezzo = new GameObject(p.mat.name) { layer = MeshBatcher.LayerDettagli };
                pezzo.transform.SetParent(s_inst.transform, false);
                pezzo.transform.SetPositionAndRotation(p.m.GetColumn(3), p.m.rotation);
                pezzo.transform.localScale = p.m.lossyScale;
                pezzo.transform.SetParent(go.transform, true);
                pezzo.AddComponent<MeshFilter>().sharedMesh = p.mesh;
                pezzo.AddComponent<MeshRenderer>().sharedMaterial = mats != null && p.mat == mats.Lanterna ? mats.Vetro : p.mat;   // la lanterna caduta è spenta
            }

            bool palo = cosa.alto > 1.3f;
            if (palo)
            {
                var c = go.AddComponent<CapsuleCollider>();
                c.radius = Mathf.Max(0.06f, cosa.raggio); c.height = cosa.alto;
                c.center = Vector3.up * (cosa.alto * 0.5f + 0.05f);
                caduta.urto = c;
            }
            else
            {
                var c = go.AddComponent<BoxCollider>();
                c.size = new Vector3(Mathf.Max(0.1f, cosa.largo * 1.7f), cosa.alto * 0.95f, Mathf.Max(0.1f, cosa.fondo * 1.7f));
                c.center = Vector3.up * (cosa.alto * 0.5f + 0.05f);
                caduta.urto = c;
            }
            var rb = caduta.corpo = go.AddComponent<Rigidbody>();
            rb.mass = d.massa;
            rb.interpolation = RigidbodyInterpolation.Interpolate;
            rb.linearDamping = 0.1f; rb.angularDamping = palo ? 0.4f : 0.8f;
            rb.maxAngularVelocity = 14f;
            car.NonToccare(caduta.urto);        // chi l'ha abbattuto non ci inciampa

            Vector3 verso = n + vp.normalized; verso.y = 0f; verso.Normalize();
            // si scosta dal centro dell'auto, così non le resta in mezzo al parabrezza
            Vector3 fuori = r - n * Vector3.Dot(r, n); fuori.y = 0f;
            if (fuori.sqrMagnitude < 0.0025f) fuori = Vector3.Cross(Vector3.up, n) * (Random.value < 0.5f ? 1f : -1f);
            fuori.Normalize();
            Vector3 asse = Vector3.Cross(Vector3.up, verso + fuori * 0.35f).normalized;
            if (palo)
            {
                float w = Mathf.Clamp(0.6f + forza * 0.09f, 0.6f, 2.4f);
                rb.angularVelocity = asse * w;
                rb.linearVelocity = verso * (w * cosa.alto * 0.5f) + vp * d.vola + fuori * (forza * 0.12f) + Vector3.up * Mathf.Min(forza * 0.06f, 1.2f);
            }
            else
            {
                rb.angularVelocity = asse * Mathf.Clamp(forza * 0.7f, 1f, 10f) + Random.insideUnitSphere * Mathf.Min(forza * 0.2f, 3f);
                float su = d.massa > 100f ? 0.06f : 0.18f;
                rb.linearVelocity = vp * d.vola + fuori * (forza * 0.2f) + Vector3.up * Mathf.Clamp(forza * su, 0.3f, 4f);
            }
        }

        // ---- la geometria

        static readonly List<Vector3> s_v = new List<Vector3>(), s_n = new List<Vector3>();
        static readonly List<Vector2> s_uv = new List<Vector2>();
        static readonly List<int> s_t = new List<int>(), s_suoi = new List<int>(), s_altri = new List<int>();

        static void Stacca(Cosa cosa, List<Presa> prese)
        {
            if (cosa.tipo == Tipo.PaloLegno) { Colture.StaccaPalo(cosa.piede, prese); return; }
            PropInstancer.Stacca(cosa, prese);
            float g = cosa.largo + cosa.fondo;
            var zona = new Bounds(cosa.piede + Vector3.up * (cosa.alto * 0.5f), new Vector3(g * 2f, cosa.alto + 1f, g * 2f));
            for (int i = 0; i < s_unite.Count; i++)
            {
                if (!s_unite[i].bounds.Intersects(zona) || s_unite[i].mf == null) continue;
                var mesh = s_unite[i].mf.sharedMesh;
                mesh.GetVertices(s_v);
                mesh.GetTriangles(s_t, 0);
                Dividi(cosa, s_v, s_t, s_suoi, s_altri);
                if (s_suoi.Count == 0) continue;
                mesh.GetNormals(s_n);
                mesh.GetUVs(0, s_uv);
                var tolti = s_suoi.ToArray();
                prese.Add(new Presa { mesh = Ritaglio(cosa.piede, tolti), mat = s_unite[i].mf.GetComponent<MeshRenderer>().sharedMaterial,
                    m = Matrix4x4.Translate(cosa.piede), da = mesh, tolti = tolti });
                mesh.SetTriangles(s_altri, 0, false);
            }
        }

        /// <summary>I triangoli tutti dentro la scatola della cosa, e gli altri.</summary>
        public static void Dividi(Cosa cosa, List<Vector3> v, List<int> t, List<int> suoi, List<int> altri)
        {
            suoi.Clear(); altri.Clear();
            for (int i = 0; i + 2 < t.Count; i += 3)
            {
                int a = t[i], b = t[i + 1], c = t[i + 2];
                var l = cosa.Dentro(v[a]) && cosa.Dentro(v[b]) && cosa.Dentro(v[c]) ? suoi : altri;
                l.Add(a); l.Add(b); l.Add(c);
            }
        }

        static Mesh Ritaglio(Vector3 origine, int[] tolti)
        {
            var nuovo = new Dictionary<int, int>();
            var v = new List<Vector3>(); var n = new List<Vector3>(); var uv = new List<Vector2>();
            var t = new int[tolti.Length];
            for (int i = 0; i < t.Length; i++)
            {
                int k = tolti[i];
                if (!nuovo.TryGetValue(k, out int j))
                {
                    nuovo[k] = j = v.Count;
                    v.Add(s_v[k] - origine); n.Add(s_n[k]); uv.Add(s_uv[k]);
                }
                t[i] = j;
            }
            var m = new Mesh { name = "abbattuto" };
            m.SetVertices(v); m.SetNormals(n); m.SetUVs(0, uv); m.SetTriangles(t, 0);
            m.UploadMeshData(true);
            return m;
        }

        // ---- dopo la caduta

        float m_prossimo;

        void Update()
        {
            if (s_cadute.Count == 0 || Time.time < m_prossimo) return;
            m_prossimo = Time.time + 0.25f;
            var cam = Camera.main;
            for (int i = s_cadute.Count - 1; i >= 0; i--)
            {
                var c = s_cadute[i];
                if (c.corpo != null)
                {
                    float eta = Time.time - c.da;
                    if (eta > 1.2f && c.cosa.alto > 1.3f && Mathf.Abs(c.go.transform.up.y) < 0.35f)
                    {
                        c.corpo.angularDamping = 3f; c.corpo.linearDamping = 1.5f;       // un palo tondo per terra rotolerebbe per mezzo minuto
                    }
                    if (eta > 1.5f && (c.corpo.IsSleeping() || (eta > Riposo && c.corpo.linearVelocity.sqrMagnitude < 1f) || eta > Riposo * 3f))
                    {
                        Destroy(c.corpo); Destroy(c.urto);       // resta lì per terra, ma non intralcia più nessuno
                        c.corpo = null; c.urto = null;
                    }
                }
                if (cam == null) continue;
                Vector3 d = cam.transform.position - c.cosa.piede; d.y = 0f;
                if (d.sqrMagnitude < Lontano * Lontano) continue;
                Rialza(c);
                s_cadute.RemoveAt(i);
            }
        }

        static void Rialza(Caduta c)
        {
            foreach (var p in c.prese)
            {
                if (p.lista != null) p.lista.Add(p.m);
                else if (p.da != null)
                {
                    p.da.GetTriangles(s_t, 0);
                    s_t.AddRange(p.tolti);
                    p.da.SetTriangles(s_t, 0, false);
                }
            }
            var cosa = c.cosa;
            if (cosa.tipo == Tipo.PaloLegno) Colture.RimettiPalo(cosa.piede);
            if (c.luce.paese != null) Lampioni.Riaccendi(c.luce);
            if (cosa.tipo == Tipo.Semaforo) Semafori.Rompi(cosa.piede, false);
            cosa.giu = false;
            if (cosa.urto != null) cosa.urto.enabled = true;
            Butta(c);
        }

        static void Butta(Caduta c)
        {
            if (c.go != null) Destroy(c.go);
            foreach (var p in c.prese) if (p.tolti != null && p.mesh != null) Destroy(p.mesh);
        }
    }
}
