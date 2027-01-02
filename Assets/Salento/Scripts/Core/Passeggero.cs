using Salento.World;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>Chi viaggia accanto a chi guida. Nelle auto coi vetri trasparenti si vede, seduto (InViaggio); nelle altre, e dietro, resta nascosto.</summary>
    public static class Passeggero
    {
        /// <summary>A bordo. fila: 0 davanti, 1 dietro.</summary>
        public static void Sale(Ped p, Car car, int fila = 0)
        {
            var ai = p.GetComponent<PedAI>(); if (ai != null) ai.enabled = false;
            var cc = p.GetComponent<CharacterController>(); if (cc != null) cc.enabled = false;
            p.Movement = Vector3.zero;
            p.enabled = false;
            p.transform.SetParent(car.transform, false);
            p.transform.localPosition = new Vector3(-car.Seat.x, car.Seat.y, car.Seat.z - (fila > 0 ? 0.9f : 0f));
            p.transform.localRotation = Quaternion.identity;
            bool siVede = fila == 0 && car.VedeAccanto;
            p.ComePasseggero(car, siVede);
            foreach (var r in p.GetComponentsInChildren<Renderer>()) r.enabled = siVede;
            if (siVede) InViaggio.Accanto(p, car);
            SaleScende.RestaVisibile(p);   // se ci è salito dallo sportello, finché non si chiude
        }

        /// <summary>Giù dal suo sportello, se c'è posto; chi scende per secondo (posto 1, 2...) si mette dietro al primo.</summary>
        public static void Scende(Ped p, int posto = 0)
        {
            var car = p.transform.parent;
            p.transform.SetParent(null, true);
            p.ComePasseggero(null, false);
            var auto = car != null ? car.GetComponent<Car>() : null;
            bool sinistra = auto != null && !SaleScende.GuidaASinistra(auto);
            Vector3 accanto = Vector3.zero;
            bool sportello = auto != null && posto == 0 && SaleScende.Tranquilla(auto) && SaleScende.Libero(auto, sinistra, p, out accanto);
            if (sportello) p.transform.position = accanto;
            else if (car != null) p.transform.position = SalentoWorld.Instance.FindFreeSpot(car.position + car.right * 1.8f - car.forward * (0.9f * posto), 1f);
            p.transform.rotation = Quaternion.Euler(0, (car != null ? car : p.transform).eulerAngles.y, 0);
            foreach (var r in p.GetComponentsInChildren<Renderer>()) r.enabled = true;
            var cc = p.GetComponent<CharacterController>(); if (cc != null) cc.enabled = true;
            p.enabled = true;
            var ai = p.GetComponent<PedAI>(); if (ai != null) ai.enabled = true;
            if (sportello) SaleScende.Scende(p, auto, sinistra, false);
        }
    }
}
