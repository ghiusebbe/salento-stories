using System;
using System.Collections;
using System.Collections.Generic;
using Salento.Missions;
using Salento.World;
using UnityEngine;

namespace Salento
{
    /// <summary>
    /// Schermata di caricamento, subito dopo "Made with Unity". Costruisce il mondo a passi su più fotogrammi
    /// (SalentoWorld.CostruisciPassi) mostrando sul dipinto a che punto è, la barra d'avanzamento, la percentuale
    /// e i secondi trascorsi; poi accende gli altri sistemi di gioco e lascia sfumare il logo sulla partita.
    /// Fuori dall'editor fa anche da spia: se qualcosa va storto scrive sullo schermo l'errore e il passo in cui è successo.
    /// </summary>
    public class Caricamento : MonoBehaviour
    {
        /// <summary>Il dipinto scelto a caso: la schermata d'apertura di MissionHUD tiene lo stesso, così non cambia sotto il logo.</summary>
        public static Texture2D DipintoScelto { get; private set; }
        /// <summary>Punto dell'animazione del logo già raggiunto durante il caricamento, così MissionHUD riparte senza lampeggiare.</summary>
        public static float TempoLogo { get; private set; }

        const int MaxErrori = 3;
        const float SecondiTempo = 10f;
        const float BudgetFotogrammaMs = 35f;
        const float LogoEntra = 0.8f, LogoResta = 3.2f, LogoEsce = 0.8f, FondoEsce = 1.0f;

        static string s_ultimoPasso = "Avvio";
        static readonly List<(string nome, double secondi)> s_tempi = new List<(string, double)>();

        /// <summary>Dove è andato il tempo dell'ultimo avvio, dal pezzo più lento ("avvio 41 s: paesi 14,2 · campagna 9,0 ...").
        /// Lo mostra il contatore di F3 per il primo minuto; vuoto finché l'avvio non è finito.</summary>
        public static string Riepilogo { get; private set; } = "";
        /// <summary>Quando è finito l'avvio (Time.realtimeSinceStartup), o -1.</summary>
        public static float FinitoA { get; private set; } = -1f;

        /// <summary>Quanto è durato un pezzo dell'avvio (una fase del mondo, un sistema acceso).</summary>
        public static void SegnaTempo(string nome, double secondi)
        {
            if (!string.IsNullOrEmpty(nome)) s_tempi.Add((nome, secondi));
        }

        static void ScriviRiepilogo(float totale)
        {
            var ordinati = new List<(string nome, double secondi)>(s_tempi);
            ordinati.Sort((a, b) => b.secondi.CompareTo(a.secondi));
            var corto = new System.Text.StringBuilder($"avvio {totale:0} s:");
            var lungo = new System.Text.StringBuilder();
            for (int i = 0; i < ordinati.Count; i++)
            {
                if (i < 6) corto.Append(i == 0 ? " " : " · ").Append($"{ordinati[i].nome} {ordinati[i].secondi:0.0}");
                if (ordinati[i].secondi >= 0.05) lungo.Append($" {ordinati[i].nome} {ordinati[i].secondi:0.00}s;");
            }
            Riepilogo = corto.ToString();
            FinitoA = Time.realtimeSinceStartup;
            Debug.Log($"[Salento] Tempi dell'avvio ({totale:0.0} s), dal più lento:{lungo}");
        }

        GameObject m_oggetto;
        Action<GameObject> m_avvia;
        Texture2D m_logo, m_fondo, m_px;
        Camera m_cam;
        bool m_avviato;
        string m_passo = "Preparazione...";
        float m_quota;
        float m_inizio, m_inizioUi, m_secondi = -1f, m_prontoDa = -1f;
        readonly List<string> m_errori = new List<string>();
        readonly HashSet<string> m_visti = new HashSet<string>();
        int m_altriErrori;
        bool m_nascondiErrori;
        GUIStyle m_testo;

        /// <summary>Uno a caso dei dipinti Hud/caricamento_1..9, caricando solo quello: prima si caricavano tutti per sceglierne
        /// uno, e gli altri restavano in memoria. Null se non ce n'è nessuno.</summary>
        public static Texture2D ScegliDipinto()
        {
            // numeri da 1 a 9 mescolati: il primo che esiste (di solito al primo o al secondo tentativo)
            var ordine = new int[9];
            for (int i = 0; i < 9; i++) ordine[i] = i + 1;
            for (int i = 8; i > 0; i--)
            {
                int j = UnityEngine.Random.Range(0, i + 1);
                (ordine[i], ordine[j]) = (ordine[j], ordine[i]);
            }
            foreach (int n in ordine)
            {
                var d = Resources.Load<Texture2D>("Salento/Hud/caricamento_" + n);
                if (d != null) return d;
            }
            return null;
        }

        /// <summary>Segna il passo in corso (usato anche da SalentoBootstrap mentre accende i sistemi uno per uno).</summary>
        public static void SegnaPasso(string passo)
        {
            if (!string.IsNullOrEmpty(passo)) s_ultimoPasso = passo;
        }

        /// <summary>Imposta l'oggetto dei sistemi e cosa chiamare una volta costruito il mondo.</summary>
        public void Avvia(GameObject oggetto, Action<GameObject> avvia)
        {
            m_oggetto = oggetto;
            m_avvia = avvia;
        }

        void Awake()
        {
            TempoLogo = 0f;
            s_ultimoPasso = "Avvio";
            s_tempi.Clear();
            Riepilogo = "";
            FinitoA = -1f;
            Application.logMessageReceived += SuLog;
            DipintoScelto = ScegliDipinto();
            m_logo = Resources.Load<Texture2D>("Salento/Hud/logo_salento_stories");
            m_fondo = DipintoScelto != null ? MissionHUD.Velatura() : MissionHUD.FondoScuro();
            m_px = new Texture2D(1, 1);
            m_px.SetPixel(0, 0, Color.white);
            m_px.Apply();

            CreaTelecameraNera();
        }

        void CreaTelecameraNera()
        {
            if (m_cam != null) return;
            // la scena è vuota: senza una telecamera lo schermo non viene pulito. Senza etichetta MainCamera:
            // quella vera la crea SalentoGame alla fine, e i sistemi del mondo restano fermi finché non c'è.
            m_cam = new GameObject("Telecamera del caricamento").AddComponent<Camera>();
            m_cam.clearFlags = CameraClearFlags.SolidColor;
            m_cam.backgroundColor = Color.black;
            m_cam.cullingMask = 0;
        }

        void Aggiorna(string passo, float quota)
        {
            if (!string.IsNullOrEmpty(passo))
            {
                m_passo = passo;
                s_ultimoPasso = passo;
            }
            if (quota > m_quota) m_quota = Mathf.Clamp01(quota);
        }

        IEnumerator Start()
        {
            m_inizio = Time.realtimeSinceStartup;
            m_inizioUi = Time.unscaledTime;
            int fpsPrima = Application.targetFrameRate;
            if (Application.isMobilePlatform && fpsPrima > 0 && fpsPrima < 60)
                Application.targetFrameRate = 60;   // durante il caricamento non si frena a 30 fotogrammi

            Aggiorna("Preparazione...", 0f);
            // primo fotogramma: mette subito sullo schermo il dipinto e la barra allo 0%
            // (non WaitForEndOfFrame: nelle prove in batch senza grafica non torna mai)
            yield return null;

            SalentoWorld mondo = null;
            if (m_oggetto != null)
            {
                SalentoWorld.CostruzioneAPassi = true;
                try { mondo = m_oggetto.AddComponent<SalentoWorld>(); }
                catch (Exception e) { Debug.LogException(e); }
                finally { SalentoWorld.CostruzioneAPassi = false; }
            }

            if (mondo != null)
            {
                var pila = new Stack<IEnumerator>();
                pila.Push(mondo.CostruisciPassi((passo, quota) => Aggiorna(passo, quota * 0.97f)));
                var sw = System.Diagnostics.Stopwatch.StartNew();
                while (pila.Count > 0)
                {
                    bool ridisegna = false;
                    sw.Restart();
                    try
                    {
                        while (pila.Count > 0)
                        {
                            var cima = pila.Peek();
                            if (!cima.MoveNext()) { pila.Pop(); continue; }
                            if (cima.Current is IEnumerator dentro) { pila.Push(dentro); continue; }
                            if (cima.Current == SalentoWorld.NextFrame || sw.ElapsedMilliseconds >= BudgetFotogrammaMs)
                            {
                                ridisegna = true;
                                break;
                            }
                        }
                    }
                    catch (Exception e)
                    {
                        Debug.LogException(e);
                        pila.Clear();
                    }
                    if (ridisegna && pila.Count > 0) yield return null;
                }
            }

            Aggiorna("Avvio dei sistemi di gioco...", 0.98f);
            yield return null;

            if (m_cam != null) { DestroyImmediate(m_cam.gameObject); m_cam = null; }
            if (Application.isMobilePlatform && fpsPrima > 0) Application.targetFrameRate = fpsPrima;
            TempoLogo = Mathf.Clamp(Time.unscaledTime - m_inizioUi, LogoEntra, LogoEntra + LogoResta);

            try { if (m_avvia != null && m_oggetto != null) m_avvia(m_oggetto); }
            catch (Exception e) { Debug.LogException(e); }

            Aggiorna("Pronto", 1f);
            m_secondi = Time.realtimeSinceStartup - m_inizio;
            m_prontoDa = Time.realtimeSinceStartup;
            m_avviato = true;

            if (mondo == null || !mondo.IsBuilt)
                Aggiungi("Il mondo non è stato completato (ultimo passo: " + s_ultimoPasso + ").");
            if (Camera.main == null)
                CreaTelecameraNera();   // se l'avvio è fallito prima della telecamera vera, lo schermo resta leggibile

            Debug.Log($"[Salento] Mondo e sistemi pronti in {m_secondi:0.0} s dalla fine del logo di Unity");

            // i sistemi finiscono di accendersi nei primi fotogrammi (i loro Start, la nascita del giocatore col suo paese):
            // si conta fino a quando Uccio è in strada, poi si scrive dove è andato il tempo
            float dopoISistemi = Time.realtimeSinceStartup;
            while (Salento.Core.Ped.Instance == null && Time.realtimeSinceStartup - dopoISistemi < 20f) yield return null;
            yield return null;
            SegnaTempo("primi fotogrammi", Time.realtimeSinceStartup - dopoISistemi);
            ScriviRiepilogo(Time.realtimeSinceStartup - m_inizio);
        }

        void OnDestroy()
        {
            Application.logMessageReceived -= SuLog;
            if (m_cam != null) Destroy(m_cam.gameObject);
            if (m_fondo != null) Destroy(m_fondo);
            if (m_px != null) Destroy(m_px);
        }

        void SuLog(string messaggio, string pila, LogType tipo)
        {
            if (tipo != LogType.Exception && tipo != LogType.Error && tipo != LogType.Assert) return;
            string riga = !m_avviato ? $"[durante: {s_ultimoPasso}] {messaggio}" : messaggio;
            if (tipo == LogType.Exception && !string.IsNullOrEmpty(pila))
            {
                // le prime righe della pila dicono dove: bastano quelle
                var righe = pila.Split('\n');
                for (int i = 0; i < righe.Length && i < 4; i++) if (righe[i].Trim().Length > 0) riga += "\n   " + righe[i].Trim();
            }
            Aggiungi(riga);
        }

        void Aggiungi(string riga)
        {
            if (!m_visti.Add(riga)) return;
            if (m_nascondiErrori)
            {
                m_errori.Clear();
                m_altriErrori = 0;
                m_nascondiErrori = false;
            }
            if (m_errori.Count < MaxErrori) m_errori.Add(riga);
            else m_altriErrori++;
        }

        void OnGUI()
        {
            float W = Screen.width, H = Screen.height;
            if (m_testo == null)
                m_testo = new GUIStyle(GUI.skin.label) { wordWrap = true, richText = false };
            GUI.depth = -100;

            if (!m_avviato)
            {
                Schermata(W, H);
                RiquadroErrori(W, H);
                return;
            }

            if (Application.isMobilePlatform && m_prontoDa > 0f && Time.realtimeSinceStartup - m_prontoDa < SecondiTempo)
            {
                float u = Hud.U;
                Hud.Riga($"Mondo pronto in {m_secondi:0} s", W - 20f * u, H - 16f * u, 22f * u, Hud.Panna, 1f);
            }

            RiquadroErrori(W, H);
        }

        void RiquadroErrori(float W, float H)
        {
            // gli errori si scrivono solo nel gioco costruito: nell'editor c'è la Console
            if (Application.isEditor || m_errori.Count == 0 || m_nascondiErrori) return;
            var testo = "Qualcosa è andato storto. Fai uno screenshot e mandalo (tocca qui per nascondere):\n\n" + string.Join("\n\n", m_errori);
            if (m_altriErrori > 0) testo += $"\n\n...e altri {m_altriErrori} errori";
            m_testo.fontSize = Mathf.RoundToInt(H * 0.024f);
            m_testo.alignment = TextAnchor.UpperLeft;
            m_testo.normal.textColor = Color.white;
            float margine = H * 0.03f, larga = W - margine * 2f;
            float alta = Mathf.Min(m_testo.CalcHeight(new GUIContent(testo), larga - margine) + margine, H - margine * 2f);
            var r = new Rect(margine, margine, larga, alta);
            for (int i = 0; i < Input.touchCount; i++)
            {
                var tocco = Input.GetTouch(i);
                if (tocco.phase == TouchPhase.Began && r.Contains(new Vector2(tocco.position.x, H - tocco.position.y)))
                    m_nascondiErrori = true;
            }
            GUI.color = new Color(0.45f, 0.05f, 0.05f, 0.92f);
            GUI.DrawTexture(r, m_px);
            GUI.color = Color.white;
            GUI.Label(new Rect(r.x + margine * 0.5f, r.y + margine * 0.5f, r.width - margine, r.height - margine), testo, m_testo);
            if (GUI.Button(r, GUIContent.none, GUIStyle.none)) m_nascondiErrori = true;
        }

        /// <summary>Dipinto a tutto schermo, velatura, logo al centro e barra col punto del caricamento in basso.</summary>
        void Schermata(float W, float H)
        {
            if (Event.current.type != EventType.Repaint) return;

            float fineLogo = LogoEntra + LogoResta + LogoEsce;
            float t = Mathf.Min(Mathf.Max(0f, Time.unscaledTime - m_inizioUi), LogoEntra + LogoResta);

            GUI.color = Color.black;
            GUI.DrawTexture(new Rect(0, 0, W, H), m_px);
            GUI.color = Color.white;
            if (DipintoScelto != null)
            {
                float zoom = 1.04f + 0.04f * Mathf.Clamp01(t / (fineLogo + FondoEsce));
                float k = Mathf.Max(W / DipintoScelto.width, H / DipintoScelto.height) * zoom;
                float dw = DipintoScelto.width * k, dh = DipintoScelto.height * k;
                GUI.DrawTexture(new Rect((W - dw) * 0.5f, (H - dh) * 0.5f, dw, dh), DipintoScelto);
            }
            if (m_fondo != null)
                GUI.DrawTexture(new Rect(0, 0, W, H), m_fondo);

            if (m_logo != null)
            {
                float al = t < LogoEntra ? t / LogoEntra : 1f;
                float sc = 0.96f + 0.04f * Mathf.Clamp01(t / fineLogo);
                float w = Mathf.Min(W * 0.5f, H * 0.95f, 900f) * sc, h = w * m_logo.height / m_logo.width;
                GUI.color = new Color(1f, 1f, 1f, Mathf.Clamp01(al));
                GUI.DrawTexture(new Rect((W - w) * 0.5f, (H - h) * 0.5f, w, h), m_logo);
                GUI.color = Color.white;
            }

            // barra d'avanzamento, fase corrente, percentuale e secondi trascorsi
            float u = Hud.U;
            Rect sicura = Screen.safeArea;
            float fondoSicuro = sicura.height > 0f ? Mathf.Max(0f, H - sicura.yMax) : 0f;
            float larga = Mathf.Min(W * 0.6f, 760f * u);
            float alta = Mathf.Max(8f, Mathf.Round(12f * u));
            float x = Mathf.Round((W - larga) * 0.5f);
            float y = Mathf.Round(H - Mathf.Max(42f * u, fondoSicuro + 26f * u) - alta);

            float quota = Mathf.Clamp01(m_quota);
            int perc = Mathf.RoundToInt(quota * 100f);
            int sec = Mathf.Max(0, Mathf.FloorToInt(Time.realtimeSinceStartup - m_inizio));
            string destra = $"{perc}% · {sec} s";
            float corpo = 24f * u;
            float wDestra = Hud.Riga(destra, x + larga, y - 9f * u, corpo, Hud.Tufo, 1f);

            float maxPasso = Mathf.Max(120f, larga - wDestra - 18f * u);
            float wPasso = Hud.LargaRiga(m_passo, corpo);
            float corpoPasso = wPasso > maxPasso ? corpo * (maxPasso / wPasso) : corpo;
            Hud.Riga(m_passo, x, y - 9f * u, corpoPasso, Hud.Panna);

            GUI.color = new Color(0.05f, 0.03f, 0.02f, 0.85f);
            GUI.DrawTexture(new Rect(x - 2f, y - 2f, larga + 4f, alta + 4f), m_px);
            GUI.color = new Color(Hud.Tufo.r, Hud.Tufo.g, Hud.Tufo.b, 0.22f);
            GUI.DrawTexture(new Rect(x, y, larga, alta), m_px);
            float pieno = Mathf.Round(larga * quota);
            if (pieno > 0f)
            {
                GUI.color = Hud.Tufo;
                GUI.DrawTexture(new Rect(x, y, pieno, alta), m_px);
            }
            GUI.color = Color.white;
        }
    }
}
