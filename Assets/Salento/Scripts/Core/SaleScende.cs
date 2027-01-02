using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Chi sale o scende da un'auto passa davvero dallo sportello. Le mosse (clip Entra_Auto, Esci_Auto e le gemelle _Destra) le scrive
    /// Tools/sale_scende.py su un'auto di riferimento: partono, o finiscono, coi piedi nel posto dietro il bordo dello sportello, e il bacino va
    /// da lì al sedile. Qui il modello si aggancia all'auto vera: posto, sedile e altezza si leggono dal suo sportello, e lo sportello si muove agli
    /// istanti della clip. Il Ped resta dov'è (nel posto, o già a bordo): si sposta solo il suo aspetto.
    /// </summary>
    public sealed class SaleScende : MonoBehaviour
    {
        // gli stessi numeri di TEMPI, CERNIERA, POSTO e SEDILE in Tools/sale_scende.py
        const float SaleApre = 0.30f, SaleChiude = 1.42f, SaleFine = 1.9f;
        const float ScendeApre = 0.10f, ScendeChiude = 1.26f, ScendeFine = 1.75f;
        const float DaCerniera = 0.55f, DaBordo = 0.13f;        // il posto: metri di lato dal perno e dietro il bordo dello sportello
        const float BacinoX = 0.95f, BacinoZ = 0.62f;           // dal posto al sedile
        const float DaCernieraZ = 0.78f;                        // dal perno al sedile
        const float Alto = 1.33f;                               // cima dello sportello di riferimento

        /// <summary>Da quando è seduto: si può farlo guidatore (o passeggero) mentre lo sportello si richiude.</summary>
        public const float Seduto = 1.36f;
        /// <summary>Quando tira fuori chi c'è al volante: a sportello aperto.</summary>
        public const float Caccia = 0.6f;
        const float Nascosto = 1.70f;                           // sportello chiuso
        const float MezziSenzaSportelli = 0.5f;                 // mano alla maniglia e basta: furgoni e camion non si aprono
        const float ScendeSenzaSportelli = 1.15f;               // da qui nella clip di chi scende: è già fuori e si raddrizza
        /// <summary>Quanto resta fermo chi scende.</summary>
        public const float Ferma = 1.3f;

        Ped m_ped;
        Car m_car;
        Animator m_anim;
        Transform m_corpo;
        Vector3 m_dov, m_posto, m_scarto, m_radice;
        Quaternion m_giro;
        float m_t, m_ritmo, m_scivola;
        int m_stato;
        bool m_sale, m_sinistra, m_sportello, m_aperto, m_aBordo, m_attivo;

        /// <summary>Si sta ancora muovendo.</summary>
        public bool Attivo => m_attivo;
        /// <summary>Secondi dall'inizio della mossa.</summary>
        public float Tempo => m_t;
        /// <summary>Può diventare guidatore o passeggero.</summary>
        public bool Pronto => m_t >= (m_sportello ? Seduto : MezziSenzaSportelli);

        /// <summary>Il guidatore sta a sinistra (nell'Ape in mezzo: conta come sinistra).</summary>
        public static bool GuidaASinistra(Car car) => car.Seat.x <= 0.01f;

        /// <summary>Il posto accanto allo sportello, nello spazio dell'auto (y = 0).</summary>
        static Vector3 Locale(Car car, bool sinistra, out Vector3 scarto, out bool sportello)
        {
            float lato = sinistra ? -1f : 1f;
            scarto = Vector3.zero;
            sportello = car.Sportello(sinistra, out float perno, out float avanti, out float bordo, out float cima);
            if (!sportello) return new Vector3(lato * (car.HalfWidth + 0.45f), 0f, car.Seat.z - 0.3f);
            var p = new Vector3(lato * (perno + DaCerniera), 0f, bordo - DaBordo);
            // il sedile vero rispetto a quello della clip
            float sedile = Mathf.Max(0.25f, Mathf.Abs(car.Seat.x));
            scarto = new Vector3(lato * (sedile - (perno + DaCerniera - BacinoX)), Mathf.Clamp(cima - Alto, -0.2f, 1.4f),
                Mathf.Clamp(avanti - DaCernieraZ - (p.z + BacinoZ), -0.4f, 0.1f));      // sulle quattro porte lo sportello è corto e il sedile sta più indietro del suo bordo
            return p;
        }

        /// <summary>Il posto accanto allo sportello nel mondo, appoggiato a terra.</summary>
        public static Vector3 Posto(Car car, bool sinistra) => ATerra(car, car.transform.TransformPoint(Locale(car, sinistra, out _, out _)), out _);

        static readonly RaycastHit[] s_colpi = new RaycastHit[16];
        static readonly Collider[] s_vicini = new Collider[24];

        static bool Conta(Collider c, Car car, Ped lui)
            => !c.transform.IsChildOf(car.transform) && (lui == null || !c.transform.IsChildOf(lui.transform));

        static Vector3 ATerra(Car car, Vector3 p, out bool trovato)
        {
            float y = car.transform.position.y, su = -1000f;
            var world = World.SalentoWorld.Instance;
            int n = Physics.RaycastNonAlloc(new Vector3(p.x, Mathf.Max(p.y, y) + 1.1f, p.z), Vector3.down, s_colpi, 2.6f, ~0, QueryTriggerInteraction.Ignore);
            for (int i = 0; i < n; i++)
            {
                var h = s_colpi[i];
                if (h.point.y <= su || h.rigidbody != null || h.normal.y < 0.6f || h.collider.GetComponentInParent<Ped>() != null) continue;
                if (Conta(h.collider, car, null)) su = h.point.y;
            }
            trovato = su > -999f;
            if (!trovato) su = world != null ? world.GroundHeight(p) : y;
            p.y = su + 0.03f;
            return p;
        }

        /// <summary>Si può stare in piedi accanto a quello sportello? Muri, altre auto, gente e dislivelli dicono di no.</summary>
        public static bool Libero(Car car, bool sinistra, Ped lui, out Vector3 posto) => Libero(car, Locale(car, sinistra, out _, out _), lui, out posto);

        /// <summary>Lo stesso per un altro posto attorno al mezzo, in metri sul mezzo.</summary>
        public static bool Libero(Car car, Vector3 locale, Ped lui, out Vector3 posto)
        {
            posto = ATerra(car, car.transform.TransformPoint(locale), out bool terra);
            if (!terra || Mathf.Abs(posto.y - car.transform.position.y) > 0.7f) return false;
            var world = World.SalentoWorld.Instance;
            if (world != null && !world.IsOnLand(posto)) return false;
            int n = Physics.OverlapCapsuleNonAlloc(posto + Vector3.up * 0.5f, posto + Vector3.up * 1.5f, 0.28f, s_vicini, ~0, QueryTriggerInteraction.Ignore);
            for (int i = 0; i < n; i++) if (Conta(s_vicini[i], car, lui)) return false;
            return true;
        }

        /// <summary>Ferma e dritta: solo così si sale e si scende con calma.</summary>
        public static bool Tranquilla(Car car) => !car.ShowsDriver && !car.IsWrecked && Mathf.Abs(car.Speed) < 2.5f && car.transform.up.y > 0.7f;

        /// <summary>Comincia a salire. Chi chiama l'ha già messo nel posto; quando è Pronto lo fa guidatore o passeggero. Null se il modello non ha la mossa.</summary>
        public static SaleScende Sale(Ped ped, Car car, bool sinistra, bool guida)
            => Comincia(ped, car, sinistra, true, guida, ped.transform.position);

        /// <summary>Comincia a scendere. Il ped dev'essere già nel posto, libero e visibile.</summary>
        public static SaleScende Scende(Ped ped, Car car, bool sinistra, bool guida)
            => Comincia(ped, car, sinistra, false, guida, ped.transform.position);

        static SaleScende Comincia(Ped ped, Car car, bool sinistra, bool sale, bool guida, Vector3 radice)
        {
            var anim = ped.Animatore;
            string nome = (sale ? "Entra" : "Esci") + (sinistra ? "" : "_Destra");
            if (anim == null || anim.transform == ped.transform || !anim.HasState(0, Animator.StringToHash(nome))) return null;
            var s = ped.GetComponent<SaleScende>();
            if (s == null) s = ped.gameObject.AddComponent<SaleScende>();
            s.Finisci(false);
            s.m_ped = ped;
            s.m_car = car;
            s.m_anim = anim;
            s.m_corpo = anim.transform;
            s.m_dov = s.m_corpo.localPosition;
            s.m_giro = s.m_corpo.localRotation;
            s.m_ritmo = anim.speed;
            s.m_stato = Animator.StringToHash(nome);
            s.m_posto = Locale(car, sinistra, out s.m_scarto, out s.m_sportello);
            s.m_radice = radice;
            s.m_sale = sale;
            s.m_sinistra = sinistra;
            // al volante passando dall'altra parte (di là c'è un muro): scivola da un sedile all'altro
            s.m_scivola = guida && s.m_sportello && sinistra != GuidaASinistra(car) ? -2f * Mathf.Max(0.25f, Mathf.Abs(car.Seat.x)) * (sinistra ? -1f : 1f) : 0f;
            s.m_aperto = s.m_aBordo = false;
            s.m_t = sale || s.m_sportello ? 0f : ScendeSenzaSportelli;
            s.m_attivo = s.enabled = true;
            anim.speed = 1f;                                    // le clip vanno a tempo con lo sportello
            ped.Gesto(nome, sale ? 0f : s.m_sportello ? Ferma : 0.4f, sale ? 0.12f : 0f);
            if (s.m_t > 0f) anim.CrossFadeInFixedTime(nome, 0f, 0, s.m_t);
            s.Metti();
            return s;
        }

        /// <summary>È diventato guidatore o passeggero, e quindi invisibile: si vede ancora finché lo sportello non è chiuso.</summary>
        public static void RestaVisibile(Ped ped)
        {
            var s = ped.GetComponent<SaleScende>();
            if (s == null || !s.m_attivo || !s.m_sale) return;
            if (!s.m_sportello) { s.Finisci(true); return; }
            s.m_aBordo = true;
            s.Mostra(true);
        }


        void Mostra(bool si)
        {
            foreach (var r in GetComponentsInChildren<Renderer>()) r.enabled = si;
        }

        void Finisci(bool nascondi)
        {
            if (!m_attivo) return;
            m_attivo = enabled = false;
            if (m_corpo != null) { m_corpo.localPosition = m_dov; m_corpo.localRotation = m_giro; }
            if (m_anim != null)
            {
                m_anim.speed = m_ritmo;
                // interrotto a metà: la clip porta il bacino lontano dai piedi, senza l'aggancio all'auto non deve andare avanti
                if (!nascondi && !m_aBordo && m_ped != null && !m_ped.IsDead && gameObject.activeInHierarchy && NellaMossa()) m_ped.Gesto("A piedi", 0f, 0.15f);
            }
            if (!nascondi) return;
            // al volante dietro un vetro trasparente si resta in vista, nella posa di ManiManubrio; chi sta accanto pure (InViaggio), se non è dietro
            bool vista = m_ped != null && m_car != null && (m_ped.CurrentVehicle == m_car ? m_car.GuidaInVista : m_ped.TryGetComponent(out InViaggio v) && v.enabled);
            Mostra(vista);
            if (vista) m_ped.Gesto("Moto", 0f, 0.25f);
        }

        static float Morbido(float da, float a, float t) => Mathf.SmoothStep(0f, 1f, (t - da) / (a - da));

        void LateUpdate()
        {
            if (!m_attivo) return;
            m_t += Time.deltaTime;
            // cambio d'abito, auto sparita, morto, spostato altrove (una scena, l'officina) o un'altra mossa sopra: si torna normali
            if (m_ped == null || m_car == null || m_anim == null || m_ped.Animatore != m_anim || m_ped.IsDead || m_car.IsWrecked) { Finisci(m_aBordo && m_car != null && m_ped != null && !m_ped.IsDead); return; }
            if (m_aBordo && transform.parent != m_car.transform) { Finisci(false); return; }      // già risceso
            if (!m_aBordo && (transform.position - m_radice).sqrMagnitude > 0.6f * 0.6f) { Finisci(false); return; }
            if (!m_aBordo && m_t > 0.2f && m_t < (m_sale ? SaleFine : ScendeFine) - 0.35f && !NellaMossa()) { Finisci(false); return; }
            if (m_sportello && !m_aperto && m_t >= (m_sale ? SaleApre : ScendeApre))
            {
                m_aperto = true;
                SalentoAudio.PlayDoor(m_car.transform.position);
                m_car.SwingDoor(m_sinistra == GuidaASinistra(m_car), m_sale ? SaleChiude - SaleApre : ScendeChiude - ScendeApre);
            }
            if (m_aBordo && m_t >= Nascosto) { Finisci(true); return; }
            if (m_t >= (m_sale ? SaleFine : ScendeFine)) { Finisci(false); return; }
            Metti();
        }

        bool NellaMossa()
        {
            if (!m_anim.isActiveAndEnabled) return false;
            if (m_anim.IsInTransition(0)) return m_anim.GetNextAnimatorStateInfo(0).shortNameHash == m_stato;
            return m_anim.GetCurrentAnimatorStateInfo(0).shortNameHash == m_stato;
        }

        /// <summary>Il modello fra il posto accanto allo sportello (dove sta il Ped, dritto) e l'auto (che può pendere).</summary>
        void Metti()
        {
            float dentro, indietro, sedile, fuori;   // indietro: il sedile più arretrato (sportelli corti), da quando i piedi non sono ancora piantati
            if (!m_sportello) { dentro = indietro = sedile = 0f; fuori = 1f; }
            else if (m_sale)
            {
                fuori = 1f - Morbido(0.30f, 0.60f, m_t);
                dentro = Morbido(0.80f, 1.28f, m_t);
                indietro = Morbido(0.35f, 0.62f, m_t);
                sedile = Morbido(1.15f, 1.65f, m_t);
            }
            else
            {
                fuori = Morbido(0.90f, 1.35f, m_t);
                dentro = 1f - Morbido(0.35f, 0.90f, m_t);
                indietro = 1f - Morbido(1.02f, 1.30f, m_t);
                sedile = 1f - Morbido(0f, 0.45f, m_t);
            }
            var auto = m_car.transform;
            Vector3 p = auto.TransformPoint(m_posto + new Vector3(m_scarto.x * dentro, m_scarto.y * dentro, m_scarto.z * indietro) + Vector3.right * (m_scivola * sedile));
            Quaternion q = auto.rotation;
            if (fuori > 0f)
            {
                p = Vector3.Lerp(p, m_radice, fuori);
                q = Quaternion.Slerp(q, Quaternion.Euler(0f, auto.eulerAngles.y, 0f), fuori);
            }
            m_corpo.SetPositionAndRotation(p + q * m_dov, q * m_giro);
        }

        void OnDisable()
        {
            if (m_attivo) Finisci(m_aBordo);
        }
    }
}
