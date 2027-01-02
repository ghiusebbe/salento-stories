using System;
using System.Collections.Generic;
using Salento.Core;
using UnityEngine;

namespace Salento.Missions
{
    /// <summary>Salvataggio della partita (missioni, soldi, attività, armi, moduli carrozzeria) in PlayerPrefs.</summary>
    [Serializable]
    public class SalentoSave
    {
        /// <summary>La Gym ha un salvataggio suo: quello che si fa lì non tocca la partita vera.</summary>
        static string Key => Salento.World.Gym.Attiva ? "salento_gym_v1" : "salento_save_v1";

        public const int SoldiProva = 500000;   // per provare tutto senza badare alle spese (era 50)
        const string ChiaveSoldiProva = "salento_soldi_prova_v1", ChiaveArmiProva = "salento_armi_prova_v2";

        public List<string> completed = new List<string>();
        public int money = SoldiProva;

        // attività, negozi e collezionabili
        public int betsPlaced;
        public int betsWon;
        public int totalBetProfit;
        public int totalBriscolaProfit;
        public int pasticciottiEaten;
        public int maxHealthBonus;
        public int briscolaPlayed;
        public int briscolaWon;
        // patrunu: serate, soldi, bicchieri di mieru e volte che si è finiti a dormire sul tavolo
        public int patrunuPlayed, patrunuWon, totalPatrunuProfit, bicchieriMieru, sbornie;
        public int carTurboLevel;
        public int carArmorLevel;
        public int carHandlingLevel;
        public int bountiesCompleted;
        public int jobBestGara;          // corse a tempo tra paesi: tappe di fila
        public int jobBestApe;           // lavori ripetibili (SalentoJobs): livello massimo raggiunto
        // auto su commissione: la lista di Don Mimmo che si sta facendo, quante ne sono finite, auto portate e soldi presi
        public List<AutoCercata> listaAuto = new List<AutoCercata>();
        public int listeAuto, autoPortate, autoGuadagno;
        // cavallo di ritorno: auto ridate ai padroni, l'ultimo padrone capitato, l'auto nascosta in campagna
        public int autoRese;
        public string ultimoPadrone;
        public AutoNascosta nascosta = new AutoNascosta();
        // tassista abusivo: clienti portati nel turno migliore, clienti e soldi in tutto, litigi con quello vero (che al telefono se lo ricorda)
        public int jobBestTaxi, taxiClienti, taxiGuadagno, taxiLiti;
        public bool tassistaOffeso;
        // la guerra dei parcheggi: di chi sono e che cosa c'è nel marsupio, soldi ritirati in tutto, e il premio di quando sono tutti propri
        public List<Parcheggi.Stato> parcheggi = new List<Parcheggi.Stato>();
        public int parcheggiIncasso;
        public bool parcheggiTutti;
        // rapine ai negozi: il passamontagna, com'è messo ogni negozio, quante e per quanti soldi, quante a viso scoperto;
        // nonnaSa: i soldi dell'ultima, finché la nonna non ha telefonato (0 = non ha niente da dire), e in quale negozio
        public bool passamontagna;
        public List<Rapine.Stato> negoziRapinati = new List<Rapine.Stato>();
        public int rapine, rapineSoldi, rapineRiconosciute, nonnaSa;
        public string nonnaNegozio = "";
        // case comprate (case.json), e quella dove si è dormito l'ultima volta: da lì si riparte, all'ora di savedHour
        public List<string> caseMie = new List<string>();
        public string dormeA = "";
        public string uccioOutfit = "uccio";
        // dal barbiere: il taglio e la barba che porta Uccio (barbiere.json), vuoto = come sempre
        public string taglio = "", barba = "";
        public int barbiereVolte;
        /// <summary>Con chi si gioca fuori dalle missioni: 0 = Uccio, 7 = Gino (dopo il finale).</summary>
        public int playerModel;
        public int equippedWeapon;
        public float savedHour = -1f;
        public List<int> ownedWeapons = new List<int>();
        public List<string> collectibles = new List<string>();
        // paesi e luoghi già visitati (per il logo che compare solo la prima volta)
        public List<string> visitedPlaces = new List<string>();

        // telefono: 0 suona, 1 vibra, 2 silenzioso; lo sfondo di Uccio e quello di Gino; le ultime chiamate, "chi|f o r|ora"
        public int suoneria, sfondo, sfondoGino = 1;
        public List<string> chiamate = new List<string>();

        // le auto di casa, una per posto: 0-2 il garage della stazione, poi quelli delle case comprate (vedi GarageMemoria)
        public List<AutoInGarage> garage = new List<AutoInGarage>();

        public bool IsCompleted(string id) => completed.Contains(id);
        public bool HasWeapon(int weaponId) => weaponId == 0 || (ownedWeapons != null && ownedWeapons.Contains(weaponId));
        public bool IsCollected(string id) => collectibles != null && collectibles.Contains(id);

        public void Complete(string id, int reward)
        {
            if (!completed.Contains(id)) completed.Add(id);
            money += reward;
            Store();
        }

        public bool TrySpend(int amount)
        {
            if (amount < 0 || money < amount) return false;
            money -= amount;
            Store();
            return true;
        }

        public void AddMoney(int amount)
        {
            money = Mathf.Max(0, money + amount);
            Store();
        }

        public void RecordBet(int stake, int payout)
        {
            betsPlaced++;
            if (payout > 0) betsWon++;
            totalBetProfit += payout - stake;
            if (payout > 0) money += payout;
            Store();
        }

        public void RecordBriscola(int stake, int payout, bool won)
        {
            briscolaPlayed++;
            if (won) briscolaWon++;
            totalBriscolaProfit += payout - stake;
            if (payout > 0) money += payout;
            Store();
        }

        public void RecordPatrunu(int stake, int payout, bool won, int bicchieri, bool crollato)
        {
            patrunuPlayed++;
            if (won) patrunuWon++;
            if (crollato) sbornie++;
            bicchieriMieru += bicchieri;
            totalPatrunuProfit += payout - stake;
            if (payout > 0) money += payout;
            Store();
        }

        public void OwnWeapon(int weaponId)
        {
            if (ownedWeapons == null) ownedWeapons = new List<int>();
            if (weaponId > 0 && !ownedWeapons.Contains(weaponId))
                ownedWeapons.Add(weaponId);
            Store();
        }

        public void SetEquippedWeapon(int weaponId)
        {
            if (equippedWeapon == weaponId) return;
            equippedWeapon = weaponId;
            Store();
        }

        /// <summary>Segna un paese o luogo come visitato; true solo la prima volta.</summary>
        public bool MarkVisited(string id)
        {
            if (string.IsNullOrEmpty(id)) return false;
            if (visitedPlaces == null) visitedPlaces = new List<string>();
            if (visitedPlaces.Contains(id)) return false;
            visitedPlaces.Add(id);
            Store();
            return true;
        }

        public bool Collect(string id, int reward)
        {
            if (collectibles == null) collectibles = new List<string>();
            if (collectibles.Contains(id)) return false;
            collectibles.Add(id);
            money += reward;
            Store();
            return true;
        }

        public void Store()
        {
            PlayerPrefs.SetString(Key, JsonUtility.ToJson(this));
            PlayerPrefs.Save();
        }

        public static SalentoSave Load()
        {
            var s = Leggi();
            if (!Salento.World.Gym.Attiva)
            {
                bool salva = false;
                if (PlayerPrefs.GetInt(ChiaveSoldiProva, 0) == 0)
                {
                    s.money = Mathf.Max(s.money, SoldiProva);
                    PlayerPrefs.SetInt(ChiaveSoldiProva, 1);
                    salva = true;
                }
                // in partita dà tutte le armi per le prove, una volta; con un'arma nuova si cambia il numero della chiave, e la riceve anche chi ha già una partita (fuori dal Play no, così TempFirstMissionTest prova il salvataggio pulito)
                if (Application.isPlaying && PlayerPrefs.GetInt(ChiaveArmiProva, 0) == 0)
                {
                    foreach (int arma in Weapons.Order)
                        if (arma != 0 && !s.ownedWeapons.Contains(arma)) s.ownedWeapons.Add(arma);
                    PlayerPrefs.SetInt(ChiaveArmiProva, 1);
                    salva = true;
                }
                if (salva) s.Store();
                return s;
            }
            // nella Gym le missioni finte si rifanno da capo a ogni avvio, e ci sono sempre soldi e tutte le armi
            s.completed.Clear();
            s.money = Mathf.Max(s.money, SoldiProva);
            foreach (int arma in Salento.Core.Weapons.Order) if (arma != 0 && !s.ownedWeapons.Contains(arma)) s.ownedWeapons.Add(arma);
            return s;
        }

        static SalentoSave Leggi()
        {
            var json = PlayerPrefs.GetString(Key, "");
            if (string.IsNullOrEmpty(json)) return new SalentoSave();
            try
            {
                var s = JsonUtility.FromJson<SalentoSave>(json) ?? new SalentoSave();
                if (s.completed == null) s.completed = new List<string>();
                if (s.ownedWeapons == null) s.ownedWeapons = new List<int>();
                if (s.collectibles == null) s.collectibles = new List<string>();
                if (s.garage == null) s.garage = new List<AutoInGarage>();
                if (s.caseMie == null) s.caseMie = new List<string>();
                if (s.visitedPlaces == null) s.visitedPlaces = new List<string>();
                if (s.listaAuto == null) s.listaAuto = new List<AutoCercata>();
                if (s.negoziRapinati == null) s.negoziRapinati = new List<Rapine.Stato>();
                if (s.parcheggi == null) s.parcheggi = new List<Parcheggi.Stato>();
                return s;
            }
            catch { return new SalentoSave(); }
        }

        public static void Reset()
        {
            PlayerPrefs.DeleteKey(Key);
            PlayerPrefs.DeleteKey(ChiaveSoldiProva);
            PlayerPrefs.DeleteKey(ChiaveArmiProva);
            PlayerPrefs.Save();
            if (MissionManager.Instance != null)
                MissionManager.Instance.ReloadSave();
        }
    }
}
