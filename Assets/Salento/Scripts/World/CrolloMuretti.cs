using System.Collections.Generic;
using Salento.Core;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// I muretti a secco che un'auto sfonda. A ogni passo di fisica l'auto chiede (<see cref="Urta"/>) se sta per toccarne uno:
    /// piano, il muretto la ferma; più forte, vengono giù le pietre in cima; forte davvero, si apre una breccia e l'auto passa
    /// perdendo la velocità che ha dato ai sassi (i conti sono in <see cref="PietreMuretto"/>).
    /// Cadono le pietre che si vedevano nel muro, ognuna con la sua forma e il suo peso, più un po' del riempimento; quello che
    /// ha ancora appoggio resta in piedi. Le pietre cadute sono corpi veri che l'auto spinge via senza sentirne il peso, tutte
    /// in un disegno solo (ogni pietra è un osso). Il muro torna com'era quando la camera è lontana.
    /// </summary>
    public class CrolloMuretti : MonoBehaviour
    {
        /// <summary>Il livello "Pietre": tocca tutto, ma telecamera, traffico e ruote non ci badano.</summary>
        public const int Livello = 20;

        const float Griglia = 200f;
        const float Lontano = 350f;        // oltre, il muretto torna intero
        const float DaCamera = 130f;       // più in là non lo vede nessuno: il muretto regge e basta
        const float Attorno = 9f;          // quanto muro si toglie dal riquadro grande quando se ne rompe un pezzo
        const float Anticipo = 1.3f;       // come per i pali: si guarda un po' oltre il passo di fisica

        static int Massimo => Cellulare.Attivo ? 110 : 340;       // pietre con la fisica vera in tutto: sono pochi metri di muro
        static int MassimoLeggere => Cellulare.Attivo ? 330 : 900;    // e quelle che finiscono di cadere senza (Alleggerisci)
        static int PerColpo => Cellulare.Attivo ? 45 : 130;       // e in un colpo solo: le più piccole si perdono nella polvere

        /// <summary>Un modulo vicino a un crollo.</summary>
        class Parte
        {
            public NucleiMuretti.Modulo m;
            public float[] h;                       // il profilo rimasto; null = intero
            public List<Abbattibili.Presa> prese;   // i suoi pezzi, tolti dall'instancing
            public GameObject resti;                // le pietre rimaste al loro posto
            public Mesh mesh;
        }

        /// <summary>Un tratto di muro tolto dal suo riquadro per poterlo rompere: rifarlo costa poco.</summary>
        class Vivo
        {
            public NucleiMuretti.Blocco padre;
            public readonly List<Parte> parti = new List<Parte>();
            public Vector2 centro;
            public GameObject go;
            public Mesh mesh;
            public MeshCollider urto;
        }

        class Corpo { public Transform t; public Rigidbody rb; public BoxCollider urto; public Car sotto; public PietreMuretto.Caduta caduta; }

        /// <summary>Le pietre cadute in un colpo.</summary>
        class Mucchio
        {
            public Vivo vivo;
            public GameObject go;
            public SkinnedMeshRenderer pelle;
            public Mesh mesh;
            public readonly List<Corpo> corpi = new List<Corpo>();
            public Vector3 centro;
            public float da;
            public int fase;            // 0 cadono, 1 frenate, 2 ferme, Leggero = finiscono di cadere senza fisica
        }

        const int Leggero = 3;

        struct Frana { public float quando; public PietreMuretto.Breccia b; public Vector3 verso; }

        struct Tocco { public Vector2 p; public Vector3 lungo, lato, vp; public float alto, passo, forza; public bool testa; }

        static readonly Dictionary<Vector2Int, List<NucleiMuretti.Blocco>> s_griglia = new Dictionary<Vector2Int, List<NucleiMuretti.Blocco>>();
        static readonly List<Vivo> s_vivi = new List<Vivo>();
        static readonly List<Mucchio> s_mucchi = new List<Mucchio>();
        static readonly List<Frana> s_frane = new List<Frana>();
        static readonly Stack<Corpo> s_liberi = new Stack<Corpo>();
        static int s_corpi, s_leggere;      // pietre create in tutto, e quante stanno cadendo senza fisica
        static readonly List<Tocco> s_tocchi = new List<Tocco>();
        static readonly List<NucleiMuretti.Blocco> s_trovati = new List<NucleiMuretti.Blocco>();
        static readonly List<PietreMuretto.Sasso> s_sassi = new List<PietreMuretto.Sasso>();
        static readonly System.Random s_rng = new System.Random();
        static CrolloMuretti s_inst;
        static Vector3 s_occhio;
        static bool s_vede;
        static PhysicsMaterial s_attrito;

        // ---- registro

        static Vector2Int CellaDi(float x, float z) => new Vector2Int(Mathf.FloorToInt(x / Griglia), Mathf.FloorToInt(z / Griglia));

        /// <summary>Un riquadro di muretti appena costruito.</summary>
        public static void Segna(NucleiMuretti.Blocco b)
        {
            if (s_inst == null) s_inst = new GameObject("Muretti crollati").AddComponent<CrolloMuretti>();
            Vector2Int da = CellaDi(b.x0, b.z0), a = CellaDi(b.x1, b.z1);
            for (int x = da.x; x <= a.x; x++)
                for (int z = da.y; z <= a.y; z++)
                {
                    var k = new Vector2Int(x, z);
                    if (!s_griglia.TryGetValue(k, out var l)) s_griglia[k] = l = new List<NucleiMuretti.Blocco>();
                    l.Add(b);
                }
        }

        /// <summary>Paese scaricato: via i suoi muretti e quello che ne è caduto, senza rimettere a posto niente.</summary>
        public static void Dimentica(int owner) { Dimentica(b => b.di.owner == owner); }
        public static void Dimentica(NucleiMuretti di) { Dimentica(b => b.di == di); }

        static void Dimentica(System.Predicate<NucleiMuretti.Blocco> suo)
        {
            for (int i = s_vivi.Count - 1; i >= 0; i--)
                if (suo(s_vivi[i].padre)) { Butta(s_vivi[i]); s_vivi.RemoveAt(i); }
            foreach (var l in s_griglia.Values) l.RemoveAll(suo);
        }

        void OnDestroy()
        {
            if (s_inst != this) return;
            foreach (var v in s_vivi) Butta(v);
            s_inst = null;
            Spinte.TogliSassi();
            s_griglia.Clear(); s_vivi.Clear(); s_mucchi.Clear(); s_frane.Clear(); s_liberi.Clear(); s_pietre.Clear();
            s_sciolte = null; s_corpi = s_leggere = 0; s_vede = false;
        }

        /// <summary>I riquadri che toccano un cerchio, ognuno una volta.</summary>
        static void Cerca(float x, float z, float raggio)
        {
            s_trovati.Clear();
            Vector2Int da = CellaDi(x - raggio, z - raggio), a = CellaDi(x + raggio, z + raggio);
            for (int cx = da.x; cx <= a.x; cx++)
                for (int cz = da.y; cz <= a.y; cz++)
                {
                    if (!s_griglia.TryGetValue(new Vector2Int(cx, cz), out var l)) continue;
                    foreach (var b in l)
                        if (x + raggio > b.x0 && x - raggio < b.x1 && z + raggio > b.z0 && z - raggio < b.z1 && b.Solido && !s_trovati.Contains(b)) s_trovati.Add(b);
                }
        }

        /// <summary>I pezzi di muretto già mezzi crollati entro raggio da p (Muretto: il nome finisce per "r").</summary>
        internal static void Rotti(Vector3 p, float raggio, List<NucleiMuretti.Modulo> dentro)
        {
            dentro.Clear();
            Cerca(p.x, p.z, raggio);
            foreach (var b in s_trovati)
                foreach (var m in b.moduli)
                    if (Muretto.Rotto(m.k) && (m.x - p.x) * (m.x - p.x) + (m.z - p.z) * (m.z - p.z) < raggio * raggio) dentro.Add(m);
        }

        // ---- l'urto

        static Vector3 s_c, s_v, s_avanti, s_destra;
        static float s_giro, s_mx, s_mz, s_sotto, s_sopra, s_raggio, s_dt;

        /// <summary>Da Car.FixedUpdate, prima che la fisica la fermi contro il muretto.</summary>
        public static void Urta(Car car, BoxCollider corpo, float dt)
        {
            if (!s_vede || s_griglia.Count == 0 || car.calma || Time.time < car.prossimoCrollo) return;
            var rb = car.RigidBody;
            s_v = rb.linearVelocity;
            float vel = Mathf.Sqrt(s_v.x * s_v.x + s_v.z * s_v.z);
            if (vel < 1f || (rb.position - s_occhio).sqrMagnitude > DaCamera * DaCamera) return;
            Quaternion q = rb.rotation;
            s_c = rb.position + q * corpo.center;
            s_avanti = q * Vector3.forward; s_avanti.y = 0f;
            if (s_avanti.sqrMagnitude < 0.01f) return;
            s_avanti.Normalize();
            s_destra = new Vector3(s_avanti.z, 0f, -s_avanti.x);
            s_giro = rb.angularVelocity.y;
            s_mx = corpo.size.x * 0.5f + 0.08f; s_mz = corpo.size.z * 0.5f + 0.1f;
            s_sotto = rb.position.y + corpo.center.y - corpo.size.y * 0.5f;
            s_sopra = s_sotto + corpo.size.y;
            s_dt = dt * Anticipo;
            s_raggio = Mathf.Sqrt(s_mx * s_mx + s_mz * s_mz) + vel * s_dt + 0.5f;

            s_tocchi.Clear();
            Cerca(s_c.x, s_c.z, s_raggio);
            foreach (var b in s_trovati) foreach (var m in b.moduli) Prova(m, null);
            foreach (var viv in s_vivi)
                if ((viv.centro - new Vector2(s_c.x, s_c.z)).sqrMagnitude < (s_raggio + Attorno + 2f) * (s_raggio + Attorno + 2f))
                    foreach (var p in viv.parti) Prova(p.m, p.h);
            if (s_tocchi.Count == 0) return;

            // il punto preso più forte dice da che parte arriva il colpo
            var t = s_tocchi[0];
            foreach (var x in s_tocchi) if (x.forza > t.forza) t = x;
            Vector3 verso = t.testa ? t.lungo * Mathf.Sign(Vector3.Dot(t.vp, t.lungo)) : t.lato;
            var asse = new Vector2(t.lungo.x, t.lungo.z);
            float da = 0f, a = 0f, alto = 0f;
            foreach (var x in s_tocchi)
            {
                float s = Vector2.Dot(x.p - t.p, asse);
                da = Mathf.Min(da, s); a = Mathf.Max(a, s);
                alto += x.alto;
            }
            alto /= s_tocchi.Count;
            float terra = Rilievo.Quota(t.p.x, t.p.y), massa = rb.mass;
            bool aperto = Time.time < car.sfonda;
            var esito = PietreMuretto.Urto(massa, t.forza, a - da, alto, Mathf.Clamp(s_sotto - terra, 0.2f, 1.2f), aperto, out float resto);
            if (esito == PietreMuretto.Esito.Regge) return;
            bool passa = esito == PietreMuretto.Esito.Sfonda;

            var breccia = new PietreMuretto.Breccia
            {
                a = t.p + asse * da, b = t.p + asse * a, resto = resto, alto = alto, seme = s_rng.Next(1 << 20),
                mezza = passa ? 0.15f : 0.1f + Mathf.Min(0.5f, Mathf.Abs(Vector3.Dot(t.vp, t.lungo)) * 0.05f),
            };
            Vector3 dopo = t.vp;
            float avanti = 0f;
            if (passa && !t.testa)
            {
                // di sbieco la carrozzeria corre lungo il muro: si apre subito anche il pezzo che sta per prendere
                avanti = Mathf.Clamp(Vector3.Dot(t.vp, t.lungo) * 0.15f, -1.5f, 1.5f);
                if (avanti > 0f) breccia.b += asse * avanti; else breccia.a += asse * avanti;
            }
            if (passa)
            {
                // l'auto dà parte della sua velocità ai sassi che ha davanti, e i bordi la frenano un po'
                float volume = 0f;
                foreach (var x in s_tocchi) volume += Mathf.Max(0f, x.alto - resto) * x.passo;
                volume += (t.testa ? 0.4f : Mathf.Abs(avanti) * 0.5f) * Mathf.Max(0f, alto - resto);
                float persa = 1f - PietreMuretto.Resta(massa, volume);
                Vector3 contro = verso * Vector3.Dot(t.vp, verso), lungo = t.vp - contro;
                Vector3 meno = contro * persa + lungo * (persa * 0.5f);
                dopo = t.vp - meno;
                rb.linearVelocity += Vector3.up * Mathf.Min(0.05f * t.forza * persa, 0.6f) - meno;     // e sobbalza sui sassi
                Vector3 r = new Vector3(t.p.x + asse.x * (da + a) * 0.5f - s_c.x, 0f, t.p.y + asse.y * (da + a) * 0.5f - s_c.z);
                var misure = car.BodySize;
                float momento = -(r.z * meno.x - r.x * meno.z) * massa, inerzia = massa * (misure.x * misure.x + misure.z * misure.z) / 12f;
                rb.angularVelocity += Vector3.up * Mathf.Clamp(momento * 0.3f / inerzia, -0.9f, 0.9f);
                if (!aperto || t.forza > 2f) car.sfonda = Time.time + 1.2f;       // chi ormai striscia soltanto non demolisce tutto il muro
            }
            else car.prossimoCrollo = Time.time + 0.15f;
            car.Paraurti();

            int prima = s_mucchi.Count;
            Rompi(new PietreMuretto.Botta { breccia = breccia, verso = verso, dopo = dopo, forza = t.forza, passa = passa }, car);

            var punto = new Vector3((breccia.a.x + breccia.b.x) * 0.5f, terra + 0.6f, (breccia.a.y + breccia.b.y) * 0.5f);
            if (passa && !aperto)
            {
                car.HaAbbattuto(punto - verso * 0.35f, verso, t.forza, 0.8f, false);
                for (int lato = -1; lato <= 1; lato += 2)       // poco dopo cede anche qualche pietra ai bordi
                {
                    Vector2 p = lato < 0 ? breccia.a - asse * 0.55f : breccia.b + asse * 0.55f;
                    s_frane.Add(new Frana
                    {
                        quando = Time.time + Random.Range(0.35f, 1.3f), verso = verso,
                        b = new PietreMuretto.Breccia { a = p, b = p, mezza = 0.1f, resto = alto * Random.Range(0.45f, 0.7f), alto = alto, seme = s_rng.Next(1 << 20) },
                    });
                }
            }
            if (s_mucchi.Count == prima) return;
            SalentoAudio.PlayPietre(punto, Mathf.Clamp01(0.35f + t.forza / 16f));
            Effetti.Polverone(new Vector3(breccia.a.x, terra + 0.3f, breccia.a.y), new Vector3(breccia.b.x, terra + 0.3f, breccia.b.y),
                passa ? dopo : verso * (t.forza * 0.3f), Mathf.Clamp01(t.forza / 14f));
        }

        /// <summary>I punti di questo modulo che la carrozzeria tocca in questo passo.</summary>
        static void Prova(in NucleiMuretti.Modulo m, float[] h)
        {
            float dx = m.x - s_c.x, dz = m.z - s_c.z, r = s_raggio + m.lungo * 0.5f;
            if (dx * dx + dz * dz > r * r) return;
            float terra = Rilievo.Quota(m.x, m.z), pieno = m.alto + 0.08f;
            if (terra > s_sopra || terra + pieno < s_sotto) return;
            float a = m.gradi * Mathf.Deg2Rad;
            Vector3 lungo = new Vector3(Mathf.Sin(a), 0f, Mathf.Cos(a)), lato = new Vector3(lungo.z, 0f, -lungo.x);
            if (dx * lato.x + dz * lato.z < 0f) lato = -lato;          // dalla parte dell'auto all'altra
            float passo = m.lungo / PietreMuretto.Tratti;
            for (int i = 0; i <= PietreMuretto.Tratti; i++)
            {
                float alto = h == null ? pieno : Mathf.Min(pieno, h[i]);
                if (terra + alto < s_sotto + 0.05f) continue;          // ci passa sopra
                float s = i * passo - m.lungo * 0.5f;
                for (int k = -1; k <= 1; k++)
                {
                    var p = new Vector3(dx + lungo.x * s + lato.x * 0.33f * k, 0f, dz + lungo.z * s + lato.z * 0.33f * k);
                    var vp = new Vector3(s_v.x + s_giro * p.z, 0f, s_v.z - s_giro * p.x);
                    if (!Abbattibili.Tocca(p, vp, s_avanti, s_destra, s_mx, s_mz, s_dt, out _, out _)) continue;
                    float contro = Mathf.Abs(Vector3.Dot(vp, lato)), via = Vector3.Dot(vp, lungo);
                    var t = new Tocco
                    {
                        p = new Vector2(m.x + lungo.x * s, m.z + lungo.z * s), lungo = lungo, lato = lato, vp = vp, alto = alto,
                        passo = i == 0 || i == PietreMuretto.Tratti ? passo * 0.5f : passo, forza = contro + 0.05f * Mathf.Abs(via),
                    };
                    // di striscio non conta; ma se da quella parte il muro è finito, lo prende di testa
                    if (Mathf.Abs(via) * 0.8f > t.forza)
                    {
                        int j = i - (int)Mathf.Sign(via);
                        float prima = j < 0 || j > PietreMuretto.Tratti ? AltezzaIn(t.p - new Vector2(lungo.x, lungo.z) * (Mathf.Sign(via) * 0.2f))
                            : h == null ? pieno : Mathf.Min(pieno, h[j]);
                        if (terra + prima < s_sotto + 0.05f) { t.forza = Mathf.Abs(via) * 0.8f; t.testa = true; }
                    }
                    s_tocchi.Add(t);
                    break;
                }
            }
        }

        /// <summary>Quanto è alto il muretto in quel punto (0 = lì non ce n'è).</summary>
        static float AltezzaIn(Vector2 p)
        {
            float alto = 0f;
            foreach (var b in s_trovati) foreach (var m in b.moduli) Guarda(m, null);
            foreach (var v in s_vivi)
                if ((v.centro - p).sqrMagnitude < (Attorno + 2f) * (Attorno + 2f)) foreach (var q in v.parti) Guarda(q.m, q.h);
            return alto;

            void Guarda(in NucleiMuretti.Modulo m, float[] h)
            {
                float dx = p.x - m.x, dz = p.y - m.z;
                if (dx * dx + dz * dz > 4f) return;
                float a = m.gradi * Mathf.Deg2Rad, sin = Mathf.Sin(a), cos = Mathf.Cos(a), s = dx * sin + dz * cos;
                if (Mathf.Abs(s) < m.lungo * 0.5f + 0.02f && Mathf.Abs(dx * cos - dz * sin) < 0.45f)
                    alto = Mathf.Max(alto, Mathf.Min(m.alto + 0.08f, PietreMuretto.Profilo(h, s, m.lungo)));
            }
        }

        // ---- il crollo

        static readonly float[] s_vecchio = new float[PietreMuretto.Tratti + 1];

        static void Rompi(PietreMuretto.Botta botta, Car car = null)
        {
            var br = botta.breccia;
            Vector2 mezzo = (br.a + br.b) * 0.5f;
            float raggio = (br.b - br.a).magnitude * 0.5f + br.Arriva + 1.3f;
            Cerca(mezzo.x, mezzo.y, raggio);
            foreach (var b in s_trovati)
                foreach (var m in b.moduli)
                    if (br.Distanza(new Vector2(m.x, m.z)) < br.Arriva + m.lungo * 0.5f) { Ritaglia(b, mezzo); break; }

            s_sassi.Clear();
            Vivo primo = null;
            Material pietra = null;
            foreach (var v in s_vivi)
            {
                if ((v.centro - mezzo).sqrMagnitude > (raggio + Attorno + 2f) * (raggio + Attorno + 2f)) continue;
                bool toccato = false;
                foreach (var p in v.parti)
                {
                    if (br.Distanza(new Vector2(p.m.x, p.m.z)) > br.Arriva + p.m.lungo * 0.5f || !Abbassa(p, br)) continue;
                    if (p.prese == null) Prendi(v, p);
                    if (p.prese.Count > 0) pietra = p.prese[0].mat;
                    Separa(p);
                    toccato = true;
                }
                if (!toccato) continue;
                Rifai(v);
                primo ??= v;
            }
            if (primo == null) return;
            // chi dormiva appoggiato al pezzo di muro che non c'è più deve accorgersene
            foreach (var mu in s_mucchi)
                if (mu.pelle != null && mu.fase != Leggero)
                    foreach (var c in mu.corpi)
                        if ((new Vector2(c.t.position.x, c.t.position.z) - mezzo).sqrMagnitude < raggio * raggio) c.rb.WakeUp();
            if (s_sassi.Count == 0 || pietra == null) return;

            // le più grosse per prime: se sono troppe, le più piccole si perdono nella polvere
            s_sassi.Sort((x, y) => y.massa.CompareTo(x.massa));
            if (s_sassi.Count > PerColpo) s_sassi.RemoveRange(PerColpo, s_sassi.Count - PerColpo);
            for (int i = 0; i < s_sassi.Count; i++)
            {
                var s = s_sassi[i];
                PietreMuretto.Lancia(ref s, botta, s_rng);
                s_sassi[i] = s;
            }
            Ammucchia(primo, pietra, car);
        }

        /// <summary>Toglie dal riquadro grande il muro attorno al colpo: d'ora in poi si rifà solo quello.</summary>
        static void Ritaglia(NucleiMuretti.Blocco b, Vector2 qui)
        {
            var v = new Vivo { padre = b, centro = qui };
            for (int i = b.moduli.Count - 1; i >= 0; i--)
            {
                var m = b.moduli[i];
                if ((new Vector2(m.x, m.z) - qui).sqrMagnitude > Attorno * Attorno) continue;
                v.parti.Add(new Parte { m = m });
                b.moduli.RemoveAt(i);
            }
            b.Rifai();
            v.go = new GameObject("Muretto rotto");
            v.go.transform.SetParent(s_inst.transform, false);
            v.go.AddComponent<MeshFilter>();
            v.go.AddComponent<MeshRenderer>().sharedMaterial = b.mat;
            v.urto = v.go.AddComponent<MeshCollider>();
            Rifai(v);
            s_vivi.Add(v);
        }

        static void Rifai(Vivo v)
        {
            var mb = NucleiMuretti.s_mb;
            mb.Clear();
            foreach (var p in v.parti) Muretto.Nucleo(mb, p.m, p.h);
            Rilievo.Posa(mb);
            if (v.mesh != null) Destroy(v.mesh);
            v.mesh = mb.ToMesh("muretto rotto");
            v.go.GetComponent<MeshFilter>().sharedMesh = v.mesh;
            v.urto.sharedMesh = null;
            if (mb.triangles.Count > 0) v.urto.sharedMesh = v.mesh;
        }

        /// <summary>Taglia il profilo del modulo con la breccia; falso se non cambia. In s_vecchio resta quello di prima.</summary>
        static bool Abbassa(Parte p, in PietreMuretto.Breccia br)
        {
            float a = p.m.gradi * Mathf.Deg2Rad;
            var lungo = new Vector2(Mathf.Sin(a), Mathf.Cos(a));
            bool cambia = false;
            for (int i = 0; i <= PietreMuretto.Tratti; i++)
            {
                float prima = p.h == null ? PietreMuretto.Intero : p.h[i];
                s_vecchio[i] = prima;
                float ora = br.Altezza(new Vector2(p.m.x, p.m.z) + lungo * (((float)i / PietreMuretto.Tratti - 0.5f) * p.m.lungo));
                if (ora >= prima - 0.01f) continue;
                if (p.h == null)
                {
                    p.h = new float[PietreMuretto.Tratti + 1];
                    for (int k = 0; k <= PietreMuretto.Tratti; k++) p.h[k] = PietreMuretto.Intero;
                }
                p.h[i] = ora;
                cambia = true;
            }
            return cambia;
        }

        /// <summary>I pezzi del modulo (e le testate ai suoi capi) escono dall'instancing.</summary>
        static void Prendi(Vivo v, Parte p)
        {
            p.prese = new List<Abbattibili.Presa>();
            float a = p.m.gradi * Mathf.Deg2Rad;
            var mezzo = new Vector3(Mathf.Sin(a), 0f, Mathf.Cos(a)) * (p.m.lungo * 0.5f);
            var c = new Vector3(p.m.x, 0f, p.m.z);
            for (int k = -1; k <= 1; k++)
                if (v.padre.di.pietre != null) v.padre.di.pietre.Stacca(c + mezzo * k, p.prese);
                else PropInstancer.StaccaMuretto(c + mezzo * k, p.prese);
        }

        // ---- le pietre

        class Forma { public PietreMuretto.Pietra[] pietre; public Vector3[] v, n; public Vector2[] uv; public int[] t, gruppi; }
        static readonly Dictionary<string, Forma> s_pietre = new Dictionary<string, Forma>();
        static List<PietreMuretto.Pietra> s_sciolte;       // sassi del riempimento, presi dai pezzi mezzo crollati

        static Forma PietreDi(string nome)
        {
            if (s_pietre.TryGetValue(nome, out var f)) return f;
            var g = OsmTownBuilder.Lib(SalentoWorld.Instance.Materials).Pietre(nome);
            f = g == null ? null : new Forma { pietre = g.Value.pietre, v = g.Value.v, n = g.Value.n, uv = g.Value.uv, t = g.Value.t, gruppi = g.Value.gruppi };
            return s_pietre[nome] = f;
        }

        static PietreMuretto.Pietra Sciolta(int caso)
        {
            if (s_sciolte == null)
            {
                s_sciolte = new List<PietreMuretto.Pietra>();
                var f = PietreDi("muretto_bbr");
                if (f != null) foreach (var p in f.pietre) if (p.sciolta && p.volume > 0.0008f && p.mezzi.z < 0.17f && p.mezzi.x < 0.17f) s_sciolte.Add(p);
            }
            return s_sciolte.Count == 0 ? null : s_sciolte[caso % s_sciolte.Count];
        }

        /// <summary>Una pietra sciolta girata a caso e messa lì.</summary>
        static Matrix4x4 Posa(PietreMuretto.Pietra p, Vector3 dove, float gradi, float storta, float scala) =>
            Matrix4x4.TRS(dove, Quaternion.Euler(storta, gradi, storta * 0.7f), Vector3.one * scala) * Matrix4x4.Translate(-p.centro);

        /// <summary>Divide le pietre del modulo: quelle senza più appoggio in s_sassi, le altre in una mesh che resta lì.</summary>
        static void Separa(Parte p)
        {
            var m = p.m;
            float a = m.gradi * Mathf.Deg2Rad;
            Vector3 lungo = new Vector3(Mathf.Sin(a), 0f, Mathf.Cos(a)), lato = new Vector3(lungo.z, 0f, -lungo.x);
            var origine = new Vector3(m.x, Rilievo.Quota(m.x, m.z), m.z);
            var mb = NucleiMuretti.s_mb;
            mb.Clear();
            for (int k = 0; k < p.prese.Count; k++)
            {
                var presa = p.prese[k];
                var f = PietreDi(presa.mesh.name);
                if (f == null) continue;
                var mm = presa.m;
                Vector3 scala = new Vector3(((Vector3)mm.GetColumn(0)).magnitude, ((Vector3)mm.GetColumn(1)).magnitude, new Vector2(mm.m02, mm.m22).magnitude);
                float gradi = Mathf.Atan2(mm.m02, mm.m22) * Mathf.Rad2Deg;
                for (int i = 0; i < f.pietre.Length; i++)
                {
                    var pietra = f.pietre[i];
                    Vector3 c = mm.MultiplyPoint3x4(pietra.centro);
                    float s = (c.x - m.x) * lungo.x + (c.z - m.z) * lungo.z, y = c.y - Rilievo.Quota(c.x, c.z), mezza = pietra.mezzi.z * scala.z;
                    if (!PietreMuretto.Cade(p.h, m.lungo, s, y, mezza, k * 1000 + i)) { Aggiungi(mb, f, pietra.da, pietra.quanti, mm, origine); continue; }
                    if (PietreMuretto.Cade(s_vecchio, m.lungo, s, y, mezza, k * 1000 + i)) continue;       // era già caduta
                    s_sassi.Add(new PietreMuretto.Sasso
                    {
                        forma = pietra, m = mm, p = c, mezzi = Vector3.Scale(pietra.mezzi, scala), gradi = gradi, alta = y,
                        massa = Mathf.Clamp(pietra.volume * scala.x * scala.y * scala.z * 2100f, 1.5f, 60f),
                    });
                }
                // il riempimento fra le due facce resta dove il muro è ancora alto
                int da = 0;
                foreach (int g in f.gruppi)
                {
                    int quanti = Mathf.Abs(g) * 3;
                    for (int i = da; g < 0 && i < da + quanti; i += 3)
                    {
                        Vector3 c = mm.MultiplyPoint3x4((f.v[f.t[i]] + f.v[f.t[i + 1]] + f.v[f.t[i + 2]]) / 3f);
                        float s = (c.x - m.x) * lungo.x + (c.z - m.z) * lungo.z;
                        if (PietreMuretto.Profilo(p.h, s, m.lungo) > PietreMuretto.Intero - 1f) Aggiungi(mb, f, i, 3, mm, origine);
                    }
                    da += quanti;
                }
            }

            float passo = m.lungo / PietreMuretto.Tratti, dentro = Cellulare.Attivo ? 5f : 15f;       // sassi del riempimento al metro
            int seme = Mathf.RoundToInt(m.x * 8f) * 31 + Mathf.RoundToInt(m.z * 8f);
            for (int i = 0; i <= PietreMuretto.Tratti; i++)
            {
                if (p.h[i] > PietreMuretto.Intero - 1f) continue;
                float s = i * passo - m.lungo * 0.5f, ora = Mathf.Max(0f, Mathf.Min(m.alto, p.h[i] - 0.05f)), prima = Mathf.Min(m.alto, s_vecchio[i] - 0.05f);
                Vector3 qui = new Vector3(m.x, 0f, m.z) + lungo * s;
                // sul taglio restano sassi in disordine: sempre gli stessi finché quel punto non cede ancora
                for (int k = 0; k < 2; k++)
                {
                    float c1 = PietreMuretto.Caso(seme, i, k * 5 + 1), c2 = PietreMuretto.Caso(seme, i, k * 5 + 2), c3 = PietreMuretto.Caso(seme, i, k * 5 + 3);
                    var f = Sciolta((int)(c1 * 997f));
                    if (f == null || c3 < 0.25f) continue;
                    Vector3 q = qui + lato * ((c2 - 0.5f) * 0.56f) + lungo * ((c3 - 0.6f) * passo);
                    q.y = Rilievo.Quota(q.x, q.z) + ora + f.mezzi.y * 0.45f;
                    var mm = Posa(f, q, c1 * 360f, (c2 - 0.5f) * 50f, 0.75f + c3 * 0.5f);
                    int o = mb.vertices.Count;
                    for (int j = 0; j < f.v.Length; j++)
                    {
                        mb.vertices.Add(mm.MultiplyPoint3x4(f.v[j]) - origine);
                        mb.normals.Add(mm.MultiplyVector(f.n[j]).normalized);
                        mb.uvs.Add(f.uv[j]);
                    }
                    foreach (int j in f.t) mb.triangles.Add(o + j);
                }
                // e quelli di dentro vengono fuori insieme alle facce
                if (prima - ora < 0.15f) continue;
                float quanti = dentro * passo * (prima - ora) / 0.8f;
                for (int n = (int)quanti + (Random.value < quanti % 1f ? 1 : 0); n > 0; n--)
                {
                    var f = Sciolta(s_rng.Next(997));
                    if (f == null) break;
                    float y = Random.Range(ora, prima), scala = Random.Range(0.75f, 1.25f), gradi = Random.Range(0f, 360f);
                    Vector3 q = qui + lato * Random.Range(-0.1f, 0.1f) + lungo * Random.Range(-0.5f, 0.5f) * passo;
                    q.y = Rilievo.Quota(q.x, q.z) + y;
                    s_sassi.Add(new PietreMuretto.Sasso
                    {
                        forma = f, m = Posa(f, q, gradi, 0f, scala), p = q, mezzi = f.mezzi * scala, gradi = gradi, alta = y,
                        massa = Mathf.Clamp(f.volume * scala * scala * scala * 2100f, 1.5f, 60f),
                    });
                }
            }

            if (p.resti == null)
            {
                p.resti = new GameObject("Pietre rimaste");
                p.resti.transform.SetParent(s_inst.transform, false);
                p.resti.transform.position = origine;
                p.resti.AddComponent<MeshFilter>();
                var mr = p.resti.AddComponent<MeshRenderer>();
                if (p.prese.Count > 0) mr.sharedMaterial = p.prese[0].mat;
                mr.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;      // l'ombra la fa il nucleo
            }
            if (p.mesh != null) Destroy(p.mesh);
            p.mesh = mb.ToMesh("pietre rimaste");
            p.resti.GetComponent<MeshFilter>().sharedMesh = p.mesh;
        }

        static int[] s_remap = new int[0], s_bollo = new int[0];
        static int s_giroBollo;

        static void Aggiungi(MeshBuilder mb, Forma f, int da, int quanti, in Matrix4x4 m, Vector3 origine)
        {
            if (s_remap.Length < f.v.Length) { s_remap = new int[f.v.Length]; s_bollo = new int[f.v.Length]; }
            s_giroBollo++;
            for (int i = da; i < da + quanti; i++)
            {
                int v = f.t[i];
                if (s_bollo[v] != s_giroBollo)
                {
                    s_bollo[v] = s_giroBollo;
                    s_remap[v] = mb.vertices.Count;
                    mb.vertices.Add(m.MultiplyPoint3x4(f.v[v]) - origine);
                    mb.normals.Add(m.MultiplyVector(f.n[v]).normalized);
                    mb.uvs.Add(f.uv[v]);
                }
                mb.triangles.Add(s_remap[v]);
            }
        }

        // ---- il mucchio

        static readonly List<BoneWeight> s_pesi = new List<BoneWeight>();

        /// <summary>Le pietre di s_sassi diventano corpi veri, disegnati da una mesh sola: ogni pietra è un osso.</summary>
        static void Ammucchia(Vivo vivo, Material mat, Car car)
        {
            while (s_corpi - s_liberi.Count - s_leggere + s_sassi.Count > Massimo && Alleggerisci(s_mucchi.Find(x => x.pelle != null && x.fase != Leggero))) { }
            while (s_leggere > MassimoLeggere) Congela(s_mucchi.Find(x => x.fase == Leggero && x.pelle != null));
            var mu = new Mucchio { vivo = vivo, da = Time.time, centro = s_sassi[0].p, go = new GameObject("Pietre cadute") };
            mu.go.transform.SetParent(s_inst.transform, false);
            mu.go.transform.position = mu.centro;
            var mb = NucleiMuretti.s_mb;
            mb.Clear(); s_pesi.Clear();
            var ossa = new Transform[s_sassi.Count];
            var pose = new Matrix4x4[s_sassi.Count];
            for (int i = 0; i < s_sassi.Count; i++)
            {
                var s = s_sassi[i];
                var c = Libero();
                mu.corpi.Add(c);
                c.t.SetPositionAndRotation(s.p, Quaternion.Euler(0f, s.gradi, 0f));
                c.urto.size = Vector3.Max(s.mezzi * 1.66f, Vector3.one * 0.05f);       // un po' più piccola della pietra: gli spigoli non ci sono
                c.t.gameObject.SetActive(true);
                c.sotto = s.sotto ? car : null;
                if (c.sotto != null) car.PassaSopra(c.urto, true);       // si perde da solo quando il corpo si spegne
                c.urto.enabled = true;
                c.rb.isKinematic = false;
                c.rb.mass = s.massa;
                c.rb.ResetInertiaTensor();
                c.rb.linearDamping = 0.02f; c.rb.angularDamping = 0.5f;
                c.rb.interpolation = RigidbodyInterpolation.Interpolate;
                c.rb.linearVelocity = s.v;
                c.rb.angularVelocity = s.w;
                ossa[i] = c.t;
                pose[i] = Matrix4x4.TRS(s.p, Quaternion.Euler(0f, s.gradi, 0f), Vector3.one).inverse * Matrix4x4.Translate(mu.centro);
                int o = mb.vertices.Count;
                for (int j = 0; j < s.forma.v.Length; j++)
                {
                    mb.vertices.Add(s.m.MultiplyPoint3x4(s.forma.v[j]) - mu.centro);
                    mb.normals.Add(s.m.MultiplyVector(s.forma.n[j]).normalized);
                    mb.uvs.Add(s.forma.uv[j]);
                    s_pesi.Add(new BoneWeight { boneIndex0 = i, weight0 = 1f });
                }
                foreach (int j in s.forma.t) mb.triangles.Add(o + j);
            }
            mu.mesh = mb.ToMesh("pietre cadute");
            mu.mesh.boneWeights = s_pesi.ToArray();
            mu.mesh.bindposes = pose;
            var pelle = mu.pelle = mu.go.AddComponent<SkinnedMeshRenderer>();
            pelle.sharedMesh = mu.mesh;
            pelle.bones = ossa;
            pelle.quality = SkinQuality.Bone1;
            pelle.localBounds = new Bounds(Vector3.zero, new Vector3(70f, 24f, 70f));
            pelle.sharedMaterial = mat;
            s_mucchi.Add(mu);
        }

        static Corpo Libero() => s_liberi.Count > 0 ? s_liberi.Pop() : Nuovo();

        static Corpo Nuovo()
        {
            var go = new GameObject("Pietra") { layer = Livello };
            go.SetActive(false);
            go.transform.SetParent(s_inst.transform, false);
            var c = new Corpo { t = go.transform, urto = go.AddComponent<BoxCollider>(), rb = go.AddComponent<Rigidbody>() };
            if (s_attrito == null)
                s_attrito = new PhysicsMaterial("pietra") { dynamicFriction = 0.7f, staticFriction = 0.8f, bounciness = 0.04f, bounceCombine = PhysicsMaterialCombine.Minimum };
            c.urto.sharedMaterial = s_attrito;
            c.rb.maxAngularVelocity = 16f;
            c.rb.maxDepenetrationVelocity = 1.5f;      // nate accostate: non devono schizzare via
            c.rb.sleepThreshold = 0.03f;
            Spinte.Sasso(c.urto);
            s_corpi++;
            return c;
        }

        /// <summary>Un mucchio lascia la fisica a quelli più nuovi. Correndo lungo un muretto succede dopo due metri, con le pietre
        /// ancora in volo: finiscono di cadere da sole (Scendono) e solo a terra diventano un disegno fermo.</summary>
        static bool Alleggerisci(Mucchio mu)
        {
            if (mu == null) return false;
            bool vecchio = Time.time - mu.da > 1f;
            foreach (var c in mu.corpi)
            {
                Vector3 p = c.t.position, v = c.rb.linearVelocity;
                c.caduta = new PietreMuretto.Caduta
                {
                    p = p, q = c.t.rotation, v = v, w = c.rb.angularVelocity, mezzi = c.urto.size * 0.5f,
                    // chi è già posato sul mucchio resta lì; chi sta più in alto è su un muro o su un'auto, che poi se ne vanno
                    ferma = vecchio && v.sqrMagnitude < 0.04f && p.y < Rilievo.Quota(p.x, p.z) + 0.4f,
                };
                c.sotto = null;
                c.rb.interpolation = RigidbodyInterpolation.None;
                c.rb.isKinematic = true;
                c.urto.enabled = false;
            }
            mu.fase = Leggero;
            s_leggere += mu.corpi.Count;
            return true;
        }

        /// <summary>Le pietre senza fisica, a ogni fotogramma.</summary>
        static void Scendono(float dt)
        {
            if (s_leggere == 0 || dt <= 0f) return;
            foreach (var mu in s_mucchi)
            {
                if (mu.fase != Leggero || mu.pelle == null) continue;
                bool ferme = true;
                foreach (var c in mu.corpi)
                {
                    if (c.caduta.ferma) continue;
                    PietreMuretto.Cadi(ref c.caduta, Rilievo.Quota(c.caduta.p.x, c.caduta.p.z), dt);
                    c.t.SetPositionAndRotation(c.caduta.p, c.caduta.q);
                    ferme &= c.caduta.ferma;
                }
                if (ferme) Congela(mu);
            }
        }

        /// <summary>Un mucchio leggero diventa un disegno fermo e i suoi corpi tornano liberi. Chi sta ancora cadendo arriva a terra subito.</summary>
        static void Congela(Mucchio mu)
        {
            foreach (var c in mu.corpi)
            {
                if (c.caduta.ferma) continue;
                c.caduta.v = new Vector3(0f, c.caduta.v.y, 0f);       // giù dritta, senza saltare avanti
                for (int i = 0; i < 100 && !c.caduta.ferma; i++) PietreMuretto.Cadi(ref c.caduta, Rilievo.Quota(c.caduta.p.x, c.caduta.p.z), 0.04f);
                c.t.SetPositionAndRotation(c.caduta.p, c.caduta.q);
            }
            var ferma = new Mesh { name = "pietre ferme" };
            mu.pelle.BakeMesh(ferma, true);
            ferma.RecalculateBounds();
            var mat = mu.pelle.sharedMaterial;
            DestroyImmediate(mu.pelle);
            mu.pelle = null;
            Destroy(mu.mesh);
            mu.mesh = ferma;
            mu.go.AddComponent<MeshFilter>().sharedMesh = ferma;
            mu.go.AddComponent<MeshRenderer>().sharedMaterial = mat;
            Rilascia(mu);
        }

        static void Rilascia(Mucchio mu)
        {
            if (mu.fase == Leggero) s_leggere -= mu.corpi.Count;
            foreach (var c in mu.corpi)
            {
                if (c.t == null) continue;
                c.sotto = null;
                c.t.gameObject.SetActive(false);
                s_liberi.Push(c);
            }
            mu.corpi.Clear();
        }

        // ---- dopo

        float m_prossimo;
        int m_pronte;

        void Update()
        {
            var cam = Camera.main;
            s_vede = cam != null;
            if (!s_vede) return;
            s_occhio = cam.transform.position;
            Prepara();
            Scendono(Mathf.Min(Time.deltaTime, 0.05f));
            if (Time.time < m_prossimo) return;
            m_prossimo = Time.time + 0.2f;

            for (int i = s_frane.Count - 1; i >= 0; i--)
            {
                var f = s_frane[i];
                if (Time.time < f.quando) continue;
                s_frane.RemoveAt(i);
                int prima = s_mucchi.Count;
                Rompi(new PietreMuretto.Botta { breccia = f.b, verso = f.verso, frana = true });
                if (s_mucchi.Count > prima) SalentoAudio.PlayPietre(s_mucchi[s_mucchi.Count - 1].centro, 0.25f);
            }

            foreach (var mu in s_mucchi)
            {
                if (mu.pelle == null || mu.fase == Leggero) continue;
                float eta = Time.time - mu.da;
                if (mu.fase == 0 && eta > 3f)
                {
                    mu.fase = 1;       // i sassi non rotolano a lungo: sull'erba si fermano
                    foreach (var c in mu.corpi) { c.rb.linearDamping = 0.7f; c.rb.angularDamping = 3f; }
                }
                else if (mu.fase == 1 && eta > 8f)
                {
                    mu.fase = 2;
                    foreach (var c in mu.corpi)
                    {
                        c.rb.interpolation = RigidbodyInterpolation.None;
                        if (c.rb.linearVelocity.sqrMagnitude < 0.1f) c.rb.Sleep();      // chi sta ancora cadendo no: resterebbe per aria
                    }
                }
                foreach (var c in mu.corpi)
                {
                    Vector3 p = c.t.position;
                    if (!ReferenceEquals(c.sotto, null) && (c.sotto == null || Libera(c.sotto, p)))
                    {
                        if (c.sotto != null) c.sotto.PassaSopra(c.urto, false);      // l'auto è passata: la pietra torna solida anche per lei
                        c.sotto = null;
                    }
                    if (c.rb.IsSleeping()) continue;
                    float terra = Rilievo.Quota(p.x, p.z);
                    if (p.y > terra - 0.6f) continue;       // finita sotto terra
                    c.rb.position = new Vector3(p.x, terra + 0.1f, p.z);
                    c.rb.linearVelocity = c.rb.angularVelocity = Vector3.zero;
                }
                // chi arriva sul mucchio spinge via i sassi col paraurti, traffico compreso
                foreach (var car in Car.All)
                    if (car != null && (car.transform.position - mu.centro).sqrMagnitude < 16f * 16f) car.Paraurti();
            }
            foreach (var mu in s_mucchi)
                if (mu.pelle != null && mu.fase != Leggero && Time.time - mu.da > 5f && (mu.centro - s_occhio).sqrMagnitude > 80f * 80f) { Alleggerisci(mu); break; }

            for (int i = s_vivi.Count - 1; i >= 0; i--)
            {
                var d = new Vector2(s_occhio.x, s_occhio.z) - s_vivi[i].centro;
                if (d.sqrMagnitude < Lontano * Lontano) continue;
                Rialza(s_vivi[i]);
                s_vivi.RemoveAt(i);
                break;       // uno per volta: si rifà tutto il suo riquadro
            }
        }

        /// <summary>L'auto non è più sopra la pietra?</summary>
        static bool Libera(Car car, Vector3 p)
        {
            Vector3 d = car.transform.InverseTransformPoint(p), m = car.BodySize;
            return Mathf.Abs(d.x) > m.x * 0.5f + 0.35f || Mathf.Abs(d.z) > m.z * 0.5f + 0.35f;
        }

        /// <summary>Prima che serva, un po' per fotogramma: le pietre di ogni pezzo e una riserva di corpi.</summary>
        void Prepara()
        {
            var w = SalentoWorld.Instance;
            if (w == null || !w.IsBuilt || m_pronte < 0) return;
            if (m_pronte < Muretto.Nomi.Length) { PietreDi(Muretto.Nomi[m_pronte++]); return; }
            if (s_corpi >= PerColpo) { m_pronte = -1; return; }
            for (int i = 0; i < 4; i++) s_liberi.Push(Nuovo());
        }

        static void Rialza(Vivo v)
        {
            foreach (var p in v.parti)
            {
                v.padre.moduli.Add(p.m);
                if (p.prese == null) continue;
                if (v.padre.di.pietre != null) v.padre.di.pietre.Rimetti(p.prese);
                else foreach (var x in p.prese) x.lista.Add(x.m);
            }
            v.padre.Rifai();
            Butta(v);
        }

        static void Butta(Vivo v)
        {
            foreach (var p in v.parti)
            {
                if (p.resti != null) Destroy(p.resti);
                if (p.mesh != null) Destroy(p.mesh);
            }
            if (v.go != null) Destroy(v.go);
            if (v.mesh != null) Destroy(v.mesh);
            for (int i = s_mucchi.Count - 1; i >= 0; i--)
            {
                var mu = s_mucchi[i];
                if (mu.vivo != v) continue;
                Rilascia(mu);
                if (mu.go != null) Destroy(mu.go);
                if (mu.mesh != null) Destroy(mu.mesh);
                s_mucchi.RemoveAt(i);
            }
        }
    }
}
