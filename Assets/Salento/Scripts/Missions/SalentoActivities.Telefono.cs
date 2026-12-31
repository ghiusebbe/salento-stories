using System.Collections;
using Salento.Core;
using Salento.Geo;
using Salento.World;
using UnityEngine;

namespace Salento.Missions
{
    /// <summary>Che cosa succede dopo una chiamata: la Pandora di Gino, il taxi, don Mimmo che ripara. Le chiamate sono in MissionHUD.Telefono.cs.</summary>
    public partial class SalentoActivities
    {
        static readonly Color s_rossoPandora = new Color(0.55f, 0.07f, 0.06f);
        const int ModelloPandora = 410;
        Car m_pandora;          // Gino ne ha una sola: la prossima volta viene a prendersi quella lasciata in giro

        /// <summary>Gino lascia la Pandora sulla via più vicina, dove il giocatore non sta guardando, e la segna sulla mappa.</summary>
        public void PortaLaPandora() => StartCoroutine(Porta());

        IEnumerator Porta()
        {
            yield return new WaitForSeconds(2.5f);
            Vector3 p = Vector3.zero;
            Quaternion r = Quaternion.identity;
            // finché ogni posto è sotto gli occhi aspetta che si giri; dopo un po' va bene anche uno lontano
            for (float fino = Time.time + 12f; !Posteggio(ModelloPandora, Time.time > fino, ref p, ref r);)
            {
                if (Ped.Instance == null) yield break;
                if (Time.time > fino)
                {
                    p = SalentoWorld.Instance.FindFreeSpot(Ped.Instance.transform.position - Ped.Instance.transform.forward * 25f, 2.5f);
                    r = TrafficManager.LungoLaVia(p, Quaternion.identity);
                    break;
                }
                yield return new WaitForSeconds(0.5f);
            }
            if (m_pandora != null && m_pandora.Driver == null && !TrafficManager.InVista(m_pandora.transform.position)) Destroy(m_pandora.gameObject);
            m_pandora = Car.Create(ModelloPandora, p, r);
            m_pandora.Paint(s_rossoPandora);
            m_pandora.nonRubata = true;
            if (SalentoMinimap.Instance != null) SalentoMinimap.Instance.Segna(p);
            SalentoAudio.PlayUi("horn");        // un colpo di clacson: è arrivata
        }

        // ------------------------------------------------------------------ l'auto del garage, con Gino alla guida

        const int ModelloGino = 7;
        /// <summary>Sta già portando un'auto: una per volta.</summary>
        public bool GinoArriva { get; private set; }

        /// <summary>L'auto di quel posto è già qui: non serve chiamare nessuno.</summary>
        public static bool EQui(int posto)
        {
            var car = GarageMemoria.DelPosto(posto);
            if (car == null || car.IsWrecked || Ped.Instance == null) return false;
            return (car.transform.position - Ped.Instance.transform.position).sqrMagnitude < 40f * 40f || TrafficManager.InVista(car.transform.position);
        }

        /// <summary>Gino va a prendere l'auto (in garage o dov'è rimasta), arriva guidando, scende e se ne va a piedi.
        /// Se da lì non si passa la lascia sul bordo della via più vicina, segnata sulla mappa.</summary>
        public void PortaLaMia(int posto, Telefono.Contatto gino)
        {
            if (!GinoArriva) StartCoroutine(PortaMia(posto, gino));
        }

        /// <summary>L'auto di quel posto rifatta in un altro punto; quella di prima, dovunque fosse, non c'è più. Null se intanto è qui davanti.</summary>
        static Car Sposta(int posto, Vector3 p, Quaternion r)
        {
            var prima = GarageMemoria.DelPosto(posto);
            if (prima != null)
            {
                if (EQui(posto) || (Ped.Instance != null && prima.Driver == Ped.Instance)) return null;
                prima.postoGarage = -1;
                prima.gameObject.SetActive(false);
                Destroy(prima.gameObject);          // con dentro Gino, se la stava guidando lui
            }
            return GarageMemoria.Crea(MissionManager.Instance.Save, posto, p, r);
        }

        IEnumerator PortaMia(int posto, Telefono.Contatto contatto)
        {
            GinoArriva = true;
            try
            {
                var strada = PortaGuidando(posto, contatto);
                while (strada.MoveNext()) yield return strada.Current;
            }
            finally { GinoArriva = false; }
        }

        IEnumerator PortaGuidando(int posto, Telefono.Contatto contatto)
        {
            yield return new WaitForSeconds(4f);
            var caso = new System.Random();
            var save = MissionManager.Instance.Save;
            Car auto = null;
            Ped gino = null;
            VehicleAI guida = null;
            for (float fino = Time.time + 8f; auto == null && Time.time < fino;)
            {
                var me = Ped.Instance;
                if (me == null) yield break;
                if (TrafficManager.ArrivaDa(me.transform.position, 70f, 160f, save.garage[posto].modello, caso, out int da, out int a, out var pos, out var giro))
                {
                    auto = Sposta(posto, pos, giro);
                    if (auto == null) yield break;          // c'è arrivato da solo
                    gino = Ped.Spawn(ModelloGino, pos + giro * Vector3.right * 3f, giro);
                    gino.EnterVehicle(auto);
                    guida = auto.gameObject.AddComponent<VehicleAI>();
                    guida.InitTraffic(TrafficManager.Network, da, a, gino, VehicleAI.DriverProfile.Default, caso.Next(1, 99999));
                    guida.SetPursuit(me.transform, 0f);
                    guida.alMassimo = 13f;                  // meno di 50 all'ora: è la macchina di un altro
                }
                else yield return new WaitForSeconds(0.5f);
            }

            if (auto != null)
            {
                var freccia = MissionMarker.Follow(auto.transform, MissionMarker.Kind.Vehicle);
                bool arrivato = false;
                float ferma = -1f;
                for (float fino = Time.time + 60f; Time.time < fino;)
                {
                    var me = Ped.Instance;
                    // per strada può succedere di tutto: l'auto distrutta, Gino a terra, chi gioca che lo tira giù
                    if (me == null || auto == null || auto.IsWrecked || gino == null || gino.IsDead || auto.Driver != gino) { Leva(freccia); yield break; }
                    if (MissionManager.Instance.ActiveMission != null) break;
                    Vector3 v = auto.transform.position - me.transform.position;
                    v.y = 0f;
                    float piano = Mathf.Abs(auto.Speed);
                    if (piano > 1f) ferma = -1f;
                    else if (ferma < 0f) ferma = Time.time;
                    bool bloccato = ferma > 0f && Time.time - ferma > 3f;
                    if (piano < 3f && (v.sqrMagnitude < 18f * 18f || (bloccato && v.sqrMagnitude < 40f * 40f))) { arrivato = true; break; }
                    if (bloccato && Time.time - ferma > 12f) break;
                    yield return null;
                }
                Leva(freccia);
                // non ci arriva: se lo si vede scende lì dov'è, se no la si ritrova sul bordo della via
                if (arrivato || EQui(posto))
                {
                    guida.enabled = false;
                    Destroy(guida);
                    auto.accelerator = auto.steering = 0f;
                    auto.handBrake = true;
                    auto.calma = false;
                    while (auto != null && gino != null && auto.Driver == gino && Mathf.Abs(auto.Speed) > 1f) yield return null;
                    if (auto == null || gino == null || gino.IsDead || auto.Driver != gino) yield break;
                    gino.ExitVehicle();
                    if (!auto.IsWrecked) auto.Repair();     // i graffi di Gino non sono di chi gioca
                    if (!arrivato && SalentoMinimap.Instance != null) SalentoMinimap.Instance.Segna(auto.transform.position);
                    var saluto = Saluta(gino, contatto, arrivato);
                    while (saluto.MoveNext()) yield return saluto.Current;
                    yield break;
                }
            }

            Vector3 p = Vector3.zero;
            Quaternion r = Quaternion.identity;
            // con Gino incastrato da qualche parte si sceglie subito: aspettando potrebbe arrivare sotto gli occhi
            for (float fino = Time.time + (auto != null ? -1f : 12f); !Posteggio(save.garage[posto].modello, Time.time > fino, ref p, ref r);)
            {
                if (Ped.Instance == null) yield break;
                if (Time.time > fino)
                {
                    p = SalentoWorld.Instance.FindFreeSpot(Ped.Instance.transform.position - Ped.Instance.transform.forward * 25f, 2.5f);
                    r = TrafficManager.LungoLaVia(p, Quaternion.identity);
                    break;
                }
                yield return new WaitForSeconds(0.5f);
            }
            auto = Sposta(posto, p, r);
            if (auto == null) yield break;
            auto.handBrake = true;
            if (SalentoMinimap.Instance != null) SalentoMinimap.Instance.Segna(p);
            SalentoAudio.PlayUi("horn");
        }

        static void Leva(MissionMarker freccia) { if (freccia != null) Destroy(freccia.gameObject); }

        /// <summary>Sceso dall'auto dice la sua, guardando chi l'ha chiamato, e poi è uno che se ne va a piedi.</summary>
        static IEnumerator Saluta(Ped gino, Telefono.Contatto contatto, bool parla)
        {
            yield return new WaitForSeconds(0.8f);
            if (parla)
                foreach (var l in Telefono.Risponde(contatto, "mia_ecco", null, null))
                {
                    var me = Ped.Instance;
                    if (me == null || gino == null || gino.IsDead || gino.Health < gino.MaxHealth || MissionManager.Instance.ActiveMission != null
                        || (gino.transform.position - me.transform.position).sqrMagnitude > 30f * 30f) break;
                    Vector3 v = me.transform.position - gino.transform.position;
                    v.y = 0f;
                    if (v.sqrMagnitude > 0.05f) gino.Heading = v.normalized;
                    MissionManager.Instance.ShowSubtitle(l);
                    gino.IsTalking = true;
                    var faccia = Faccia.Of(gino);
                    if (faccia != null) faccia.Parla(l.text, l.Durata);
                    for (float fino = Time.time + l.Durata; Time.time < fino && gino != null && !gino.IsDead && gino.Health >= gino.MaxHealth;) yield return null;
                }
            if (gino != null && !gino.IsDead) CavalloDiRitorno.Libera(gino, false);
        }

        /// <summary>Un posto accostato lungo la via, o sul ciglio di una strada di campagna, fra 15 e 130 metri.</summary>
        static bool Posteggio(int modello, bool ancheInVista, ref Vector3 p, ref Quaternion r)
        {
            var net = TrafficManager.Network;
            var world = SalentoWorld.Instance;
            if (net == null || Ped.Instance == null) return false;
            Vector3 io = Ped.Instance.transform.position;
            float meglio = 130f * 130f, minimo = ancheInVista ? 40f * 40f : 15f * 15f;
            int strato = Rilievo.Strato(io.x, io.z);
            bool trovato = false;
            bool Prova(Vector3 q, Vector3 verso, ref Vector3 pp, ref Quaternion rr)
            {
                float d = new Vector2(q.x - io.x, q.z - io.z).sqrMagnitude;
                if (d < minimo || d >= meglio || !world.IsOnLand(q)) return false;
                q = Rilievo.A(q);
                var giro = Quaternion.LookRotation(verso);
                // dalla parte giusta delle mura, e non sul filo
                if (Rilievo.Strato(q.x, q.z) != strato || !Rilievo.StessoPiano(q.x, q.z, strato, 3f)) return false;
                if ((!ancheInVista && TrafficManager.InVista(q)) || !TrafficManager.FitsAt(modello, q, giro)) return false;
                meglio = d; pp = q; rr = giro;
                return true;
            }
            foreach (var sw in net.sidewalks)
            {
                if (sw.halfWidth < 2.8f || (sw.pos - io).sqrMagnitude > 150f * 150f) continue;
                for (int lato = -1; lato <= 1; lato += 2)
                {
                    Vector3 fianco = Vector3.Cross(Vector3.up, sw.dir) * lato;
                    trovato |= Prova(sw.pos + sw.dir * 6f + fianco * (sw.halfWidth - 0.55f), (sw.via.senso != 0 ? sw.via.senso > 0 : lato > 0) ? sw.dir : -sw.dir, ref p, ref r);
                }
            }
            if (trovato) return true;
            foreach (int id in net.Near(io, 130f))
            {
                var n = net.nodes[id];
                if (n.ponte || n.IsIntersection) continue;
                foreach (var e in n.edges)
                {
                    if (e.contromano) continue;
                    Vector3 verso = net.nodes[e.to].pos - n.pos;
                    verso.y = 0f;
                    if (verso.sqrMagnitude < 100f) continue;
                    verso.Normalize();
                    trovato |= Prova(n.pos + verso * 5f + Vector3.Cross(Vector3.up, verso) * Mathf.Max(1.6f, e.width * 0.5f - 0.6f), verso, ref p, ref r);
                }
            }
            return trovato;
        }

        /// <summary>L'auto che don Mimmo riparerebbe: quella che si guida o la più vicina. Null se non ce n'è.</summary>
        public static Car DaRiparare()
        {
            var ped = Ped.Instance;
            if (ped == null) return null;
            if (ped.CurrentVehicle != null) return ped.CurrentVehicle.IsWrecked ? null : ped.CurrentVehicle;
            return FindNearestCar(ped.transform.position, 25f);
        }

        public static bool Rotta(Car c) => c.Health < c.MaxHealth - 5f;

        public void RiparaQui(Car auto) => StartCoroutine(Nero("Mezz'ora dopo", "Come nuova", 30, () => { if (auto != null) auto.Repair(); }));

        /// <summary>Chilometri veri dal paese più vicino a quello scelto.</summary>
        public static float KmPerAndare(TownData a)
        {
            var w = SalentoWorld.Instance;
            var da = w.GetNearestTown(Ped.Instance.transform.position, out _);
            return da == null ? 0f : w.Projection.RealMetersBetween(da.lat, da.lon, a.lat, a.lon).magnitude / 1000f;
        }

        /// <summary>Il paese più vicino a un punto qualsiasi della mappa.</summary>
        public static TownData PaeseVicino(Vector3 p) => SalentoWorld.Instance.GetNearestTown(p, out _);

        /// <summary>Chilometri per il taxi fino a un punto: quelli veri fra i due paesi; dentro lo stesso paese quelli della mappa (è 1:1).</summary>
        public static float KmFinoA(Vector3 punto)
        {
            Vector3 d = punto - Ped.Instance.transform.position;
            d.y = 0f;
            return Mathf.Max(KmPerAndare(PaeseVicino(punto)), d.magnitude / 1000f);
        }

        /// <summary>Dove il taxi può lasciare chi vuole andare in un punto: sul ciglio della via più vicina, dalla parte del punto.
        /// Così non si finisce in mare, in un cortile chiuso, dietro la rete della base o oltre il confine.</summary>
        static Vector3 Fermata(Vector3 punto)
        {
            var net = TrafficManager.Network;
            var p = new Vector2(punto.x, punto.z);
            float meglio = float.MaxValue, mezza = 0f;
            Vector2 su = p;
            if (net != null)
                foreach (var n in net.nodes)
                {
                    if (n.ponte) continue;
                    var a = new Vector2(n.pos.x, n.pos.z);
                    foreach (var e in n.edges)
                    {
                        if (net.nodes[e.to].ponte) continue;
                        var ab = new Vector2(net.nodes[e.to].pos.x, net.nodes[e.to].pos.z) - a;
                        if (ab.sqrMagnitude < 1f) continue;
                        var q = a + ab * Mathf.Clamp01(Vector2.Dot(p - a, ab) / ab.sqrMagnitude);
                        float d = (q - p).sqrMagnitude;
                        if (d >= meglio) continue;
                        var qui = new Vector3(q.x, 0f, q.y);
                        if (Confine.Oltre(q) > 0f || Aeroporto.Dentro(qui)) continue;
                        meglio = d; su = q; mezza = e.width * 0.5f;
                    }
                }
            su += Vector2.ClampMagnitude(p - su, Mathf.Max(0f, mezza - 0.6f));
            return new Vector3(su.x, 0f, su.y);
        }

        public void PrendiIlTaxiFino(Vector3 punto)
        {
            var a = PaeseVicino(punto);
            int minuti = 8 + Mathf.RoundToInt(KmFinoA(punto) * 1.2f);
            Vector3 fermata = Rilievo.A(Fermata(punto));
            StartCoroutine(Nero("Taxi di Lecce per", "il punto segnato", minuti, () =>
            {
                Vector3 p = SalentoWorld.Instance.FindFreeSpot(fermata, 0.8f);
                Sposta(p, TrafficManager.LungoLaVia(p, Quaternion.identity));
            }, fermata));
        }

        public void PrendiIlTaxi(TownData a)
        {
            int minuti = 8 + Mathf.RoundToInt(KmPerAndare(a) * 1.2f);
            Vector3 centro = SalentoWorld.Instance.GetTownArrival(a.id);
            StartCoroutine(Nero("Taxi di Lecce per", a.name, minuti, () =>
            {
                Vector3 p = SalentoWorld.Instance.FindFreeSpot(centro, 0.8f);
                Sposta(p, TrafficManager.LungoLaVia(p, Quaternion.identity));
            }, centro));
        }
    }
}
