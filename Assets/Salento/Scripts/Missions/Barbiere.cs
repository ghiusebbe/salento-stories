using System;
using System.Collections;
using System.Collections.Generic;
using Salento.Core;
using Salento.Geo;
using Salento.World;
using UnityEngine;

namespace Salento.Missions
{
    /// <summary>
    /// Il salone di Mesciu Rafeli a Galatina: ci si siede in poltrona, si provano tagli e barbe girando attorno alla testa, si paga e lui li fa.
    /// Tagli, prezzi e battute sono in barbiere.json; i capelli veri e propri in Core/Taglio.cs; il barbiere al lavoro in Barbiere.Scena.cs.
    /// </summary>
    [DefaultExecutionOrder(80)]
    public partial class Barbiere : GiocoSeduto
    {
        [Serializable]
        public class Voce
        {
            public string id, nome, nota, con;
            public int prezzo;
        }

        [Serializable] class Battuta { public string quando; public List<DialogueLine> righe = new List<DialogueLine>(); }

        [Serializable]
        class Dati
        {
            public string luogo, nome;
            public int modello;
            public List<Voce> capelli = new List<Voce>(), barbe = new List<Voce>();
            public List<Battuta> battute = new List<Battuta>();
        }

        static Barbiere s_io;
        static Dati s_dati;
        static Dati D
        {
            get
            {
                if (s_dati != null) return s_dati;
                var ta = Resources.Load<TextAsset>("Salento/barbiere");
                return s_dati = ta != null ? JsonUtility.FromJson<Dati>(ta.text) : new Dati();
            }
        }

        static readonly string[] s_schede = { "Capelli", "Barba" };

        int m_scheda, m_voce, m_prima;           // capelli o barba; la voce scelta; la prima che si vede nell'elenco
        bool m_menu, m_compra, m_esce, m_speso;  // l'elenco è aperto; ha confermato; vuole alzarsi; ha comprato qualcosa
        float m_menuDa, m_giro;                  // da quando è aperto; i gradi attorno alla testa (0 = di faccia)
        string m_detto;                          // una riga al posto della spiegazione
        float m_dettoFino;
        Rect m_fuori;                            // accanto al pannello: lì un dito trascinato gira la visuale

        static SalentoSave Save => MissionManager.Instance.Save;
        List<Voce> Voci => m_scheda == 0 ? D.capelli : D.barbe;
        string Addosso => m_scheda == 0 ? Save.taglio : Save.barba;

        void Awake() { s_io = this; useGUILayout = false; }
        void OnDestroy() { if (s_io == this) { if (m_seduto) PlayerController.Seduto = false; s_io = null; } }

        static PoiData Luogo => SalentoWorld.Instance != null ? SalentoWorld.Instance.Data.pois.Find(p => p.id == D.luogo) : null;

        /// <summary>Il barbiere è al suo posto e ha voglia di lavorare: se no al banco non c'è niente da fare.</summary>
        public static bool Aperto => s_io != null && !s_io.m_seduto && !Ricercato && Interno.Persona(Luogo, D.modello) != null && StanzaFerma.Stanza("barbiere") != null;

        /// <summary>Il tasto al banco.</summary>
        public static void Usa(Ped ped)
        {
            if (!Aperto || ped == null) return;
            s_io.m_lui = Interno.Persona(Luogo, D.modello);
            if (Looks.PlayerModel != 0) { s_io.Dice("gino"); return; }
            if (Passamontagna.Addosso) { s_io.Dice("lana"); return; }
            s_io.Comincia(ped, s_io.Seduta(ped));
        }

        // ------------------------------------------------------------------ dall'inizio alla fine

        IEnumerator Seduta(Ped ped)
        {
            m_stanza = StanzaFerma.Stanza("barbiere");
            m_menu = m_compra = m_esce = m_speso = false;
            m_neroMeta = 1f;
            while (m_nero < 1f) yield return null;
            if (!AlPosto(ped, m_stanza.TransformPoint(s_sedile), m_stanza.rotation * s_verso)) { InPiedi(ped); yield break; }
            Prepara();
            Scheda(0);
            m_giro = 25f;
            yield return null;                              // il primo fotogramma in posa resta al buio
            m_neroMeta = 0f;
            yield return Aspetta(0.35f);
            Dice(Save.barbiereVolte == 0 ? "prima" : "saluta");
            Apri();

            while (true)
            {
                yield return null;
                if (m_esce)
                {
                    m_menu = false;
                    if (!m_speso) Dice("guarda");
                    m_neroMeta = 1f;
                    while (m_nero < 1f) yield return null;
                    InPiedi(ped);
                    m_nero = 0.999f;                        // si riapre da in piedi, vedi OnGUI
                    yield break;
                }
                if (!m_compra) continue;
                m_compra = false;
                yield return Lavora(Voci[m_voce]);
                Scheda(m_scheda);
                Apri();
            }
        }

        void Apri() { m_menu = true; m_menuDa = Time.unscaledTime; }

        void InPiedi(Ped ped)
        {
            m_menu = false;
            Sgombera();
            TornaInPiedi(ped);
            if (MissionManager.Instance != null) Taglio.Scegli(Save.taglio, Save.barba);      // quello che ha pagato, non quello che stava provando
            Resources.UnloadUnusedAssets();                 // le trame dei tagli provati
        }

        // ------------------------------------------------------------------ scegliere

        void Scheda(int quale)
        {
            m_scheda = quale;
            m_prima = 0;
            m_voce = Mathf.Max(0, Voci.FindIndex(v => v.id == Addosso));
            Prova();
        }

        void Scorri(int voce)
        {
            m_voce = voce;
            m_dettoFino = 0f;
            SalentoAudio.PlayUi("sfiora");
            Prova();
        }

        /// <summary>Glielo fa vedere addosso, senza che sia ancora suo.</summary>
        void Prova()
        {
            string id = Voci[m_voce].id;
            Taglio.Scegli(m_scheda == 0 ? id : Save.taglio, m_scheda == 1 ? id : Save.barba, true);
        }

        void Avvisa(string testo) { m_detto = testo; m_dettoFino = Time.unscaledTime + 2.5f; }

        void Paga()
        {
            var v = Voci[m_voce];
            if (v.id == Addosso) { Avvisa("Ce l'hai già: scegline un altro."); return; }
            if (!Save.TrySpend(v.prezzo)) { Avvisa($"Costa {Hud.Euro(v.prezzo)}, in tasca hai {Hud.Euro(Save.money)}."); Dice("nosordi"); return; }
            // è suo da adesso: se lo disturbano a metà lavoro, i capelli sono fatti
            m_eranoCapelli = Save.taglio;
            m_eraBarba = Save.barba;
            if (m_scheda == 0) Save.taglio = v.id; else Save.barba = v.id;
            Save.barbiereVolte++;
            Save.Store();
            if (v.prezzo > 0) SalentoAudio.PlayUi("monete");
            m_speso = m_compra = true;
            m_menu = false;
        }

        void Update()
        {
            if (!m_seduto) return;
            var ped = Ped.Instance;
            if (Disturbato(ped) || (m_cam != null && (m_lui == null || m_lui.IsDead))) { InPiedi(ped); return; }
            Sfuma();
            if (!m_menu) return;

            int n = Voci.Count, voce = m_voce;
            if (Comandi.Giu(KeyCode.UpArrow) || Comandi.Giu(KeyCode.W)) voce = (voce + n - 1) % n;
            if (Comandi.Giu(KeyCode.DownArrow) || Comandi.Giu(KeyCode.S)) voce = (voce + 1) % n;
            int rotella = Rotella();
            if (rotella != 0) voce = Mathf.Clamp(voce - rotella, 0, n - 1);
            if (voce != m_voce) Scorri(voce);

            // il tasto che l'ha fatto sedere non deve anche cambiare scheda. Sul pad E è la croce in su: lì le schede sono destra e sinistra
            if (Time.unscaledTime > m_menuDa + 0.25f)
            {
                if (Comandi.Giu(KeyCode.Q) || Comandi.Giu(KeyCode.LeftArrow) || Input.GetKeyDown(KeyCode.E) || Comandi.Giu(KeyCode.RightArrow)) { Scheda(1 - m_scheda); SalentoAudio.PlayUi("hit"); }
                else if (Comandi.Giu(KeyCode.Return) || Comandi.Giu(KeyCode.KeypadEnter) || Comandi.Giu(KeyCode.Space)) Paga();
                else if (Comandi.Giu(KeyCode.Escape) || Comandi.Giu(KeyCode.Backspace)) m_esce = true;
            }

            // attorno alla testa: A e D, la levetta destra, il mouse col tasto destro, un dito accanto al pannello
            float gira = (Comandi.Tasto(KeyCode.D) ? 1f : 0f) - (Comandi.Tasto(KeyCode.A) ? 1f : 0f) + Comandi.Visuale.x;
            m_giro += Mathf.Clamp(gira, -1f, 1f) * 130f * Time.deltaTime;
            if (!Application.isMobilePlatform && Input.GetMouseButton(1)) m_giro += Input.GetAxis("Mouse X") * 4f;
            m_giro += Tocco.Trascinato(m_fuori).x * 360f / Mathf.Max(1, Screen.width);
        }

        // ------------------------------------------------------------------ quello che si vede

        void OnGUI()
        {
            if (m_seduto && m_menu) Pannello();
            if (!Hud.Adesso) return;
            if (!m_seduto && m_nero > 0f && Event.current.type == EventType.Repaint) m_nero = Mathf.Max(0f, m_nero - Time.deltaTime * 4f);
            if (m_nero > 0f) Buio();
        }

        void Pannello()
        {
            const float Sotto = 124f;            // la spiegazione, e quanto ha in tasca
            float u = Hud.U;
            int n = Voci.Count, sel = m_voce;
            bool tocco = Tocco.Attivo, disegna = Event.current.type == EventType.Repaint;
            var r = Menu.ApriFianco(D.nome, "Barba e capelli", 540f, 370f + n * 50f + Sotto);
            int scheda = Menu.Schede(ref r, s_schede, m_scheda);

            // l'elenco scorre tenendo in vista la voce scelta e la sua vicina, come in officina
            int stanno = Mathf.Clamp(Mathf.FloorToInt((r.height - Sotto * u) / (40f * u)), 1, n), vicina = stanno > 2 ? 1 : 0;
            m_prima = Mathf.Clamp(Mathf.Clamp(m_prima, sel + vicina - stanno + 1, sel - vicina), 0, n - stanno);
            float riga = Mathf.Min(54f * u, (r.height - Sotto * u) / stanno);
            m_fuori = Rect.MinMaxRect(r.xMax + 88f * u, 0f, Screen.width, Screen.height);
            int cliccata = -1;
            for (int i = m_prima; i < m_prima + stanno; i++)
            {
                var v = Voci[i];
                var q = new Rect(r.x, r.y + (i - m_prima) * riga, r.width, riga - 5f * u);
                bool suo = v.id == Addosso;
                Menu.DisegnaVoce(q, i == sel, v.nome, null, suo ? "Ce l'hai" : v.prezzo == 0 ? "Offre lui" : Hud.Euro(v.prezzo), Hud.Tufo, suo || v.prezzo <= Save.money);
                if (tocco) { if (disegna && Time.unscaledTime > m_menuDa + 0.1f && Tocco.Toccato(new Rect(q.x, q.y - 2.5f * u, q.width, riga))) cliccata = i; }
                else if (Event.current.type == EventType.MouseDown && Event.current.button == 0 && q.Contains(Event.current.mousePosition)) cliccata = i;
            }
            bool detto = Time.unscaledTime < m_dettoFino;
            Hud.Testo(detto ? m_detto : Voci[sel].nota, new Rect(r.x + 4f * u, r.yMax - (Sotto - 12f) * u, r.width - 8f * u, 66f * u), 25f * u, detto ? Hud.Tufo : Menu.Tenue, TextAnchor.UpperLeft, Hud.Mano.Corsivo, true);
            string gira = tocco ? "col dito giri la visuale" : Comandi.UsaPad ? "levetta destra: giri la visuale" : "A e D: giri la visuale";
            Hud.Testo($"In tasca {Hud.Euro(Save.money)} — {gira}", new Rect(r.x + 4f * u, r.yMax - 38f * u, r.width - 8f * u, 32f * u), 22f * u, Menu.Ferma);

            bool conferma = Menu.Comando(KeyCode.Return, "Taglia"), via = Menu.Comando(KeyCode.Escape, "Ti alzi");
            Menu.ComandoScegli();
            // in fondo, perché l'elenco può cambiare: un clic sceglie, il secondo conferma
            if (scheda != m_scheda) Scheda(scheda);
            else if (cliccata >= 0)
            {
                if (Event.current.type == EventType.MouseDown) Event.current.Use();
                if (cliccata != sel) Scorri(cliccata); else Paga();
            }
            else if (via) m_esce = true;
            else if (conferma) Paga();
        }
    }
}
