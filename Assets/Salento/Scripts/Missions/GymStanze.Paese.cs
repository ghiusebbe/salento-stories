using Salento.Core;
using Salento.World;
using UnityEngine;

namespace Salento.Missions
{
    /// <summary>La Gym: i bottoni del paesino e dell'autorimessa, il traffico che si accende solo lì, e quanto ci si mette a seminare i Carabinieri.</summary>
    public partial class GymStanze
    {
        const int AutoInGiro = 7, Passanti = 16, AutoDaBruciare = 540;

        Gym.Stanza m_paesino;
        TrafficManager m_traffico;
        PedestrianManager m_passanti;
        bool m_paeseAcceso, m_sportelli;
        float m_ricercatoDa = -1f;      // da quando si hanno stelle; -1 = nessuna, o tolte da un bottone e non seminando
        int m_stelleMax;
        Car m_incendiata;

        void BottonePaese(string quale, Vector3 p)
        {
            switch (quale)
            {
                case "sportelli":
                    Metti(p, 1.6f, "Apri o chiudi tutti gli sportelli", () =>
                    {
                        m_sportelli = !m_sportelli;
                        foreach (var m in m_mezzi) if (m.dati.s == "autorimessa" && m.car != null) m.car.SetDoorsOpen(m_sportelli);
                    });
                    break;
                case "stella_1": Metti(p, 1.4f, "Una stella", () => WantedSystem.ReportCrime(1)); break;
                case "stella_3": Metti(p, 1.4f, "Tre stelle", () => WantedSystem.ReportCrime(3)); break;
                case "blocco":
                    var blocco = Gym.Leggi().prove.Find(x => x.id == "blocco");
                    Metti(p, 1.4f, "Tre stelle e un posto di blocco sul corso", () =>
                        Di(WantedSystem.Blocco(Gym.V(blocco.a), (Gym.V(blocco.a) - Gym.V(blocco.da)).normalized)
                            ? "Il posto di blocco è sul corso, dopo il semaforo: prendi un'auto" : "Il posto di blocco c'è già, o lì c'è un'auto in mezzo", Hud.Tufo, 5f));
                    break;
                case "incendio":
                    var incendio = Gym.Leggi().prove.Find(x => x.id == "incendio");
                    Metti(p, 1.4f, "Un'auto in fiamme: arrivano i pompieri", () => Incendia(Gym.V(incendio.a)));
                    break;
            }
        }

        /// <summary>Un'auto in mezzo alla via che prende fuoco e scoppia: dopo pochi secondi la sirena (World/Pompieri.cs).</summary>
        void Incendia(Vector3 dove)
        {
            if (m_incendiata != null)
            {
                if (m_incendiata.IsBurning || Fuochi.Accesi.Contains(m_incendiata)) { Di("Sta già bruciando: aspetta i pompieri", Hud.Tufo, 4f); return; }
                Destroy(m_incendiata.gameObject);
            }
            m_incendiata = Car.Create(AutoDaBruciare, Rilievo.A(dove), Quaternion.identity);
            m_incendiata.Damage(m_incendiata.Health + 1f);
            Di("L'auto in fondo alla via scoppia fra poco: stai lontano e aspetta la sirena", Hud.Tufo, 6f);
        }

        void GuardaPaesino(Ped ped)
        {
            if (m_paesino == null)
            {
                m_paesino = Gym.Trova("paesino");
                m_traffico = GetComponent<TrafficManager>();
                m_passanti = GetComponent<PedestrianManager>();
            }
            bool vicino = m_paesino.Dentro(ped.transform.position, m_paeseAcceso ? 40f : 9f);      // si accende sulla porta, si spegne quando non si vede più
            if (vicino != m_paeseAcceso)
            {
                m_paeseAcceso = vicino;
                m_traffico.maxCars = vicino ? AutoInGiro : 0;
                m_passanti.maxPeds = vicino ? Passanti : 0;
                if (!vicino) { m_traffico.Svuota(); m_passanti.Svuota(); }
            }

            // quanto ci si mette a seminarli: dal primo reato all'ultima stella che si spegne da sola
            var legge = WantedSystem.Instance;
            if (legge == null) return;
            if (ped.IsDead || SalentoGame.InArresto) { m_ricercatoDa = -1f; return; }
            if (legge.Stars > 0)
            {
                if (m_ricercatoDa < 0f) { m_ricercatoDa = Time.time; m_stelleMax = 0; }
                m_stelleMax = Mathf.Max(m_stelleMax, legge.Stars);
            }
            else if (m_ricercatoDa >= 0f)
            {
                float t = Time.time - m_ricercatoDa;
                m_ricercatoDa = -1f;
                Di($"Seminati in {t:0} secondi (erano {(m_stelleMax == 1 ? "una stella" : m_stelleMax + " stelle")})", Hud.Verde, 7f);
            }
        }
    }
}
