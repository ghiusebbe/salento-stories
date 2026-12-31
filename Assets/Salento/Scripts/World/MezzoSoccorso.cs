using System.Collections.Generic;
using Salento.Core;
using Salento.Missions;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Ambulanza, autopompa o auto dei Vigili del Fuoco in servizio: i lampeggianti accesi (muti finché non corre a un intervento) e
    /// l'equipaggio a bordo, da "soccorso" ed "equipaggio" di veicoli.json. La mette TrafficManager ai mezzi che crea; dove deve
    /// andare l'autopompa lo decide Pompieri.
    /// </summary>
    public class MezzoSoccorso : MonoBehaviour
    {
        public static readonly List<MezzoSoccorso> Tutti = new List<MezzoSoccorso>();

        public Car Car { get; private set; }
        public Ped Autista { get; private set; }
        public Ped Compagno { get; private set; }      // sta dentro, nascosto, finché non scende
        public CarabinieriLightbar Luci { get; private set; }

        public void Prepara(VehicleEntry voce, Ped autista)
        {
            Car = GetComponent<Car>();
            Autista = autista;
            Luci = gameObject.AddComponent<CarabinieriLightbar>();
            Luci.Muta = true;
            Luci.Attach("sirena_soccorso");
            if (voce.equipaggio == null || voce.equipaggio.Length < 2) return;
            Compagno = Ped.Spawn(voce.equipaggio[1], transform.position + transform.right * 3f, transform.rotation);
            Passeggero.Sale(Compagno, Car);
        }

        /// <summary>Tutti a bordo, intero e guidato dal suo autista: può rispondere a una chiamata.</summary>
        public bool Pronto => Car != null && !Car.IsWrecked && !Car.IsBurning && Autista != null && !Autista.IsDead && Car.Driver == Autista
            && (Compagno == null || Compagno.transform.parent == transform);

        /// <summary>Alla guida c'è qualcun altro: il giocatore l'ha rubato.</summary>
        public bool Rubato => Car != null && Car.Driver != null && Car.Driver != Autista;

        void OnEnable() => Tutti.Add(this);
        void OnDisable() => Tutti.Remove(this);

        void Update()
        {
            if (Compagno == null || Compagno.transform.parent != transform) return;
            if (Car.IsWrecked) Destroy(Compagno.gameObject);
            else if (Rubato && Mathf.Abs(Car.Speed) < 3f)      // il compagno non resta chiuso dentro col ladro: salta giù appena può
            {
                Car.SwingDoor(false, 0.75f);
                Passeggero.Scende(Compagno);
                SalentoWalker.Diventa(Compagno).PanicFrom(transform.position, 14f);
            }
        }
    }
}
