using System;
using System.Collections.Generic;

namespace Salento.Missions
{
    /// <summary>
    /// Che cosa si vede nella diretta dei virtualini, inquadratura per inquadratura (lo manda in onda RegiaCalcio).
    /// Niente Unity qui dentro: Tools/prova_diretta.py lo fa girare fuori dal gioco e ne fa un filmato.
    /// Una diretta è una partita sola: gli spezzoni vengono tutti dalle stesse due squadre (campo "partita"), chi gioca in casa ha
    /// sempre la stessa maglia, si attacca sempre dalla stessa parte e all'intervallo si cambia campo. L'immagine si specchia solo
    /// quando da quella parte non c'è altro. Ogni gol ha già il suo spezzone, con la squadra giusta che segna, e parte
    /// in modo che la palla entri quando cambia il punteggio; dopo c'è il replay al rallentatore.
    /// </summary>
    public class CopioneCalcio
    {
        // i nomi dei campi sono quelli di Resources/Salento/video_calcio.json, che scrive Tools/video_calcio.py
        [Serializable] public class Clip
        {
            public string nome, tipo, partita;
            public int bianchi;       // verso dove attacca la squadra in bianco: 1 destra, -1 sinistra
            public int attacca;       // chi ha la palla: 1 i bianchi, -1 gli altri, 0 un po' e un po'
            public float momento;     // quando la palla entra o viene parata
            public float durata;
            [NonSerialized] public float visto;     // fin dove si è già visto in questa partita
            [NonSerialized] public int usi;
        }
        [Serializable] public class Squadre { public string id; public int[] maglia, bordo; }   // i colori di quelli che non sono in bianco
        [Serializable] public class Dati { public Squadre[] partite; public Clip[] clip; }

        public struct Inquadratura
        {
            public Clip clip;
            public float da, dura;      // da dove parte lo spezzone, e quanti secondi veri sta in onda
            public float velocita;      // 1, o meno per il rallentatore
            public bool specchio, replay;
            public float palla;         // dopo quanti secondi veri la palla arriva in porta (negativo: non ci arriva)
            public float gol;           // per il gol in diretta: a che secondo della partita cambia il punteggio (negativo: non è un gol)
            public float coda;          // e quanto si resta dopo
        }

        struct Gol { public float quando; public bool casa; public Clip clip; public bool specchio; }

        public const float Anticipo = 9.5f;             // quanto prima del gol si può attaccare il suo spezzone (video_calcio.py controlla che basti)
        const float Attesa = 5f;                        // e quanto prima, al più tardi, se c'è il tempo
        public const int InGiornata = 5;              // partite in una giornata: è SalaBet.NumPartite, che qui non si vede perché il copione si prova da solo
        const float Lento = 0.5f, LentoFine = 0.65f;

        readonly Dati m_dati;
        readonly List<Gol> m_gol = new List<Gol>();
        Random m_caso = new Random(1);
        Squadre m_squadre;
        bool m_casaBianca;
        int m_primoTempo = 1;      // verso dove attaccano i bianchi nel primo tempo
        float m_durata = 90f;
        int m_prossimoGol, m_replay, m_finale;
        Clip m_ultimo;
        int m_meta;                // quale metà degli spezzoni si preferisce in questa partita

        public CopioneCalcio(Dati dati) { m_dati = dati; }

        /// <summary>I colori delle maglie che si vedono: per il tabellone.</summary>
        public void Maglia(bool casa, out int[] maglia, out int[] bordo)
        {
            bool bianca = casa == m_casaBianca || m_squadre == null;
            maglia = bianca ? s_bianco : m_squadre.maglia;
            bordo = bianca ? s_blu : m_squadre.bordo;
        }
        static readonly int[] s_bianco = { 244, 246, 250 }, s_blu = { 60, 92, 190 };

        /// <summary>Una partita nuova. Con lo stesso seme viene uguale: chi esce dalla sala e rientra ritrova le stesse squadre.
        /// I tempi dei gol vanno da 0 a 1; i colori sono quelli sociali delle due squadre.</summary>
        public void Nuova(int seme, float durata, float[] tempiCasa, float[] tempiOspite, int[] coloreCasa, int[] coloreOspite)
        {
            m_caso = new Random(unchecked(seme * 7919 + 17));
            m_durata = durata;
            m_gol.Clear();
            foreach (float t in tempiCasa) m_gol.Add(new Gol { quando = t * durata, casa = true });
            foreach (float t in tempiOspite) m_gol.Add(new Gol { quando = t * durata, casa = false });
            m_gol.Sort((a, b) => a.quando.CompareTo(b.quando));
            m_prossimoGol = m_finale = 0;
            m_replay = -1;
            m_ultimo = null;
            foreach (var c in m_dati.clip) { c.visto = 0f; c.usi = 0; }

            // le squadre: fra quelle che hanno gli spezzoni per i gol di questa partita
            var buone = new List<(Squadre s, bool bianca)>();
            for (int volte = 1; volte <= 3 && buone.Count == 0; volte++)   // prima senza rivedere mai lo stesso gol
                foreach (var s in m_dati.partite)
                {
                    bool lontana = Distanza(coloreCasa, s) >= Distanza(coloreOspite, s);   // in bianco chi somiglia di meno agli altri
                    if (Bastano(s, lontana, volte)) buone.Add((s, lontana));
                    else if (Bastano(s, !lontana, volte)) buone.Add((s, !lontana));
                }
            if (buone.Count == 0) buone.Add((m_dati.partite[0], true));
            // a turno, non a caso: due partite di fila non vengono dallo stesso campo, e quando quel campo torna si parte dalle azioni dell'altra volta rimaste fuori
            int turno = TurnoDi(seme);
            var scelta = buone[turno % buone.Count];
            m_meta = turno / m_dati.partite.Length % 2;
            m_squadre = scelta.s;
            m_casaBianca = scelta.bianca;

            // il verso: quello che fa specchiare meno gol
            int destra = DaSpecchiare(1), sinistra = DaSpecchiare(-1);
            m_primoTempo = destra == sinistra ? (m_caso.Next(2) == 0 ? 1 : -1) : destra < sinistra ? 1 : -1;
            for (int i = 0; i < m_gol.Count; i++)
            {
                var g = m_gol[i];
                int chi = g.casa == m_casaBianca ? 1 : -1, verso = Verso(g.quando);
                float meglio = float.MaxValue;
                foreach (var c in m_dati.clip)
                {
                    if (c.partita != m_squadre.id || c.tipo != "gol") continue;
                    float peso = c.usi * 10f + (c.attacca != chi ? 1000f : 0f) + (c.bianchi != verso ? 1f : 0f) + (float)m_caso.NextDouble() * 0.5f;
                    if (peso < meglio) { meglio = peso; g.clip = c; }
                }
                if (g.clip == null) continue;
                g.clip.usi++;
                g.specchio = g.clip.bianchi != verso;
                m_gol[i] = g;
            }
            foreach (var c in m_dati.clip) c.usi = 0;
        }

        int Verso(float ora) => ora < m_durata * 0.5f ? m_primoTempo : -m_primoTempo;

        /// <summary>Cresce di uno sia quando si passa alla partita accanto sia quando cambia giornata.</summary>
        static int TurnoDi(int seme) => Math.Abs(seme) / InGiornata + Math.Abs(seme) % InGiornata;

        static float Distanza(int[] a, Squadre s)
        {
            float d = float.MaxValue;
            foreach (var b in new[] { s.maglia, s.bordo })
                d = Math.Min(d, (a[0] - b[0]) * (a[0] - b[0]) + (a[1] - b[1]) * (a[1] - b[1]) + (a[2] - b[2]) * (a[2] - b[2]));
            return d;
        }

        /// <summary>Ci sono gli spezzoni per tutti i gol, usando ognuno non più di tante volte?</summary>
        bool Bastano(Squadre s, bool casaBianca, int volte)
        {
            int bianchi = 0, altri = 0;
            foreach (var c in m_dati.clip) if (c.partita == s.id && c.tipo == "gol") { if (c.attacca > 0) bianchi++; else altri++; }
            int servonoB = 0, servonoA = 0;
            foreach (var g in m_gol) if (g.casa == casaBianca) servonoB++; else servonoA++;
            return servonoB <= bianchi * volte && servonoA <= altri * volte;
        }

        int DaSpecchiare(int primoTempo)
        {
            int n = 0;
            foreach (var g in m_gol)
            {
                int chi = g.casa == m_casaBianca ? 1 : -1, verso = g.quando < m_durata * 0.5f ? primoTempo : -primoTempo;
                bool c_e = false;
                foreach (var c in m_dati.clip) c_e |= c.partita == m_squadre.id && c.tipo == "gol" && c.attacca == chi && c.bianchi == verso;
                if (!c_e) n++;
            }
            return n;
        }

        float Tra(float a, float b) => a + (float)m_caso.NextDouble() * (b - a);

        /// <summary>L'inquadratura che va in onda al secondo "ora" della partita. casa: quanto è probabile che attacchi la squadra di casa;
        /// intensita: quante occasioni (1 normale); finita: la partita è finita, si rivedono i gol.</summary>
        public bool Prossima(float ora, float casa, float intensita, bool finita, out Inquadratura q)
        {
            q = new Inquadratura { velocita = 1f, palla = -1f, gol = -1f };
            if (finita) return Riassunto(ref q);
            while (m_prossimoGol < m_gol.Count && m_gol[m_prossimoGol].quando < ora + 0.5f) m_prossimoGol++;
            float aGol = m_prossimoGol < m_gol.Count ? m_gol[m_prossimoGol].quando - ora : float.MaxValue;
            if (aGol <= Anticipo && m_gol[m_prossimoGol].clip != null)
            {
                var g = m_gol[m_prossimoGol];
                m_replay = m_prossimoGol++;
                q.clip = g.clip;
                q.specchio = g.specchio;
                q.da = Math.Max(0f, g.clip.momento - aGol);
                q.coda = Math.Min(g.clip.durata - g.clip.momento, 2.6f);
                // se ne arriva subito un altro si stacca prima
                if (m_prossimoGol < m_gol.Count) q.coda = Math.Min(q.coda, Math.Max(0.7f, m_gol[m_prossimoGol].quando - g.quando - 2f));
                if (m_prossimoGol >= m_gol.Count) q.coda = FinoAlFischio(g.quando + q.coda, g.clip.durata - g.clip.momento - q.coda, 1f) - g.quando;
                q.palla = aGol;
                q.gol = g.quando;
                q.dura = aGol + q.coda;
                m_ultimo = q.clip;
                return true;
            }
            if (m_replay >= 0)
            {
                var g = m_gol[m_replay];
                m_replay = -1;
                Rivedi(ref q, g.clip, g.specchio, 2.2f, 0.9f, Lento);
                q.dura = FinoAlFischio(ora + q.dura, g.clip.durata - q.da - q.dura * Lento, Lento) - ora;
                if (aGol > q.dura + 4f && ora + q.dura <= m_durata + 1f) return true;
                q = new Inquadratura { velocita = 1f, palla = -1f, gol = -1f };
            }

            if (ora > m_durata - 1.5f) return Riassunto(ref q);   // manca un attimo al fischio: si comincia già a rivedere

            // il resto della partita: fino all'intervallo, al fischio finale o allo spezzone del gol
            float meta = m_durata * 0.5f;
            bool primo = ora < meta - 2.5f;
            int verso = primo ? m_primoTempo : -m_primoTempo;
            float spazio = Math.Max(1.5f, Math.Min((primo ? meta : m_durata + 0.5f) - ora, aGol - Attesa));
            for (int giro = 0; giro < 4; giro++)
            {
                if (giro == 2) foreach (var c in m_dati.clip) { c.visto = 0f; c.usi = 0; }   // visti tutti: si ricomincia
                if (Pesca(verso, giro % 2 == 1, spazio, casa, intensita, ref q)) return true;
            }
            return false;
        }

        /// <summary>Se dopo questa inquadratura resterebbe meno di un paio di secondi, la si tiene fino alla fine (se lo spezzone basta).</summary>
        float FinoAlFischio(float fine, float avanza, float velocita)
        {
            float manca = m_durata + 0.3f - fine;
            return manca > 0f && manca < 2.5f ? fine + Math.Min(manca, Math.Max(0f, avanza / velocita)) : fine;
        }

        /// <summary>Scosta i gol troppo vicini (tempi da 0 a 1, già in ordine): ognuno deve avere il tempo di farsi vedere. Il risultato non cambia.</summary>
        public static void Scosta(float[] casa, float[] ospite, float minimo)
        {
            int n = casa.Length + ospite.Length;
            if (n < 2) return;
            var t = new float[n];
            var chi = new int[n];      // l'indice in "casa", o dopo quelli in "ospite"
            for (int i = 0; i < n; i++) { chi[i] = i; t[i] = i < casa.Length ? casa[i] : ospite[i - casa.Length]; }
            Array.Sort(t, chi);
            minimo = Math.Min(minimo, 0.9f / n);
            for (int i = 1; i < n; i++) t[i] = Math.Max(t[i], t[i - 1] + minimo);
            t[n - 1] = Math.Min(t[n - 1], 0.98f);
            for (int i = n - 2; i >= 0; i--) t[i] = Math.Min(t[i], t[i + 1] - minimo);
            for (int i = 0; i < n; i++) if (chi[i] < casa.Length) casa[chi[i]] = t[i]; else ospite[chi[i] - casa.Length] = t[i];
        }

        bool Pesca(int verso, bool specchio, float spazio, float casa, float intensita, ref Inquadratura q)
        {
            float bianchi = m_casaBianca ? casa : 1f - casa, somma = 0f;
            bool trovato = false;
            int azioni = 0, occasioni = 0, quale = 0;
            foreach (var c in m_dati.clip) if (c.partita == m_squadre.id) { if (c.tipo == "azione") azioni++; else if (c.tipo != "gol") occasioni++; }
            foreach (var c in m_dati.clip)
            {
                if (c.partita != m_squadre.id || c.tipo == "gol") continue;
                bool altraVolta = quale++ % 2 != m_meta;
                if (c == m_ultimo || (c.bianchi == verso) == specchio) continue;
                float da, dura, palla = -1f, peso;
                if (c.tipo == "azione")
                {
                    // le azioni lunghe si vedono a pezzi, riprendendo da dove si era rimasti
                    float resto = c.durata - c.visto;
                    if (resto < 3f) continue;
                    da = c.visto;
                    dura = Math.Min(Tra(6f, 9.5f), Math.Min(spazio, resto));
                    if (resto - dura < 3f && resto <= Math.Min(spazio, 12f)) dura = resto;
                    if (spazio - dura < 2.5f && spazio <= resto) dura = spazio;   // niente avanzi di un secondo prima del fischio
                    peso = 1f / azioni;
                }
                else
                {
                    if (c.usi > 0) continue;
                    da = c.momento > 0f ? Math.Max(0f, c.momento - 6f) : 0f;
                    dura = (c.momento > 0f ? Math.Min(c.durata, c.momento + 3f) : c.durata) - da;
                    if (dura > spazio) continue;   // le occasioni si vedono intere
                    if (spazio - dura < 2.5f) { if (c.durata - da < spazio) continue; dura = spazio; }
                    if (c.momento > 0f) palla = c.momento - da;
                    peso = (c.momento > 0f ? 1.2f * intensita : 0.35f) / occasioni;
                }
                peso *= c.attacca == 0 ? 0.5f : c.attacca > 0 ? bianchi : 1f - bianchi;
                if (altraVolta) peso *= 0.15f;
                somma += peso;
                if (m_caso.NextDouble() * somma >= peso) continue;
                trovato = true;
                q.clip = c; q.da = da; q.dura = dura; q.palla = palla; q.specchio = specchio;
            }
            if (!trovato) return false;
            q.clip.visto = q.da + q.dura;
            q.clip.usi++;
            m_ultimo = q.clip;
            return true;
        }

        static void Rivedi(ref Inquadratura q, Clip c, bool specchio, float prima, float dopo, float velocita)
        {
            q.clip = c;
            q.specchio = specchio;
            q.replay = true;
            q.velocita = velocita;
            float palla = c.momento > 0f ? c.momento : c.durata * 0.5f;
            q.da = Math.Max(0f, palla - prima);
            q.dura = (Math.Min(c.durata, palla + dopo) - q.da) / velocita;
        }

        /// <summary>Dopo il fischio finale: i gol uno dopo l'altro al rallentatore; se non ce ne sono, le occasioni.</summary>
        bool Riassunto(ref Inquadratura q)
        {
            int n = m_finale++;
            if (m_gol.Count > 0)
            {
                var g = m_gol[n % m_gol.Count];
                if (g.clip == null) return false;
                Rivedi(ref q, g.clip, g.specchio, 4f, 1.2f, LentoFine);
                return true;
            }
            var l = new List<Clip>();
            foreach (var c in m_dati.clip) if (c.partita == m_squadre.id && (c.tipo == "tiro" || c.tipo == "parata")) l.Add(c);
            if (l.Count == 0) foreach (var c in m_dati.clip) if (c.partita == m_squadre.id && c.tipo == "azione" && c.attacca != 0) l.Add(c);
            if (l.Count == 0) return false;
            Rivedi(ref q, l[n % l.Count], false, 4f, 1.6f, LentoFine);
            return true;
        }
    }
}
