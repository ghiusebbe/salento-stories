using Salento.World;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Chi sta dentro un'auto coi vetri trasparenti, mentre l'auto si muove: il busto va in fuori nelle curve e in avanti nelle frenate, la testa guarda la
    /// curva, gli specchietti, gli incroci e dietro in retromarcia; col bel tempo il finestrino si abbassa e il gomito sta fuori. Vale per chi guida (sopra la posa di
    /// <see cref="ManiManubrio"/>: le mani tornano dove le ha messe lui) e per chi gli sta accanto, che qui si siede da solo. Solo da vicino. I conti sono
    /// in InViaggio.Conti.cs; Tools/prova_in_viaggio.py rifà le stesse pose (se si cambia uno si cambia l'altro).
    /// </summary>
    [DefaultExecutionOrder(50)]       // dopo ManiManubrio
    public class InViaggio : MonoBehaviour
    {
        const float Vicino = 32f;                                   // metri dalla telecamera: oltre non si distingue
        const float Piede = 0.11f, Coscia = 0.62f, Carne = 0.085f;  // passeggero: piedi dal centro del sedile, mani lungo la coscia e sopra l'osso
        const float Alza = 0.9f;                                    // secondi che ci mette il finestrino
        static readonly Vector3 s_anche = new Vector3(0f, 0.5415f, -0.3315f);     // come in ManiManubrio
        static readonly int s_moto = Animator.StringToHash("Moto");
        static readonly string[] s_corpo =
        {
            "DEF-hips", "DEF-spine.001", "DEF-spine.002", "DEF-neck", "DEF-head",
            "DEF-thigh.R", "DEF-shin.R", "DEF-foot.R", "DEF-toe.R", "DEF-thigh.L", "DEF-shin.L", "DEF-foot.L", "DEF-toe.L"
        };
        const int Corpo = 13, Braccio = ManiManubrio.Braccio;
        static readonly Quaternion[] s_prima = new Quaternion[Braccio];

        Ped m_ped;
        Car m_car;
        Animator m_anim;
        AnimatorCullingMode m_culling;
        readonly Transform[] m_ossa = new Transform[Corpo + Braccio * 2];
        readonly Quaternion[] m_posa = new Quaternion[Corpo + Braccio * 2], m_clip = new Quaternion[Corpo + Braccio * 2];
        Vector3 m_anche;
        InViaggioConti m_conti;
        SaleScende m_mossa;
        bool m_guida, m_intero, m_posato, m_vicino, m_spento, m_puoFuori, m_bello, m_diPassaggio, m_gliPiace, m_saliva;
        float m_peso, m_entra, m_guarda, m_cielo, m_vetro, m_spinge, m_vaPrima, m_mezza, m_dietro, m_davanti, m_sparato = -99f;
        Vector3 m_soglia;
        Renderer[] m_pelle;
        Ped m_autista;
        VehicleAI m_ai;

        bool FuoriASinistra => transform.localPosition.x < 0f;

        // ------------------------------------------------ chi
        /// <summary>Si è messo al volante.</summary>
        public static void Guida(Ped ped) => Comincia(ped, ped.CurrentVehicle, true);

        /// <summary>Si è messo accanto a chi guida. Il Ped è già nel suo posto.</summary>
        public static InViaggio Accanto(Ped ped, Car car) => Comincia(ped, car, false);

        static InViaggio Comincia(Ped ped, Car car, bool guida)
        {
            var v = ped.GetComponent<InViaggio>();
            if (v == null) v = ped.gameObject.AddComponent<InViaggio>();
            else v.enabled = false;                       // da un'auto all'altra: lascia in ordine quella di prima
            v.m_ped = ped;
            v.m_car = car;
            v.m_guida = guida;
            v.m_diPassaggio = false;
            v.m_autista = car.Driver;
            v.m_ai = null;
            v.m_mossa = ped.GetComponent<SaleScende>();
            v.m_conti = new InViaggioConti(Random.Range(1, int.MaxValue)) { Guida = guida, Mezzeria = Mathf.Abs(ped.transform.localPosition.x) < 0.05f ? 0f : ped.transform.localPosition.x < 0f ? 1f : -1f };
            v.m_peso = v.m_spinge = v.m_vetro = v.m_guarda = v.m_cielo = 0f;
            v.m_vaPrima = car.Speed;
            v.m_mezza = car.BodySize.x * 0.5f;
            v.m_posato = v.m_vicino = v.m_saliva = false;
            v.m_gliPiace = Random.value < 0.25f;
            v.m_puoFuori = car.Finestrino(v.FuoriASinistra, out v.m_soglia, out v.m_dietro, out v.m_davanti);
            v.m_soglia.x += v.FuoriASinistra ? -0.03f : 0.03f;
            v.m_anim = null;
            v.enabled = true;
            return v;
        }

        /// <summary>Passeggero di un'auto del traffico: se l'auto cambia guidatore salta giù e scappa, se l'auto brucia sparisce con lei.</summary>
        public static void DiPassaggio(Car car, int modello, int seme)
        {
            var p = Ped.Spawn(modello, car.transform.position + car.transform.right * 3f, car.transform.rotation, seme);
            Passeggero.Sale(p, car);
            var v = p.GetComponent<InViaggio>();
            if (v != null) v.m_diPassaggio = true;
        }

        void OnDisable()
        {
            Spegni(false);
            m_pelle = null;
            if (m_car != null && m_vetro > 0f) m_car.AbbassaVetro(FuoriASinistraDi(m_conti), 0f);
            m_vetro = 0f;
            if (m_anim != null && !m_guida && m_intero) m_anim.cullingMode = m_culling;
            m_anim = null;
        }

        static bool FuoriASinistraDi(InViaggioConti c) => c.Mezzeria > 0f;      // quando scende non è più figlio dell'auto: la posizione non dice niente

        void Spegni(bool si)
        {
            if (m_spento == si) return;
            m_spento = si;
            if (m_pelle == null) m_pelle = GetComponentsInChildren<Renderer>(true);
            foreach (var r in m_pelle) if (r != null) r.forceRenderingOff = si;
        }

        // ------------------------------------------------ ogni fotogramma
        void LateUpdate()
        {
            if (m_ped == null || m_car == null || transform.parent != m_car.transform || (m_guida && m_ped.CurrentVehicle != m_car)) { enabled = false; return; }
            if (!m_guida && Via()) return;
            m_saliva |= StaSalendo;
            if (Time.time >= m_guarda)
            {
                m_guarda = Time.time + 0.25f;
                var cam = Camera.main;
                float d = cam != null ? (cam.transform.position - transform.position).sqrMagnitude : 0f;
                m_vicino = d < Vicino * Vicino;
                if (!m_guida) Spegni(m_car.IsWrecked || d > AutoLontana.Distanza * AutoLontana.Distanza || (!m_posato && !m_saliva));      // salito dallo sportello resta in vista
            }
            if (m_anim == null || m_anim != m_ped.Animatore) Prendi(m_ped.Animatore);
            if (!m_intero || StaSalendo) { m_peso = 0f; return; }
            if (!m_guida)
            {
                if (!m_posato) { if (!Seduto) return; Siedi(); m_guarda = 0f; m_entra = m_saliva ? 0f : 1f; }
                if (m_spento) return;
                m_entra = Mathf.MoveTowards(m_entra, 1f, Time.deltaTime * 2.5f);
                float w = Mathf.SmoothStep(0f, 1f, m_entra);
                m_ossa[0].localPosition = Vector3.Lerp(m_ossa[0].localPosition, m_anche, w);
                for (int i = 1; i < m_ossa.Length; i++) m_ossa[i].localRotation = Quaternion.Slerp(m_ossa[i].localRotation, m_posa[i], w);
            }
            else if (!Seduto) { m_peso = 0f; return; }
            if (!m_vicino) { m_peso = 0f; m_vaPrima = m_car.Speed; return; }

            float dt = Time.deltaTime;
            if (dt > 0f) Avanza(dt);
            Muovi(Mathf.SmoothStep(0f, 1f, m_peso));
        }

        bool StaSalendo => m_mossa != null && m_mossa.Attivo;
        bool Seduto => m_anim.GetCurrentAnimatorStateInfo(0).shortNameHash == s_moto && !m_anim.IsInTransition(0);

        /// <summary>Il passeggero del traffico quando qualcosa va storto. Vero se non è più affar nostro.</summary>
        bool Via()
        {
            if (!m_diPassaggio) return false;
            if (m_car.IsWrecked) { enabled = false; Destroy(gameObject); return true; }
            if (m_car.Driver == m_autista && m_autista != null && !m_autista.IsDead) return false;
            if (Mathf.Abs(m_car.Speed) > 3f) return false;             // non si butta giù in corsa
            m_car.SwingDoor(false, 0.75f);
            var da = m_car.transform.position;
            Passeggero.Scende(m_ped);
            SalentoWalker.Diventa(m_ped).PanicFrom(da, 14f);
            enabled = false;
            return true;
        }

        void Avanza(float dt)
        {
            m_peso = Mathf.MoveTowards(m_peso, 1f, dt * 2f);
            float va = m_car.Speed;
            // la velocità salta un po' a ogni passo della fisica: la spinta si prende ammorbidita
            m_spinge += (Mathf.Clamp((va - m_vaPrima) / dt, -15f, 15f) - m_spinge) * Mathf.Min(1f, dt * 8f);
            m_vaPrima = va;
            if (m_ai == null && m_guida) m_car.TryGetComponent(out m_ai);
            var rb = m_car.RigidBody;
            var fa = new InViaggioConti.Mezzo
            {
                va = va, spinge = m_spinge,
                gira = rb != null ? Vector3.Dot(rb.angularVelocity, m_car.transform.up) * Mathf.Rad2Deg : 0f,
                freccia = m_ai != null && m_ai.enabled && m_ped != Ped.Instance ? m_ai.Freccia : 0
            };
            if (Time.time >= m_cielo)
            {
                m_cielo = Time.time + 2f;
                var c = SalentoAtmosphere.Instance;
                m_bello = m_puoFuori && m_guida && SalentoAtmosphere.Pioggia < 0.05f && c != null && c.Hours > 8f && c.Hours < 21f
                    && (m_ped == Ped.Instance || m_gliPiace);
            }
            if (m_ped == Ped.Instance && Comandi.MiraDalMezzo) m_sparato = Time.time;
            if (m_bello && m_vetro <= 0f && !CiArriva(out _)) m_puoFuori = m_bello = false;      // in quest'auto sta scomodo: il vetro resta su
            bool gomito = m_bello && Time.time - m_sparato > 4f && !m_car.IsWrecked && !m_car.IsBurning;
            var volante = m_guida ? m_car.Volante : null;
            if (volante != null && Mathf.Abs(volante.Gradi) > 30f) gomito = false;              // per sterzare servono tutte e due le mani, anche da fermi
            m_conti.Avanza(dt, fa, gomito && m_vetro >= 1f);
            if (volante != null) volante.ManoVia = m_conti.Gomito > 0.05f ? (FuoriASinistra ? 1 : 0) : -1;

            // il vetro: scende quando comincia ad andare tranquillo, e resta giù finché non piove o non scende lui
            bool giu = m_bello && (m_vetro > 0f || m_conti.Dritto > 1.5f);
            if (!giu && m_conti.Gomito > 0f) giu = true;               // prima rientra il braccio
            float v = Mathf.MoveTowards(m_vetro, giu ? 1f : 0f, dt / Alza);
            if (v != m_vetro) m_car.AbbassaVetro(FuoriASinistra, m_vetro = v);
        }

        void Prendi(Animator anim)
        {
            if (m_anim != null && !m_guida && m_intero) m_anim.cullingMode = m_culling;
            m_anim = anim;
            m_intero = m_posato = false;
            m_pelle = null;
            if (anim == null) return;
            System.Array.Clear(m_ossa, 0, m_ossa.Length);
            foreach (var t in anim.GetComponentsInChildren<Transform>())
                for (int i = 0; i < Corpo; i++) if (t.name == s_corpo[i]) m_ossa[i] = t;
            m_intero = ManiManubrio.TrovaBraccia(anim, m_ossa, Corpo);
            for (int i = 0; i < Corpo; i++) m_intero &= m_ossa[i] != null;
            if (!m_intero || m_guida) return;                          // a chi guida ci pensa ManiManubrio
            m_culling = anim.cullingMode;
            anim.cullingMode = AnimatorCullingMode.AlwaysAnimate;      // anche finché è nascosto: la posa parte dalla clip
        }

        static void Gira(Transform t, Quaternion q) => t.rotation = q * t.rotation;

        // ------------------------------------------------ il passeggero
        /// <summary>Seduto accanto: schiena allo schienale, piedi sul pavimento, mani sulle cosce. Si calcola una volta sola.</summary>
        void Siedi()
        {
            m_posato = true;
            Vector3 ancheClip = m_ossa[0].localPosition;
            for (int i = 0; i < m_ossa.Length; i++) m_clip[i] = m_ossa[i].localRotation;
            Vector3 destra = transform.right, su = transform.up, avanti = transform.forward;
            m_ossa[0].position = transform.TransformPoint(s_anche);
            var p = m_car.Pedane;
            if (p != null)
            {
                int k = p.Length < 6 ? 1 : 4;                          // il piede sinistro di chi guida: quello che sta a terra
                float y = p[k] - m_car.Seat.y, z = p[k + 1] - m_car.Seat.z;
                Gamba(5, 1f, new Vector3(Piede, y, z), destra, su, avanti);
                Gamba(9, -1f, new Vector3(-Piede, y, z), destra, su, avanti);
            }
            Gira(m_ossa[1], Quaternion.AngleAxis(-m_car.Schienale, destra));
            Gira(m_ossa[3], Quaternion.AngleAxis(m_car.Schienale * 0.5f, destra));
            Gira(m_ossa[4], Quaternion.AngleAxis(m_car.Schienale * 0.2f, destra));
            for (int i = 0; i < 2; i++)
            {
                float lato = i == 0 ? 1f : -1f;
                Vector3 anca = m_ossa[5 + i * 4].position, ginocchio = m_ossa[6 + i * 4].position, lungo = (ginocchio - anca).normalized;
                Vector3 sopra = Vector3.ProjectOnPlane(su, lungo).normalized;
                int b = Corpo + Braccio * i;
                Appoggia(b, Vector3.Lerp(anca, ginocchio, Coscia) + sopra * Carne, -sopra, lungo - destra * (lato * 0.35f), destra * lato - su * 0.6f - avanti * 0.4f);
            }
            m_anche = m_ossa[0].localPosition;
            for (int i = 0; i < m_ossa.Length; i++) m_posa[i] = m_ossa[i].localRotation;
            m_ossa[0].localPosition = ancheClip;
            for (int i = 0; i < m_ossa.Length; i++) m_ossa[i].localRotation = m_clip[i];
        }

        readonly Transform[] m_braccia = new Transform[Braccio * 2];      // Presa capisce che mano è dal posto: la destra da 0, la sinistra da Braccio

        void Appoggia(int b, Vector3 punto, Vector3 palmo, Vector3 dita, Vector3 gomito)
        {
            System.Array.Copy(m_ossa, Corpo, m_braccia, 0, Braccio * 2);
            Presa.Appoggia(m_braccia, b - Corpo, punto, palmo, dita, 1f, transform, gomito);
        }

        /// <summary>Come ManiManubrio.Gamba, col piede piatto.</summary>
        void Gamba(int b, float lato, Vector3 posto, Vector3 destra, Vector3 su, Vector3 avanti)
        {
            Transform coscia = m_ossa[b], ginocchio = m_ossa[b + 1], piede = m_ossa[b + 2];
            Quaternion piatto = piede.rotation;
            float alta = Vector3.Dot(piede.position - m_ossa[b + 3].position, su) + 0.018f;
            Vector3 a = coscia.position, appoggio = transform.TransformPoint(posto), pianta = avanti * 0.08f - su * alta, caviglia = a, piega = a;
            Vector3 verso = (avanti + su).normalized + destra * (lato * 0.105f);                // ginocchia aperte di sei gradi
            float l1 = Vector3.Distance(a, ginocchio.position), l2 = Vector3.Distance(ginocchio.position, piede.position), punta = 0f;
            for (int giro = 0; giro < 4; giro++)
            {
                Vector3 v = appoggio - Quaternion.AngleAxis(punta, destra) * pianta - a;
                float d = Mathf.Min(v.magnitude, (l1 + l2) * 0.995f);
                v.Normalize();
                float x = (l1 * l1 - l2 * l2 + d * d) / (2f * d);
                piega = a + v * x + Vector3.ProjectOnPlane(verso, v).normalized * Mathf.Sqrt(Mathf.Max(l1 * l1 - x * x, 0f));
                caviglia = a + v * d;
                if (giro == 3) break;
                Vector3 stinco = piega - caviglia;
                punta = Mathf.Clamp(Mathf.Atan2(Vector3.Dot(stinco, avanti), Vector3.Dot(stinco, su)) * Mathf.Rad2Deg - 25f, 0f, 35f);
            }
            Gira(coscia, Quaternion.FromToRotation(ginocchio.position - a, piega - a));
            Gira(ginocchio, Quaternion.FromToRotation(piede.position - ginocchio.position, caviglia - ginocchio.position));
            piede.rotation = Quaternion.AngleAxis(punta, destra) * piatto;
        }

        // ------------------------------------------------ il movimento
        void Muovi(float w)
        {
            if (w <= 0f) return;
            Vector3 destra = transform.right, su = transform.up, avanti = transform.forward;
            Transform manoD = m_ossa[Corpo + 2], manoS = m_ossa[Corpo + Braccio + 2];
            Vector3 pD = manoD.position, pS = manoS.position;
            Quaternion qD = manoD.rotation, qS = manoS.rotation;

            var c = m_conti;
            Quaternion busto = Giro(c.BustoGira, c.BustoAvanti, c.BustoLato, 0.5f * w, destra, su, avanti);
            Gira(m_ossa[1], busto);
            Gira(m_ossa[2], busto);
            float giu = c.TestaAvanti - 0.5f * c.BustoAvanti;
            Gira(m_ossa[3], Giro(c.TestaGira, giu, c.TestaLato, 0.4f * w, destra, su, avanti));
            Gira(m_ossa[4], Giro(c.TestaGira, giu, c.TestaLato, 0.6f * w, destra, su, avanti));

            Rimetti(Corpo, pD, qD);
            Rimetti(Corpo + Braccio, pS, qS);
            if (c.Gomito > 0f) Penzola(c.Gomito, w, destra, su, avanti);
        }

        static Quaternion Giro(float gira, float giu, float lato, float k, Vector3 destra, Vector3 su, Vector3 avanti) =>
            Quaternion.AngleAxis(gira * k, su) * Quaternion.AngleAxis(giu * k, destra) * Quaternion.AngleAxis(-lato * k, avanti);

        /// <summary>La mano di nuovo dove stava, col gomito dalla parte in cui è.</summary>
        void Rimetti(int b, Vector3 dove, Quaternion come)
        {
            Transform spalla = m_ossa[b], gomito = m_ossa[b + 1], mano = m_ossa[b + 2];
            Vector3 s = spalla.position, v = dove - s, fuori = gomito.position - (s + dove) * 0.5f;
            float l1 = Vector3.Distance(s, gomito.position), l2 = Vector3.Distance(gomito.position, mano.position);
            float d = Mathf.Min(v.magnitude, (l1 + l2) * 0.99f);
            v.Normalize();
            float x = (l1 * l1 - l2 * l2 + d * d) / (2f * d);
            Vector3 piega = s + v * x + Vector3.ProjectOnPlane(fuori, v).normalized * Mathf.Sqrt(Mathf.Max(l1 * l1 - x * x, 0f));
            Gira(spalla, Quaternion.FromToRotation(gomito.position - s, piega - s));
            Gira(gomito, Quaternion.FromToRotation(mano.position - gomito.position, s + v * d - gomito.position));
            mano.rotation = come;
        }

        bool CiArriva(out Vector3 gomito)
        {
            int b = FuoriASinistra ? Corpo + Braccio : Corpo;
            Vector3 spalla = m_ossa[b].position;
            return InViaggioConti.DoveIlGomito(m_car.transform.InverseTransformPoint(spalla), m_soglia, Vector3.Distance(spalla, m_ossa[b + 1].position), m_dietro, m_davanti, out gomito);
        }

        /// <summary>Il gomito sulla soglia del finestrino e l'avambraccio giù lungo la portiera.</summary>
        void Penzola(float quanto, float peso, Vector3 destra, Vector3 su, Vector3 avanti)
        {
            bool sinistra = FuoriASinistra;
            int b = sinistra ? Corpo + Braccio : Corpo;
            float fuori = sinistra ? -1f : 1f;
            Transform spalla = m_ossa[b], gomito = m_ossa[b + 1], mano = m_ossa[b + 2];
            float l2 = Vector3.Distance(gomito.position, mano.position);
            CiArriva(out Vector3 e);
            for (int i = 0; i < Braccio; i++) s_prima[i] = m_ossa[b + i].localRotation;
            float palmoLungo = Vector3.Distance(mano.position, m_ossa[b + ManiManubrio.Medio].position);
            float largo = Mathf.Clamp((m_mezza + 0.05f - Mathf.Abs(e.x)) / 0.22f, 0.05f, 0.6f);      // sotto il vetro la portiera è più larga
            // dal volante la mano passa sopra il filo del finestrino, e solo quando è fuori scende: se no attraversa la portiera
            float t = Mathf.SmoothStep(0f, 1f, (quanto - 0.35f) / 0.65f), r = 1f - t;
            peso *= Mathf.SmoothStep(0f, 1f, quanto / 0.5f);
            Vector3 giu = (su * 0.42f + destra * (fuori * 0.42f) + avanti * 0.55f).normalized * (r * r)
                + (destra * (fuori * 0.75f) + avanti * 0.65f).normalized * (3f * r * t) + (destra * (fuori * largo) - su + avanti * 0.45f).normalized * (t * t);
            giu.Normalize();
            Vector3 dita = giu - su * (0.5f * t), palmo = Vector3.ProjectOnPlane(-destra * fuori - avanti * 0.35f - su * (4.8f * r * t), giu).normalized;
            Vector3 posto = m_car.transform.TransformPoint(e);
            Appoggia(b, posto + giu * (l2 + palmoLungo * 0.6f) + palmo * 0.032f, palmo, dita, posto - spalla.position + su * 0.3f);
            Vector3 k = Vector3.Cross(Vector3.ProjectOnPlane(dita, palmo).normalized, palmo);
            for (int f = ManiManubrio.Indice, n = 0; f < ManiManubrio.Pollice; f++, n++)
                Gira(m_ossa[b + f], Quaternion.AngleAxis(14f + 5.5f * (n / 3), k));                 // le dita molli
            if (peso >= 1f) return;
            for (int i = 0; i < Braccio; i++) m_ossa[b + i].localRotation = Quaternion.Slerp(s_prima[i], m_ossa[b + i].localRotation, peso);
        }
    }
}
