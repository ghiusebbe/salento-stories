using System;
using System.Collections.Generic;
using Salento.Core;
using UnityEngine;

namespace Salento.Missions
{
    /// <summary>Un posto del garage: l'auto che ci sta di casa, con i suoi colori e i suoi pezzi.</summary>
    [Serializable]
    public class AutoInGarage
    {
        public bool piena;
        public int modello;
        public Color tinta, cerchi;
        public string disegno = "";                        // Verniciatura: vuoto = tinta unita
        public Color secondo;
        public List<string> moduli = new List<string>();   // "Mod_Opt_Spoiler:1"
    }

    /// <summary>
    /// La memoria del garage. L'auto che si lascia dentro (e da cui si scende) diventa di quel posto: colori e pezzi si
    /// salvano con lei, anche se poi cambiano altrove, e si ritrova al posto suo quando non è più in giro.
    /// Sta sullo stesso oggetto delle serrande (GarageSerrande), nelle coordinate del garage.
    /// </summary>
    public class GarageMemoria : MonoBehaviour
    {
        const float Entro = 60f;          // da quanto vicino si fanno ricomparire le auto
        const float Dietro = 3.3f;        // il centro del posto, dalla serranda verso dentro

        static GarageMemoria s_garage;
        Vector3[] m_posti;
        Car m_ultima;
        float m_prossimo;
        readonly Collider[] m_dentro = new Collider[16];

        public void Posti(Vector3[] serrande)
        {
            s_garage = this;
            m_posti = new Vector3[serrande.Length];
            for (int i = 0; i < serrande.Length; i++) m_posti[i] = serrande[i] + new Vector3(0f, 0f, Dietro);
        }

        public static List<string> LeggiModuli(Car car)
        {
            var lista = new List<string>();
            foreach (var id in OfficinaModShop.ModuleIds)
                if (car.HasVisualModule(id)) lista.Add(id + (car.IsVisualModuleActive(id) ? ":1" : ":0"));
            return lista;
        }

        public static void MontaModuli(Car car, List<string> moduli)
        {
            if (car == null || moduli == null) return;
            foreach (var voce in moduli)
                if (voce != null && voce.StartsWith(VehicleCustomizer.OptPrefix) && voce.EndsWith(":1")) { car.PreparaPezzi(); break; }
            foreach (var voce in moduli)
                if (voce != null && voce.Length > 2) car.SetVisualModule(voce.Substring(0, voce.Length - 2), voce.EndsWith("1"));
        }

        static bool DaGarage(Car car)
        {
            var voce = VehicleCatalog.GetEntry(car.Model);
            return voce != null && voce.classe is "utilitaria" or "berlina" or "sportiva" or "supercar";
        }

        void Update()
        {
            var ped = Ped.Instance;
            var mm = MissionManager.Instance;
            if (ped == null || mm == null || mm.Save == null || m_posti == null) return;

            var auto = ped.CurrentVehicle;
            if (auto != null) m_ultima = auto;

            if (Time.time < m_prossimo) return;
            m_prossimo = Time.time + 0.5f;
            // in missione non si tocca niente; in officina i colori provati non sono ancora comprati
            if (mm.ActiveMission != null || (SalentoActivities.Instance != null && SalentoActivities.Instance.OfficinaAperta)) return;

            var save = mm.Save;
            while (save.garage.Count < m_posti.Length) save.garage.Add(new AutoInGarage());

            if (auto == null && m_ultima != null && m_ultima.postoGarage < 0 && !m_ultima.IsWrecked && Dentro(m_ultima.transform.position))
                Accogli(save, m_ultima);

            bool vicino = (ped.transform.position - transform.position).sqrMagnitude < Entro * Entro;
            for (int i = 0; i < m_posti.Length; i++)
            {
                var posto = save.garage[i];
                if (!posto.piena) continue;
                Car car = DelPosto(i);
                if (car == null)
                {
                    if (vicino) Rimetti(save, i);
                }
                else if (car.IsWrecked)
                {
                    // il relitto sparisce quando non si guarda, e l'auto torna al posto suo com'era
                    if (car != auto && (ped.transform.position - car.transform.position).sqrMagnitude > 100f * 100f) Destroy(car.gameObject);
                }
                else Segna(save, posto, car);
            }
        }

        /// <summary>L'auto di quel posto, se in questo momento esiste da qualche parte; null se non c'è (o è lontana, in garage).</summary>
        public static Car DelPosto(int i) => Car.All.Find(c => c != null && c.postoGarage == i);

        /// <summary>È stata lasciata in giro e non al posto suo.</summary>
        public static bool InGiro(int i)
        {
            var car = DelPosto(i);
            return car != null && !car.IsWrecked && !(s_garage != null && s_garage.Dentro(car.transform.position));
        }

        bool Dentro(Vector3 p)
        {
            Vector3 q = transform.InverseTransformPoint(p);
            return Mathf.Abs(q.x) < 5.2f && q.z > 0.3f && q.z < 6.8f && Mathf.Abs(q.y) < 3f;
        }

        void Accogli(SalentoSave save, Car car)
        {
            if (!DaGarage(car)) return;
            Vector3 q = transform.InverseTransformPoint(car.transform.position);
            int scelto = -1;
            for (int i = 0; i < m_posti.Length; i++)
                if (!save.garage[i].piena && (scelto < 0 || Mathf.Abs(m_posti[i].x - q.x) < Mathf.Abs(m_posti[scelto].x - q.x))) scelto = i;
            m_ultima = null;        // il messaggio una volta sola
            if (scelto < 0)
            {
                MissionManager.Instance.ShowBigMessage("Garage pieno", "Ci stanno tre auto: questa non resta");
                return;
            }
            car.postoGarage = scelto;
            car.nonRubata = true;
            save.garage[scelto].piena = true;
            Segna(save, save.garage[scelto], car);
            MissionManager.Instance.ShowBigMessage("Auto in garage", VehicleCatalog.GetName(car.Model) + ": da adesso è tua");
        }

        static void Segna(SalentoSave save, AutoInGarage posto, Car car)
        {
            string prima = JsonUtility.ToJson(posto);
            posto.modello = car.Model;
            posto.tinta = car.CurrentPaint;
            posto.cerchi = car.CurrentWheelPaint;
            posto.moduli = LeggiModuli(car);
            posto.disegno = car.Disegno;
            posto.secondo = car.SecondoColore;
            if (JsonUtility.ToJson(posto) != prima) save.Store();
        }

        void Rimetti(SalentoSave save, int i)
        {
            Vector3 dove = transform.TransformPoint(m_posti[i] + Vector3.up * 0.5f);
            int n = Physics.OverlapBoxNonAlloc(dove + Vector3.up * 0.3f, new Vector3(1.1f, 0.5f, 2.2f), m_dentro, transform.rotation, ~0, QueryTriggerInteraction.Ignore);
            for (int k = 0; k < n; k++)
                if (m_dentro[k].GetComponentInParent<Car>() != null) return;   // il posto è occupato: più tardi

            Crea(save, i, dove, transform.rotation * Quaternion.Euler(0f, 180f, 0f));
        }

        /// <summary>L'auto di quel posto, com'era: colori, disegno e pezzi. In garage, o dove la porta Gino.</summary>
        public static Car Crea(SalentoSave save, int i, Vector3 dove, Quaternion giro)
        {
            var posto = save.garage[i];
            var car = Car.Create(posto.modello, dove, giro);
            car.postoGarage = i;
            car.nonRubata = true;
            car.handBrake = true;
            if (save.carTurboLevel > 0 || save.carArmorLevel > 0 || save.carHandlingLevel > 0)
                car.ApplyTuning(save.carTurboLevel, save.carArmorLevel, save.carHandlingLevel);
            car.Paint(posto.tinta);
            car.PaintWheels(posto.cerchi);
            MontaModuli(car, posto.moduli);
            car.Decora(posto.disegno, posto.secondo);
            return car;
        }
    }
}
