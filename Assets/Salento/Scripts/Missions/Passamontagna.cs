using Salento.Core;
using Salento.World;
using UnityEngine;

namespace Salento.Missions
{
    /// <summary>
    /// Il passamontagna: si compra in ferramenta, si mette e si toglie con H (croce giù sul pad). Con quello in faccia in negozio nessuno
    /// riconosce chi gioca; in mezzo alla gente chi lo vede scappa, e dopo un po' qualcuno chiama i carabinieri.
    /// In missione, da morti e in arresto se lo toglie da solo. Il modello: Tools/modelli/passamontagna.py, uno per Uccio e uno per Gino.
    /// </summary>
    public class Passamontagna : MonoBehaviour
    {
        static Passamontagna s_io;
        public const KeyCode Tasto = KeyCode.H;

        bool m_su;
        GameObject m_lana;
        int m_spaventati;
        float m_prossimo;

        public static bool Addosso => s_io != null && s_io.m_su;
        /// <summary>Ce l'ha, e qui se lo può mettere o togliere.</summary>
        public static bool SiPuo => s_io != null && s_io.Pronto(Ped.Instance, MissionManager.Instance);
        public static string Azione => Addosso ? "Togliti il passamontagna" : "Mettiti il passamontagna";

        void Awake() { s_io = this; useGUILayout = false; }
        void OnDestroy() { if (s_io == this) s_io = null; }

        bool Pronto(Ped me, MissionManager mm) => me != null && mm != null && mm.Save.passamontagna && mm.ActiveMission == null && !me.IsDead && !me.IsInCraft && !me.IsSwimming && !me.ATerra
            && !SalentoGame.InArresto && !PlayerController.CutsceneActive && !PlayerController.Seduto;

        void Update()
        {
            var me = Ped.Instance;
            var mm = MissionManager.Instance;
            if (me == null || mm == null) return;
            if (m_su && (mm.ActiveMission != null || me.IsDead || SalentoGame.InArresto)) Togli();
            // cambiando vestito, o personaggio, la testa è un'altra
            if (m_su && m_lana == null) Infila(me);
            if (Comandi.Giu(Tasto) && Pronto(me, mm) && !PlayerController.UiOpen && !PlayerController.TelefonoAperto && !PlayerController.RuotaAperta && !GuerraParcheggi.Vicino)
            {
                if (m_su) Togli();
                else
                {
                    m_su = true;
                    Infila(me);
                }
                SalentoAudio.PlayUi("hit");
            }
            if (m_su && !me.IsInCraft && Time.time >= m_prossimo) Spaventa(me);
        }

        void Togli()
        {
            m_su = false;
            m_spaventati = 0;
            if (m_lana != null) Destroy(m_lana);
            m_lana = null;
            if (Ped.Instance != null) Taglio.Copri(Ped.Instance.transform.Find("Aspetto"), false);
        }

        void Infila(Ped me)
        {
            var world = SalentoWorld.Instance;
            var aspetto = me.transform.Find("Aspetto");
            if (world == null || aspetto == null) return;
            Transform testa = null;
            foreach (var t in aspetto.GetComponentsInChildren<Transform>()) if (t.name == "DEF-head") { testa = t; break; }
            var ogg = testa != null ? OsmTownBuilder.Lib(world.Materials)?.CreaOggetto(Telefono.SonoGino ? "passamontagna_gino" : "passamontagna_uccio", testa) : null;
            if (ogg == null) { m_su = false; return; }          // senza modello niente passamontagna invisibile
            m_lana = ogg.Value.oggetto.gameObject;
            Taglio.Copri(aspetto, true);
            if (me.IsInVehicle && !me.CurrentVehicle.GuidaInVista) foreach (var r in m_lana.GetComponentsInChildren<Renderer>()) r.enabled = false;
        }

        /// <summary>Chi lo vede da vicino scappa, uno per volta; dopo qualcuno, parte la telefonata.</summary>
        void Spaventa(Ped me)
        {
            var r = Rapine.R.maschera;
            m_prossimo = Time.time + 0.4f;
            Vector3 io = me.transform.position;
            foreach (var w in PedestrianManager.Passanti)
            {
                if (w == null || !w.enabled || w.InFuga || w.Ped == null || w.Ped.IsDead || w.Ped.IsInCraft) continue;
                Vector3 d = w.transform.position - io;
                if (d.sqrMagnitude > r.spaventa * r.spaventa) continue;
                // di spalle non lo vede, a meno di averlo addosso
                if (d.sqrMagnitude > 9f && Vector3.Dot(w.transform.forward, -d.normalized) < 0.1f) continue;
                SalentoChatter.DiceMascherato(w.Ped);
                w.PanicFrom(io, 9f);
                m_prossimo = Time.time + r.dopo;
                if (++m_spaventati < r.passanti) return;
                m_spaventati = 0;
                WantedSystem.ReportCrime(1);
                AutoSuCommissione.Instance?.Avvisa("In giro col passamontagna: qualcuno ha chiamato i carabinieri", 6f);
                return;
            }
        }

        // col tocco non c'è un pulsante suo: quando ce l'ha in faccia, toglierselo è un invito da toccare
        void OnGUI()
        {
            if (!Hud.Adesso) return;
            if (!m_su || !Tocco.Mostra || PlayerController.UiOpen || Tabacchi.Invita || Casa.Invita || !SiPuo || GuerraParcheggi.Vicino) return;
            if (SalentoActivities.Instance != null && SalentoActivities.Instance.NearbySpot != null) return;
            Hud.Invito(Tasto, Azione);
        }
    }
}
