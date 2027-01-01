using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Video;

namespace Salento.Missions
{
    /// <summary>
    /// La regia dei filmati di calcio sul televisore della sala: manda in onda spezzoni veri
    /// (Resources/Salento/Video/Calcio, fatti da Tools/video_calcio.py) seguendo la partita virtuale in evidenza.
    /// Che cosa si vede lo decide CopioneCalcio; qui ci sono i due lettori che si danno il cambio (quello fermo prepara
    /// l'inquadratura dopo, già sul fotogramma giusto), le divise coi colori delle squadre (Maglie.shader), il sonoro.
    /// Senza filmati il televisore resta quello disegnato a pixel.
    /// </summary>
    public class RegiaCalcio
    {
        const string Cartella = "Salento/Video/Calcio/", Elenco = "Salento/video_calcio";
        const int W = 1024, H = 576;     // la misura dell'immagine: la decide Tools/video_calcio.py
        const int ConMappe = H * 3 / 2;     // nel filmato, sotto l'immagine, ci sono le mappe per colorare le divise
        const float Prima = 2f;     // quanto prima si prepara l'inquadratura dopo: sul telefono aprire un filmato e saltare al punto ci mette

        readonly CopioneCalcio m_copione;
        readonly Dictionary<string, VideoClip> m_filmati = new Dictionary<string, VideoClip>();
        readonly VideoPlayer[] m_lettori = new VideoPlayer[2];
        readonly RenderTexture[] m_rt = new RenderTexture[2];
        readonly RenderTexture m_vestito;      // quello che si vede: l'immagine in onda con le divise colorate
        readonly Material m_maglie;
        CopioneCalcio.Divisa m_casa, m_ospite;

        int m_attivo = -1, m_prossimo = -1;
        long m_frameCercato;
        VideoPlayer m_cercato;      // il lettore che ha appena finito di saltare al punto giusto
        float m_fine;               // quando finisce l'inquadratura in onda (Time.time)
        float m_chiesto;            // quando si è chiesta la prossima
        bool m_avviato, m_pronto;
        CopioneCalcio.Inquadratura m_onda, m_dopo;
        int m_chiave = int.MinValue, m_partita = int.MinValue;
        float[] m_tempi;            // i gol della partita montata: una giornata nuova può avere lo stesso numero (partita caricata)
        bool m_dopoFischio;         // la prossima inquadratura è già per dopo il fischio finale
        float m_oohAlle = -1f;

        public bool HaVideo => m_filmati.Count > 0;
        public Texture Immagine => m_attivo >= 0 ? m_vestito : null;
        public bool Specchio => m_attivo >= 0 && m_onda.specchio;
        /// <summary>In onda c'è un gol rivisto al rallentatore.</summary>
        public bool Replay => m_attivo >= 0 && m_onda.replay;

        /// <summary>I colori delle divise in campo, per il tabellone: di solito quelli sociali, ma chi gioca fuori può avere la seconda maglia.</summary>
        public void Maglia(bool casa, out Color32 maglia, out Color32 bordo)
        {
            var d = casa ? m_casa : m_ospite;
            maglia = Colore(d.maglia);
            bordo = Colore(d.corti);
        }

        static Color32 Colore(int[] c) => c == null ? new Color32(255, 255, 255, 255) : new Color32((byte)c[0], (byte)c[1], (byte)c[2], 255);

        /// <summary>Colora le divise del fotogramma in onda. Da chiamare a ogni fotogramma del gioco, se no il filmato va a scatti.</summary>
        public void Vesti()
        {
            if (m_attivo < 0) return;
            CopioneCalcio.Divisa bianchi = m_onda.casaBianca ? m_casa : m_ospite, blu = m_onda.casaBianca ? m_ospite : m_casa;
            m_maglie.SetVector(s_bianchi, Tinta(bianchi.maglia));
            m_maglie.SetVector(s_bianchiCorti, Tinta(bianchi.corti));
            m_maglie.SetVector(s_blu, Tinta(blu.maglia));
            m_maglie.SetVector(s_bluCorti, Tinta(blu.corti));
            var prima = RenderTexture.active;
            Graphics.Blit(m_rt[m_attivo], m_vestito, m_maglie);
            RenderTexture.active = prima;
        }
        static readonly int s_bianchi = Shader.PropertyToID("_Bianchi"), s_bianchiCorti = Shader.PropertyToID("_BianchiCorti"),
            s_blu = Shader.PropertyToID("_Blu"), s_bluCorti = Shader.PropertyToID("_BluCorti");

        static Vector4 Tinta(int[] c) { Color v = Colore(c); return new Vector4(v.r, v.g, v.b, 1f); }

        public RegiaCalcio(Transform padre)
        {
            var testo = Resources.Load<TextAsset>(Elenco);
            var dati = testo != null ? JsonUtility.FromJson<CopioneCalcio.Dati>(testo.text) : null;
            if (dati == null || dati.clip == null || dati.partite == null || dati.partite.Length == 0) return;
            var maglie = Resources.Load<Shader>("Salento/Maglie");
            if (maglie == null || !maglie.isSupported) return;      // senza, le divise sarebbero tutte grigie: meglio il campo disegnato
            var ci_sono = new List<CopioneCalcio.Clip>();
            foreach (var c in dati.clip)
            {
                var v = Resources.Load<VideoClip>(Cartella + c.nome);
                if (v == null) continue;
                m_filmati[c.nome] = v;
                ci_sono.Add(c);
            }
            if (m_filmati.Count == 0) return;
            dati.clip = ci_sono.ToArray();
            m_copione = new CopioneCalcio(dati);
            m_maglie = new Material(maglie) { name = "tv_maglie" };
            m_vestito = new RenderTexture(W, H, 0, RenderTextureFormat.ARGB32) { name = "tv_video", filterMode = FilterMode.Bilinear };

            var go = new GameObject("Regia calcio");
            go.transform.SetParent(padre, false);
            for (int i = 0; i < 2; i++)
            {
                m_rt[i] = new RenderTexture(W, ConMappe, 0, RenderTextureFormat.ARGB32) { name = "tv_video_" + i, filterMode = FilterMode.Bilinear };
                var v = go.AddComponent<VideoPlayer>();
                v.playOnAwake = false;
                v.isLooping = false;   // gli spezzoni non superano mai il filmato: in fondo resta fermo, non riparte dall'inizio
                v.skipOnDrop = true;
                v.waitForFirstFrame = true;
                v.timeUpdateMode = VideoTimeUpdateMode.GameTime;   // in pausa si ferma anche il filmato, se no il gol va per conto suo
                v.audioOutputMode = VideoAudioOutputMode.None;
                v.renderMode = VideoRenderMode.RenderTexture;
                v.targetTexture = m_rt[i];
                v.aspectRatio = VideoAspectRatio.FitOutside;
                v.seekCompleted += x => { m_cercato = x; m_frameCercato = x.frame; };
                m_lettori[i] = v;
            }
            m_folla = go.AddComponent<AudioSource>();
            m_effetti = go.AddComponent<AudioSource>();
            foreach (var a in new[] { m_folla, m_effetti }) { a.playOnAwake = false; a.spatialBlend = 0f; }
            m_folla.loop = true;
            m_folla.volume = 0f;
            SuoniCalcio.Prepara();   // si fanno entrando nella sala, non a metà partita
        }

        // ------------------------------------------------------------------ il sonoro: folla, fischi, boato del gol

        readonly AudioSource m_folla, m_effetti;
        SalaBet.Fase m_faseSentita = SalaBet.Fase.Scommesse;
        int m_chiaveSentita = int.MinValue, m_golSentiti;
        float m_oraSentita, m_sfogo, m_ultimoSuono;

        /// <summary>
        /// La folla del campo sotto le immagini (forte con la diretta a tutto schermo, piano se il televisore è solo nella
        /// sala), i fischi dell'arbitro a inizio, metà e fine partita, l'"ohhh" sui tiri e il boato ai gol.
        /// I suoni sono fatti dal gioco (SuoniCalcio), come gli altri di SalentoAudio: niente file.
        /// </summary>
        void Suona(SalaBet.Momento m)
        {
            float ora = Time.time, dt = Mathf.Clamp(ora - m_ultimoSuono, 0f, 0.5f);
            m_ultimoSuono = ora;
            bool vivo = m.fase == SalaBet.Fase.Diretta || m.fase == SalaBet.Fase.Risultati && m.ora < m.durata + 10f;
            float vol = Core.SalentoAudio.SfxVolume * (SalaBet.InDiretta ? 1f : 0.35f);
            m_effetti.volume = vol;
            if (vivo && !m_folla.isPlaying) { m_folla.clip = SuoniCalcio.Folla; m_folla.Play(); }

            if (m.chiave != m_chiaveSentita)
            {
                // un'altra partita o un'altra fase: fischi solo se la fase è andata avanti davvero
                if (m_chiaveSentita != int.MinValue && m.fase != m_faseSentita)
                {
                    if (m.fase == SalaBet.Fase.Diretta && m.ora < 3f) m_effetti.PlayOneShot(SuoniCalcio.FischioInizio);
                    else if (m.fase == SalaBet.Fase.Risultati && m.ora < m.durata + 3f) { m_effetti.PlayOneShot(SuoniCalcio.FischioFine); m_effetti.PlayOneShot(SuoniCalcio.Boato, 0.5f); m_sfogo = 0.7f; }
                }
                m_chiaveSentita = m.chiave;
                m_faseSentita = m.fase;
                m_golSentiti = m.golCasa + m.golOspite;
                m_oraSentita = m.ora;
            }
            if (m.fase == SalaBet.Fase.Diretta)
            {
                if (m_oraSentita < m.durata * 0.5f && m.ora >= m.durata * 0.5f) m_effetti.PlayOneShot(SuoniCalcio.FischioMeta);
                if (m.golCasa + m.golOspite > m_golSentiti) { m_effetti.PlayOneShot(SuoniCalcio.Boato); m_sfogo = 1f; }
                if (m_oohAlle > 0f && ora >= m_oohAlle) { m_oohAlle = -1f; m_effetti.PlayOneShot(SuoniCalcio.Ooh, 0.8f); m_sfogo = Mathf.Max(m_sfogo, 0.5f); }
                if (m.prossimoGol >= 0f && m.prossimoGol < 3f) m_sfogo = Mathf.Max(m_sfogo, 0.45f * (1f - m.prossimoGol / 3f));
            }
            m_golSentiti = m.golCasa + m.golOspite;
            m_oraSentita = m.ora;

            m_sfogo = Mathf.MoveTowards(m_sfogo, 0f, dt * 0.15f);
            float voluto = vivo ? vol * (0.45f + 0.55f * m_sfogo) : 0f;
            m_folla.volume = Mathf.MoveTowards(m_folla.volume, voluto, dt * 0.8f);
            if (!vivo && m_folla.volume <= 0f && m_folla.isPlaying) m_folla.Stop();
        }

        /// <summary>Da chiamare spesso (il televisore lo fa 10 volte al secondo). Vero se in onda c'è un filmato.</summary>
        public bool Aggiorna()
        {
            if (!HaVideo) return false;
            var m = SalaBet.InRegia();
            Suona(m);
            float ora = Time.time;
            bool altra = m.partita != m_partita || m.tempiCasa != m_tempi;
            if (altra)
            {
                m_partita = m.partita;
                m_tempi = m.tempiCasa;
                m_copione.Nuova(m.partita, m.durata, m.tempiCasa, m.tempiOspite);
                m_casa = new CopioneCalcio.Divisa { maglia = Rgb(m.magliaCasa), corti = Rgb(m.bordoCasa) };
                m_ospite = new CopioneCalcio.Divisa { maglia = Rgb(m.magliaOspite), corti = Rgb(m.bordoOspite) };
                CopioneCalcio.Divise(ref m_casa, ref m_ospite);
            }
            if (altra || m.chiave != m_chiave)
            {
                // cambia partita o fase: si stacca subito
                m_chiave = m.chiave;
                m_fine = 0f;
                m_oohAlle = -1f;
                if (m_prossimo >= 0 && (altra || !m_dopoFischio || m.fase != SalaBet.Fase.Risultati)) { m_lettori[m_prossimo].Stop(); m_prossimo = -1; }
                m_chiesto = ora;
            }
            if (m.fase == SalaBet.Fase.Scommesse) { Spegni(); return false; }   // mentre si scommette niente filmati: fondo neutro

            // la prossima inquadratura si prepara prima, nel lettore che non è in onda
            if (m_prossimo < 0 && ora >= m_fine - Prima)
            {
                float fra = Mathf.Max(0f, m_fine - ora);
                if (!Scegli(m, m.ora + fra, out m_dopo))
                {
                    if (ora >= m_fine) Spegni();
                    return m_attivo >= 0;
                }
                m_prossimo = m_attivo == 0 ? 1 : 0;
                var v = m_lettori[m_prossimo];
                v.Stop();
                v.clip = m_filmati[m_dopo.clip.nome];
                v.playbackSpeed = 1f;
                v.Prepare();
                m_avviato = m_pronto = false;
                m_dopoFischio = m.ora + fra >= m.durata;
                m_chiesto = Mathf.Max(ora, m_fine);
            }
            if (m_prossimo >= 0)
            {
                var v = m_lettori[m_prossimo];
                if (!m_avviato && v.isPrepared)
                {
                    // dall'inizio non serve saltare; altrimenti si aspetta che il salto sia finito, se no si vede l'inizio dello spezzone
                    if (m_dopo.da < 0.05f) { m_cercato = v; m_frameCercato = v.frame; }
                    else { m_cercato = null; v.time = m_dopo.da; }
                    v.Play();
                    m_avviato = true;
                }
                // due fotogrammi dopo il salto: la sua immagine tiene ancora per un attimo l'ultima inquadratura che aveva mostrato
                if (m_avviato && !m_pronto && m_cercato == v && v.frame >= m_frameCercato + 2)
                {
                    m_pronto = true;
                    if (ora < m_fine) v.Pause();   // fermo sul fotogramma giusto finché non tocca a lui
                }
                if (!m_avviato && ora >= m_chiesto + 4f) { v.Stop(); m_prossimo = -1; }   // non si apre: se ne prova un altro
                else if (ora >= m_fine && (m_pronto || m_avviato && ora >= m_chiesto + 1.5f))
                {
                    if (m_attivo >= 0 && m_attivo != m_prossimo) m_lettori[m_attivo].Pause();
                    m_attivo = m_prossimo;
                    m_prossimo = -1;
                    m_onda = m_dopo;
                    Vesti();
                    v.playbackSpeed = m_onda.velocita;
                    v.Play();
                    m_fine = ora + (m_onda.gol >= 0f ? Mathf.Max(0.5f, m_onda.gol + m_onda.coda - m.ora) : m_onda.dura);
                    m_oohAlle = m_onda.palla > 0f && m_onda.gol < 0f ? ora + m_onda.palla : -1f;
                }
            }
            Accorda(m.ora);
            return m_attivo >= 0;
        }

        /// <summary>La palla deve entrare quando cambia il punteggio: se il filmato è partito un po' tardi (o il telefono ha perso
        /// fotogrammi) lo si fa correre appena di più, o di meno. Non si nota.</summary>
        void Accorda(float ora)
        {
            if (m_attivo < 0 || m_onda.gol < 0f) return;
            var v = m_lettori[m_attivo];
            float manca = m_onda.gol - ora, filmato = m_onda.clip.momento - (float)v.time;
            float passo = manca > 0.3f && filmato > 0f ? Mathf.Clamp(filmato / manca, 0.8f, 1.3f) : 1f;
            if (Mathf.Abs(passo - v.playbackSpeed) > 0.03f) v.playbackSpeed = passo;
        }

        static int[] Rgb(Color32 c) => new int[] { c.r, c.g, c.b };

        /// <summary>Il giocatore è uscito dalla sala: i lettori si fermano.</summary>
        public void Ferma()
        {
            Spegni();
            if (m_folla != null) { m_folla.Stop(); m_folla.volume = 0f; m_effetti.Stop(); }
            m_chiaveSentita = int.MinValue;
            m_chiave = int.MinValue;
        }

        void Spegni()
        {
            foreach (var v in m_lettori) if (v != null) v.Stop();
            m_attivo = m_prossimo = -1;
            m_fine = 0f;
        }

        bool Scegli(SalaBet.Momento m, float ora, out CopioneCalcio.Inquadratura q)
        {
            // chi attacca: chi ha più gol attesi, e nel finale chi sta perdendo
            float casa = m.attesiCasa / Mathf.Max(0.01f, m.attesiCasa + m.attesiOspite);
            if (ora > m.durata * 0.6f && m.golCasa != m.golOspite) casa += m.golCasa < m.golOspite ? 0.2f : -0.2f;
            float intensita = Mathf.Clamp((m.attesiCasa + m.attesiOspite) / 2.6f, 0.5f, 1.8f);
            return m_copione.Prossima(ora, Mathf.Clamp(casa, 0.15f, 0.85f), intensita, m.fase == SalaBet.Fase.Risultati || ora >= m.durata, out q);
        }
    }

    /// <summary>
    /// I suoni della partita, fatti al volo la prima volta che servono (come quelli di SalentoAudio): la folla in loop
    /// è rumore filtrato più tante "voci" a sillabe su vocali diverse; il boato e l'"ohhh" sono le stesse voci tenute;
    /// il fischietto è un fischio a pallina, una nota alta che trilla.
    /// </summary>
    static class SuoniCalcio
    {
        const int Hz = 22050;
        static AudioClip s_folla, s_boato, s_ooh, s_inizio, s_meta, s_fine;
        static readonly System.Random s_caso = new System.Random(7);

        public static AudioClip Folla => s_folla != null ? s_folla : (s_folla = Crea("folla", Morbido(FaiFolla())));
        public static AudioClip Boato => s_boato != null ? s_boato : (s_boato = Crea("boato", Morbido(FaiVoci(4.2f, 26, 520f, 1300f, 0.25f, 1.6f, false))));
        public static AudioClip Ooh => s_ooh != null ? s_ooh : (s_ooh = Crea("ooh", Morbido(FaiVoci(2.2f, 20, 300f, 460f, 0.45f, 0.4f, true))));
        public static AudioClip FischioInizio => s_inizio != null ? s_inizio : (s_inizio = Crea("fischio_inizio", Fischio(1.1f)));
        public static AudioClip FischioMeta => s_meta != null ? s_meta : (s_meta = Crea("fischio_meta", Fischio(0.3f, 0.9f)));
        public static AudioClip FischioFine => s_fine != null ? s_fine : (s_fine = Crea("fischio_fine", Fischio(0.3f, 0.3f, 1.3f)));

        public static void Prepara() { var x = new[] { Folla, Boato, Ooh, FischioInizio, FischioMeta, FischioFine }; }

        /// <summary>Filtro passa-banda (biquad RBJ).</summary>
        class Banda
        {
            readonly float b0, b2, a1, a2;
            float x1, x2, y1, y2;
            public Banda(float f, float q)
            {
                float w = 2f * Mathf.PI * f / Hz, al = Mathf.Sin(w) / (2f * q), a0 = 1f + al;
                b0 = al / a0; b2 = -al / a0; a1 = -2f * Mathf.Cos(w) / a0; a2 = (1f - al) / a0;
            }
            public float F(float x)
            {
                float y = b0 * x + b2 * x2 - a1 * y1 - a2 * y2;
                x2 = x1; x1 = x; y2 = y1; y1 = y;
                return y;
            }
        }

        /// <summary>Toglie il fruscio alto (sopra i 2,5 kHz circa): la folla sentita da lontano, non pioggia.</summary>
        static float[] Morbido(float[] a)
        {
            float k = 1f - Mathf.Exp(-2f * Mathf.PI * 2500f / Hz), y1 = 0f, y2 = 0f;
            for (int i = 0; i < a.Length; i++) { y1 += k * (a[i] - y1); y2 += k * (y1 - y2); a[i] = y2; }
            return a;
        }

        static float Rumore() => (float)s_caso.NextDouble() * 2f - 1f;
        static float Tra(float a, float b) => a + (float)s_caso.NextDouble() * (b - a);

        static AudioClip Crea(string nome, float[] s)
        {
            float picco = 0.0001f;
            foreach (float v in s) picco = Mathf.Max(picco, Mathf.Abs(v));
            for (int i = 0; i < s.Length; i++) s[i] *= 0.85f / picco;
            var c = AudioClip.Create("calcio_" + nome, s.Length, 1, Hz, false);
            c.SetData(s, 0);
            return c;
        }

        /// <summary>Tante voci: rumore stretto attorno a una vocale, a sillabe (chiacchiera) o tenuto (boato, ohhh).</summary>
        static void Voci(float[] a, int quante, float fMin, float fMax, bool sillabe, float forza)
        {
            for (int v = 0; v < quante; v++)
            {
                var b = new Banda(Tra(fMin, fMax), Tra(4f, 8f));
                float sil = Tra(2.5f, 5.5f), ph = Tra(0f, 6.3f), onda = Tra(0.1f, 0.35f), ph2 = Tra(0f, 6.3f), amp = Tra(0.6f, 1.2f) * forza;
                for (int i = 0; i < a.Length; i++)
                {
                    float t = (float)i / Hz;
                    float inv = sillabe ? Mathf.Max(0f, Mathf.Sin(2f * Mathf.PI * sil * t + ph)) : 1f;
                    inv *= 0.55f + 0.45f * Mathf.Sin(2f * Mathf.PI * onda * t + ph2);
                    a[i] += b.F(Rumore()) * inv * inv * amp;
                }
            }
        }

        static float[] FaiFolla()
        {
            const float Giro = 8f;
            int n = (int)(Hz * (Giro + 1f)), giro = (int)(Hz * Giro);
            var a = new float[n];
            var basso = new Banda(450f, 0.5f);
            var alto = new Banda(1600f, 0.8f);
            for (int i = 0; i < n; i++) { float r = Rumore(); a[i] = basso.F(r) * 0.55f + alto.F(r) * 0.18f; }
            Voci(a, 16, 350f, 1100f, true, 2.2f);
            // il giro si chiude senza scatto: l'ultimo secondo sfuma nel primo
            var s = new float[giro];
            for (int i = 0; i < giro; i++)
            {
                float k = i < Hz ? (float)i / Hz : 1f;
                s[i] = a[i] * k + (i < Hz ? a[i + giro] * (1f - k) : 0f);
            }
            return s;
        }

        static float[] FaiVoci(float durata, int quante, float fMin, float fMax, float salita, float tenuta, bool scende)
        {
            int n = (int)(Hz * durata);
            var a = new float[n];
            var aria = new Banda(1100f, 0.6f);
            for (int i = 0; i < n; i++) a[i] = aria.F(Rumore()) * 0.35f;
            Voci(a, quante, fMin, fMax, false, 2.5f);
            for (int i = 0; i < n; i++)
            {
                float t = (float)i / Hz;
                float inv = t < salita ? t / salita : t < salita + tenuta ? 1f : Mathf.Exp(-(t - salita - tenuta) * (scende ? 3.5f : 1.6f));
                a[i] *= inv * Mathf.Min(1f, (n - i) / (Hz * 0.05f));
            }
            return a;
        }

        /// <summary>Il fischietto dell'arbitro: una nota alta che trilla, per ogni tratto; fra un tratto e l'altro una pausa.</summary>
        static float[] Fischio(params float[] tratti)
        {
            const float Pausa = 0.14f;
            float tot = 0f;
            foreach (float d in tratti) tot += d + Pausa;
            var a = new float[(int)(Hz * tot)];
            var soffio = new Banda(3100f, 3f);
            int i0 = 0;
            float fase = 0f;
            foreach (float d in tratti)
            {
                int n = (int)(Hz * d);
                for (int i = 0; i < n && i0 + i < a.Length; i++)
                {
                    float t = (float)i / Hz;
                    float trillo = Mathf.Sin(2f * Mathf.PI * 27f * t);
                    fase += 2f * Mathf.PI * (2950f + 140f * trillo) / Hz;
                    float inv = Mathf.Min(1f, t / 0.012f) * Mathf.Min(1f, (d - t) / 0.03f);
                    a[i0 + i] = (Mathf.Sin(fase) * (0.7f + 0.3f * trillo) + soffio.F(Rumore()) * 0.6f) * inv;
                }
                i0 += n + (int)(Hz * Pausa);
            }
            return a;
        }
    }
}
