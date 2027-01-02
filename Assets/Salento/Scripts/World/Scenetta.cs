using System.Collections.Generic;
using System.Threading.Tasks;
using Salento.Core;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// La vita di paese: i vecchi sulla panchina, chi spazza davanti alla porta, chi si mette fuori con la sedia, chi suona la chitarra in piazza. Sono
    /// passanti come gli altri (SalentoWalker) che per adesso stanno lì: se qualcuno spara scappano, se piove se ne vanno, se li prendi a botte reagiscono.
    /// Poche e ognuna alle sue ore; li crea PedestrianManager dove non si vede, in più rispetto all'affluenza. Nessun oggetto in scena tranne le cose.
    /// Chi lavora nei campi è in Scenetta.Campagna.cs.
    /// </summary>
    public partial class Scenetta
    {
        enum Tipo { Panchina, Scopa, Sedia, Chitarra, Ulivi, Zappa, Muretto, Gregge }

        class Uno
        {
            public SalentoWalker w;
            public Ped ped;
            public CapsuleCollider corpo;       // solo da seduti: il CharacterController è spento
            public Arnese arnese;
            public string gesto;
            public float occhi, via;            // quando guarda altrove; quando se ne va per la pioggia
            // chi lavora nei campi (Scenetta.Campagna)
            public Vector3 meta, lungo, attorno;
            public float cambia, scade, fatti;
            public int colpi;
            public bool lavora, va;
        }

        static readonly List<Scenetta> s_tutte = new List<Scenetta>();
        static readonly List<Abbattibili.Cosa> s_panchine = new List<Abbattibili.Cosa>();
        static readonly List<Soglie.Porta> s_porte = new List<Soglie.Porta>();
        static float s_prossima;
        static Task<float[]> s_musica;
        static AudioClip s_clip;

        readonly Tipo m_tipo;
        readonly Vector3 m_dove, m_fuori;       // il posto, e da che parte guarda
        readonly List<Uno> m_chi = new List<Uno>();
        readonly List<GameObject> m_cose = new List<GameObject>();
        Abbattibili.Cosa m_panchina;
        AudioSource m_suono;
        Uno m_parla;
        float m_turno, m_cambia, m_ascolta;
        int m_frame = -1, m_colpi;
        // chi spazza
        Vector3 m_lungo, m_meta;
        bool m_lavora = true;
        float m_fatti;

        Scenetta(Tipo tipo, Vector3 dove, Vector3 fuori) { m_tipo = tipo; m_dove = dove; m_fuori = fuori; s_tutte.Add(this); }

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Azzera() { s_tutte.Clear(); s_prossima = 0f; s_clip = null; s_musica = null; }

        /// <summary>Quanti passanti adesso stanno in una scena: non contano nell'affluenza.</summary>
        public static int Gente { get { int n = 0; foreach (var s in s_tutte) n += s.m_chi.Count; return n; } }

        // ---------------------------------------------------------------- quando e dove
        static int Massimo(Tipo t) => t == Tipo.Panchina ? (Cellulare.Attivo ? 1 : 3) : t == Tipo.Chitarra || Cellulare.Attivo ? 1 : 2;

        /// <summary>Da 0 a 1: quanto è l'ora giusta. Alla controra non c'è nessuno.</summary>
        static float Ora(Tipo t, float h)
        {
            static float Fra(float h, float da, float a) => Mathf.Clamp01(Mathf.Min((h - da) / 0.5f, (a - h) / 0.5f));
            switch (t)
            {
                case Tipo.Panchina: return Mathf.Max(0.7f * Fra(h, 8f, 12.7f), Fra(h, 16.5f, 22f));
                case Tipo.Scopa: return Mathf.Max(Fra(h, 6.3f, 11f), 0.35f * Fra(h, 17f, 19f));
                case Tipo.Sedia: return Mathf.Max(0.3f * Fra(h, 9f, 12f), 0.9f * Fra(h, 17.5f, 23f));
                default: return Mathf.Max(0.5f * Fra(h, 10.5f, 13f), Fra(h, 18f, 23.8f));
            }
        }

        /// <summary>Lo stesso posto nelle stesse tre ore dice sempre la stessa cosa: una panchina vuota non si riempie a girarci attorno.</summary>
        static float Caso(Vector3 p, Tipo t, float h)
        {
            unchecked
            {
                uint x = (uint)(Mathf.RoundToInt(p.x * 2f) * 73856093) ^ (uint)(Mathf.RoundToInt(p.z * 2f) * 19349663) ^ (uint)(((int)(h / 3f) + 1) * 83492791) ^ (uint)((int)t * 2654435);
                x = (x ^ (x >> 15)) * 2246822519u; x = (x ^ (x >> 13)) * 3266489917u; x ^= x >> 16;
                return (x & 0xffffff) / (float)0x1000000;
            }
        }

        /// <summary>Ogni tanto mette su una scena in un posto che non si vede. Falso se non ha fatto niente.</summary>
        public static bool Cerca(SalentoWorld world, RoadNetwork net, Vector3 focus, System.Random rng, bool buio, float da, float a)
        {
            if (Time.time < s_prossima && !buio) return false;
            s_prossima = Time.time + 1.1f;
            if (SalentoAtmosphere.Pioggia > 0.03f || Gym.Attiva || (WantedSystem.Instance != null && WantedSystem.Instance.Stars > 1)) return false;
            float h = SalentoAtmosphere.Instance != null ? SalentoAtmosphere.Instance.Hours : 12f;
            var tipo = (Tipo)rng.Next(4);
            float ora = Ora(tipo, h);
            int gia = 0;
            foreach (var s in s_tutte) if (s.m_tipo == tipo) gia++;
            if (ora <= 0f || gia >= Massimo(tipo)) return false;
            bool Va(Vector3 p)
            {
                float d = Vector3.Distance(p, focus);
                if (d < da || d > a || (!buio && d < 60f && PedestrianManager.SiVede(p))) return false;
                foreach (var s in s_tutte) if ((s.m_dove - p).sqrMagnitude < 8f * 8f) return false;      // mai due attaccate
                return true;
            }

            if (tipo == Tipo.Panchina)
            {
                Abbattibili.Panchine(focus, a, s_panchine);
                for (int i = 0, k = s_panchine.Count; i < s_panchine.Count; i++)
                {
                    var p = s_panchine[(i + rng.Next(k)) % k];
                    if (p.giu || Caso(p.piede, tipo, h) > 0.6f * ora || !Va(p.piede)) continue;
                    return Seduti(p, rng);
                }
                return false;
            }
            if (tipo == Tipo.Chitarra)
            {
                var vicini = PedestrianManager.LocalSidewalks;
                for (int i = 0; i < 24 && vicini.Count > 0; i++)
                {
                    var sw = net.sidewalks[vicini[rng.Next(vicini.Count)]];
                    if (sw.via.piazza == 0 && sw.via.kind != "pedestrian") continue;
                    Vector3 lato = Vector3.Cross(Vector3.up, sw.dir).normalized * (rng.NextDouble() < 0.5 ? -1f : 1f);
                    Vector3 p = sw.pos + lato * (sw.via.piazza != 0 ? sw.halfWidth + 1.1f : Mathf.Max(0.5f, sw.halfWidth - 0.8f));
                    if (!Va(p) || !Terra(p, out p) || Caso(new Vector3(Mathf.Floor(p.x / 40f), 0f, Mathf.Floor(p.z / 40f)), tipo, h) > 0.7f * ora || !Libero(p, 0.5f) || !Libero(p - lato * 1f, 0.45f)) continue;
                    return Musica(p, -lato, rng);
                }
                return false;
            }
            Soglie.Vicine(focus, a, s_porte);
            for (int i = 0; i < 14 && s_porte.Count > 0; i++)
            {
                var porta = s_porte[rng.Next(s_porte.Count)];
                Vector3 lungo = Vector3.Cross(Vector3.up, porta.fuori) * (rng.NextDouble() < 0.5 ? -1f : 1f);
                bool sedia = tipo == Tipo.Sedia;
                Vector3 p = porta.dove + porta.fuori * (sedia ? 0.72f : 0.95f) + lungo * (sedia ? 1.15f : 0.2f);
                if (Caso(porta.dove, tipo, h) > 0.16f * ora || !Va(Rilievo.A(p)) || !Terra(p, out p) || !Libero(p, 0.3f) || SullaStrada(net, p)) continue;
                return sedia ? Fuori(p, porta.fuori, rng) : Spazza(p, porta.fuori, lungo, rng);
            }
            return false;
        }

        static bool Terra(Vector3 p, out Vector3 q)
        {
            q = Rilievo.A(p);
            if (!Physics.Raycast(q + Vector3.up * 2.2f, Vector3.down, out var h, 4f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore) || h.normal.y < 0.97f || h.rigidbody != null) return false;
            q = h.point;
            return true;
        }

        static bool Libero(Vector3 p, float r) => !Physics.CheckCapsule(p + Vector3.up * (r + 0.15f), p + Vector3.up * 1.6f, r, ~0, QueryTriggerInteraction.Ignore);

        /// <summary>In mezzo alle auto no: nelle vie strette dei centri, dove si cammina in mezzo, sì.</summary>
        static bool SullaStrada(RoadNetwork net, Vector3 p)
        {
            foreach (int i in PedestrianManager.LocalSidewalks)
            {
                var sw = net.sidewalks[i];
                Vector3 d = p - sw.pos;
                d.y = 0f;
                if (d.sqrMagnitude > 12f * 12f || sw.via.ztl != 0 || sw.via.piazza != 0 || sw.via.kind == "pedestrian" || sw.via.kind == "living_street" || sw.via.kind == "footway") continue;
                Vector3 dir = new Vector3(sw.dir.x, 0f, sw.dir.z).normalized;
                if (Mathf.Abs(Vector3.Dot(d, dir)) < 8f && Mathf.Abs(Vector3.Dot(d, Vector3.Cross(Vector3.up, dir))) < sw.halfWidth - 0.1f) return true;
            }
            return false;
        }

        // ---------------------------------------------------------------- chi ci sta
        static readonly string[] s_vecchi = { "anziano" }, s_vecchie = { "anziana" }, s_tutti = { "anziano", "anziano", "anziana" }, s_casa = { "anziana", "donna" }, s_giovani = { "giovane", "turista" };

        Uno Entra(string[] archetipi, Vector3 p, Vector3 verso, System.Random rng, bool seduto, ArneseConti.Cosa cosa)
        {
            CharacterCatalog.Semina(rng, archetipi[rng.Next(archetipi.Length)], out int modello, out int seme);
            var ped = Ped.Spawn(modello, p + Vector3.up * (seduto ? 0f : 0.1f), Quaternion.LookRotation(verso), seme);
            var w = ped.gameObject.AddComponent<SalentoWalker>();
            w.Init(ped, rng.Next());
            PedestrianManager.Adopt(w);
            var u = new Uno { w = w, ped = ped, occhi = Time.time + Random.Range(0.5f, 4f) };
            w.Scenetta = this;
            if (seduto)
            {
                // la posa (Sitting_Idle_Loop) è seduta a 45 cm, col bacino 33 cm dietro ai piedi
                float alto = 1f;
                if (ped.TryGetComponent<CharacterController>(out var cc)) { alto = cc.height / 1.75f; cc.enabled = false; }
                ped.transform.position = p + Vector3.up * (0.445f - 0.45f * alto);
                u.corpo = ped.gameObject.AddComponent<CapsuleCollider>();
                u.corpo.radius = 0.25f;
                u.corpo.height = 0.95f;
                u.corpo.center = new Vector3(0f, 0.85f, -0.25f);
                ped.Petto = 0.95f;
                Fa(u, "Siede", 0f);
            }
            if (seduto || cosa != ArneseConti.Cosa.Niente) u.arnese = Arnese.Dai(ped, cosa, seduto);
            m_chi.Add(u);
            return u;
        }

        static bool Seduti(Abbattibili.Cosa p, System.Random rng)
        {
            Vector3 fuori = Vector3.Cross(p.destra, Vector3.up).normalized;
            var s = new Scenetta(Tipo.Panchina, p.piede, fuori) { m_panchina = p };
            double caso = rng.NextDouble();
            int quanti = caso < 0.3 ? 1 : caso < 0.8 ? 2 : 3;
            float solo = rng.NextDouble() < 0.5 ? -0.42f : 0.42f;
            for (int i = 0; i < quanti; i++)
            {
                float x = quanti == 1 ? solo : quanti == 2 ? (i == 0 ? -0.36f : 0.36f) : (i - 1) * 0.53f;
                Vector3 verso = Quaternion.AngleAxis(quanti > 1 ? -Mathf.Sign(x) * (x == 0f ? 0f : 9f) : 0f, Vector3.up) * fuori;      // si girano un po' l'uno verso l'altro
                bool bastone = rng.NextDouble() < 0.45;
                s.Entra(s_tutti, p.piede + p.destra * x + fuori * 0.20f, verso, rng, true, bastone ? ArneseConti.Cosa.Bastone : ArneseConti.Cosa.Niente);
            }
            return true;
        }

        static bool Fuori(Vector3 p, Vector3 fuori, System.Random rng)
        {
            var s = new Scenetta(Tipo.Sedia, p, fuori);
            s.Oggetto("sedia_paglia", p - fuori * 0.31f, fuori);
            s.Entra(rng.NextDouble() < 0.7 ? s_vecchie : s_vecchi, p, fuori, rng, true, rng.NextDouble() < 0.3 ? ArneseConti.Cosa.Bastone : ArneseConti.Cosa.Niente);
            return true;
        }

        static bool Musica(Vector3 p, Vector3 verso, System.Random rng)
        {
            var s = new Scenetta(Tipo.Chitarra, p, verso);
            s.Oggetto("sedia_paglia", p - verso * 0.31f, verso);
            s.Oggetto("chitarra_custodia", p + verso * 0.55f + Vector3.Cross(Vector3.up, verso) * 0.75f, Quaternion.AngleAxis(60f, Vector3.up) * verso);      // di fianco: il coperchio alzato non gli copre le gambe
            var u = s.Entra(s_giovani, p, verso, rng, true, ArneseConti.Cosa.Chitarra);
            s.m_suono = u.ped.gameObject.AddComponent<AudioSource>();
            s.m_suono.playOnAwake = false;
            s.m_suono.loop = true;
            s.m_suono.spatialBlend = 1f;
            s.m_suono.dopplerLevel = 0f;
            s.m_suono.rolloffMode = AudioRolloffMode.Linear;
            s.m_suono.minDistance = 2.5f;
            s.m_suono.maxDistance = 38f;
            u.arnese.Suono = s.m_suono;
            s.m_ascolta = Time.time + Random.Range(4f, 9f);
            if (s_clip == null && s_musica == null) s_musica = Task.Run(() => SuonoChitarra.Campioni(22050));
            return true;
        }

        static bool Spazza(Vector3 p, Vector3 fuori, Vector3 lungo, System.Random rng)
        {
            // spazza andando lungo il muro, col muro di lato
            var s = new Scenetta(Tipo.Scopa, p, fuori) { m_lungo = lungo, m_meta = p };
            s.Entra(s_casa, p, lungo, rng, false, ArneseConti.Cosa.Scopa);
            return true;
        }

        void Oggetto(string modello, Vector3 p, Vector3 verso)
        {
            var world = SalentoWorld.Instance;
            var o = world != null ? OsmTownBuilder.Lib(world.Materials).CreaOggetto(modello, null) : null;
            if (!o.HasValue) return;
            o.Value.oggetto.SetPositionAndRotation(p, Quaternion.LookRotation(verso));
            m_cose.Add(o.Value.oggetto.gameObject);
        }

        // ---------------------------------------------------------------- che cosa fanno
        static void Fa(Uno u, string stato, float dissolvenza = 0.5f)
        {
            if (u.gesto == stato) return;
            u.gesto = stato;
            u.ped.Gesto(stato, 0f, dissolvenza);
        }

        /// <summary>Ogni passante lo chiama a ogni fotogramma finché sta qui. Falso: da adesso va per conto suo.</summary>
        public bool Segui(SalentoWalker w)
        {
            Uno u = null;
            for (int i = 0; i < m_chi.Count; i++) if (m_chi[i].w == w) { u = m_chi[i]; break; }
            if (u == null) return false;
            if (u.ped.ATerra || u.ped.IsInCraft || (m_panchina != null && m_panchina.giu)) { Lascia(w, true); return false; }
            // piove: uno per volta si alzano e vanno
            if (u.via <= 0f && m_tipo != Tipo.Gregge && (SalentoAtmosphere.Pioggia > 0.12f || (InCampagna && FineGiornata()))) u.via = Time.time + Random.Range(0.8f, 5f);
            if (u.via > 0f && Time.time >= u.via) { Lascia(w, false); return false; }

            w.Stand();
            if (Time.time >= u.occhi) Guarda(u);
            if (m_tipo == Tipo.Scopa) Ramazza(u);
            if (InCampagna && !Campagna(u)) return false;
            if (m_frame == Time.frameCount) return true;
            m_frame = Time.frameCount;
            if (m_tipo == Tipo.Panchina && m_chi.Count > 1) Parlano();
            if (m_tipo == Tipo.Chitarra) Suona(u);
            return true;
        }

        /// <summary>Chi sta seduto guarda chi passa: prima di tutto chi gioca, se no qualcuno per la via.</summary>
        void Guarda(Uno u)
        {
            if (m_tipo == Tipo.Scopa && m_lavora) { u.occhi = Time.time + 1f; u.ped.Guarda(u.w.transform.position + u.w.transform.forward * 0.9f + Vector3.up * 0.2f, 1.2f); return; }
            if (InCampagna && Occupato(u)) return;
            var io = Ped.Instance;
            Vector3 qui = u.w.transform.position;
            float quanto = Random.Range(2f, 4.5f);
            u.occhi = Time.time + quanto + Random.Range(0.5f, 5f);
            if (u == m_parla || (m_tipo == Tipo.Chitarra && Random.value < 0.6f)) return;      // chi suona si guarda le mani
            if (io != null && !io.IsInCraft && (io.transform.position - qui).sqrMagnitude < 9f * 9f && Random.value < 0.7f) { u.ped.Guarda(io.transform, quanto); return; }
            var gente = PedestrianManager.Passanti;
            for (int i = 0, k = gente.Count; i < 6 && k > 0; i++)
            {
                var g = gente[Random.Range(0, k)];
                if (g == null || g == u.w || g.Scenetta == this || (g.transform.position - qui).sqrMagnitude > 14f * 14f) continue;
                u.ped.Guarda(g.transform, quanto);
                return;
            }
        }

        void Parlano()
        {
            if (Time.time < m_turno) return;
            bool tace = m_parla != null && Random.value < 0.35f;      // ogni tanto stanno zitti e guardano la strada
            var prima = m_parla;
            m_turno = Time.time + (tace ? Random.Range(3f, 9f) : Random.Range(3f, 7f));
            if (tace) m_parla = null;
            else do m_parla = m_chi[Random.Range(0, m_chi.Count)]; while (m_parla == prima);
            foreach (var u in m_chi)
            {
                u.ped.IsTalking = u == m_parla;
                // chi ha il bastone ci tiene su le mani: parla e basta
                Fa(u, u == m_parla && (u.arnese == null || !u.arnese.InMano) ? "SiedeParla" : "Siede");
                if (m_parla == null) continue;
                var chi = u == m_parla ? m_chi[(m_chi.IndexOf(u) + 1) % m_chi.Count] : m_parla;
                u.ped.Guarda(chi.w.transform, Random.Range(2f, 6f));
                u.occhi = m_turno;
            }
        }

        void Suona(Uno u)
        {
            if (s_clip == null && s_musica != null && s_musica.IsCompleted)
            {
                if (s_musica.Status == TaskStatus.RanToCompletion)
                {
                    var s = s_musica.Result;
                    s_clip = AudioClip.Create("chitarra", s.Length, 1, 22050, false);
                    s_clip.SetData(s, 0);
                }
                s_musica = null;
            }
            if (m_suono == null) return;
            m_suono.volume = SalentoAudio.AmbienteVolume * 0.85f;
            if (!m_suono.isPlaying && s_clip != null) { m_suono.clip = s_clip; m_suono.Play(); }
            if (Time.time < m_ascolta) return;
            // qualcuno che passa si ferma ad ascoltare
            m_ascolta = Time.time + Random.Range(7f, 16f);
            SalentoWalker.Ascolta(u.w.transform, 11f, 3);
        }

        void Ramazza(Uno u)
        {
            var t = u.w.transform;
            if (Time.time >= m_cambia)
            {
                // un po' spazza, un po' si riposa appoggiata al manico
                m_lavora = m_colpi++ % 2 == 0;
                m_cambia = Time.time + (m_lavora ? Random.Range(9f, 18f) : Random.Range(4f, 9f));
                u.occhi = Time.time + 0.4f;
            }
            if (u.arnese != null) u.arnese.Lavora = m_lavora;
            if (!m_lavora) return;
            m_fatti += Time.deltaTime;
            Vector3 d = m_meta - t.position;
            d.y = 0f;
            if (m_fatti > ArneseConti.Colpo * 2f)
            {
                // ogni due colpi un passetto; in fondo alla casa si gira e torna
                m_fatti = 0f;
                if (Mathf.Abs(Vector3.Dot(t.position + t.forward * 0.4f - m_dove, m_lungo)) > 1.7f || !Libero(t.position + t.forward * 0.9f, 0.28f)) m_lungo = -m_lungo;
                m_meta = t.position + m_lungo * 0.34f;
                m_meta += m_fuori * Mathf.Clamp(Vector3.Dot(m_dove - m_meta, m_fuori), -0.2f, 0.2f);
            }
            else if (d.sqrMagnitude > 0.12f * 0.12f && m_fatti < 1.6f && Vector3.Dot(d, m_lungo) > 0f)
            {
                u.ped.IsWalkOn = true;
                u.ped.Frena(0.45f);
                u.ped.Movement = d.normalized;
                return;
            }
            if (Vector3.Angle(t.forward, m_lungo) > 4f) t.rotation = Quaternion.RotateTowards(t.rotation, Quaternion.LookRotation(m_lungo), 110f * Time.deltaTime);
        }

        // ---------------------------------------------------------------- andarsene
        /// <summary>Uno se ne va. fuga: scappa e lascia cadere tutto; se no si alza con calma e quello che aveva lo appoggia (il bastone se lo porta).</summary>
        public void Lascia(SalentoWalker w, bool fuga)
        {
            for (int i = m_chi.Count - 1; i >= 0; i--)
            {
                var u = m_chi[i];
                if (u.w != w) continue;
                m_chi.RemoveAt(i);
                if (u == m_parla) { m_parla = null; m_turno = 0f; }
                Esce(u, fuga);
            }
        }

        void Esce(Uno u, bool fuga)
        {
            u.w.Scenetta = null;
            u.ped.IsTalking = false;
            bool seduto = u.corpo != null, basso = seduto || u.gesto == "Raccoglie";
            if (seduto) Object.Destroy(u.corpo);
            if (basso)
            {
                u.ped.Petto = 1.05f;
                if (!u.ped.IsDead && !u.ped.IsInCraft)
                {
                    if (u.ped.TryGetComponent<CharacterController>(out var cc)) cc.enabled = true;      // anche se l'hanno buttato giù: senza, non si rialzerebbe
                    if (!u.ped.InBalia && !u.ped.ATerra) u.ped.Gesto("A piedi", 0f, fuga ? 0.25f : 0.6f);
                }
            }
            if (m_suono != null) { Object.Destroy(m_suono); m_suono = null; }
            if (u.arnese != null)
            {
                u.arnese.Seduto = false;
                if (fuga) u.arnese.Molla();
                else if (InCampagna) PosaATerra(u);
                else if (m_tipo == Tipo.Scopa || m_tipo == Tipo.Chitarra)
                {
                    // la scopa contro il muro di casa, la chitarra contro la sedia
                    Vector3 p = m_tipo == Tipo.Scopa ? m_dove - m_fuori * 0.55f : m_dove + Vector3.Cross(Vector3.up, m_fuori) * 0.36f - m_fuori * 0.16f + Vector3.up * 0.34f;
                    if (m_tipo == Tipo.Scopa && Terra(p, out var q)) p = q;
                    Vector3 su = (Vector3.up - m_fuori * (m_tipo == Tipo.Scopa ? 0.22f : 0.20f)).normalized;
                    var o = u.arnese.Appoggia(p, Quaternion.LookRotation(Vector3.ProjectOnPlane(m_fuori, su), su));
                    if (o != null) m_cose.Add(o.gameObject);
                }
            }
            if (!fuga) u.w.Riparte(basso ? 0.7f : 0.3f);
        }

        /// <summary>Toglie chi non c'è più, e le cose di una scena finita quando nessuno le vede.</summary>
        public static void Riordina(Vector3 focus)
        {
            for (int i = s_tutte.Count - 1; i >= 0; i--)
            {
                var s = s_tutte[i];
                s.Mezzo();
                for (int k = s.m_chi.Count - 1; k >= 0; k--)
                {
                    var u = s.m_chi[k];
                    if (u.w == null || u.ped == null) { if (u == s.m_parla) s.m_parla = null; s.m_chi.RemoveAt(k); }
                    else if (u.ped.IsDead) s.Lascia(u.w, true);
                }
                if (s.m_chi.Count > 0) continue;
                Vector3 dove = s.m_gregge != null ? s.m_gregge.Centro : s.m_dove;
                float d = Vector3.Distance(dove, focus);
                if ((s.m_cose.Count > 0 || s.m_gregge != null) && d < (s.InCampagna ? 200f : 150f) && (d < 25f || PedestrianManager.SiVede(dove) || (s.m_gregge != null && s.m_gregge.Visto()))) continue;
                s.ViaCampagna();
                foreach (var o in s.m_cose) if (o != null) Object.Destroy(o);
                s_tutte.RemoveAt(i);
            }
        }
    }

    /// <summary>Le porte di casa sulla via, segnate da chi costruisce il paese (OsmTownBuilder): dove sta la gente che esce davanti all'uscio.</summary>
    public static class Soglie
    {
        public struct Porta { public Vector3 dove, fuori; public int owner; }      // in piano, sul filo del muro; fuori: verso la via

        const float Cella = 40f;
        static readonly Dictionary<Vector2Int, List<Porta>> s_celle = new Dictionary<Vector2Int, List<Porta>>();

        static Vector2Int CellaDi(Vector3 p) => new Vector2Int(Mathf.FloorToInt(p.x / Cella), Mathf.FloorToInt(p.z / Cella));

        public static void Add(Vector3 dove, Vector3 fuori)
        {
            if (!Application.isPlaying) return;
            dove.y = 0f;
            var k = CellaDi(dove);
            if (!s_celle.TryGetValue(k, out var l)) s_celle[k] = l = new List<Porta>();
            l.Add(new Porta { dove = dove, fuori = fuori, owner = PropInstancer.Owner });
        }

        public static void Dimentica(int owner) { foreach (var l in s_celle.Values) l.RemoveAll(p => p.owner == owner); }

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Azzera() => s_celle.Clear();

        public static void Vicine(Vector3 p, float raggio, List<Porta> dentro)
        {
            dentro.Clear();
            var c = CellaDi(p);
            int r = Mathf.CeilToInt(raggio / Cella);
            for (int x = -r; x <= r; x++)
                for (int z = -r; z <= r; z++)
                    if (s_celle.TryGetValue(new Vector2Int(c.x + x, c.y + z), out var l))
                        foreach (var q in l) { float dx = q.dove.x - p.x, dz = q.dove.z - p.z; if (dx * dx + dz * dz < raggio * raggio) dentro.Add(q); }
        }
    }
}
