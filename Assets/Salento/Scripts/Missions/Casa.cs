using System.Collections.Generic;
using Salento.Core;
using Salento.World;
using UnityEngine;

namespace Salento.Missions
{
    /// <summary>
    /// La casa di chi gioca (stanza "casa_quarto_interno", Tools/modelli/casa_interno.py): ci si entra a piedi dal portone, che si apre da
    /// solo (World/StanzeVere.cs). Solo nella Gym si entra col tasto e la stanza sta 45 m sotto. Prima di comprarla
    /// ci si entra a guardare, e si compra dal tavolo; dopo ci si dorme (passano le ore, torna la vita, si salva e da lì si riparte), ci si
    /// cambia all'armadio, si beve il caffè della moka (CaffeDellaMoka.cs). Nel garage resta un'auto (GarageMemoria). Quali case e quanto costano: Case.cs.
    /// </summary>
    public class Casa : MonoBehaviour
    {
        const float Sotto = 45f;
        const float DuraSonno = 2.6f;                // secondi di schermo nero con l'orologio che corre
        const string Modello = "casa_quarto_interno";

        // ---- posizioni nella stanza (Unity: x di lato, z verso il fondo; sono quelle di Tools/modelli/casa_interno.py)
        static readonly Vector3 Arrivo = new Vector3(-0.6f, 0.05f, -3.8f), Alzato = new Vector3(-0.72f, 0.05f, 3.2f);
        static readonly Vector2 Porta = new Vector2(-0.6f, -4.7f), Tavolo = new Vector2(1.35f, -3.45f);

        static readonly AlBanco.Banco Cucina = new AlBanco.Banco { origine = new Vector3(-2.08f, 0f, -2.10f), verso = Quaternion.Euler(0f, -90f, 0f), alto = 0.905f, largo = 0.60f };      // il marmo accanto ai fornelli

        enum Stato { Fuori, Entra, Dentro, Dorme, Esce }
        enum Punto { Niente, Porta, Tavolo, Letto, Armadio, Moka }

        static Casa s_io;
        Stato m_stato;
        float m_nero, m_sicuro, m_da, m_sonno;
        SalentoActivities.ActivitySpot m_spot;
        Case.Scheda m_casa;
        Transform m_stanza;
        MeshRenderer m_vetrina;
        CaffeDellaMoka m_caffe;
        Punto m_vicino;

        // ---- la porta vera (nella Gym non c'è)
        PortaVera m_porta;
        BoxCollider m_tappo;                         // il vano chiuso, dove la porta è finta
        bool m_accesa = true;
        readonly List<Light> m_luci = new List<Light>();
        string m_ora = "", m_compra, m_conferma;
        int m_minuto = -1;
        readonly Dictionary<string, GameObject> m_cartelli = new Dictionary<string, GameObject>();

        /// <summary>Il giocatore è dentro (o ci sta entrando o uscendo).</summary>
        public static bool DentroCasa => s_io != null && s_io.m_stato != Stato.Fuori;
        /// <summary>Lo schermo è nero, o quasi.</summary>
        public static bool Buio => s_io != null && s_io.m_nero > 0f;
        public static bool Dorme => s_io != null && s_io.m_stato == Stato.Dorme;
        /// <summary>C'è già un invito sullo schermo.</summary>
        public static bool Invita => s_io != null && s_io.m_stato == Stato.Dentro && s_io.m_vicino != Punto.Niente;

        static SalentoSave Save => MissionManager.Instance.Save;
        static float Adesso => SalentoAtmosphere.Instance != null ? SalentoAtmosphere.Instance.Hours : 12f;
        static void Avvisa(string s, float secondi = 5f) => AutoSuCommissione.Instance?.Avvisa(s, secondi);

        void Awake() { s_io = this; useGUILayout = false; }
        void OnDestroy() { if (s_io == this) s_io = null; }

        // ------------------------------------------------------------------ alla porta

        public static void InvitoPorta(SalentoActivities.ActivitySpot spot, KeyCode usa)
        {
            var c = Case.Di(spot.poi);
            if (c == null || !Hud.Adesso) return;
            bool mia = Case.Mia(Save, c);
            Hud.InvitoLuogo(mia ? "Casa tua" : c.nome, Hud.Tufo, mia ? "Un letto, l'armadio, il caffè" : "In vendita a " + Hud.Euro(c.prezzo) + ", garage compreso", usa, mia ? "Entra" : "Entra a vedere");
        }

        /// <summary>La stanza va dietro questa porta. La chiede PortaVera quando chi gioca è in zona; vero quando c'è.</summary>
        public static bool Dietro(PortaVera porta)
        {
            if (s_io == null) return false;
            if (s_io.m_porta == porta) return true;
            var c = Case.Di(porta.Poi);
            var spot = SalentoActivities.Instance != null ? SalentoActivities.Instance.Del(porta.Poi) : null;
            if (c == null || spot == null || (s_io.m_stanza == null && !s_io.Costruisci())) return false;
            s_io.Scelta(c, spot);
            s_io.m_porta = porta;
            s_io.m_tappo.enabled = false;
            porta.Posa(s_io.m_stanza);
            s_io.Via();
            return true;
        }

        void Scelta(Case.Scheda c, SalentoActivities.ActivitySpot spot)
        {
            m_spot = spot;
            m_casa = c;
            m_compra = "Compra la casa: " + Hud.Euro(c.prezzo);
            m_conferma = "Sicuro? Premi ancora e paghi " + Hud.Euro(c.prezzo);
        }

        /// <summary>Il tasto davanti alla porta.</summary>
        public static void Usa(SalentoActivities.ActivitySpot spot, Ped ped)
        {
            var c = Case.Di(spot.poi);
            if (s_io == null || c == null || s_io.m_stato != Stato.Fuori) return;
            if (s_io.m_stanza == null && !s_io.Costruisci()) return;
            ped.TriggerInteract();
            SalentoAudio.PlayUi("hit");
            s_io.Scelta(c, spot);
            s_io.m_stato = Stato.Entra;
        }

        /// <summary>Il cartello VENDESI sul balcone: c'è finché la casa non è di chi gioca (anche ricominciando da capo).</summary>
        void Cartelli()
        {
            var world = SalentoWorld.Instance;
            if (Gym.Attiva || world == null || !world.IsBuilt) return;
            foreach (var c in Case.Tutte)
            {
                bool mia = Case.Mia(Save, c);
                if (m_cartelli.TryGetValue(c.id, out var go) && go != null)
                {
                    if (mia) Destroy(go);
                    continue;
                }
                if (mia || !world.TryGetPoi(c.poi, out var p, out var r)) continue;
                go = new GameObject("Vendesi " + c.nome);
                go.transform.SetParent(world.BuildParent, false);
                go.transform.SetPositionAndRotation(p + r * c.Cartello, r);
                OsmTownBuilder.Lib(world.Materials)?.CreaOggetto("casa_vendesi", go.transform);
                m_cartelli[c.id] = go;
            }
        }

        // ------------------------------------------------------------------ costruzione (una volta)

        bool Costruisci()
        {
            var lib = OsmTownBuilder.Lib(SalentoWorld.Instance.Materials);
            if (lib == null || !lib.Has(Modello)) return false;
            m_stanza = new GameObject("Casa (interno)").transform;
            var modello = lib.CreaOggetto(Modello, m_stanza).Value.oggetto;
            SalaSlotInterno.Accendi(modello);
            m_vetrina = modello.Find("prop_neon_strada")?.GetComponent<MeshRenderer>();

            m_caffe = new CaffeDellaMoka(m_stanza, Cucina);

            // da x a x, da z a z, alto fin qui (da terra)
            BoxCollider Muro(float x0, float x1, float z0, float z1, float alto, float da = 0f)
            {
                var c = m_stanza.gameObject.AddComponent<BoxCollider>();
                c.center = new Vector3((x0 + x1) / 2f, (da + alto) / 2f, (z0 + z1) / 2f);
                c.size = new Vector3(x1 - x0, alto - da, z1 - z0);
                return c;
            }
            if (Gym.Attiva) lib.CreaOggetto(Modello + "_porta", m_stanza);
            Muro(-3f, 3f, -5.3f, 5.3f, 0f, -0.3f);
            Muro(-3f, 3f, -5.3f, 5.3f, 3.4f, 3.1f);              // la volta comincia qui: la telecamera resta sotto
            Muro(-3f, -2.7f, -5.3f, 5.3f, 3.2f);
            Muro(2.7f, 3f, -5.3f, 5.3f, 3.2f);
            PortaVera.Parete(m_stanza.gameObject, 2.7f, -5f, 3.2f, -1.15f, -0.05f, 2.2f);
            m_tappo = Muro(-1.15f, -0.05f, -5.3f, -5f, 2.2f);
            Muro(-2.7f, 2.7f, 5f, 5.3f, 3.2f);
            Muro(-2.7f, -1.25f, -0.2f, 0.2f, 3.2f);              // le spalle dell'arco
            Muro(1.25f, 2.7f, -0.2f, 0.2f, 3.2f);
            Muro(-2.7f, -2.08f, -4.5f, -1.3f, 0.92f);            // cucina
            Muro(-2.7f, -2f, -4.5f, -3.75f, 1.62f);              // frigo
            Muro(0.93f, 1.77f, -4.13f, -2.77f, 0.76f);           // tavolo
            Muro(1.77f, 2.2f, -3.95f, -2.95f, 0.94f);            // sedie
            Muro(0.54f, 0.93f, -3.65f, -3.25f, 0.94f);
            Muro(1.95f, 2.7f, -2.2f, -0.6f, 0.8f);               // divano
            Muro(-2.7f, -2.05f, -0.92f, -0.32f, 1.05f);          // televisore
            Muro(1.36f, 1.88f, -0.78f, -0.26f, 0.8f);            // capasone
            Muro(-0.27f, 1.37f, 2.85f, 5f, 0.6f);                // letto
            Muro(-0.27f, 1.37f, 2.82f, 2.92f, 0.95f);
            Muro(-2.7f, -2.08f, 0.9f, 2.9f, 2.15f);              // armadio
            Muro(-2.62f, -1.68f, 3.18f, 4.06f, 1f);              // sedia a dondolo
            Muro(2.15f, 2.7f, -2.94f, -2.18f, 1.95f);            // piattaia
            Muro(1.08f, 1.72f, -1.9f, -0.9f, 0.36f);             // tavolino
            Muro(1.37f, 1.95f, 0.2f, 0.63f, 2.05f);              // pendola
            Muro(-0.04f, 1.14f, 2.29f, 2.72f, 0.46f);            // cassapanca
            Muro(2.1f, 2.56f, 4.35f, 4.81f, 0.95f);              // pianta
            Muro(2.1f, 2.7f, 0.7f, 1.8f, 1.1f);                  // cassettone
            Muro(-0.84f, -0.32f, 4.5f, 5f, 0.56f);               // comodini
            Muro(1.42f, 1.94f, 4.5f, 5f, 0.56f);

            foreach (var (p, raggio) in new[] { (new Vector3(1.2f, 2.1f, -3.3f), 5f), (new Vector3(-0.8f, 2.4f, -2.1f), 5.5f), (new Vector3(0f, 2.3f, 2.2f), 5.5f), (new Vector3(0.5f, 1.4f, 4.2f), 4f) })
            {
                var l = new GameObject("Luce").AddComponent<Light>();
                l.transform.SetParent(m_stanza, false);
                l.transform.localPosition = p;
                l.type = LightType.Point;
                l.color = new Color(1f, 0.88f, 0.7f);
                l.intensity = 1f;
                l.range = raggio;
                l.shadows = LightShadows.None;
                m_luci.Add(l);
            }
            SalentoAtmosphere.Interni.Add((m_stanza, new Bounds(new Vector3(0f, 1.9f, 0f), new Vector3(5.4f, 4f, 10f))));
            return true;
        }

        // ------------------------------------------------------------------ entrare, stare, uscire

        void Update()
        {
            var ped = Ped.Instance;
            if (ped == null || MissionManager.Instance == null || Save == null) return;
            Cartelli();
            float dt = Time.unscaledDeltaTime;
            if (!Gym.Attiva && m_stato != Stato.Dorme) { DallaStrada(ped, dt); return; }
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
                    Via();
                    m_sicuro = 0f;
                    m_stato = Stato.Dentro;
                    if (!Case.Mia(Save, m_casa)) Avvisa("Guarda pure: se ti piace, la compri dal tavolo in cucina", 6f);
                    return;

                case Stato.Dentro:
                    m_nero = Mathf.MoveTowards(m_nero, 0f, dt * 3f);
                    // morto, arrestato o portato via da altro
                    if (ped.IsDead || !NellaStanza(ped.transform.position)) { m_vicino = Punto.Niente; m_stato = Stato.Fuori; return; }
                    Vivi(ped);
                    return;

                case Stato.Dorme:
                    if (ped.IsDead) { m_stato = Stato.Fuori; return; }
                    Dormi(ped, dt);
                    return;

                case Stato.Esce:
                    m_nero = Mathf.MoveTowards(m_nero, 1f, dt * 3.5f);
                    if (m_nero < 1f) return;
                    if (!ped.IsDead) InStrada(ped);
                    m_stato = Stato.Fuori;
                    return;
            }
        }

        /// <summary>La casa dietro la porta vera: si entra a piedi, senza passaggi.</summary>
        void DallaStrada(Ped ped, float dt)
        {
            m_nero = Mathf.MoveTowards(m_nero, 0f, dt * 3f);           // resta nero solo svegliandosi
            bool dentro = m_porta != null && !ped.IsDead && NellaStanza(ped.transform.position);
            bool vede = dentro || (m_porta != null && m_porta.Aperta > 0f);
            if (vede != m_accesa)
            {
                m_accesa = vede;
                foreach (var l in m_luci) l.enabled = vede;
                if (vede) Via();
            }
            if (!dentro) { m_vicino = Punto.Niente; m_stato = Stato.Fuori; return; }
            if (m_stato == Stato.Fuori)
            {
                m_sicuro = 0f;
                if (!Case.Mia(Save, m_casa) && MissionManager.Instance.ActiveMission == null) Avvisa("In vendita a " + Hud.Euro(m_casa.prezzo) + ", garage compreso: se ti piace, la compri dal tavolo in cucina", 6f);
            }
            m_stato = Stato.Dentro;
            m_vicino = Punto.Niente;
            if (MissionManager.Instance.ActiveMission == null) Vivi(ped);      // durante una missione si entra e basta
        }

        bool NellaStanza(Vector3 p)
        {
            Vector3 q = m_stanza.InverseTransformPoint(p);
            if (m_porta != null) return Mathf.Abs(q.x) < 2.8f && Mathf.Abs(q.z) < 5.05f && q.y > -0.5f && q.y < 3.2f;
            return Mathf.Abs(q.x) < 3.1f && Mathf.Abs(q.z) < 5.4f && q.y > -2f && q.y < 4f;
        }

        /// <summary>Dalla finestra si vede la via com'è a quest'ora.</summary>
        void Via()
        {
            var via = Resources.Load<Texture2D>("Salento/Textures/props/" + (Adesso < 6f || Adesso >= 19.5f ? "tab_strada_notte" : "tab_strada"));
            if (m_vetrina != null && via != null) m_vetrina.sharedMaterial.mainTexture = via;
        }

        void InStrada(Ped ped)
        {
            if (Gym.Attiva || !SalentoWorld.Instance.TryGetPoi(m_spot.poi, out _, out var r)) { SalaSlotInterno.InStrada(ped, m_spot); return; }
            SalaSlotInterno.Metti(ped, Rilievo.A(m_spot.worldPos) + Vector3.up * 0.2f, r * Vector3.back);      // con la porta alle spalle
        }

        Punto Accanto(Vector3 q, bool mia)
        {
            if (m_porta == null && (new Vector2(q.x, q.z) - Porta).sqrMagnitude < 1f) return Punto.Porta;
            if (!mia) return (new Vector2(q.x, q.z) - Tavolo).sqrMagnitude < 1.7f * 1.7f ? Punto.Tavolo : Punto.Niente;
            if (q.x < -1.2f && Mathf.Abs(q.z + 2.55f) < 0.8f) return Punto.Moka;
            if (q.x < -1.1f && Mathf.Abs(q.z - 1.9f) < 1.1f) return Punto.Armadio;
            return q.z > 2.1f && q.x > -1.1f && q.x < 2.2f ? Punto.Letto : Punto.Niente;
        }

        void Vivi(Ped ped)
        {
            m_vicino = Punto.Niente;
            if (m_caffe.InCorso || PlayerController.UiOpen || PlayerController.CutsceneActive || PlayerController.TelefonoAperto || PlayerController.RuotaAperta) return;
            m_vicino = Accanto(m_stanza.InverseTransformPoint(ped.transform.position), Case.Mia(Save, m_casa));
            if (m_vicino != Punto.Tavolo) m_sicuro = 0f;
            if (m_vicino == Punto.Niente || !Comandi.Giu(KeyCode.E)) return;
            if (m_vicino != Punto.Moka) ped.TriggerInteract();
            switch (m_vicino)
            {
                case Punto.Porta: m_stato = Stato.Esce; SalentoAudio.PlayUi("hit"); break;
                case Punto.Tavolo: Compra(); break;
                case Punto.Letto: ALetto(); break;
                case Punto.Armadio: Armadio(); break;
                case Punto.Moka: Caffe(ped); break;
            }
        }

        void Caffe(Ped ped)
        {
            if (ped.ColCibo) { Avvisa("Finisci prima quello che hai in mano", 3f); return; }
            StartCoroutine(m_caffe.Fai(this, ped, () => Avvisa(Tabacchi.Caffeina(ped.GetComponent<PlayerController>()), 4f)));
        }

        void Compra()
        {
            if (Save.money < m_casa.prezzo) { Avvisa("Ti mancano " + Hud.Euro(m_casa.prezzo - Save.money), 4f); return; }
            if (Time.time > m_sicuro) { m_sicuro = Time.time + 5f; SalentoAudio.PlayUi("hit"); return; }
            m_sicuro = 0f;
            Save.caseMie.Add(m_casa.id);
            if (!Save.TrySpend(m_casa.prezzo)) { Save.caseMie.Remove(m_casa.id); return; }
            SalentoAudio.PlayUi("monete");
            MissionManager.Instance.ShowBigMessage("Casa tua", m_casa.nome + ", " + m_casa.paese);
            Avvisa("Dormi per salvare, e nel garage accanto alla porta ci sta un'auto", 7f);
        }

        void Armadio()
        {
            if (Looks.PlayerModel != 0) { Avvisa("Sono i vestiti di Uccio: a te non stanno", 4f); return; }
            MissionHUD.Instance?.ApriVestiti();
        }

        // ------------------------------------------------------------------ dormire

        void ALetto()
        {
            if (MissionManager.Instance.ActiveMission != null) { Avvisa("Prima finisci quello che stai facendo", 4f); return; }
            if (WantedSystem.Instance != null && WantedSystem.Instance.Stars > 0) { Avvisa("Coi carabinieri che ti cercano non si dorme", 4f); return; }
            SalentoAudio.PlayUi("ui_ok");
            m_vicino = Punto.Niente;
            m_da = Adesso;
            m_sonno = 0f;
            m_stato = Stato.Dorme;
        }

        /// <summary>L'orologio corre un po' per volta: chi conta le ore che passano (negozi, parcheggi) se ne accorge.</summary>
        void Dormi(Ped ped, float dt)
        {
            if (m_nero < 1f) { m_nero = Mathf.MoveTowards(m_nero, 1f, dt * 1.6f); return; }
            var sonno = Case.Ora(m_da);
            m_sonno = Mathf.Min(1f, m_sonno + Mathf.Min(dt, 0.1f) / DuraSonno);
            int minuti = Mathf.RoundToInt((m_da + Case.Quanto(m_da, sonno) * Mathf.SmoothStep(0f, 1f, m_sonno)) * 60f);
            if (minuti != m_minuto)
            {
                m_minuto = minuti;
                m_ora = (minuti / 60 % 24) + ":" + (minuti % 60).ToString("00");
                SalentoGame.SetHour(minuti / 60 % 24, minuti % 60);
            }
            if (m_sonno < 1f) return;
            ped.Health = ped.MaxHealth;
            Sbornia.Livello = 0f;
            Save.dormeA = m_casa.id;
            Save.savedHour = sonno.sveglia;
            Save.Store();
            SalaSlotInterno.Metti(ped, m_stanza.TransformPoint(Alzato), m_stanza.TransformDirection(new Vector3(-0.3f, 0f, -1f)).normalized);
            Via();
            m_stato = Stato.Dentro;
            Avvisa("Partita salvata: la prossima volta riparti da qui", 5f);
        }

        // ------------------------------------------------------------------ scritte a schermo

        void OnGUI()
        {
            if (!Hud.Adesso) return;
            SalaSlotInterno.Velo(m_nero);
            if (m_stato == Stato.Dorme && m_nero >= 1f) Hud.Scritta(m_ora, Screen.width * 0.5f, Screen.height * 0.53f, 90f * Hud.U, Hud.Tufo, 0.5f);
            if (!Invita || PlayerController.UiOpen || PlayerController.CutsceneActive) return;
            Hud.Invito(KeyCode.E, m_vicino switch
            {
                Punto.Porta => "Esci",
                Punto.Tavolo => Time.time < m_sicuro ? m_conferma : m_compra,
                Punto.Letto => Case.Ora(Adesso).invito,
                Punto.Armadio => "Cambiati",
                _ => "Fatti un caffè",
            });
        }
    }
}
