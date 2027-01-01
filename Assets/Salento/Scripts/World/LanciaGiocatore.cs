using Salento.Core;
using Salento.Missions;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// L'autopompa in mano a chi gioca: a piedi, davanti alla serranda di sinistra, si prende la lancia (Core/Lancia) e si spruzza dove guarda il
    /// mirino; la si ripone lì, o la si lascia tirando fuori un'arma, salendo su un mezzo o tirando oltre la fine della manichetta.
    /// Finché un'autopompa è sua, ai fuochi lì attorno ci pensa lui: le fiamme lo aspettano e la squadra di <see cref="Pompieri"/> non parte.
    /// I comandi glieli passa PlayerController.
    /// </summary>
    public class LanciaGiocatore : MonoBehaviour
    {
        const KeyCode Tasto = KeyCode.E;
        const float Accanto = 3f;            // dalla serranda, per prendere e riporre la lancia
        const float Manichetta = 40f;        // metri dall'autopompa
        const float Strappo = 1.3f;          // tirando ancora per tanti secondi la lancia scappa di mano
        const float Zona = 120f;             // i fuochi entro questa distanza sono suoi, se l'autopompa è sua
        const float Guinzaglio = 50f;        // più lontano di così dall'autopompa non è più "sua"

        static LanciaGiocatore s_io;

        Car m_mezzo;                         // l'ultima autopompa guidata, o quella da cui viene la lancia
        Lancia m_lancia;
        Ped m_ped;                           // chi la tiene
        CarabinieriLightbar m_luci;          // accese da qui: si rispengono da qui
        PrendeLancia m_mossa;                // la sta prendendo o riponendo
        bool m_riponendo;
        float m_tira, m_prossimo;
        int m_arma;
        bool m_vicino, m_diTurno, m_altro;

        /// <summary>Chi gioca ha la lancia in mano.</summary>
        public static bool InMano => s_io != null && s_io.m_lancia != null && !Occupato;
        /// <summary>La sta prendendo o riponendo: niente spari, pugni e armi.</summary>
        public static bool Occupato => s_io != null && s_io.m_mossa != null;
        /// <summary>Il tasto adesso la prende.</summary>
        public static bool SiPrende => s_io != null && s_io.m_vicino && s_io.m_lancia == null && !Occupato;
        /// <summary>Il tasto adesso la ripone, o lontano dal mezzo la lascia.</summary>
        public static bool SiLascia => InMano && !s_io.m_altro;
        /// <summary>E l'acqua è aperta.</summary>
        public static bool Spruzza => InMano && s_io.m_lancia.Aperta;

        /// <summary>A questo fuoco ci pensa chi gioca, con la sua autopompa.</summary>
        public static bool CiPensa(Vector3 fuoco) => s_io != null && s_io.m_diTurno && Ped.Instance != null
            && (fuoco - Ped.Instance.transform.position).sqrMagnitude < Zona * Zona;

        void Awake() => s_io = this;
        void OnDestroy() { Lascia(); if (s_io == this) s_io = null; }

        /// <summary>A ogni fotogramma con la lancia in mano, da PlayerController: dove si punta, se si punta e se esce l'acqua.</summary>
        public static void Comanda(Ped ped, Vector3 avanti, Vector3 punto, bool mira, bool acqua)
        {
            var io = s_io;
            if (io.m_mezzo == null) return;         // sparita in questo fotogramma: la lascia Update
            io.m_lancia.Libera = true;
            io.m_lancia.Punta = punto;
            io.m_lancia.Pronta = mira || acqua;
            io.m_lancia.Aperta = acqua;
            ped.JumpRequested = ped.IsCrouching = false;
            ped.Heading = Vector3.zero;
            if (mira || acqua)
            {
                ped.IsRunOn = false;
                ped.IsWalkOn = true;
                ped.Heading = Quaternion.Euler(0f, Pompiere.TreQuarti, 0f) * avanti;
                ped.InGuardia();
            }

            // in fondo alla manichetta non si va oltre: si può solo girarle attorno o tornare
            Vector3 via = ped.transform.position - io.m_mezzo.transform.TransformPoint(Naspo.Uscita);
            via.y = 0f;
            float fuori = via.magnitude > Manichetta ? Vector3.Dot(ped.Movement, via.normalized) : 0f;
            if (fuori <= 0.05f) { io.m_tira = 0f; return; }
            ped.Movement -= via.normalized * fuori;
            io.m_tira += Time.deltaTime;
            if (io.m_tira > Strappo) io.Lascia();
        }

        void Update()
        {
            var ped = Ped.Instance;
            if (ped == null || ped.IsDead) { Lascia(); m_vicino = false; return; }
            if (ped.CurrentVehicle != null && ped.CurrentVehicle != m_mezzo && ped.CurrentVehicle.Model == Pompieri.Autopompa) Sale(ped.CurrentVehicle);

            if (m_mossa != null)
            {
                if (ped == m_ped && m_mossa.Attivo) { m_vicino = false; return; }
                var fatta = m_mossa;
                m_mossa = null;
                m_lancia = ped == m_ped ? fatta.InMano : null;
                if (m_lancia == null) Lascia();
                else
                {
                    m_arma = ped.Weapon;
                    if (!m_riponendo) Presa();
                }
            }

            bool libero = !ped.IsInCraft && !ped.IsSwimming && !ped.ATerra && !ped.StaSalendo && !SalentoGame.InArresto
                && !PlayerController.CutsceneActive && !PlayerController.Seduto && !PlayerController.TelefonoAperto && !PlayerController.UiOpen;
            if (m_lancia != null)
            {
                // in pausa o in un menu si chiude l'acqua e basta
                bool menu = PlayerController.UiOpen && !PlayerController.Seduto && !PlayerController.CutsceneActive;
                if (menu) m_lancia.Aperta = false;
                else if (!libero || ped != m_ped || ped.Weapon != m_arma || !Buona(m_mezzo)
                    || (ped.transform.position - m_mezzo.transform.position).sqrMagnitude > Guinzaglio * Guinzaglio) Lascia();      // anche portato altrove di colpo
            }
            else if (m_ped != null) Lascia();        // la Lancia si è tolta da sola

            m_vicino = false;
            m_altro = !libero || Altro();
            if (!m_altro)
            {
                var car = m_lancia != null ? m_mezzo : Cerca(ped.transform.position);
                m_vicino = car != null && Davanti(car, ped.transform.position);
                if (Comandi.Giu(Tasto))
                {
                    if (m_vicino) Comincia(ped, car);
                    else if (m_lancia != null) Lascia();
                }
            }

            if (Time.time < m_prossimo) return;
            m_prossimo = Time.time + 0.25f;
            DiTurno(ped);
        }

        /// <summary>Lì accanto il tasto serve già a qualcos'altro.</summary>
        static bool Altro() => (SalentoActivities.Instance != null && SalentoActivities.Instance.NearbySpot != null)
            || (MissionManager.Instance != null && MissionManager.Instance.NearbyAvailableMission != null)
            || GuerraParcheggi.Vicino || TavoloBriscola.Vicino || TavoloPatrunu.Vicino;

        /// <summary>Intera, ferma e senza nessuno alla guida.</summary>
        static bool Buona(Car c) => c != null && !c.IsWrecked && !c.IsBurning && c.Driver == null && Mathf.Abs(c.Speed) < 1.5f;

        static bool Davanti(Car c, Vector3 p)
        {
            Vector3 q = c.transform.InverseTransformPoint(p);
            return q.x < -c.HalfWidth + 0.2f && Mathf.Abs(q.y) < 2f && new Vector2(q.x - Naspo.Uscita.x, q.z - Naspo.Uscita.z).sqrMagnitude < Accanto * Accanto;
        }

        static Car Cerca(Vector3 p)
        {
            for (int i = 0; i < Car.All.Count; i++)
            {
                var c = Car.All[i];
                if (c != null && c.Model == Pompieri.Autopompa && (c.transform.position - p).sqrMagnitude < 64f && Buona(c)) return c;
            }
            return null;
        }

        /// <summary>Al volante: quella presa al traffico i lampeggianti ce li ha già, quella trovata ferma (la Gym) li prende adesso.</summary>
        void Sale(Car car)
        {
            m_mezzo = car;
            if (car.GetComponent<CarabinieriLightbar>() != null) return;
            var luci = car.gameObject.AddComponent<CarabinieriLightbar>();
            luci.Muta = true;
            luci.Attach("sirena_soccorso");
        }

        /// <summary>Davanti alla serranda: la apre e prende la lancia, o la rimette a posto e chiude.</summary>
        void Comincia(Ped ped, Car car)
        {
            m_mezzo = car;
            m_ped = ped;
            m_tira = 0f;
            m_vicino = false;
            ped.ArmaVia = true;
            ped.IsCrouching = false;
            m_riponendo = m_lancia != null;
            if (m_riponendo) { m_lancia.Aperta = m_lancia.Pronta = false; }
            m_mossa = m_riponendo ? PrendeLancia.Ripone(ped, car, m_lancia) : PrendeLancia.Prende(ped, car);
        }

        void Presa()
        {
            var luci = m_mezzo.GetComponent<CarabinieriLightbar>();
            if (luci != null && !luci.Sempre) { m_luci = luci; luci.Sempre = true; }
        }

        void Lascia()
        {
            if (m_lancia != null) Destroy(m_lancia);
            m_lancia = null;
            if (m_mossa != null) m_mossa.Annulla();
            m_mossa = null;
            if (m_luci != null) m_luci.Sempre = false;
            m_luci = null;
            if (m_ped != null && !PlayerController.CutsceneActive) m_ped.ArmaVia = false;      // in una scena l'arma in tasca la decide la scena
            m_ped = null;
        }

        /// <summary>I fuochi attorno aspettano la sua acqua, come fanno con quella dei pompieri.</summary>
        void DiTurno(Ped ped)
        {
            bool prima = m_diTurno;
            m_diTurno = m_mezzo != null && !m_mezzo.IsWrecked && !m_mezzo.IsBurning
                && (m_mezzo.Driver == ped || (m_mezzo.Driver == null && (m_mezzo.transform.position - ped.transform.position).sqrMagnitude < Guinzaglio * Guinzaglio));
            if (!m_diTurno && (!prima || Pompieri.AlLavoro)) return;       // con una squadra in giro l'attesa la decide lei
            Vector3 io = ped.transform.position;
            foreach (var f in Fuochi.Accesi)
                if (!m_diTurno) f.Atteso = false;
                else if ((f.Punto - io).sqrMagnitude < Zona * Zona) f.Atteso = true;
        }

        static readonly KeyCode[] s_nessuno = new KeyCode[0];
        static readonly string[] s_niente = new string[0];

        void OnGUI()
        {
            if (!Hud.Adesso || PlayerController.UiOpen || PlayerController.CutsceneActive) return;
            if (m_lancia != null && m_tira > 0f) Hud.Avviso(Hud.Posto.Avviso, "La manichetta finisce qui: se tiri ancora la lasci", Hud.Tufo, 32f);
            if (!m_vicino) return;
            // col tocco c'è il pulsante sotto il pollice: qui solo la scritta, che non si tocca e lascia girare la visuale
            if (Tocco.Mostra) Hud.InvitoLuogo("Autopompa", Hud.Tufo, m_lancia != null ? "Riponi la lancia" : "Prendi la lancia", s_nessuno, s_niente, 0);
            else if (m_lancia != null) Hud.InvitoLuogo("Autopompa", Hud.Tufo, "La manichetta si riavvolge da sola", Tasto, "Riponi la lancia");
            else Hud.InvitoLuogo("Autopompa", Hud.Tufo, "Quaranta metri di manichetta", Tasto, "Prendi la lancia");
        }
    }
}
