using Salento.Core;
using Salento.Missions;
using UnityEngine;
using UnityEngine.AI;

namespace Salento.World
{
    /// <summary>
    /// I Vigili del Fuoco: quando vicino al giocatore c'è un fuoco (Fuochi) l'autopompa arriva a sirena accesa, si ferma, i due pompieri scendono,
    /// prendono la lancia e lo spengono; se lì accanto ne bruciano altri passano a quelli, poi risalgono e tornano nel traffico.
    /// Una squadra per volta. Se c'è già un'autopompa in giro lì vicino parte quella, se no ne spunta una da dietro l'angolo.
    /// </summary>
    public class Pompieri : MonoBehaviour
    {
        public const int Autopompa = 573;

        const float Vista = 260f;           // si occupano dei fuochi entro questa distanza dal giocatore
        const float Allarme = 3f;           // un fuoco deve ardere da tanto prima che qualcuno chiami
        const float Strada = 55f;           // oltre questi metri da una via la manichetta non arriva
        const float Sosta = 15.5f;          // dove si ferma il centro dell'autopompa: il muso resta a 12 metri
        const float Gruppo = 55f;           // i fuochi così vicini sono lo stesso intervento
        const float Distanza = 6.5f;        // dal bordo del fuoco a chi tiene la lancia
        const float Raffredda = 2.5f;       // acqua ancora per un po' quando le fiamme sono spente
        static readonly float[] s_angoli = { 0f, 30f, -30f, 60f, -60f, 95f, -95f, 140f, -140f };

        enum Stato { Attesa, Viaggio, Scende, Spegne, Risale }

        TrafficManager m_traffico;
        readonly System.Random m_rng = new System.Random(115);
        Stato m_stato;
        float m_prossimo, m_da, m_fermaDa, m_spentoDa, m_dalFuoco, m_riprova;
        int m_tentativi;
        IFuoco m_visto, m_fuoco;            // il mezzo che brucia può sparire (arresto, giocatore lontano): Punto si chiede solo se è Acceso
        Vector3 m_dove;                     // l'ultimo posto dove ardeva m_fuoco
        float m_vistoDa;

        MezzoSoccorso m_mezzo;
        VehicleAI m_guida;
        Ped m_primo, m_secondo;             // chi guida e tiene la lancia, e il caposquadra
        Pompiere m_uno, m_due;
        SaleScende m_mossa;                 // il caposquadra che sta risalendo
        Lancia m_lancia;
        PrendeLancia m_presa;               // la sta prendendo dalla serranda, o riponendo
        float m_vita;

        void Start()
        {
            m_traffico = GetComponent<TrafficManager>();
            AlLavoro = false;
        }

        void Update()
        {
            if (Time.time < m_prossimo) return;
            m_prossimo = Time.time + 0.25f;
            if (m_stato != Stato.Attesa && !Regge())
            {
                if (m_mezzo != null && m_primo != null && m_primo.StaSalendo && m_presa == null) return;      // è già sullo sportello: finisce di salire
                Interrotti();
                return;
            }
            switch (m_stato)
            {
                case Stato.Attesa: Aspetta(); break;
                case Stato.Viaggio: Viaggia(); break;
                case Stato.Scende: Scende(); break;
                case Stato.Spegne: Spegne(); break;
                case Stato.Risale: Risale(); break;
            }
        }

        /// <summary>C'è una squadra chiamata, al lavoro o che sta risalendo.</summary>
        public static bool AlLavoro { get; private set; }

        void Passa(Stato s) { m_stato = s; m_da = Time.time; AlLavoro = s != Stato.Attesa; }

        // ------------------------------------------------------------------ la chiamata

        void Aspetta()
        {
            var ped = Ped.Instance;
            if (ped == null || m_traffico == null || m_traffico.maxCars <= 0 || TrafficManager.Network == null || PlayerController.CutsceneActive) return;
            var f = Vicino(ped.transform.position, Vista, null);
            if (f != m_visto) { m_visto = f; m_vistoDa = Time.time; m_tentativi = 0; }
            if (f == null || Time.time - m_vistoDa < Allarme) return;
            if (LanciaGiocatore.CiPensa(f.Punto)) return;       // l'autopompa ce l'ha chi gioca: tocca a lui
            if (Chiama(f)) return;
            m_prossimo = Time.time + 2f;
            // da qui non passa nessuno: il fuoco finisce da solo, e prima di riprovare con lo stesso si aspetta un pezzo
            if (++m_tentativi >= 6) { m_tentativi = 0; m_prossimo = Time.time + 20f; }
        }

        /// <summary>Il fuoco acceso più vicino a p dove i pompieri possono arrivare; null se non ce n'è.</summary>
        static IFuoco Vicino(Vector3 p, float max, IFuoco escluso)
        {
            IFuoco meglio = null;
            float md = max * max;
            var mondo = SalentoWorld.Instance;
            foreach (var f in Fuochi.Accesi)
            {
                if (f == escluso || !f.Arde) continue;
                Vector3 q = f.Punto;
                float d = (q - p).sqrMagnitude;
                if (d >= md || !mondo.IsOnLand(q) || Aeroporto.Dentro(q)) continue;      // alla base militare ci pensano i loro
                if (!TrafficManager.Network.TrattoVicino(q, Strada, 3.5f, out _, out _, out _)) continue;
                md = d;
                meglio = f;
            }
            return meglio;
        }

        bool Chiama(IFuoco f)
        {
            Vector3 p = f.Punto;
            foreach (var m in MezzoSoccorso.Tutti)
                if (m.Pronto && m.Car.Model == Autopompa && (m.transform.position - p).sqrMagnitude < 350f * 350f && Parte(m, f)) return true;

            var net = TrafficManager.Network;
            float min = m_traffico.soloInPaese ? 40f : 100f, max = m_traffico.soloInPaese ? 130f : 230f;
            for (int prova = 0; prova < 4; prova++)
            {
                if (!TrafficManager.ArrivaDa(p, min, max, Autopompa, m_rng, out int da, out int a, out Vector3 pos, out Quaternion rot)) return false;
                if (!net.TryGetEdge(da, a, out var via) || via.contromano || via.width < 4.5f || net.Lunghezza(pos, p, 600f) < 0f) continue;
                var guida = m_traffico.Crea(Autopompa, da, a, pos, rot);
                if (guida == null) return false;
                if (Parte(guida.GetComponent<MezzoSoccorso>(), f)) return true;
                guida.DestroyCar();
                return false;
            }
            return false;
        }

        bool Parte(MezzoSoccorso m, IFuoco f)
        {
            var guida = m.GetComponent<VehicleAI>();
            if (guida == null || !guida.Corri(f.Punto, Sosta)) return false;
            m_mezzo = m;
            m_guida = guida;
            m_primo = m.Autista;
            m_secondo = m.Compagno;
            m_fuoco = f;
            m_fermaDa = m_spentoDa = -1f;
            m_vita = Vita();
            Attesi(true);
            m.Luci.Muta = false;
            Passa(Stato.Viaggio);
            return true;
        }

        /// <summary>Tutti i fuochi di questo intervento aspettano l'acqua, o tornano a finire da soli.</summary>
        void Attesi(bool si)
        {
            if (m_fuoco == null) return;
            if (Acceso) m_dove = m_fuoco.Punto;
            foreach (var f in Fuochi.Accesi) if ((f.Punto - m_dove).sqrMagnitude < Gruppo * Gruppo) f.Atteso = si;
        }

        bool Acceso => m_fuoco != null && Fuochi.Accesi.Contains(m_fuoco) && m_fuoco.Arde;

        // ------------------------------------------------------------------ l'intervento

        void Viaggia()
        {
            Attesi(true);
            var car = m_mezzo.Car;
            if (!Acceso && !Altro()) { Riparte(); return; }
            float dista = Vector3.Distance(car.transform.position, m_fuoco.Punto);
            // bloccata nella coda lì accanto: scendono lo stesso
            bool ferma = Mathf.Abs(car.Speed) < 0.5f && dista < 32f;
            if (!ferma) m_fermaDa = -1f;
            else if (m_fermaDa < 0f) m_fermaDa = Time.time;
            if (m_guida.Arrivata || (ferma && Time.time - m_fermaDa > 3.5f))
            {
                m_mezzo.Luci.Muta = true;       // sul posto la sirena si spegne, i lampeggianti no
                m_mezzo.Luci.Sempre = true;
                m_primo.ExitVehicle();
                m_uno = Pompiere.Su(m_primo);
                m_uno.Vai(PrendeLancia.Posto(car));
                if (m_secondo != null)
                {
                    Passeggero.Scende(m_secondo);
                    m_due = Pompiere.Su(m_secondo);
                    m_due.Guarda = m_fuoco.Punto;
                    m_due.Vai(Accanto(1f, car.BodySize.z * 0.5f + 1f));
                }
                Passa(Stato.Scende);
                return;
            }
            // non ci arriva (ingorgo, incastrata, presa a sportellate): se nessuno la guarda si ricomincia con un'altra
            if (m_guida.InCorsa && Time.time - m_da < 100f) return;
            if (TrafficManager.InVista(car.transform.position) && Time.time - m_da < 130f)
            {
                if (!m_guida.InCorsa && Time.time > m_riprova) { m_riprova = Time.time + 2f; m_guida.Corri(m_fuoco.Punto, Sosta); }
                return;
            }
            var via = m_mezzo.GetComponent<TrafficDriver>();
            if (TrafficManager.InVista(car.transform.position)) Riparte();
            else { Lascia(); if (via != null) via.DestroyCar(); }
        }

        /// <summary>Un punto a terra accanto all'autopompa: lato -1 = sinistra, avanti in metri dal centro.</summary>
        Vector3 Accanto(float lato, float avanti)
        {
            var car = m_mezzo.Car;
            return Rilievo.A(car.transform.TransformPoint(new Vector3(lato * (car.HalfWidth + 0.75f), 0f, avanti)));
        }

        void Scende()
        {
            Attesi(true);
            if (!m_uno.Arrivato) return;
            if (m_presa == null)                // davanti alla serranda: la alza e tira fuori lancia e tubo
            {
                m_uno.Guarda = m_mezzo.transform.TransformPoint(Naspo.Uscita);
                m_presa = PrendeLancia.Prende(m_primo, m_mezzo.Car);
                return;
            }
            if (m_presa.Attivo) return;
            m_lancia = m_presa.InMano;
            m_presa = null;
            if (m_lancia == null) m_lancia = Lancia.InMano(m_primo, m_mezzo.transform, Naspo.Uscita);
            if (!Acceso && !Altro()) { VannoVia(); return; }
            Posiziona();
            Passa(Stato.Spegne);
        }

        /// <summary>Il prossimo fuoco dello stesso intervento.</summary>
        bool Altro()
        {
            var f = Vicino(m_lancia != null ? m_primo.transform.position : m_mezzo.transform.position, Gruppo, m_fuoco);
            if (f == null) return false;
            m_fuoco = f;
            return true;
        }

        /// <summary>Dove si mettono: dalla parte dell'autopompa, a qualche metro dalle fiamme e con la vista libera.</summary>
        void Posiziona()
        {
            Vector3 p = m_fuoco.Punto, dal = m_mezzo.transform.position - p;
            dal.y = 0f;
            dal = dal.sqrMagnitude > 0.1f ? dal.normalized : Vector3.forward;
            float lontano = m_fuoco.Raggio + Distanza;
            Vector3 posto = Rilievo.A(p + dal * lontano);
            foreach (float g in s_angoli)
            {
                Vector3 q = Rilievo.A(p + Quaternion.Euler(0f, g, 0f) * dal * lontano);
                if (!NavMesh.SamplePosition(q, out var h, 2f, NavMesh.AllAreas) || !Libero(h.position, p)) continue;
                posto = h.position;
                break;
            }
            m_lancia.Aperta = false;
            m_lancia.Fuoco = m_fuoco;
            m_uno.Saldo = true;
            m_uno.Guarda = p;
            m_uno.Vai(posto);
            m_dalFuoco = Time.time;
            m_spentoDa = -1f;
            if (m_due == null) return;
            Vector3 verso = (p - posto).normalized;
            verso.y = 0f;
            m_due.Guarda = p;
            m_due.Vai(Rilievo.A(posto - verso * 1.3f + Vector3.Cross(Vector3.up, verso) * 1.7f));
        }

        /// <summary>Lì si sta in piedi, e fra la lancia e il fuoco non c'è un muro.</summary>
        bool Libero(Vector3 q, Vector3 fuoco)
        {
            if (Physics.CheckCapsule(q + Vector3.up * 0.5f, q + Vector3.up * 1.5f, 0.3f, ~0, QueryTriggerInteraction.Ignore)) return false;
            return !Physics.Linecast(q + Vector3.up * 1.2f, fuoco, out var h, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore)
                || (h.point - fuoco).sqrMagnitude < 9f || h.collider.GetComponentInParent<Ped>() != null;
        }

        void Spegne()
        {
            Attesi(true);
            if (Acceso)
            {
                m_spentoDa = -1f;
                if (m_uno.Arrivato && !m_lancia.Aperta) { m_lancia.Aperta = true; m_dalFuoco = Time.time; }
                if (Time.time - m_dalFuoco < 45f) return;       // non lo prende: è rotolato via, o c'è qualcosa in mezzo
            }
            else
            {
                if (m_spentoDa < 0f) m_spentoDa = Time.time;
                if (m_lancia.Aperta && Time.time - m_spentoDa < Raffredda) return;
            }
            if (Altro()) Posiziona();
            else VannoVia();
        }

        // ------------------------------------------------------------------ il ritorno

        void VannoVia()
        {
            Attesi(false);
            if (m_lancia != null) m_lancia.Aperta = false;
            m_uno.Saldo = false;
            m_uno.Guarda = m_mezzo.transform.TransformPoint(Naspo.Uscita);
            if (m_lancia != null) m_uno.Vai(PrendeLancia.Posto(m_mezzo.Car));
            else m_uno.Vai(SaleScende.Posto(m_mezzo.Car, true), 1.2f);
            if (m_due != null) m_due.Vai(SaleScende.Posto(m_mezzo.Car, false), 0.35f);
            Passa(Stato.Risale);
        }

        void Risale()
        {
            var car = m_mezzo.Car;
            // prima rimette a posto la lancia e chiude la serranda, poi va allo sportello
            if (m_presa != null && !m_presa.Attivo)
            {
                m_presa = null;
                if (m_lancia != null) Destroy(m_lancia);
                m_lancia = null;
                m_uno.Vai(SaleScende.Posto(car, true), 1.2f);
            }
            else if (m_presa == null && m_lancia != null && m_uno.Arrivato) m_presa = PrendeLancia.Ripone(m_primo, car, m_lancia);
            // ognuno dal suo sportello, con la mossa vera; si parte quando sono dentro tutti e due
            if (m_due != null && m_due.Arrivato)
            {
                if (!Vicina(m_secondo) && !Nascosti()) m_due.Vai(SaleScende.Posto(car, false), 0.35f);
                else
                {
                    Destroy(m_due);
                    m_due = null;
                    bool alPosto = SaleScende.Libero(car, false, m_secondo, out Vector3 posto) && (m_secondo.transform.position - posto).sqrMagnitude < 0.6f * 0.6f;
                    if (alPosto) m_secondo.transform.rotation = Quaternion.Euler(0f, car.transform.eulerAngles.y, 0f);
                    m_mossa = alPosto ? SaleScende.Sale(m_secondo, car, false, false) : null;
                    if (m_mossa == null) Passeggero.Sale(m_secondo, car);
                }
            }
            if (m_mossa != null && (m_mossa.Pronto || !m_mossa.Attivo)) { m_mossa = null; Passeggero.Sale(m_secondo, car); }
            if (m_uno != null)
            {
                if (!m_uno.Arrivato || m_lancia != null) return;
                bool vicino = Vicina(m_primo);
                if (!vicino && !Nascosti()) { m_uno.Vai(SaleScende.Posto(car, true), 1.2f); return; }
                Destroy(m_uno);
                m_uno = null;
                if (vicino) m_primo.EnterVehicleAnimated(car);
                else m_primo.EnterVehicle(car);
                return;
            }
            if (m_primo.StaSalendo || m_due != null || m_mossa != null) return;
            if (m_primo.CurrentVehicle != car) m_primo.EnterVehicle(car);
            Riparte();
        }

        bool Vicina(Ped p) => Vector3.Distance(p.transform.position, m_mezzo.transform.position) < m_mezzo.Car.BodySize.z * 0.5f + 2f;

        /// <summary>È passato troppo tempo e nessuno guarda: risalgono da dove sono.</summary>
        bool Nascosti() => Time.time - m_da > 25f && (Time.time - m_da > 60f || (!TrafficManager.InVista(m_primo.transform.position)
            && (m_secondo == null || !TrafficManager.InVista(m_secondo.transform.position))));

        /// <summary>Torna a girare come prima, coi lampeggianti accesi e senza sirena.</summary>
        void Riparte()
        {
            m_guida.ResumeTraffic();
            Lascia();
            m_prossimo = Time.time + 15f;
        }

        // ------------------------------------------------------------------ quando va storto

        float Vita() => (m_primo != null ? m_primo.Health : 0f) + (m_secondo != null ? m_secondo.Health : 0f);

        /// <summary>Mezzo e squadra ci sono ancora, nessuno li ha presi di mira e il mezzo è il loro.</summary>
        bool Regge() => m_mezzo != null && m_mezzo.Car != null && m_guida != null && !m_mezzo.Car.IsWrecked && !m_mezzo.Car.IsBurning && !m_mezzo.Rubato
            && m_primo != null && !m_primo.IsDead && Vita() > m_vita - 1f;

        /// <summary>Qualcuno li ha aggrediti, o si è preso l'autopompa: chi è a piedi scappa e per un po' non ne arrivano altri.</summary>
        void Interrotti()
        {
            Vector3 qui = m_mezzo != null ? m_mezzo.transform.position : transform.position;
            bool sparita = m_mezzo == null;     // il giocatore è andato lontano: via anche loro
            Ped uno = APiedi(m_primo), due = APiedi(m_secondo);
            if (m_mossa != null) m_mossa.enabled = false;
            Lascia();
            foreach (var p in new[] { uno, due })
            {
                if (p == null || p.IsDead || p.IsInCraft) continue;
                if (sparita) Destroy(p.gameObject);
                else SalentoWalker.Diventa(p).PanicFrom(qui, 14f);
            }
            m_prossimo = Time.time + (sparita ? 5f : 60f);
        }

        static Ped APiedi(Ped p) => p != null && p.transform.parent == null ? p : null;

        void Lascia()
        {
            Attesi(false);
            if (m_presa != null) m_presa.Annulla();
            if (m_lancia != null) Destroy(m_lancia);
            if (m_uno != null) Destroy(m_uno);
            if (m_due != null) Destroy(m_due);
            if (m_mezzo != null) { m_mezzo.Luci.Muta = true; m_mezzo.Luci.Sempre = false; }
            m_lancia = null; m_mossa = null; m_presa = null; m_uno = m_due = null; m_mezzo = null; m_guida = null; m_primo = m_secondo = null; m_fuoco = m_visto = null;
            Passa(Stato.Attesa);
        }
    }
}
