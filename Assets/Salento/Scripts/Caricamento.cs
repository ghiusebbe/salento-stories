using System;
using System.Collections;
using System.Collections.Generic;
using UnityEngine;

namespace Salento
{
    /// <summary>
    /// Schermata di caricamento, subito dopo "Made with Unity". Il mondo si costruisce tutto in un colpo (SalentoWorld.Build) e finché
    /// non ha finito lo schermo non si aggiorna: senza questa, sul telefono restava nero. Qui prima si disegna il dipinto col logo,
    /// e solo dopo un paio di fotogrammi si accendono i sistemi (SalentoBootstrap), con lo schermo fermo sul dipinto.
    /// Fuori dall'editor fa anche da spia: se qualcosa va storto (un errore nel codice, il mondo che non nasce) lo scrive sullo
    /// schermo, perché dal telefono il log non si legge. Sul telefono dice anche in quanti secondi è nato il mondo.
    /// </summary>
    public class Caricamento : MonoBehaviour
    {
        /// <summary>Il dipinto scelto a caso: la schermata d'apertura di MissionHUD tiene lo stesso, così non cambia sotto il logo.</summary>
        public static Texture2D DipintoScelto { get; private set; }

        const int MaxErrori = 3;
        const float SecondiTempo = 10f;

        Action m_avvia;
        Texture2D m_logo, m_velo;
        Camera m_cam;
        bool m_avviato;
        float m_secondi = -1f, m_prontoDa = -1f;
        readonly List<string> m_errori = new List<string>();
        int m_altriErrori;
        bool m_nascondiErrori;
        GUIStyle m_testo;

        /// <summary>Cosa fare quando la schermata è sullo schermo: accendere i sistemi (e con loro costruire il mondo).</summary>
        public void Avvia(Action avvia) => m_avvia = avvia;

        void Awake()
        {
            Application.logMessageReceived += SuLog;
            var dipinti = new List<Texture2D>();
            for (int i = 1; i <= 9; i++)
            {
                var d = Resources.Load<Texture2D>("Salento/Hud/caricamento_" + i);
                if (d != null) dipinti.Add(d);
            }
            DipintoScelto = dipinti.Count > 0 ? dipinti[UnityEngine.Random.Range(0, dipinti.Count)] : null;
            m_logo = Resources.Load<Texture2D>("Salento/Hud/logo_salento_stories");
            m_velo = new Texture2D(1, 1);
            m_velo.SetPixel(0, 0, Color.white);
            m_velo.Apply();

            // la scena è vuota: senza una telecamera lo schermo non verrebbe pulito e il dipinto non si vedrebbe bene.
            // Senza etichetta MainCamera: quella vera la crea SalentoGame, e non deve trovare questa.
            m_cam = new GameObject("Telecamera del caricamento").AddComponent<Camera>();
            m_cam.clearFlags = CameraClearFlags.SolidColor;
            m_cam.backgroundColor = Color.black;
            m_cam.cullingMask = 0;
        }

        IEnumerator Start()
        {
            // qualche fotogramma col dipinto, così è davvero sullo schermo prima che la costruzione lo fermi lì
            // (non WaitForEndOfFrame: nelle prove in batch senza grafica non torna mai)
            for (int i = 0; i < 3; i++) yield return null;
            if (m_cam != null) DestroyImmediate(m_cam.gameObject);

            float da = Time.realtimeSinceStartup;
            m_avviato = true;
            try { m_avvia?.Invoke(); }
            catch (Exception e) { Debug.LogException(e); }
            m_secondi = Time.realtimeSinceStartup - da;
            m_prontoDa = Time.realtimeSinceStartup;

            var mondo = Salento.World.SalentoWorld.Instance;
            if (mondo == null || !mondo.IsBuilt) Aggiungi("Il mondo non è stato costruito (vedi l'errore qui sopra, se c'è).");
            Debug.Log($"[Salento] Mondo e sistemi pronti in {m_secondi:0.0} s dalla fine del logo di Unity");
        }

        void OnDestroy()
        {
            Application.logMessageReceived -= SuLog;
            if (m_cam != null) Destroy(m_cam.gameObject);
            if (m_velo != null) Destroy(m_velo);
        }

        void SuLog(string messaggio, string pila, LogType tipo)
        {
            if (tipo != LogType.Exception && tipo != LogType.Error && tipo != LogType.Assert) return;
            string riga = messaggio;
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
            if (m_errori.Count < MaxErrori) m_errori.Add(riga);
            else m_altriErrori++;
        }

        void OnGUI()
        {
            float W = Screen.width, H = Screen.height;
            if (m_testo == null)
                m_testo = new GUIStyle(GUI.skin.label) { wordWrap = true, richText = false };
            GUI.depth = -100;

            if (!m_avviato) { Schermata(W, H); return; }

            if (Application.isMobilePlatform && m_prontoDa > 0f && Time.realtimeSinceStartup - m_prontoDa < SecondiTempo)
            {
                m_testo.fontSize = Mathf.RoundToInt(H * 0.022f);
                m_testo.alignment = TextAnchor.LowerRight;
                m_testo.normal.textColor = new Color(1f, 1f, 1f, 0.8f);
                GUI.Label(new Rect(0, 0, W - H * 0.02f, H - H * 0.02f), $"Mondo pronto in {m_secondi:0} s");
            }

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
            GUI.color = new Color(0.45f, 0.05f, 0.05f, 0.9f);
            GUI.DrawTexture(r, m_velo);
            GUI.color = Color.white;
            GUI.Label(new Rect(r.x + margine * 0.5f, r.y + margine * 0.5f, r.width - margine, r.height - margine), testo, m_testo);
            if (GUI.Button(r, GUIContent.none, GUIStyle.none)) m_nascondiErrori = true;
        }

        /// <summary>Il dipinto a tutto schermo (ritagliato, mai schiacciato), un velo scuro, il logo al centro e la scritta in basso.</summary>
        void Schermata(float W, float H)
        {
            GUI.color = Color.black;
            GUI.DrawTexture(new Rect(0, 0, W, H), m_velo);
            GUI.color = Color.white;
            if (DipintoScelto != null)
            {
                float k = Mathf.Max(W / DipintoScelto.width, H / DipintoScelto.height) * 1.04f;
                float dw = DipintoScelto.width * k, dh = DipintoScelto.height * k;
                GUI.DrawTexture(new Rect((W - dw) * 0.5f, (H - dh) * 0.5f, dw, dh), DipintoScelto);
                GUI.color = new Color(0.05f, 0.03f, 0.02f, 0.45f);
                GUI.DrawTexture(new Rect(0, 0, W, H), m_velo);
                GUI.color = Color.white;
            }
            if (m_logo != null)
            {
                float w = Mathf.Min(W * 0.5f, H * 0.95f, 900f) * 0.96f, h = w * m_logo.height / m_logo.width;
                GUI.DrawTexture(new Rect((W - w) * 0.5f, (H - h) * 0.5f, w, h), m_logo);
            }
            m_testo.fontSize = Mathf.RoundToInt(H * 0.03f);
            m_testo.alignment = TextAnchor.LowerCenter;
            m_testo.normal.textColor = new Color(1f, 0.95f, 0.85f);
            GUI.Label(new Rect(0, 0, W, H - H * 0.06f), "Si prepara il Salento...", m_testo);
        }
    }
}
