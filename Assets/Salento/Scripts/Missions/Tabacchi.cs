using System.Collections;
using System.Collections.Generic;
using Salento.Core;
using Salento.World;
using UnityEngine;

namespace Salento.Missions
{
    /// <summary>
    /// I negozi con la cassa (rapine.json), uno per ogni copia di questo script: il tabacchi di Galatina, l'alimentari di Nardò. Ci si entra a piedi
    /// dalla porta (stanze "tabacchi_interno" e "putea_interno", Tools/modelli/tabacchi.py e putea.py, dietro la facciata vera: World/StanzeVere.cs).
    /// Solo nella Gym si entra col tasto e la stanza sta 45 m sotto, ed è quella del primo. Bancone, cassa e porta stanno allo stesso posto in tutte.
    /// Al banco un caffè o un panino; puntando un'arma a chi sta alla cassa si alzano le mani e la cassa si apre, una mazzetta per volta sul bancone:
    /// più si resta e più si porta via, ma più è facile che qualcuno chiami i carabinieri. A viso scoperto ti riconoscono: per qualche
    /// giorno lì non entri più, e poi telefona la nonna. Col passamontagna no. Regole e testi: Rapine.cs.
    /// </summary>
    public partial class Tabacchi : MonoBehaviour
    {
        const float Sotto = 45f, Mirino = 14f;       // gradi fra il centro dello schermo e chi sta alla cassa

        // ---- posizioni nella stanza (Unity: x di lato, z verso il fondo; sono quelle di Tools/modelli/tabacchi.py, putea.py e negozio.py)
        static readonly Vector3 Arrivo = new Vector3(0f, 0.05f, -2.4f), Porta = new Vector3(0f, 0f, -3.3f), PostoCassiera = new Vector3(0.72f, 0.05f, 2.25f), Cassa = new Vector3(0.72f, 1.02f, 1.36f);
        const float Apertura = 0.26f;                 // metri di cassetto fuori

        enum Stato { Fuori, Entra, Dentro, Esce }
        enum Punto { Niente, Porta, Banco }

        static readonly List<Tabacchi> s_tutti = new List<Tabacchi>();
        bool m_primo;                                 // tiene il conto delle ore e fa telefonare la nonna, per tutti
        readonly System.Random m_caso = new System.Random();
        Stato m_stato;
        float m_nero;
        SalentoActivities.ActivitySpot m_spot;
        Rapine.Negozio m_negozio;
        Transform m_stanza, m_cassetto;
        Transform[] m_mazzette;
        MeshRenderer m_vetrina;
        Punto m_vicino;

        // ---- la porta vera (nella Gym non c'è)
        const float Arriva = 30f, VaVia = 55f;       // metri dalla porta: chi sta alla cassa compare e sparisce
        PortaVera m_porta;
        BoxCollider m_tappo;                         // il vano chiuso, dove la porta è finta
        bool m_visita, m_accesa = true;
        readonly List<Light> m_luci = new List<Light>();

        // questa visita
        Ped m_lei;
        ManoAlzata m_mani;
        PlayerController m_chi;
        Coroutine m_scena;
        bool m_rapina, m_visto, m_allarme, m_ferita;
        int m_cassa, m_uscite, m_sulBanco, m_presi;
        float m_da, m_tiroFino, m_prossima, m_aperto;
        string m_prendi;

        float m_ora = -1f, m_prossimaOra;
        static float s_telefona;                      // quando telefona
        Coroutine m_chiamata;

        /// <summary>Il giocatore è dentro (o ci sta entrando o uscendo).</summary>
        public static bool Dentro { get { foreach (var t in s_tutti) if (t.m_stato != Stato.Fuori) return true; return false; } }
        /// <summary>Lo schermo è nero, o quasi.</summary>
        public static bool Buio { get { foreach (var t in s_tutti) if (t.m_nero > 0f) return true; return false; } }
        /// <summary>C'è già un invito sullo schermo.</summary>
        public static bool Invita { get { foreach (var t in s_tutti) if (t.Invito) return true; return false; } }
        bool Invito => m_stato == Stato.Dentro && m_vicino != Punto.Niente;
        static Tabacchi Quello(Rapine.Negozio n) { foreach (var t in s_tutti) if (n != null && t.m_negozio == n) return t; return null; }

        static SalentoSave Save => MissionManager.Instance.Save;
        static void Avvisa(string s, float secondi = 5f) => AutoSuCommissione.Instance?.Avvisa(s, secondi);

        void Awake()
        {
            useGUILayout = false;
            int quale = GetComponents<Tabacchi>().Length - 1;
            s_tutti.Add(this);
            if (quale < Rapine.R.negozi.Count) m_negozio = Rapine.R.negozi[quale];
            m_primo = quale == 0;
            if (!m_primo) return;
            s_telefona = 0f;
            if (!Gym.Attiva) for (int i = 1; i < Rapine.R.negozi.Count; i++) gameObject.AddComponent<Tabacchi>();
        }
        void OnDestroy() => s_tutti.Remove(this);

        // ------------------------------------------------------------------ alla porta

        static readonly KeyCode[] s_tasti = new KeyCode[2];
        static readonly string[] s_azioni = new string[2];

        /// <summary>L'invito davanti alla porta: entrare, e mettersi o togliersi il passamontagna.</summary>
        public static void InvitoPorta(SalentoActivities.ActivitySpot spot, KeyCode usa)
        {
            var n = Rapine.Di(spot.poi);
            if (n == null || !Hud.Adesso || Dentro) return;
            var s = Rapine.Di(Save, n);
            bool aperto = s.ferita <= 0f && Orario(n), offesa = s.offesa > 0f && !Passamontagna.Addosso;
            var io = Quello(n);
            bool vera = io != null && io.m_porta != null;
            if (vera && aperto && !offesa && !Passamontagna.SiPuo) return;      // si entra e basta
            int righe = 0;
            if (aperto && (offesa || !vera)) { s_tasti[0] = usa; s_azioni[0] = offesa ? "Bussa" : "Entra"; righe = 1; }
            if (Passamontagna.SiPuo) { s_tasti[righe] = Passamontagna.Tasto; s_azioni[righe++] = Passamontagna.Azione; }
            string sotto = s.ferita > 0f ? "Chiuso: riapre fra qualche giorno" : !aperto ? "Chiuso a quest'ora" : offesa ? "Ti hanno riconosciuto: per qualche giorno non ti vogliono vedere"
                : Passamontagna.Addosso ? "Col passamontagna non ti riconoscono" : n.banco.sotto;
            Hud.InvitoLuogo(spot.title, Hud.Tufo, sotto, s_tasti, s_azioni, righe);
        }

        static bool Orario(Rapine.Negozio n) => Gym.Attiva || SalentoAtmosphere.Instance == null || n.Aperto(SalentoAtmosphere.Instance.Hours);

        /// <summary>Il tasto davanti alla porta.</summary>
        public static void Usa(SalentoActivities.ActivitySpot spot, Ped ped)
        {
            var n = Rapine.Di(spot.poi);
            var io = Quello(n);
            if (io == null || io.m_stato != Stato.Fuori) return;
            var s = Rapine.Di(Save, n);
            if (s.ferita > 0f || !Orario(n)) return;
            if (io.m_porta != null && (s.offesa <= 0f || Passamontagna.Addosso)) return;      // la porta è aperta: ci pensano i piedi
            ped.TriggerInteract();
            SalentoAudio.PlayUi("hit");
            if (s.offesa > 0f && !Passamontagna.Addosso)
            {
                foreach (var l in Rapine.Una(n.cassiera.chiuso, n.cassiera.nome, io.m_caso)) MissionManager.Instance.ShowSubtitle(l);
                return;
            }
            if (io.m_stanza == null && !io.Costruisci()) return;
            io.m_spot = spot;
            io.m_stato = Stato.Entra;
        }

        /// <summary>La stanza va dietro questa porta. La chiede PortaVera quando chi gioca è in zona; vero quando c'è.</summary>
        public static bool Dietro(PortaVera porta)
        {
            var n = Rapine.Di(porta.Poi);
            var io = Quello(n);
            if (io == null) return false;
            if (io.m_porta == porta) return true;
            if (MissionManager.Instance == null || (io.m_stanza == null && !io.Costruisci())) return false;
            io.Finisce(false);
            io.Via();
            io.m_porta = porta;
            io.m_tappo.enabled = false;
            porta.Posa(io.m_stanza);
            return true;
        }

        // ------------------------------------------------------------------ costruzione (una volta)

        bool Costruisci()
        {
            var lib = OsmTownBuilder.Lib(SalentoWorld.Instance.Materials);
            string nome = m_negozio.stanza + "_interno";
            if (lib == null || !lib.Has(nome)) return false;
            m_stanza = new GameObject(m_negozio.nome + " (interno)").transform;
            var modello = lib.CreaOggetto(nome, m_stanza).Value.oggetto;
            SalaSlotInterno.Accendi(modello);
            var chiusa = Gym.Attiva ? lib.CreaOggetto(nome + "_porta", m_stanza)?.oggetto : null;      // la porta ferma e la via disegnata dietro i vetri
            if (chiusa != null)
            {
                SalaSlotInterno.Accendi(chiusa);
                m_vetrina = chiusa.Find("prop_neon_strada")?.GetComponent<MeshRenderer>();
            }

            BoxCollider Muro(float x, float y, float z, float lx, float ly, float lz)
            {
                var c = m_stanza.gameObject.AddComponent<BoxCollider>();
                c.center = new Vector3(x, y, z);
                c.size = new Vector3(lx, ly, lz);
                return c;
            }
            Muro(0f, -0.15f, 0f, 6.2f, 0.3f, 7.2f);
            Muro(0f, 3.15f, 0f, 6.2f, 0.3f, 7.2f);                  // la volta comincia qui: la telecamera resta sotto
            Muro(-2.95f, 1.5f, 0f, 0.3f, 3f, 7.2f);
            Muro(2.95f, 1.5f, 0f, 0.3f, 3f, 7.2f);
            PortaVera.Parete(m_stanza.gameObject, 2.8f, -3.3f, 3f, -0.5f, 0.5f, 2.3f);
            m_tappo = Muro(0f, 1.15f, -3.45f, 1f, 2.3f, 0.3f);
            Muro(0f, 1.5f, 3.45f, 5.6f, 3f, 0.3f);
            Muro(0f, 0.51f, 1.46f, 5.6f, 1.02f, 0.68f);             // bancone, da parete a parete
            if (m_negozio.stanza == "putea")
            {
                Muro(-0.71f, 0.49f, 3.07f, 4.16f, 0.98f, 0.48f);    // cassetti della pasta
                Muro(-2.6f, 1.1f, -0.4f, 0.4f, 2.2f, 2.7f);         // scaffale delle conserve
                Muro(-2.5f, 0.25f, -2.55f, 0.5f, 0.5f, 1.42f);      // sacchi dei legumi
                Muro(-2.02f, 0.21f, -2.94f, 0.46f, 0.42f, 0.46f);
                Muro(2.48f, 1.02f, 0.56f, 0.64f, 2.04f, 0.64f);     // frigo
                Muro(2.45f, 0.44f, -0.52f, 0.62f, 0.88f, 0.62f);    // botte
                Muro(2.51f, 0.4f, -1.59f, 0.56f, 0.8f, 1.46f);      // damigiane e capasone
                Muro(1.62f, 0.3f, -2.88f, 1.46f, 0.6f, 0.84f);      // frutta
            }
            else
            {
                Muro(-0.72f, 0.49f, 3.05f, 4.16f, 0.98f, 0.52f);        // mobile del bar e cassettiera sotto i pacchetti
                Muro(-2.55f, 1.05f, -1.26f, 0.52f, 2.1f, 2.98f);        // riviste
                Muro(2.44f, 0.43f, -2.42f, 0.72f, 0.86f, 1.18f);        // gelati
                Muro(2.48f, 1.02f, -1.3f, 0.64f, 2.04f, 0.64f);         // frigo
                Muro(2.3f, 0.85f, -0.72f, 0.4f, 1.7f, 0.4f);            // cartoline
                Muro(-2.5f, 0.38f, 0.72f, 0.36f, 0.76f, 0.36f);         // sgabelli
                Muro(2.42f, 0.38f, 0.70f, 0.36f, 0.76f, 0.36f);
                Muro(-1.42f, 0.35f, -2.88f, 0.6f, 0.7f, 0.6f);          // palloni
                Muro(0.95f, 0.25f, -2.98f, 0.32f, 0.5f, 0.32f);         // cestino
            }

            foreach (float z in new[] { -1.5f, 1f })                 // sotto le quattro lampade
                foreach (float x in new[] { -1.35f, 1.35f })
                {
                    var l = new GameObject("Luce").AddComponent<Light>();
                    l.transform.SetParent(m_stanza, false);
                    l.transform.localPosition = new Vector3(x, 2.4f, z);
                    l.type = LightType.Point;
                    l.color = new Color(1f, 0.93f, 0.8f);
                    l.intensity = 1f;
                    l.range = 5.5f;
                    l.shadows = LightShadows.None;
                    m_luci.Add(l);
                }

            m_cassetto = lib.CreaOggetto("tabacchi_cassetto", m_stanza)?.oggetto;
            if (m_cassetto != null) m_cassetto.localPosition = Cassa;
            m_mazzette = new Transform[Rapine.R.mazzette];
            for (int i = 0; i < m_mazzette.Length; i++)
            {
                var m = lib.CreaOggetto("tabacchi_mazzetta", m_stanza)?.oggetto;
                if (m == null) continue;
                // quattro pile davanti alla cassa, dalla parte del cliente, un po' storte
                m.localPosition = new Vector3(0.64f + 0.16f * (i % 2), 1.02f + 0.0215f * (i / 4), 1.17f + 0.1f * (i / 2 % 2));
                m.localRotation = Quaternion.Euler(0f, (i * 37 % 23) - 11f, 0f);
                m.gameObject.SetActive(false);
                m_mazzette[i] = m;
            }
            SalentoAtmosphere.Interni.Add((m_stanza, new Bounds(new Vector3(0f, 1.9f, 0f), new Vector3(5.6f, 4f, 6.6f))));
            return true;
        }

        // ------------------------------------------------------------------ entrare, stare, uscire

        void Update()
        {
            var ped = Ped.Instance;
            var mm = MissionManager.Instance;
            if (ped == null || mm == null) return;
            float dt = Time.unscaledDeltaTime;
            if (m_primo && Time.time >= m_prossimaOra)
            {
                m_prossimaOra = Time.time + 0.5f;
                Ore();
                if (!Dentro) Nonna(ped, mm);
            }
            if (!Gym.Attiva) { DallaStrada(ped, mm); return; }
            switch (m_stato)
            {
                case Stato.Fuori:
                    m_nero = Mathf.MoveTowards(m_nero, 0f, dt * 3f);
                    return;

                case Stato.Entra:
                    m_nero = Mathf.MoveTowards(m_nero, 1f, dt * 3.5f);
                    if (m_nero < 1f) return;
                    if (ped.IsDead || ped.IsInCraft) { m_stato = Stato.Fuori; return; }
                    m_stanza.SetPositionAndRotation(m_spot.worldPos + Vector3.down * Sotto, Quaternion.identity);
                    Physics.SyncTransforms();
                    SalaSlotInterno.Metti(ped, m_stanza.TransformPoint(Arrivo), m_stanza.forward);
                    Apre(ped);
                    m_stato = Stato.Dentro;
                    return;

                case Stato.Dentro:
                    m_nero = Mathf.MoveTowards(m_nero, 0f, dt * 3f);
                    // morto, arrestato o portato via da altro: la stanza si svuota
                    if (ped.IsDead || !NellaStanza(ped.transform.position)) { Chiude(false); m_stato = Stato.Fuori; return; }
                    Vivi(ped);
                    return;

                case Stato.Esce:
                    m_nero = Mathf.MoveTowards(m_nero, 1f, dt * 3.5f);
                    if (m_nero < 1f) return;
                    Chiude(!ped.IsDead);
                    if (!ped.IsDead) SalaSlotInterno.InStrada(ped, m_spot);
                    m_stato = Stato.Fuori;
                    return;
            }
        }

        /// <summary>Il negozio dietro la porta vera: la visita comincia quando si è dentro e finisce quando si è fuori, senza passaggi.</summary>
        void DallaStrada(Ped ped, MissionManager mm)
        {
            m_nero = 0f;
            if (m_porta == null)        // il paese è lontano, e la sua porta con lui
            {
                if (m_visita) Finisce(false);
                if (m_lei != null) Via();
                m_stato = Stato.Fuori;
                return;
            }
            var s = Rapine.Di(Save, m_negozio);
            bool aperto = s.ferita <= 0f && Orario(m_negozio);
            bool dentro = !ped.IsDead && NellaStanza(ped.transform.position);
            m_porta.Chiuso = !aperto || (s.offesa > 0f && !Passamontagna.Addosso);

            if (m_lei == null) { if (aperto && (dentro || m_porta.Lontano < Arriva)) Cassiera(); }
            else if (!dentro && !m_visita && (m_porta.Lontano > VaVia || (!aperto && !m_lei.IsDead && m_lei.Health >= m_lei.MaxHealth && m_porta.Aperta <= 0f))) Via();
            else if (!m_visita && s.ferita <= 0f && (m_lei.IsDead || m_lei.Health < m_lei.MaxHealth))
            {
                // colpita dalla porta, o durante una missione: il negozio chiude lo stesso
                s.ferita = Rapine.R.ore.ferita;
                Save.Store();
            }

            bool vede = dentro || m_porta.Lontano < Arriva;        // dalle vetrine si guarda dentro
            if (vede != m_accesa) { m_accesa = vede; foreach (var l in m_luci) l.enabled = vede; }

            m_stato = dentro ? Stato.Dentro : Stato.Fuori;
            if (!dentro) { if (m_visita) Finisce(!ped.IsDead); m_vicino = Punto.Niente; return; }
            if (!m_visita && m_lei != null && mm.ActiveMission == null) Comincia(ped);      // durante una missione si entra e basta
            if (m_visita) Vivi(ped);
        }

        bool NellaStanza(Vector3 p)
        {
            Vector3 q = m_stanza.InverseTransformPoint(p);
            if (m_porta != null) return Mathf.Abs(q.x) < 2.9f && Mathf.Abs(q.z) < 3.35f && q.y > -0.5f && q.y < 3f;
            return Mathf.Abs(q.x) < 3.3f && Mathf.Abs(q.z) < 3.8f && q.y > -2f && q.y < 4f;
        }

        void Apre(Ped ped)
        {
            // dalla vetrina si vede la via com'è a quest'ora
            float ora = SalentoAtmosphere.Instance != null ? SalentoAtmosphere.Instance.Hours : 12f;
            var via = Resources.Load<Texture2D>("Salento/Textures/props/" + (ora < 6f || ora >= 19.5f ? "tab_strada_notte" : "tab_strada"));
            if (m_vetrina != null && via != null) m_vetrina.sharedMaterial.mainTexture = via;
            Cassiera();
            Comincia(ped);
        }

        void Cassiera()
        {
            var ai = PedAI.Spawn(m_negozio.cassiera.model, m_stanza.TransformPoint(PostoCassiera), Quaternion.LookRotation(-m_stanza.forward));
            ai.StartIdling();
            m_lei = ai.MyPed;
            m_mani = m_lei.gameObject.AddComponent<ManoAlzata>();
        }

        /// <summary>Comincia una visita, con la cassa piena o vuota secondo quanto è passato dall'ultima rapina.</summary>
        void Comincia(Ped ped)
        {
            m_visita = true;
            m_chi = ped.GetComponent<PlayerController>();
            m_rapina = m_visto = m_allarme = m_ferita = false;
            m_cassa = Rapine.Di(Save, m_negozio).vuota > 0f ? 0 : Rapine.Cassa(m_caso);
            m_uscite = m_sulBanco = m_presi = 0;
            m_da = m_tiroFino = m_aperto = 0f;
            m_prossima = Rapine.R.primo;
            if (m_cassetto != null) m_cassetto.localPosition = Cassa;
            if (!Passamontagna.Addosso) m_scena = StartCoroutine(Saluta(ped));
            if (Save.rapine == 0) Avvisa("Punta un'arma da fuoco contro chi sta alla cassa, e la cassa si apre", 7f);
        }

        /// <summary>Finisce la visita: i conti con chi sta alla cassa, e la stanza torna vuota.</summary>
        /// <param name="uscito">È uscito dalla porta, con le sue gambe.</param>
        void Chiude(bool uscito)
        {
            Finisce(uscito);
            Via();
        }

        void Via()
        {
            if (m_lei != null) Destroy(m_lei.gameObject);
            m_lei = null;
        }

        void Finisce(bool uscito)
        {
            m_visita = false;
            if (m_scena != null) StopCoroutine(m_scena);
            m_scena = null;
            m_vicino = Punto.Niente;
            if (Ped.Instance != null) Ped.Instance.IsTalking = false;
            if (m_lei != null) m_lei.IsTalking = false;
            if (m_mani != null) m_mani.Arresa = false;
            if (m_mazzette != null) foreach (var m in m_mazzette) if (m != null) m.gameObject.SetActive(false);
            if (!m_rapina) return;
            m_rapina = false;
            var r = Rapine.R;
            var s = Rapine.Di(Save, m_negozio);
            if (m_uscite > 0) s.vuota = r.ore.vuota;
            if (m_ferita) s.ferita = r.ore.ferita;
            else if (m_visto)
            {
                s.offesa = r.ore.offesa;
                s.riconosciuto++;
                Save.rapineRiconosciute++;
                if (m_presi > 0 && ConNonna)
                {
                    Save.nonnaSa = m_presi;
                    Save.nonnaNegozio = m_negozio.id;
                    s_telefona = 0f;
                }
            }
            if (m_presi > 0)
            {
                Save.rapine++;
                Save.rapineSoldi += m_presi;
                if (uscito) MissionManager.Instance.ShowBigMessage(m_negozio.nome, "+" + Hud.Euro(m_presi));
            }
            Save.Store();
        }

        void Vivi(Ped ped)
        {
            if (!Passamontagna.Addosso) m_visto = true;
            if (m_lei != null && !m_lei.IsDead)
            {
                Vector3 verso = ped.transform.position - m_lei.transform.position; verso.y = 0f;
                m_lei.Heading = verso.normalized;
            }
            Rapina(ped);

            m_vicino = Punto.Niente;
            if (StaServendo || PlayerController.UiOpen || PlayerController.TelefonoAperto || PlayerController.RuotaAperta) return;
            Vector3 q = m_stanza.InverseTransformPoint(ped.transform.position);
            if (new Vector2(q.x - Porta.x, q.z - Porta.z).sqrMagnitude < 1.2f * 1.2f) m_vicino = m_porta != null ? Punto.Niente : Punto.Porta;
            else if (q.z > 0f && q.z < 1.15f && (m_sulBanco > 0 ? Mathf.Abs(q.x - Cassa.x) < 1.3f : !m_rapina && !Passamontagna.Addosso && q.x > -2.6f && q.x < 2.2f)) m_vicino = Punto.Banco;
            if (m_vicino == Punto.Niente || !Comandi.Giu(KeyCode.E)) return;
            if (m_vicino != Punto.Banco || m_sulBanco > 0) ped.TriggerInteract();
            if (m_vicino == Punto.Porta) { m_stato = Stato.Esce; SalentoAudio.PlayUi("hit"); }
            else if (m_sulBanco > 0) Prendi();
            else Serve(ped);
        }

        /// <summary>Quello che si compra al banco: un caffè, o un panino che rimette in forze.</summary>
        void Serve(Ped ped)
        {
            var b = m_negozio.banco;
            if (ped.ColCibo) { Avvisa("Finisci prima quello che hai in mano", 3f); return; }
            if (!Save.TrySpend(b.prezzo)) { Avvisa("Non hai abbastanza soldi", 3f); return; }
            SalentoAudio.PlayUi("monete");
            StartCoroutine(b.vita > 0f ? Panino(ped, b) : Caffe(ped));
        }

        bool m_porge;
        /// <summary>Lei sta servendo: finché dura non si rapina e non si compra altro.</summary>
        bool StaServendo => m_porge || AlBanco.Occupato(m_lei);

        /// <summary>Lei va alla macchina del bar e posa la tazzina sul marmo lì davanti; lui la raggiunge al banco (misure della stanza).</summary>
        IEnumerator Caffe(Ped io)
        {
            m_porge = true;
            var chi = m_chi;
            var lei = m_lei;
            var posto = new AlBanco.Banco { origine = m_stanza.TransformPoint(-1.55f, 0.05f, 1.12f), verso = m_stanza.rotation, alto = 0.97f, largo = 0.68f, macchina = m_stanza.TransformPoint(-1.80f, 0.05f, 2.28f) };
            // da sinistra c'è lo sgabello in mezzo: ci gira attorno
            if (m_stanza.InverseTransformPoint(io.transform.position).x < -2f)
                yield return io.Accostati(() => { var p = m_stanza.TransformPoint(-1.80f, 0f, 0.30f); p.y = io.transform.position.y; return p; }, () => m_stanza.rotation, () => !io.IsDead && !io.ATerra);
            StartCoroutine(AlBanco.Posa(this, io, lei, posto, Cibo.Tazzina, 0f, null, () => Avvisa(Caffeina(chi), 4f)));
            m_porge = false;             // da qui lo dice AlBanco: la tazzina vuota resta sul banco, lei intanto è tornata alla cassa
        }

        /// <summary>Fra la vetrina dei formaggi e la bilancia, dove il piano è libero (misure della stanza).</summary>
        IEnumerator Panino(Ped io, Rapine.Banco banco)
        {
            m_porge = true;
            var posto = new AlBanco.Banco { origine = m_stanza.TransformPoint(-0.28f, 0.05f, 1.12f), verso = m_stanza.rotation, alto = 0.97f, largo = 0.68f };
            yield return AlBanco.Porge(this, io, m_lei, posto, Cibo.Panino, banco.vita, () => Avvisa(banco.dopo, 4f), null);
            m_porge = false;
        }

        /// <summary>Che cosa fa un caffè, al banco e a casa: trenta secondi di corsa, e la sbornia che cala. Restituisce che cosa dire.</summary>
        internal static string Caffeina(PlayerController chi)
        {
            if (chi != null) chi.speedBoostUntil = Time.time + 30f;
            bool girava = Sbornia.Livello > 0.35f;
            Sbornia.Livello = Mathf.Max(0f, Sbornia.Livello - 0.5f);
            SalentoAudio.PlayUi("ui_ok");
            return girava ? "Ti si schiariscono le idee, e corri più forte" : "Buono: per 30 secondi corri più forte";
        }

        void Prendi()
        {
            m_presi += m_sulBanco;
            Save.AddMoney(m_sulBanco);
            m_sulBanco = 0;
            foreach (var m in m_mazzette) if (m != null) m.gameObject.SetActive(false);
            SalentoAudio.PlayUi("monete");
        }

        // ------------------------------------------------------------------ la rapina

        /// <summary>Le punta contro un'arma da fuoco: mira, e chi sta alla cassa è vicino al centro dello schermo.</summary>
        bool Puntata(Ped ped)
        {
            var cam = Camera.main;
            if (cam == null || m_chi == null || !m_chi.IsAiming || !Weapons.IsFirearm(ped.Weapon)) return false;
            return Vector3.Angle(cam.transform.forward, m_lei.transform.position + Vector3.up * 1.2f - cam.transform.position) < Mirino;
        }

        void Rapina(Ped ped)
        {
            if (m_lei == null || StaServendo) return;
            if (m_lei.IsDead || m_lei.Health < m_lei.MaxHealth) Ferita(ped);
            bool puntata = !m_lei.IsDead && Puntata(ped);
            if (puntata) m_tiroFino = Time.time + 2.5f;      // non si rimette tranquilla appena si abbassa il braccio
            if (!m_rapina)
            {
                if (!puntata) return;
                m_rapina = true;
                if (m_scena != null) StopCoroutine(m_scena);
                m_scena = StartCoroutine(Battute(ped));
            }
            bool sottoTiro = Time.time < m_tiroFino, svuota = sottoTiro && !m_ferita && m_cassa > 0 && m_uscite < m_mazzette.Length;
            m_da += Time.deltaTime;
            if (svuota)
            {
                m_prossima -= Time.deltaTime;
                if (m_prossima <= 0f) Mazzetta();
            }
            m_mani.Arresa = (sottoTiro || m_ferita) && (!svuota || m_da < Rapine.R.primo * 0.6f);
            m_aperto = Mathf.MoveTowards(m_aperto, m_uscite > 0 || (svuota && m_da > Rapine.R.primo * 0.6f) ? 1f : 0f, Time.deltaTime * 4f);
            if (m_cassetto != null) m_cassetto.localPosition = Cassa + Vector3.forward * (Apertura * m_aperto);
            if (!m_allarme && m_caso.NextDouble() < Rapine.Rischio(m_da, sottoTiro) * Time.deltaTime) Allarme();
        }

        void Mazzetta()
        {
            int quanto = Rapine.Mazzetta(m_cassa, m_uscite);
            if (m_mazzette[m_uscite] != null) m_mazzette[m_uscite].gameObject.SetActive(true);
            m_uscite++;
            m_sulBanco += quanto;
            m_prendi = "Prendi i soldi: " + Hud.Euro(m_sulBanco);
            m_prossima = Rapine.R.passo;
            m_lei.TriggerInteract();
            SalentoAudio.PlayUi("monete");
        }

        void Allarme()
        {
            m_allarme = true;
            WantedSystem.ReportCrime(Rapine.R.allarme.stelle);
            Avvisa("Qualcuno ha chiamato i carabinieri: esci", 5f);
        }

        /// <summary>Si è fatta male: niente più soldi e niente più parole.</summary>
        void Ferita(Ped ped)
        {
            if (m_ferita) return;
            m_ferita = m_rapina = true;
            if (m_scena != null) StopCoroutine(m_scena);
            m_scena = null;
            ped.IsTalking = m_lei.IsTalking = false;
            if (!m_allarme) Allarme();
        }

        // ------------------------------------------------------------------ che cosa si dicono

        IEnumerator Dicono(List<DialogueLine> righe, Ped io)
        {
            var lei = m_lei;
            return CavalloDiRitorno.Dicono(righe, m_negozio.cassiera.nome, lei, io, () => m_stato == Stato.Dentro && io != null && !io.IsDead && lei != null && !lei.IsDead && !m_ferita);
        }

        IEnumerator Saluta(Ped io)
        {
            yield return new WaitForSeconds(0.8f);
            var c = m_negozio.cassiera;
            yield return Dicono(Rapine.Una(ConNonna ? c.saluta : c.salutaSenza, c.nome, m_caso), io);
            m_scena = null;
        }

        IEnumerator Battute(Ped io)
        {
            var c = m_negozio.cassiera;
            yield return Dicono(Rapine.Una(c.mani, c.nome, m_caso), io);
            // col passamontagna nessuna battuta su chi gioca: solo la rapina. A metterselo dentro il negozio è tardi
            bool visto = m_visto;
            if (visto && Passamontagna.Addosso) yield return Dicono(Rapine.Una(c.tardi, c.nome, m_caso), io);
            else if (visto) yield return Dicono(Rapine.Righe(Rapine.Volta(ConNonna ? c.riconosce : c.riconosceSenza, Rapine.Di(Save, m_negozio).riconosciuto), c.nome), io);
            if (m_cassa > 0)
            {
                if (m_uscite < m_mazzette.Length) yield return Dicono(Rapine.Una(visto ? c.svuota : c.svuotaMuto, c.nome, m_caso), io);
                while (m_uscite < m_mazzette.Length) yield return null;
                yield return new WaitForSeconds(0.6f);
            }
            yield return Dicono(Rapine.Una(c.vuota, c.nome, m_caso), io);
            m_scena = null;
        }

        // ------------------------------------------------------------------ il tempo che passa, e la nonna

        /// <summary>Le ore passano anche dormendo o in taxi; l'orologio messo indietro da una missione non conta.</summary>
        void Ore()
        {
            var cielo = SalentoAtmosphere.Instance;
            if (cielo == null) return;
            float passate = m_ora < 0f ? 0f : Mathf.Repeat(cielo.Hours - m_ora, 24f);
            m_ora = cielo.Hours;
            if (passate > 0f && passate < 12f) Rapine.Passano(Save, passate);
        }

        static Telefono.Contatto s_nonna;
        /// <summary>La nonna c'entra: si gioca con Uccio, e lei lo sa vivo e risponde al telefono.</summary>
        static bool ConNonna
        {
            get
            {
                if (Telefono.SonoGino) return false;
                if (s_nonna == null) foreach (var c in Telefono.Contatti) if (c.nome == Rapine.R.nonna.nome) s_nonna = c;
                return s_nonna != null && Telefono.InRubrica(s_nonna, Save, false);
            }
        }

        void Nonna(Ped me, MissionManager mm)
        {
            if (Save.nonnaSa <= 0 || m_chiamata != null) return;
            var n = Rapine.R.nonna;
            if (s_telefona <= 0f) s_telefona = Time.time + n.dopo[0] + (n.dopo[1] - n.dopo[0]) * (float)m_caso.NextDouble();
            if (Time.time < s_telefona || mm.ActiveMission != null || me.IsDead || SalentoGame.InArresto || !ConNonna || !GuerraParcheggi.Tranquillo(me)) return;
            m_chiamata = StartCoroutine(Chiama(mm));
        }

        IEnumerator Chiama(MissionManager mm)
        {
            var n = Rapine.R.nonna;
            var da = Rapine.R.negozi.Find(x => x.id == Save.nonnaNegozio) ?? Rapine.R.negozi[0];      // le ha telefonato chi sta lì alla cassa
            var righe = Rapine.Righe(Rapine.Volta(da.chiamate, Rapine.Di(Save, da).chiamate++), n.nome, Save.nonnaSa, true);
            Save.nonnaSa = 0;
            Save.Store();
            mm.Squilla(n.nome + " (al telefono)");
            for (float fino = Time.time + 1.4f; Time.time < fino;) yield return null;
            foreach (var l in righe)
            {
                if (mm.ActiveMission != null) break;
                mm.ShowSubtitle(l);
                for (float fino = Time.time + l.Durata + 0.1f; Time.time < fino && mm.ActiveMission == null;) yield return null;
            }
            mm.Riaggancia();
            m_chiamata = null;
        }

        // ------------------------------------------------------------------ scritte a schermo

        void OnGUI()
        {
            if (!Hud.Adesso) return;
            SalaSlotInterno.Velo(m_nero);
            if (!Invito || PlayerController.UiOpen || PlayerController.CutsceneActive) return;
            if (m_vicino == Punto.Porta) Hud.Invito(KeyCode.E, "Esci");
            else Hud.Invito(KeyCode.E, m_sulBanco > 0 ? m_prendi : m_negozio.banco.invito);
        }
    }
}
